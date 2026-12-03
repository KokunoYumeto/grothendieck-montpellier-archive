#!/usr/bin/env python3
"""Audit outline/contents destinations against exact edition headings.

The matching unit is one bold heading (possibly wrapped), never all large text
on a page. A pass requires the destination at that heading, expected cote
metadata for a text, and a contents link to the same destination. Unrecognized
or ambiguous typography is REVIEW. This is not a manuscript or mathematics check.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata
import fitz


def plain(text):
    return ''.join(c.lower() for c in unicodedata.normalize('NFKD', text) if c.isalnum())


def union(rects):
    return [min(r[0] for r in rects), min(r[1] for r in rects),
            max(r[2] for r in rects), max(r[3] for r in rects)]


def page_headings(page):
    """Merge same-baseline fragments and up to four wrapped bold lines.

    All spans of a heading line are retained, including math subscripts. Large
    mathematical glyphs alone cannot initiate a heading candidate.
    """
    raw, all_lines = [], []
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            spans = line.get('spans', [])
            text = ''.join(s['text'] for s in spans)
            all_lines.append({'text': text, 'bbox': list(line['bbox'])})
            bold = [s for s in spans if s['size'] > 11.1
                    and ('bold' in s['font'].lower() or s.get('flags', 0) & 16)
                    and any(c.isalnum() for c in s['text'])]
            if bold:
                raw.append({'text': text, 'bbox': list(line['bbox']),
                            'size': max(s['size'] for s in bold)})
    raw.sort(key=lambda h: (round(h['bbox'][1], 1), h['bbox'][0]))
    lines = []
    for h in raw:
        if (lines and abs(lines[-1]['bbox'][1] - h['bbox'][1]) < 2
                and abs(lines[-1]['size'] - h['size']) < .5
                and h['bbox'][0] >= lines[-1]['bbox'][2] - 2):
            lines[-1]['text'] += ' ' + h['text']
            lines[-1]['bbox'] = union([lines[-1]['bbox'], h['bbox']])
        else:
            lines.append(dict(h))
    headings = []
    for i, h in enumerate(lines):
        parts = [h]
        for j in range(i, min(i + 4, len(lines))):
            if j > i:
                previous, current = lines[j - 1], lines[j]
                gap = current['bbox'][1] - previous['bbox'][3]
                if (abs(current['size'] - h['size']) >= .5
                        or not (-h['size'] * .5 <= gap <= h['size'] * .8)
                        or abs(current['bbox'][0] - h['bbox'][0]) > 5):
                    break
                parts.append(current)
            text = ' '.join(p['text'] for p in parts)
            headings.append({'text': text, 'normalized': plain(text),
                             'bbox': union([p['bbox'] for p in parts]), 'size': h['size']})
    return headings, all_lines


def destination_point(page, details):
    point = details.get('to')
    if point is None:
        return None
    point = fitz.Point(point)
    # Named destinations are PDF bottom-origin coordinates. Text coordinates
    # are unrotated MuPDF coordinates, also on /Rotate=90 landscape leaves.
    if details.get('nameddest') or details.get('kind') == fitz.LINK_NAMED:
        point *= page.transformation_matrix
    return [point.x, point.y]


def metadata_cote(lines, heading):
    candidates = []
    for line in lines:
        if heading['bbox'][3] - 2 <= line['bbox'][1] <= heading['bbox'][3] + 180:
            match = re.search(r'\bCote\s+(\d+(?:-\d+)*)\b', line['text'])
            if match:
                candidates.append((line['bbox'][1], match.group(1), line['text']))
    return min(candidates) if candidates else None


def audit_pdf(pdf):
    document = fitz.open(pdf)
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    outline = document.get_toc(simple=False)
    named_counts = Counter(r[3].get('nameddest') for r in outline if r[3].get('nameddest'))
    coordinate_counts = Counter((r[2], tuple(r[3]['to'])) for r in outline if r[3].get('to') is not None)
    page_data = [page_headings(page) for page in document]
    all_headings = defaultdict(list)
    for number, (headings, _) in enumerate(page_data, 1):
        for h in headings:
            all_headings[h['normalized']].append((number, h))
    first_body_page = min((r[2] for r in outline if r[2] > 0), default=len(document) + 1)
    contents_links = defaultdict(list)
    for number in range(first_body_page - 1):
        for link in document[number].get_links():
            if link.get('nameddest'):
                contents_links[link['nameddest']].append((number + 1, link))
    rows = []
    for ordinal, (level, title, physical, details) in enumerate(outline, 1):
        match = re.search(r'\s*\(cotes?\s+([^)]+)\)\s*$', title)
        expected_cote = match.group(1) if match else ''
        expected_title = title[:match.start()] if match else title
        expected = plain(expected_title)
        candidates = all_headings.get(expected, [])
        local = [h for number, h in candidates if number == physical]
        reasons, point = [], None
        if named_counts.get(details.get('nameddest'), 0) > 1:
            reasons.append('outline destination name reused')
        if details.get('to') is not None and coordinate_counts[(physical, tuple(details['to']))] > 1:
            reasons.append('outline destination coordinate reused')
        if not 1 <= physical <= len(document):
            reasons.append('destination page is absent')
        else:
            point = destination_point(document[physical - 1], details)
        positioned = []
        for h in local:
            if point is None:
                continue
            delta = point[1] - h['bbox'][1]
            # A chapter anchor precedes its mandated top skip; a text/back
            # heading has a fresh phantomsection immediately at its heading.
            lower = -30 if h['size'] >= 13 else -8
            if lower <= delta <= 8 and abs(point[0] - h['bbox'][0]) <= 8:
                positioned.append(h)
        if not local:
            reasons.append('exact bold heading absent at destination')
        if point is None:
            reasons.append('destination coordinate unavailable')
        elif not positioned:
            reasons.append('destination is not at the matching heading')
        elif len(positioned) > 1:
            reasons.append('more than one exact heading at destination')
        heading = positioned[0] if len(positioned) == 1 else (local[0] if len(local) == 1 else None)
        found_cote, cote_line = '', ''
        if expected_cote and heading and 1 <= physical <= len(document):
            metadata = metadata_cote(page_data[physical - 1][1], heading)
            if metadata:
                _, found_cote, cote_line = metadata
            if found_cote != expected_cote:
                reasons.append('text cote metadata does not match outline')
        elif expected_cote:
            reasons.append('text cote metadata cannot be checked')
        links = contents_links.get(details.get('nameddest', ''), [])
        if not links:
            reasons.append('matching contents link absent')
        elif any(link.get('page', -1) + 1 != physical or link.get('to') != details.get('to') for _, link in links):
            reasons.append('contents link and outline target different coordinates')
        rows.append({
            'pdf': pdf.stem, 'pdf_sha256': digest, 'outline_ordinal': ordinal,
            'level': level, 'title': title, 'physical_destination': physical,
            'named_destination': details.get('nameddest', ''),
            'destination_x': '' if point is None else round(point[0], 3),
            'destination_y': '' if point is None else round(point[1], 3),
            'heading_present_at_destination': int(bool(local)),
            'heading_text': '' if heading is None else heading['text'],
            'heading_bbox': '' if heading is None else ','.join(f'{v:.3f}' for v in heading['bbox']),
            'anchor_minus_heading_top_pt': '' if point is None or heading is None else round(point[1] - heading['bbox'][1], 3),
            'possible_heading_pages': ','.join(map(str, sorted(set(p for p, _ in candidates)))),
            'expected_cote': expected_cote, 'metadata_cote': found_cote,
            'metadata_cote_line': cote_line, 'contents_link_instances': len(links),
            'contents_link_origin_pages': ','.join(map(str, sorted(set(p for p, _ in links)))),
            'status': 'REVIEW' if reasons else 'PASS', 'reason': '; '.join(reasons),
        })
    return rows, {'pdf': str(pdf), 'pdf_sha256': digest, 'physical_pages': len(document),
                  'outline_destinations': len(outline), 'status_counts': dict(Counter(r['status'] for r in rows))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdfs', nargs='*', type=Path)
    parser.add_argument('--books-dir', type=Path, help='Discover all seven books and four forms, not SAMPLE.')
    parser.add_argument('--expect-pdfs', type=int)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--summary', type=Path)
    parser.add_argument('--fail-on-review', action='store_true')
    args = parser.parse_args()
    pdfs = list(args.pdfs)
    if args.books_dir:
        pdfs.extend(p for p in args.books_dir.glob('*.pdf')
                    if re.fullmatch(r'(?:I|II|III|IV|V|VI|W)_(?:FR_(?:lecture|complet)|EN_(?:reading|full))', p.stem))
    pdfs = sorted(set(pdfs))
    if not pdfs:
        parser.error('No PDFs selected.')
    if args.expect_pdfs is not None and len(pdfs) != args.expect_pdfs:
        parser.error(f'Expected {args.expect_pdfs} PDFs; selected {len(pdfs)}.')
    rows, summaries = [], []
    for pdf in pdfs:
        part, summary = audit_pdf(pdf)
        rows.extend(part)
        summaries.append(summary)
    if not rows:
        parser.error('Selected PDFs contain no outline entries; no navigation check is possible.')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    counts = dict(Counter(r['status'] for r in rows))
    summary_path = args.summary or args.output.with_suffix('.json')
    summary_path.write_text(json.dumps({
        'check': 'Exact bold heading, target position, text cote metadata and contents destination agreement',
        'limits': 'Unrecognized typography is flagged for manual review. This does not audit manuscript readings or mathematical truth.',
        'pdf_count': len(pdfs), 'outline_destinations': len(rows), 'status_counts': counts,
        'pdfs': summaries, 'tsv': str(args.output),
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Checked {len(rows)} outline destinations in {len(pdfs)} PDFs: {counts}.')
    if args.fail_on_review and (counts.get('REVIEW') or any(not p['outline_destinations'] for p in summaries)):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
