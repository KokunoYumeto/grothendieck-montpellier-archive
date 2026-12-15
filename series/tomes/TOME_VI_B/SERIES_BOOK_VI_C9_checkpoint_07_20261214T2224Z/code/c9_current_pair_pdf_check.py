#!/usr/bin/env python3
"""Current paired build: every line, compiled locators, and specified new proof ranges.

Adapted from c7_pdf_check.py. This program measures and renders only. It never
asserts that a person or model has inspected any image. Root records that later.
"""
from collections import Counter
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import time

import fitz
from PIL import Image, ImageDraw

from c7_pdf_check import B, labels

D = B / 'records/build_current'
parser = argparse.ArgumentParser()
parser.add_argument('--checkpoint', type=int, required=True)
parser.add_argument('--ranges', type=Path, required=True)
args = parser.parse_args()
CP = args.checkpoint
TAG = f'checkpoint{CP:02d}'
R = B.parents[1] / 'runtime_c7/pdf_samples' / TAG
STEMS = ('TOME', 'TOME_WITH_HIS_TEXT')
PROOF_RANGES = json.loads(args.ranges.read_text())



def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render_pages(pdf, stem, selected):
    """Render exact contiguous runs of the selected pages, without intervening pages."""
    dest = R / 'source_pages' / stem
    dest.mkdir(parents=True, exist_ok=True)
    groups = []
    for number in selected:
        if groups and groups[-1][-1] + 1 == number:
            groups[-1].append(number)
        else:
            groups.append([number])
    found = {}
    for index, group in enumerate(groups):
        prefix = dest / f'run-{index:02d}'
        subprocess.run(['pdftoppm', '-f', str(group[0]), '-l', str(group[-1]),
                        '-scale-to', '1200', '-jpeg', '-jpegopt', 'quality=92',
                        str(pdf), str(prefix)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        for path in dest.glob(prefix.name + '-*.jpg'):
            number = int(path.stem.rsplit('-', 1)[1])
            if number in group:
                found[number] = path
        assert all(number in found for number in group), (stem, group)
    return found


def main():
    D.mkdir(parents=True, exist_ok=True)
    R.mkdir(parents=True, exist_ok=True)
    summary, samples, compiled, page_maps = {}, [], {}, {}
    build_reports = {}
    for stem in STEMS:
        report_path = D / f'{TAG}_{stem}_lua.json'
        while not report_path.exists():
            time.sleep(2)
        report = json.loads(report_path.read_text())
        assert report['checkpoint'] == CP and report['engine'] == 'lua'
        assert report['build_success'] and report['source_hashes_unchanged']
        assert sha(B / (stem + '.pdf')) == report['pdf_sha256']
        assert sha(B / (stem + '.log')) == report['log_sha256']
        build_reports[stem] = report
        path = B / (stem + '.pdf')
        digest = sha(path)
        lab = labels((B / (stem + '.aux')).read_text())
        compiled[stem] = lab
        ends, lines, pages = Counter(), [], []
        printed_pages = {}
        with fitz.open(path) as doc:
            for number, page in enumerate(doc, 1):
                printed_pages.setdefault(page.get_label(), []).append(number)
                values = []
                data = page.get_text('dict', flags=fitz.TEXTFLAGS_DICT &
                                     ~fitz.TEXT_PRESERVE_IMAGES)
                for block in data['blocks']:
                    for line in block.get('lines', []):
                        x = line['bbox'][2]
                        values.append(x)
                        ends[round(x, 1)] += 1
                        lines.append((number, x,
                                      ''.join(s['text'] for s in line['spans'])))
                pages.append((number, len(values), max(values, default=0)))
            edge = ends.most_common(1)[0][0]
            flags = [dict(pdf_page=n, right_end=x, text=s)
                     for n, x, s in lines if x > edge + 4]
            result = dict(pdf=path.name, pdf_sha256=digest, pages=len(doc),
                          lines=len(lines), modal_right_edge_pt=edge,
                          maximum_right_end_pt=max(x for _, x, _ in lines),
                          violations_beyond_4pt=flags,
                          empty_pages=[n for n, count, _ in pages if not count])
            (D / (stem + '.measurement.json')).write_text(
                json.dumps(result, indent=2) + '\n')
            (D / (stem + '.edges.tsv')).write_text(
                'pdf_page\tlines\tmax_line_end\n' +
                ''.join(f'{n}\t{count}\t{x:.4f}\n' for n, count, x in pages))
            rules = [r for r in doc.get_page_labels()
                     if r.get('style') == 'D' and not r.get('prefix')]
            assert len(rules) == 1, rules
            rule = rules[0]
            page_maps[stem] = rule

            def pdfpage(label):
                printed = lab[label][1]
                if printed.isdigit():
                    return rule['startpage'] + int(printed) - rule['firstpagenum'] + 1
                hits = printed_pages.get(printed, [])
                assert len(hits) == 1, (label, printed, hits)
                return hits[0]

            proof_ranges = []
            proof_pages = set()
            for eid, start_label, next_label in PROOF_RANGES:
                start = pdfpage(start_label)
                end = pdfpage(next_label)
                assert 1 <= start <= end <= len(doc), (eid, start, end)
                group = list(range(start, end + 1))
                proof_pages.update(group)
                proof_ranges.append(dict(eid=eid, start_label=start_label,
                                         next_label=next_label,
                                         inclusive_next_section_boundary=True,
                                         pdf_pages=group))
            new_findings_start = pdfpage('ch:new-findings')
            plan_start = pdfpage('ch:plan')
            front_pages = sorted(set(
                range(max(1, new_findings_start - 1),
                      min(len(doc), new_findings_start + 2) + 1)) |
                set(range(plan_start, min(len(doc), plan_start + 2) + 1)))
            end_pages = list(range(max(1, len(doc) - 2), len(doc) + 1))
            selected = {1, 2, 3, 4, 5, 6, len(doc) // 4, len(doc) // 2,
                        3 * len(doc) // 4,
                        pdfpage('chap:primary-reversible')}
            selected.update(end_pages)
            selected.update(front_pages)
            selected.update(proof_pages)
            finding_pages = []
            for key in ('sf:finmon-fifth-commuting-alternative',
                        'sf:finmon-projective-initial-singleton-scope',
                        'sf:finmon-row-pd-one-empty-act',
                        'sf:finmon-small-ends-singleton-long-context'):
                if key in lab:
                    start = pdfpage(key)
                    finding_pages.extend(range(start, min(len(doc), start + 2) + 1))
            selected.update(finding_pages)
            selected.update(x['pdf_page'] for x in flags)
            selected = sorted(selected)
            summary[stem] = {k: v for k, v in result.items()
                             if k != 'violations_beyond_4pt'}
            summary[stem].update(
                flagged_lines=len(flags),
                flagged_pages=sorted({x['pdf_page'] for x in flags}),
                new_proof_ranges=proof_ranges,
                new_proof_pages=sorted(proof_pages),
                changed_front_intro_and_plan_pages=front_pages,
                current_finding_pages=sorted(set(finding_pages)),
                end_sample_pages=end_pages,
                rendered_pages=selected,
                visual_review_status='rendered; root inspection pending')
        print(stem, 'measured', len(lines), 'lines;', len(flags),
              'flags;', len(selected), 'pages selected', flush=True)
        images = render_pages(path, stem, selected)
        for start in range(0, len(selected), 6):
            group = selected[start:start + 6]
            sheet = Image.new('RGB', (1800, 1760), '#eeeeee')
            draw = ImageDraw.Draw(sheet)
            for pos, number in enumerate(group):
                with Image.open(images[number]) as page_image:
                    im = page_image.convert('RGB')
                im.thumbnail((580, 830))
                x = (pos % 3) * 600 + (600 - im.width) // 2
                y = (pos // 3) * 880 + 30
                sheet.paste(im, (x, y))
                draw.text(((pos % 3) * 600 + 12, (pos // 3) * 880 + 8),
                          f'{stem}: PDF page {number}', fill='black')
            dest = R / f'{stem}_{start // 6 + 1:02d}.jpg'
            sheet.save(dest, quality=92)
            samples.append(dict(path=str(dest), pdf=path.name, pages=group,
                                pdf_sha256=digest, image_sha256=sha(dest),
                                visual_inspection='pending'))
        print(stem, 'rendered contact sheets', flush=True)
        partial = [x for x in samples if x['pdf'] == stem + '.pdf']
        (D / f'{TAG}_{stem}_render_manifest.json').write_text(
            json.dumps(partial, indent=2) + '\n')

    assert len({r['source_manifest_sha256'] for r in build_reports.values()}) == 1
    with (B / 'LIBRARY_LINKS.tsv').open() as f:
        reader = csv.DictReader(f, delimiter='\t')
        header, rows = reader.fieldnames, list(reader)
    assert len(rows) >= 747, f'Library locator table shrank unexpectedly: {len(rows)}'
    missing, number_mismatches, mapped = [], [], []
    for row in rows:
        key = row['label']
        if any(key not in compiled[stem] for stem in STEMS):
            missing.append(key)
            continue
        values = {}
        for stem in STEMS:
            n, p = compiled[stem][key]
            rule = page_maps[stem]
            values[stem] = (n, p, rule['startpage'] + int(p) -
                            rule['firstpagenum'] + 1)
        row['theorem_number'], row['page'] = values['TOME'][:2]
        if values['TOME'][0] != values['TOME_WITH_HIS_TEXT'][0]:
            number_mismatches.append(key)
        mapped.append([row['eid'], row['library_number'], key,
                       *values['TOME'], *values['TOME_WITH_HIS_TEXT']])
    with (B / 'LIBRARY_LINKS.tsv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=header, delimiter='\t')
        writer.writeheader(); writer.writerows(rows)
    for stem in STEMS:
        suffix = '' if stem == 'TOME' else '_reader'
        (D / f'compiled_labels{suffix}.tsv').write_text(
            'label\tnumber\tpage\n' + ''.join(
                f'{k}\t{n}\t{p}\n' for k, (n, p) in compiled[stem].items()))
    with (D / 'compiled_library_locators.tsv').open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(['eid', 'library_number', 'label', 'public_number',
                         'public_printed_page', 'public_pdf_page',
                         'reader_number', 'reader_printed_page', 'reader_pdf_page'])
        writer.writerows(mapped)
    summary.update(library_locator_count=len(rows), mapped_locator_count=len(mapped),
                   missing_library_labels=missing,
                   edition_number_mismatches=number_mismatches,
                   checkpoint=CP,
                   source_manifest_sha256=next(iter(build_reports.values()))['source_manifest_sha256'],
                   measurement_program='code/c9_current_pair_pdf_check.py',
                   rendering_engine='Poppler pdftoppm',
                   visual_review_status='rendered; root inspection pending')
    (B / 'records/current_pdf_checks.json').write_text(json.dumps(summary, indent=2) + '\n')
    (R / 'sample_manifest.json').write_text(json.dumps(samples, indent=2) + '\n')
    (D / f'{TAG}_render_manifest.json').write_text(json.dumps(samples, indent=2) + '\n')
    print(json.dumps(summary, indent=2), flush=True)
    print('Sample manifest:', R / 'sample_manifest.json', flush=True)


if __name__ == '__main__':
    main()
