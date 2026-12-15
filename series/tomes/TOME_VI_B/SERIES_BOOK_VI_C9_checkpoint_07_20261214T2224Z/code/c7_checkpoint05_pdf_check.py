#!/usr/bin/env python3
"""Checkpoint05: every line, all compiled locators, and all new proof pages.

Adapted from c7_pdf_check.py. This program measures and renders only. It never
asserts that a person or model has inspected any image. Root records that later.
"""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import subprocess

import fitz
from PIL import Image, ImageDraw

from c7_pdf_check import B, labels

D = B / 'records/build_current'
R = B.parents[1] / 'runtime_c7/pdf_samples/checkpoint05'
STEMS = ('TOME', 'TOME_WITH_HIS_TEXT')
PROOFS = [
    ('B874 numerical clause', 'sec:finmon-right-zero-three-four-states-minimum25',
     'sec:finmon-graph-action-comparisons', True),
    ('B799/B800/B801', 'sec:finmon-graph-action-comparisons',
     'sec:finmon-fifteen-profiles-six-state-controls', True),
    ('B740/B870', 'sec:finmon-fifteen-profiles-six-state-controls',
     'sec:finmon-right-zero-six-connected', True),
    ('B868', 'sec:finmon-right-zero-six-connected',
     'sec:finmon-connected-six-rational-square', True),
    ('B708', 'sec:finmon-connected-six-rational-square',
     'sec:finmon-small-corner-two-states-per-object', True),
    ('Small-corner binary fibers', 'sec:finmon-small-corner-two-states-per-object',
     'chap:primary-reversible', False),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render_pages(pdf, stem, selected, first, last):
    """Use Poppler for the complete new-proof interval and spread pages."""
    dest = R / 'source_pages' / stem
    dest.mkdir(parents=True, exist_ok=True)
    prefix = dest / 'proof'
    command = ['pdftoppm', '-f', str(first), '-l', str(last),
               '-scale-to', '1200', '-jpeg', '-jpegopt', 'quality=92',
               str(pdf), str(prefix)]
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.PIPE)
    found = {int(p.stem.rsplit('-', 1)[1]): p
             for p in dest.glob('proof-*.jpg')}
    for number in selected:
        if first <= number <= last:
            assert number in found, (stem, number)
            continue
        output = dest / f'page-{number}'
        subprocess.run(['pdftoppm', '-f', str(number), '-l', str(number),
                        '-singlefile', '-scale-to', '1200', '-jpeg',
                        '-jpegopt', 'quality=92', str(pdf), str(output)],
                       check=True, stdout=subprocess.DEVNULL,
                       stderr=subprocess.PIPE)
        found[number] = output.with_suffix('.jpg')
    return found


def main():
    D.mkdir(parents=True, exist_ok=True)
    R.mkdir(parents=True, exist_ok=True)
    summary, samples, compiled, page_maps = {}, [], {}, {}
    for stem in STEMS:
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
            for eid, start_label, next_label, shared in PROOFS:
                start = pdfpage(start_label)
                end = pdfpage(next_label) - (0 if shared else 1)
                assert 1 <= start <= end <= len(doc), (eid, start, end)
                group = list(range(start, end + 1))
                proof_pages.update(group)
                proof_ranges.append(dict(eid=eid, start_label=start_label,
                                         next_label=next_label,
                                         inclusive_next_section_boundary=shared,
                                         pdf_pages=group))
            old_tail_end = pdfpage('sec:finmon-fifteen-triangular-structural')
            old_tail = list(range(max(1, old_tail_end - 2), old_tail_end + 1))
            finding_start = pdfpage('C7-SF-FINMON-001')
            finding_pages = list(range(finding_start, min(len(doc), finding_start + 2) + 1))
            new_findings_start = pdfpage('ch:new-findings')
            front_pages = list(range(new_findings_start, min(len(doc), new_findings_start + 2) + 1))
            selected = {1, 2, 3, 4, 5, 6, len(doc) // 4, len(doc) // 2,
                        3 * len(doc) // 4, len(doc),
                        pdfpage('chap:primary-reversible')}
            selected.update(old_tail)
            selected.update(finding_pages)
            selected.update(front_pages)
            selected.update(proof_pages)
            selected.update(x['pdf_page'] for x in flags)
            selected = sorted(selected)
            summary[stem] = {k: v for k, v in result.items()
                             if k != 'violations_beyond_4pt'}
            summary[stem].update(
                flagged_lines=len(flags),
                flagged_pages=sorted({x['pdf_page'] for x in flags}),
                new_proof_ranges=proof_ranges,
                new_proof_pages=sorted(proof_pages),
                changed_old_reduction_tail_pages=old_tail,
                source_finding_C7_SF_FINMON_001_pages=finding_pages,
                changed_new_findings_intro_pages=front_pages,
                rendered_pages=selected,
                visual_review_status='rendered; root inspection pending')
        print(stem, 'measured', len(lines), 'lines;', len(flags),
              'flags;', len(selected), 'pages selected', flush=True)
        images = render_pages(path, stem, selected, min(proof_pages), max(proof_pages))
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

    with (B / 'LIBRARY_LINKS.tsv').open() as f:
        reader = csv.DictReader(f, delimiter='\t')
        header, rows = reader.fieldnames, list(reader)
    assert len(rows) == 743, f'Expected 743 Library locators, got {len(rows)}'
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
                   measurement_program='code/c7_checkpoint05_pdf_check.py',
                   rendering_engine='Poppler pdftoppm',
                   visual_review_status='rendered; root inspection pending')
    (B / 'records/current_pdf_checks.json').write_text(json.dumps(summary, indent=2) + '\n')
    (R / 'sample_manifest.json').write_text(json.dumps(samples, indent=2) + '\n')
    (D / 'checkpoint05_render_manifest.json').write_text(json.dumps(samples, indent=2) + '\n')
    print(json.dumps(summary, indent=2), flush=True)
    print('Sample manifest:', R / 'sample_manifest.json', flush=True)


if __name__ == '__main__':
    main()
