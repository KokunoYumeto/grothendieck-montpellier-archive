#!/usr/bin/env python3
"""Measure final edition PDFs and render checkpoint samples outside delivery.

This program records measurements and selected pages. Rendering does not assert
that a human or model inspected those pages. Only the canonical PDF pair remains
in the tome root; no duplicate PDFs or build auxiliaries are made here.
"""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import fitz
from PIL import Image, ImageDraw

B = Path(__file__).resolve().parents[1]
D = B/'records/build_current'
R = B.parents[1]/'runtime_c7/pdf_samples'
TARGETS = ['thm:finmon-extreme-corner-removal',
           'cor:finmon-finite-target-opposite-corner',
           'cor:finmon-finite-target-corner-cp2',
           'cor:finmon-finite-target-endpoints',
           'lem:finmon-small-band-finite-target-cups']


def labels(text):
    return {k: (n.strip('{}'), p) for k, n, p in re.findall(
        r'^\\newlabel\{([^}]+)\}\{\{((?:[^{}]|\{[^{}]*\})*)\}\{([^}]*)\}',
        text, re.M)}


def main():
    D.mkdir(parents=True, exist_ok=True)
    R.mkdir(parents=True, exist_ok=True)
    summary, samples = {}, []
    for stem in ('TOME', 'TOME_WITH_HIS_TEXT'):
        path = B/(stem+'.pdf')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        lab = labels((B/(stem+'.aux')).read_text())
        ends, lines, pages = Counter(), [], []
        with fitz.open(path) as doc:
            for number, page in enumerate(doc, 1):
                values = []
                data = page.get_text('dict', flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES)
                for block in data['blocks']:
                    for line in block.get('lines', []):
                        x = line['bbox'][2]
                        values.append(x)
                        ends[round(x, 1)] += 1
                        lines.append((number, x, ''.join(s['text'] for s in line['spans'])))
                pages.append((number, len(values), max(values, default=0)))
            edge = ends.most_common(1)[0][0]
            flags = [dict(pdf_page=n, right_end=x, text=s)
                     for n, x, s in lines if x > edge+4]
            result = dict(pdf=path.name, pdf_sha256=digest, pages=len(doc),
                          lines=len(lines), modal_right_edge_pt=edge,
                          maximum_right_end_pt=max(x for _, x, _ in lines),
                          violations_beyond_4pt=flags,
                          empty_pages=[n for n, count, _ in pages if not count])
            (D/(stem+'.measurement.json')).write_text(json.dumps(result, indent=2)+'\n')
            (D/(stem+'.edges.tsv')).write_text('pdf_page\tlines\tmax_line_end\n'+
                ''.join(f'{n}\t{count}\t{x:.4f}\n' for n, count, x in pages))
            rules = [r for r in doc.get_page_labels() if r.get('style') == 'D' and not r.get('prefix')]
            assert len(rules) == 1, rules
            rule = rules[0]

            def pdfpage(label):
                return rule['startpage']+int(lab[label][1])-rule['firstpagenum']+1

            selected = {1, 2, 5, len(doc)//2, 3*len(doc)//4, len(doc)}
            selected.update(x['pdf_page'] for x in flags)
            for label in TARGETS:
                first = pdfpage(label)
                selected.update(range(first, min(first+3, len(doc)+1)))
            selected = sorted(selected)
            for start in range(0, len(selected), 6):
                group = selected[start:start+6]
                sheet = Image.new('RGB', (1800, 1760), '#eeeeee')
                draw = ImageDraw.Draw(sheet)
                for pos, number in enumerate(group):
                    pix = doc[number-1].get_pixmap(matrix=fitz.Matrix(1.05, 1.05), alpha=False)
                    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
                    im.thumbnail((580, 830))
                    x = (pos % 3)*600+(600-im.width)//2
                    y = (pos//3)*880+30
                    sheet.paste(im, (x, y))
                    draw.text(((pos % 3)*600+12, (pos//3)*880+8), f'{stem}: PDF page {number}', fill='black')
                dest = R/f'{stem}_{start//6+1:02d}.jpg'
                sheet.save(dest, quality=92)
                samples.append(dict(path=str(dest), pdf=path.name, pages=group,
                                    pdf_sha256=digest,
                                    image_sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
            summary[stem] = {k: v for k, v in result.items() if k != 'violations_beyond_4pt'}
            summary[stem]['flagged_lines'] = len(flags)
            summary[stem]['flagged_pages'] = sorted({x['pdf_page'] for x in flags})
    lab = labels((B/'TOME.aux').read_text())
    fn = B/'LIBRARY_LINKS.tsv'
    with fn.open() as f:
        reader = csv.DictReader(f, delimiter='\t')
        header, rows = reader.fieldnames, list(reader)
    missing = []
    for row in rows:
        if row['label'] in lab:
            row['theorem_number'], row['page'] = lab[row['label']]
        else:
            missing.append(row['label'])
    with fn.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=header, delimiter='\t')
        writer.writeheader(); writer.writerows(rows)
    (D/'compiled_labels.tsv').write_text('label\tnumber\tpage\n'+
        ''.join(f'{k}\t{n}\t{p}\n' for k, (n, p) in lab.items()))
    summary['missing_library_labels'] = missing
    (B/'records/current_pdf_checks.json').write_text(json.dumps(summary, indent=2)+'\n')
    (R/'sample_manifest.json').write_text(json.dumps(samples, indent=2)+'\n')
    print(json.dumps(summary, indent=2))
    print('Sample manifest:', R/'sample_manifest.json')


if __name__ == '__main__':
    main()
