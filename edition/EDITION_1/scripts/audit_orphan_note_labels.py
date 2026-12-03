#!/usr/bin/env python3
"""Flag standalone late-page marginal-note labels with no following body ink.

This is a bounded typesetting screen, not a claim of visual inspection. Every
candidate requires a rendered-page view; ordinary blank source geometry and
other semantic questions are deliberately outside this screen.
"""
from __future__ import annotations
import argparse,csv,hashlib,json,re
from pathlib import Path
import fitz
LABEL=re.compile(r'^(?:Marginal note|Note marginale)\.$')
FOOTER=re.compile(r'^\d+$')
def rect(page,value):return fitz.Rect(value)*page.rotation_matrix

def inspect(pdf):
 doc=fitz.open(pdf);digest=hashlib.sha256(pdf.read_bytes()).hexdigest();hits=[];labels=0
 for index,page in enumerate(doc):
  width,height=page.rect.width,page.rect.height;lines=[]
  for block in page.get_text('dict',clip=fitz.INFINITE_RECT())['blocks']:
   for line in block.get('lines',[]):
    text=''.join(s['text'] for s in line['spans']);text=' '.join(text.split())
    if text:lines.append((text,rect(page,line['bbox'])))
  paths=[rect(page,p['rect']) for p in page.get_drawings() if p.get('items')]
  for li,(text,box) in enumerate(lines):
   if not LABEL.fullmatch(text):continue
   labels+=1
   if box.y0<height*.60 or box.x0>width*.85:continue
   following=[]
   for oi,(ot,ob) in enumerate(lines):
    if oi==li:continue
    if FOOTER.fullmatch(ot) and ob.y0>height*.88 and width*.25<ob.x0<width*.75:continue
    if ob.y1<0 or ob.y0>=height:continue
    if ob.y0>box.y1+.5 or (ob.y0>=box.y0-1 and ob.y1<=box.y1+2 and ob.x0>box.x1+2):following.append((ot,list(ob)))
   # Below-label vectors count as content even when they have no words; ink
   # outside the physical sheet does not excuse an orphan on the sheet.
   following_paths=[p for p in paths if p.y1>box.y1+2 and p.y0<height-35 and p.x1>=0 and p.x0<width]
   if following or following_paths:continue
   preceding=[(t,list(r)) for t,r in lines if r.y0<=box.y0 and r.y0>50]
   preceding.sort(key=lambda item:(item[1][1],item[1][0]))
   hits.append({'pdf':str(pdf),'pdf_sha256':digest,'physical_page':index+1,'label':text,'bbox':list(box),'following_body_text_count':0,'following_vector_ink_count':0,'preceding_context':preceding[-14:],'status':'requires actual visual inspection','viewed':'not recorded'})
 return {'pdf':str(pdf),'pdf_sha256':digest,'pages':len(doc),'standalone_labels':labels,'candidates':hits}

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--pdf-dir',type=Path,action='append',required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 pdfs=sorted({p for d in a.pdf_dir for p in d.glob('*.pdf')});reports=[inspect(p) for p in pdfs];hits=[r for report in reports for r in report['candidates']]
 result={'scope':'Current supplied directories, top-level PDFs only; no image has been claimed viewed by this script.','method':'Standalone exact marginal-note label in final40percent of page, with no later nonfooter text, no same-line continuation to the right, and no later on-sheet vector ink. Glyph extraction uses INFINITE_RECT and normalized page rotation.','pdf_count':len(reports),'pages':sum(r['pages'] for r in reports),'standalone_labels':sum(r['standalone_labels'] for r in reports),'candidate_count':len(hits),'pdfs':reports}
 (a.output/'ORPHAN_NOTE_LABELS.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
 with (a.output/'ORPHAN_NOTE_LABELS.tsv').open('w',newline='') as f:
  fields=['pdf','pdf_sha256','physical_page','label','bbox','following_body_text_count','following_vector_ink_count','status','viewed'];w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(hits)
 print(json.dumps({'pdfs':len(reports),'pages':result['pages'],'standalone_labels':result['standalone_labels'],'candidates':[{k:r[k] for k in ('pdf','physical_page','label')} for r in hits]},ensure_ascii=False))
if __name__=='__main__':main()
