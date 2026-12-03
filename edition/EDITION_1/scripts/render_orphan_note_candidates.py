#!/usr/bin/env python3
"""Render hash-checked bottom/top page pairs for the bounded note-caption screen."""
from pathlib import Path
import argparse,hashlib,json,re
import fitz
from PIL import Image,ImageDraw

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('report_dir',type=Path)
a=ap.parse_args()
base=Path(__file__).resolve().parents[2]
folder=a.report_dir.resolve()
data=json.loads((folder/'ORPHAN_NOTE_LABELS.json').read_text())
hits=[c for pdf in data['pdfs'] for c in pdf['candidates']]
docs={}
for i,c in enumerate(hits):
    pdf=base/c['pdf']
    if str(pdf) not in docs:
        assert hashlib.sha256(pdf.read_bytes()).hexdigest()==c['pdf_sha256'],str(pdf)+' changed since screening'
        docs[str(pdf)]=fitz.open(pdf)
    doc=docs[str(pdf)];page=doc[c['physical_page']-1];label=fitz.Rect(c['bbox'])
    nearby=[x for x in page.get_links() if x.get('uri') and x['from'].y0<=label.y0+2]
    nearby.sort(key=lambda x:(x['from'].y0,x['from'].x0))
    uri=nearby[-1].get('uri','') if nearby else ''
    match=re.search(r'file=\.\./([^&]+)\.pdf#page=(\d+)',uri)
    c['source_hint']=match.group(1)+'_scan'+match.group(2).zfill(3) if match else uri
    c['source_hint_method']='Nearest preceding source URI on this physical page; verify against source before assigning a repair.'
    c['source_hint_uri']=uri
    c['contact_index']=i//4+1;c['candidate_index']=i+1
    if i%4==0:
        sheet=Image.new('RGB',(1240,1840),'#ddd');draw=ImageDraw.Draw(sheet)
    y=(i%4)*460
    draw.text((8,y+4),f"{i+1}. {pdf.stem} p{c['physical_page']} bottom | {c['source_hint']}",fill='black')
    draw.text((628,y+4),f"Next page {c['physical_page']+1} top",fill='black')
    clips=[(page,fitz.Rect(0,max(30,label.y0-155),page.rect.width,page.rect.height))]
    if c['physical_page']<len(doc):
        nxt=doc[c['physical_page']]
        clips.append((nxt,fitz.Rect(0,0,nxt.rect.width,min(420,nxt.rect.height))))
    for j,(pg,clip) in enumerate(clips):
        pix=pg.get_pixmap(matrix=fitz.Matrix(1.2,1.2),clip=clip,alpha=False)
        im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
        im.thumbnail((600,430));sheet.paste(im,(620*j+10,y+25))
    if i%4==3 or i==len(hits)-1:
        sheet.save(folder/f'candidates_{i//4+1:03d}.jpg',quality=91)
for c in hits:
    image=folder/f"candidates_{c['contact_index']:03d}.jpg"
    c['render_path']=str(image)
    c['render_sha256']=hashlib.sha256(image.read_bytes()).hexdigest()
(folder/'CANDIDATES_WITH_CONTEXT.json').write_text(json.dumps(hits,indent=2,ensure_ascii=False)+'\n')
print(json.dumps([{'index':c['candidate_index'],'pdf':Path(c['pdf']).stem,'page':c['physical_page'],'source_hint':c['source_hint']} for c in hits]))
