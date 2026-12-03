#!/usr/bin/env python3
"""Carry an actual page view through a front-only page-number change.

This is deliberately separate from carry_identical_review.py. The entire page
raster must remain identical except for the separately verified numeric folio.
The old actual-view PNG is itself checked against its original PDF rendering.
No body text, figure, running head, or margin label may intersect the folio mask.
Any failure remains unreviewed and requires a fresh actual view.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import math
import re

import fitz
from PIL import Image, ImageChops, ImageDraw
from audit_pdf_bounds import painted_bounds, visible


def digest(data):
    return hashlib.sha256(data).hexdigest()


def rows(path):
    with path.open(newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def raster(page):
    pix = page.get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False)
    return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)


def numeric_folio(page, physical_page):
    spans = [s for b in page.get_text('dict', clip=fitz.INFINITE_RECT())['blocks']
             for line in b.get('lines', []) for s in line.get('spans', [])
             if s.get('text', '').strip()]
    candidates = []
    for span in spans:
        rect = fitz.Rect(span['bbox']) * page.rotation_matrix
        if (span['text'].strip() == str(physical_page - 1)
                and rect.y0 > page.rect.height - 70
                and abs((rect.x0 + rect.x1) / 2 - page.rect.width / 2) < 40
                and span.get('size', 100) <= 12):
            candidates.append((span, rect))
    if len(candidates) != 1:
        raise ValueError('No unique expected centered numeric folio')
    chosen, rect = candidates[0]
    return chosen, rect, spans


def prove_folio_only(old_page, new_page, old_n, new_n, old_image, new_image):
    if old_page.rect != new_page.rect or old_image.size != new_image.size:
        raise ValueError('Page geometry changed')
    if ImageChops.difference(old_image, new_image).getbbox() is None:
        return {'method': 'whole_page_raster_identical', 'masked_rect_pt': None,
                'body_raster_sha256': digest(old_image.tobytes())}
    old_folio, old_box, old_spans = numeric_folio(old_page, old_n)
    new_folio, new_box, new_spans = numeric_folio(new_page, new_n)
    for key in ('font','size','color'):
        if old_folio.get(key) != new_folio.get(key):
            raise ValueError('Folio typography changed beyond its numeric value')
    mask = old_box | new_box
    mask = fitz.Rect(mask.x0 - 2, mask.y0 - 2, mask.x1 + 2, mask.y1 + 2)
    for page, chosen, spans in [(old_page, old_folio, old_spans),
                                (new_page, new_folio, new_spans)]:
        for span in spans:
            if span is chosen:
                continue
            rect = fitz.Rect(span['bbox']) * page.rotation_matrix
            if rect.intersects(mask):
                raise ValueError('Non-folio text intersects proposed mask')
        if page.get_images():
            raise ValueError('Raster image objects require fresh review')
        for drawing in page.get_drawings():
            if visible(drawing):
                rect = painted_bounds(drawing) * page.rotation_matrix
                stroke = max(0.5, float(drawing.get('width') or 0) / 2)
                rect = fitz.Rect(rect.x0-stroke, rect.y0-stroke,
                                 rect.x1+stroke, rect.y1+stroke)
                if rect.intersects(mask):
                    raise ValueError('Non-folio vector ink intersects proposed mask')
    pixels = (math.floor(mask.x0 * 1.2), math.floor(mask.y0 * 1.2),
              math.ceil(mask.x1 * 1.2), math.ceil(mask.y1 * 1.2))
    left, right = old_image.copy(), new_image.copy()
    ImageDraw.Draw(left).rectangle(pixels, fill='white')
    ImageDraw.Draw(right).rectangle(pixels, fill='white')
    if ImageChops.difference(left, right).getbbox() is not None:
        raise ValueError('Raster differs outside the verified numeric folio')
    return {'method': 'exact_raster_except_verified_numeric_folio',
            'masked_rect_pt': list(mask), 'masked_rect_pixels': list(pixels),
            'old_folio': old_folio['text'], 'new_folio': new_folio['text'],
            'expected_old_folio': str(old_n - 1),
            'expected_new_folio': str(new_n - 1),
            'body_raster_sha256': digest(left.tobytes())}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--old-pdf-dir', type=Path, required=True)
    p.add_argument('--new-pdf-dir', type=Path, required=True)
    p.add_argument('--old-plan-dir', type=Path, required=True)
    p.add_argument('--new-plan-dir', type=Path, required=True)
    p.add_argument('--pdf', action='append', required=True)
    p.add_argument('--removed-front-pages', type=int, default=1)
    p.add_argument('--new-body-start', type=int, default=3)
    p.add_argument('--report', type=Path, required=True)
    a = p.parse_args()
    records = []
    for stem in a.pdf:
        old_path, new_path = a.old_pdf_dir/(stem+'.pdf'), a.new_pdf_dir/(stem+'.pdf')
        old_hash, new_hash = digest(old_path.read_bytes()), digest(new_path.read_bytes())
        old_doc, new_doc = fitz.open(old_path), fitz.open(new_path)
        old_plan = a.old_plan_dir/(stem+'_review_plan.tsv')
        new_plan = a.new_plan_dir/(stem+'_review_plan.tsv')
        previous = {int(r['physical_page']): r for r in rows(old_plan)}
        current = rows(new_plan)
        # Keep every formerly required body context even when a new automatic
        # renderer selection would otherwise omit it after front renumbering.
        selected = {int(r['physical_page']) for r in current}
        restored_targets = []
        for old_n, prior in previous.items():
            if old_n < a.new_body_start + a.removed_front_pages:
                continue
            n = old_n - a.removed_front_pages
            if n in selected or not 1 <= n <= len(new_doc):
                continue
            image_path = a.new_plan_dir/f'{stem}_{n:04d}.png'
            new_doc[n-1].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(image_path)
            current.append({'pdf':stem,'pdf_sha256':new_hash,'physical_page':str(n),
                            'reason':'Retained prior required target after front renumbering: '+prior['reason'],
                            'image':str(image_path),'viewed':'not recorded'})
            selected.add(n); restored_targets.append(n)
        current.sort(key=lambda r:int(r['physical_page']))
        evidence = []
        for row in current:
            n = int(row['physical_page'])
            old_n = n if n < a.new_body_start else n + a.removed_front_pages
            prior = previous.get(old_n)
            item = {'new_physical_page': n, 'old_physical_page': old_n, 'carried': False}
            try:
                if row['pdf_sha256'] != new_hash:
                    raise ValueError('Stale new PDF binding')
                if (not prior or prior.get('viewed') != 'yes' or prior['pdf_sha256'] != old_hash
                    or prior.get('review_status','').upper().startswith(('NEEDS_', 'BLOCK'))
                    or prior.get('finding','').upper().startswith(('NEEDS_', 'BLOCK', 'DEFECT'))):
                    raise ValueError('No accepted actual view under the old PDF hash')
                old_png, new_png = Path(prior['image']), Path(row['image'])
                old_image, new_image = Image.open(old_png).convert('RGB'), Image.open(new_png).convert('RGB')
                if ImageChops.difference(old_image, raster(old_doc[old_n-1])).getbbox() is not None:
                    raise ValueError('Old actually-viewed PNG does not match original PDF raster')
                if ImageChops.difference(new_image, raster(new_doc[n-1])).getbbox() is not None:
                    raise ValueError('New PNG does not match delivered PDF raster')
                proof = prove_folio_only(old_doc[old_n-1], new_doc[n-1], old_n, n, old_image, new_image)
                item.update(carried=True, **proof,
                            old_image_sha256=digest(old_png.read_bytes()),
                            new_image_sha256=digest(new_png.read_bytes()),
                            prior_actual_finding=prior.get('finding',''),
                            prior_visual_evidence=prior.get('visual_evidence',''))
                row.update(viewed='yes', reviewer=prior.get('reviewer',''),
                           review_status='reviewed', finding='Prior actual-view finding (former physical page '+str(old_n)+'): '+prior.get('finding',''),
                           visual_evidence='Prior actual view; entire raster identical except separately verified numeric folio. See '+str(a.report))
                for key in ('low_fill_classification','low_fill_reason'):
                    if prior.get(key): row[key] = prior[key]
            except (ValueError, IndexError, FileNotFoundError) as error:
                item['reason'] = str(error)
            evidence.append(item)
        fields = list(dict.fromkeys(k for row in current for k in row))
        temp = new_plan.with_suffix('.tmp')
        with temp.open('w',newline='',encoding='utf-8') as handle:
            writer=csv.DictWriter(handle,fieldnames=fields,delimiter='\t',lineterminator='\n')
            writer.writeheader();writer.writerows(current)
        temp.replace(new_plan)
        records.append({'pdf':stem,'old_pdf_sha256':old_hash,'new_pdf_sha256':new_hash,
                        'old_plan_sha256':digest(old_plan.read_bytes()),
                        'new_plan_sha256':digest(new_plan.read_bytes()),
                        'restored_prior_required_targets':restored_targets,
                        'carried':sum(r['carried'] for r in evidence),
                        'fresh_actual_views_required':[r['new_physical_page'] for r in evidence if not r['carried']],
                        'pages':evidence})
    a.report.parent.mkdir(parents=True,exist_ok=True)
    a.report.write_text(json.dumps({'scope':'Front-only renumbering; no inference from matching source text.',
                                   'pdfs':records},ensure_ascii=False,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in r.items() if k!='pages'} for r in records]))


if __name__=='__main__':
    main()
