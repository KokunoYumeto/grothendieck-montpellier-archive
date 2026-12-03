#!/usr/bin/env python3
"""Bounded PDF scan/manuscript-label geometry audit.

Only actual PDF /NM ARCH annotations resolved through the matching runtime
ledger participate. Different rectangles of the same logical mark are one
label, and their internal intersections are never counted. This intentionally
does not compare font ascender/descender boxes or arbitrary authorial notes.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import csv
import hashlib
import itertools
import json
from pathlib import Path
import fitz


def rectangle_values(rect):
    return [round(v, 4) for v in rect]


def audit_pdf(pdf, tolerance):
    ledger_path = pdf.with_suffix('.archive-links.tsv')
    with ledger_path.open(encoding='utf-8', newline='') as handle:
        ledger = {row['marker']: row for row in csv.DictReader(handle, delimiter='\t')}
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    document = fitz.open(pdf)
    events, labels, diagnostics = [], [], []
    rectangles_total = 0
    label_identities = set()
    for page in document:
        # PyMuPDF link rectangles are in the displayed page coordinate system;
        # page.rect includes /Rotate=90. Do not compare them to portrait bounds.
        bounds = page.rect
        groups = defaultdict(list)
        records = {}
        for link in page.get_links():
            xref = link.get('xref', 0)
            if not xref:
                continue
            key_type, value = document.xref_get_key(xref, 'NM')
            if key_type != 'string' or not value.startswith('ARCH'):
                continue
            for marker in value[4:].split(','):
                record = ledger.get(marker)
                if not record:
                    diagnostics.append({'physical_page': page.number + 1, 'xref': xref,
                                        'message': 'Annotation marker absent from runtime ledger', 'marker': marker})
                    continue
                if record['kind'] not in ('scan', 'mspage'):
                    continue
                sid = record['source_id']
                if not sid or link.get('uri') != record['url']:
                    diagnostics.append({'physical_page': page.number + 1, 'xref': xref,
                                        'message': 'Label has no source ID or its URI disagrees with the runtime ledger',
                                        'marker': marker, 'source_id': sid})
                    continue
                groups[sid].append({'rect': fitz.Rect(link['from']), 'xref': xref,
                                    'marker': marker, 'uri': link.get('uri', '')})
                records[sid] = record
                label_identities.add(sid)
        for sid, rects in groups.items():
            # An ancestor and its descendant can share one annotation. Count
            # each actual rectangle once per logical label, not once per ID.
            unique = {(r['xref'], tuple(r['rect'])): r for r in rects}
            groups[sid] = list(unique.values())
            rectangles_total += len(unique)
            labels.append({'pdf': str(pdf), 'pdf_sha256': digest, 'physical_page': page.number + 1,
                           'rotation_degrees': page.rotation, 'source_id': sid,
                           'kind': records[sid]['kind'], 'cote': records[sid]['cote'],
                           'scan': records[sid]['scan'], 'rectangles': len(unique),
                           'bounds': json.dumps([rectangle_values(r['rect']) for r in unique.values()])})
            for item in unique.values():
                r = item['rect']
                excess = max(bounds.x0 - r.x0, bounds.y0 - r.y0, r.x1 - bounds.x1, r.y1 - bounds.y1, 0)
                if excess > tolerance:
                    events.append({'pdf': str(pdf), 'pdf_sha256': digest, 'physical_page': page.number + 1,
                                   'kind': 'label_annotation_outside_page', 'source_id_a': sid, 'source_id_b': '',
                                   'xref_a': item['xref'], 'xref_b': '', 'rectangle_a': rectangle_values(r),
                                   'rectangle_b': [], 'intersection': [], 'width_pt': '', 'height_pt': '',
                                   'maximum_outside_pt': round(excess, 4),
                                   'finding': 'Inspect for clipped label ink; annotation bounds extend beyond the displayed page.'})
        for sid_a, sid_b in itertools.combinations(sorted(groups), 2):
            intersections = []
            for a in groups[sid_a]:
                for b in groups[sid_b]:
                    # A shared ancestor/descendant annotation is one printed
                    # run, not two independently positioned margin labels.
                    if a['xref'] == b['xref']:
                        continue
                    intersection = a['rect'] & b['rect']
                    if intersection.width > tolerance and intersection.height > tolerance:
                        intersections.append((intersection.get_area(), a, b, intersection))
            if intersections:
                _, a, b, inter = max(intersections, key=lambda v: v[0])
                events.append({'pdf': str(pdf), 'pdf_sha256': digest, 'physical_page': page.number + 1,
                               'kind': 'distinct_label_annotations_intersect',
                               'source_id_a': sid_a, 'source_id_b': sid_b, 'xref_a': a['xref'], 'xref_b': b['xref'],
                               'rectangle_a': rectangle_values(a['rect']), 'rectangle_b': rectangle_values(b['rect']),
                               'intersection': rectangle_values(inter), 'width_pt': round(inter.width, 4),
                               'height_pt': round(inter.height, 4), 'maximum_outside_pt': '',
                               'finding': 'Distinct logical labels overlap; inspect the actual glyphs and repair a confirmed collision.'})
    if not label_identities:
        diagnostics.append({'message': 'PDF has no identified scan or manuscript-page labels; no positive coverage is established.'})
    return {'pdf': str(pdf), 'pdf_sha256': digest, 'runtime_ledger_sha256': hashlib.sha256(ledger_path.read_bytes()).hexdigest(),
            'physical_pages': len(document), 'logical_labels': len(label_identities),
            'label_page_occurrences': len(labels), 'label_annotation_rectangles': rectangles_total,
            'distinct_label_pairs_intersecting': sum(e['kind'] == 'distinct_label_annotations_intersect' for e in events),
            'label_rectangles_outside_page': sum(e['kind'] == 'label_annotation_outside_page' for e in events),
            'diagnostics': diagnostics}, labels, events


def write_tsv(path, rows, fields):
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v for k, v in row.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdfs', nargs='*', type=Path)
    parser.add_argument('--pdf-dir', action='append', default=[], type=Path)
    parser.add_argument('--expect-pdfs', type=int)
    parser.add_argument('--output', required=True, type=Path, help='JSON summary path; sibling event/label TSVs are written.')
    parser.add_argument('--tolerance-pt', type=float, default=.5)
    parser.add_argument('--fail-on-alert', action='store_true')
    args = parser.parse_args()
    pdfs = sorted(set(args.pdfs + [p for directory in args.pdf_dir for p in directory.glob('*.pdf')]))
    if not pdfs:
        parser.error('No PDFs selected.')
    if args.expect_pdfs is not None and len(pdfs) != args.expect_pdfs:
        parser.error(f'Expected {args.expect_pdfs} PDFs; selected {len(pdfs)}.')
    summaries, labels, events = [], [], []
    for pdf in pdfs:
        summary, page_labels, page_events = audit_pdf(pdf, args.tolerance_pt)
        summaries.append(summary); labels.extend(page_labels); events.extend(page_events)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    label_path = args.output.with_name(args.output.stem + '_labels.tsv')
    event_path = args.output.with_name(args.output.stem + '_alerts.tsv')
    write_tsv(label_path, labels, ['pdf', 'pdf_sha256', 'physical_page', 'rotation_degrees', 'source_id', 'kind', 'cote', 'scan', 'rectangles', 'bounds'])
    write_tsv(event_path, events, ['pdf', 'pdf_sha256', 'physical_page', 'kind', 'source_id_a', 'source_id_b', 'xref_a', 'xref_b', 'rectangle_a', 'rectangle_b', 'intersection', 'width_pt', 'height_pt', 'maximum_outside_pt', 'finding'])
    counts = {'pdfs': len(pdfs), 'logical_labels': sum(s['logical_labels'] for s in summaries),
              'label_annotation_rectangles': sum(s['label_annotation_rectangles'] for s in summaries),
              'distinct_label_pairs_intersecting': sum(s['distinct_label_pairs_intersecting'] for s in summaries),
              'label_rectangles_outside_page': sum(s['label_rectangles_outside_page'] for s in summaries),
              'diagnostics': sum(len(s['diagnostics']) for s in summaries)}
    result = {'method': 'Actual PDF /NM ARCH annotation rectangles mapped to scan/mspage source_id in the matching runtime ledger; intersections within a logical mark or a shared annotation are ignored.',
              'tolerance_pt': args.tolerance_pt,
              'limits': 'This bounded geometry gate does not compare arbitrary authorial notes or font metric boxes. Alerts require actual glyph inspection; annotation bounds can include link padding. Absence of an alert does not certify all margin-note placement.',
              'counts': counts, 'pdfs': summaries, 'labels_tsv': str(label_path), 'alerts_tsv': str(event_path)}
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(counts))
    if args.fail_on_alert and (events or counts['diagnostics']):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
