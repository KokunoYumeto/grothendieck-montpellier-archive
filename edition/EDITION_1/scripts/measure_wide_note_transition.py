#!/usr/bin/env python3
"""Measure the natural 148/31 note-to-foldout continuation in the final PDFs.

This is a conservative geometric lower bound: visible ink excludes all TeX
inter-block glue. If that lower bound exceeds the available canvas height, the
two blocks cannot be stacked there at their preserved size and source order.
"""
from pathlib import Path
import hashlib,json
import fitz

ROOT=Path(__file__).resolve().parents[1]

def body_ink(page):
    rects=[]
    for block in page.get_text('dict',clip=fitz.INFINITE_RECT())['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                r=fitz.Rect(span['bbox'])
                if r.y0>=50 and r.y1<=page.rect.height-40:
                    rects.append(r)
    for drawing in page.get_drawings():
        r=fitz.Rect(drawing['rect'])
        if r.y0>=50 and r.y1<=page.rect.height-40:
            rects.append(r)
    union=fitz.Rect(rects[0])
    for r in rects[1:]:union|=r
    return union

rows=[]
for stem in ('III_EN_full','III_EN_reading','III_FR_complet','III_FR_lecture'):
    path=ROOT/'books'/f'{stem}.pdf';doc=fitz.open(path)
    wide=[i for i,p in enumerate(doc) if p.rect.width>1600]
    assert len(wide)==1,(stem,wide)
    i=wide[0];prev,note,foldout=doc[i-2],doc[i-1],doc[i]
    prev_box,note_box,wide_box=(body_ink(x) for x in (prev,note,foldout))
    remaining=prev.rect.height-22*72/25.4-prev_box.y1
    wide_capacity=foldout.rect.height-(21+22)*72/25.4
    combined=note_box.height+wide_box.height
    row={'pdf':path.name,'pdf_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
         'physical_pages':{'previous':i-1,'note':i,'foldout':i+1},
         'units':'PDF points (1/72 inch)',
         'previous_remaining_below_ink':remaining,
         'note_visible_ink_height':note_box.height,
         'foldout_visible_ink_height':wide_box.height,
         'foldout_body_height':wide_capacity,
         'combined_ink_lower_bound':combined,
         'excess_over_foldout_body':combined-wide_capacity,
         'note_fits_previous':note_box.height<=remaining,
         'stack_fits_foldout_without_glue':combined<=wide_capacity,
         'body_ink_boxes':{'previous':list(prev_box),'note':list(note_box),'foldout':list(wide_box)}}
    assert not row['note_fits_previous'] and not row['stack_fits_foldout_without_glue'],row
    rows.append(row)
report={'pass':True,'source':'148_scan031, both languages',
        'method':'Actual PDF text/path bounds, excluding the running head and folio. The sum of visible ink heights is a lower bound; all positive TeX glue is ignored.',
        'decision':'Retain the natural note-only continuation before the foldout. The note cannot fit the preceding A4 remainder, and note plus full wide diagram cannot fit vertically on the foldout at their preserved sizes. Side-by-side rearrangement would change the drawing order and geometry.',
        'pdfs':rows}
out=ROOT/'reports/WIDE_NOTE_TRANSITION_148_31.json';out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pass':True,'pdfs':[{k:r[k] for k in ('pdf','previous_remaining_below_ink','note_visible_ink_height','combined_ink_lower_bound','foldout_body_height','excess_over_foldout_body')} for r in rows]},indent=2))
