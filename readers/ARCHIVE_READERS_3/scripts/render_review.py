#!/usr/bin/env python3
"""Render exact PDF pages/contact sheets for recorded human-readable inspection."""
from pathlib import Path
import fitz,csv,argparse,json,math
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
def scan_pages(book,source):
    with open(ROOT/'validation'/(book+'.ar-links.tsv'),newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
    scans=[r for r in rows if r['kind']=='scan']
    target=source.replace('_scan','-s')+'-s001'
    for i,r in enumerate(scans):
        if r['source_id']!=target:continue
        start=min(map(int,r['physical_pages'].split(',')))
        later=[int(p) for rr in scans[i+1:i+2] for p in rr['physical_pages'].split(',') if p]
        stop=min(later) if later else start+1
        return list(range(start,max(start+1,stop)))
    raise ValueError('No scan mark '+target)
def render(book,pages,label='review',width=760):
    out=ROOT/'review';out.mkdir(exist_ok=True)
    doc=fitz.open(ROOT/(book+'.pdf'));pages=sorted(set(pages))
    made=[]
    for group in range(0,len(pages),6):
        selected=pages[group:group+6];ims=[]
        for n in selected:
            page=doc[n-1];scale=width/page.rect.width
            pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
            im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
            ims.append((n,im))
        tileh=max(im.height for n,im in ims)+32
        canvas=Image.new('RGB',(width*2,tileh*math.ceil(len(ims)/2)),(225,229,233));draw=ImageDraw.Draw(canvas)
        for j,(n,im) in enumerate(ims):
            x=(j%2)*width;y=(j//2)*tileh
            draw.text((x+10,y+9),book+' — PDF page '+str(n),fill='black')
            canvas.paste(im,(x,y+32))
        dest=out/(book+'_'+label+'_'+str(group//6+1).zfill(2)+'.png');canvas.save(dest);made.append({'file':str(dest),'pages':selected})
    doc.close();return made
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('book');ap.add_argument('--pages',default='');ap.add_argument('--scans',default='');ap.add_argument('--label',default='review');ap.add_argument('--width',type=int,default=760);a=ap.parse_args()
    pages=[int(x) for x in a.pages.split(',') if x]
    for x in filter(None,a.scans.split(',')):pages+=scan_pages(a.book,x)
    print(json.dumps(render(a.book,pages,a.label,a.width),ensure_ascii=False))
