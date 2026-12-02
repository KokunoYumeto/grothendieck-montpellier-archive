#!/usr/bin/env python3
"""Render a deterministic review sample and every locally repaired source span.

This creates a review plan and images. It does NOT claim that images were viewed.
Human/model visual dispositions are recorded separately against the PDF hash.
"""
import argparse,csv,hashlib,json,math
from pathlib import Path
import fitz
from PIL import Image,ImageDraw

OUT=Path(__file__).resolve().parents[1]

def rows(path):
    with path.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('editions',nargs='+');ap.add_argument('--dpi',type=int,default=110)
    a=ap.parse_args()
    patches=json.loads((OUT/'scripts/typesetting_patches.json').read_text())
    layouts=json.loads((OUT/'scripts/page_layouts.json').read_text())
    wrappers=json.loads((OUT/'scripts/local_wrappers.json').read_text())
    repaired={x['page'] for x in patches}|set(layouts)|{x['page'] for x in wrappers}|{'156-4_scan003'}
    out=OUT/'reports/visual_plan';out.mkdir(parents=True,exist_ok=True)
    for edition in a.editions:
        pdf=OUT/(edition+'.pdf');doc=fitz.open(pdf)
        digest=hashlib.sha256(pdf.read_bytes()).hexdigest()
        meta=rows(OUT/'reports'/(edition.rsplit('_',1)[0]+'_pages.tsv'))
        runtime=rows(OUT/(edition+'.ar-links.tsv'))
        scans={r['source_id'].rsplit('-S',1)[0]:min(int(x) for x in r['physical_pages'].split(',') if x) for r in runtime if r['kind']=='scan'}
        link_pages={r['page']:set() for r in meta}
        for r in runtime:
            source=f"{r['cote']}_scan{int(r['scan']):03d}"
            if source in link_pages:link_pages[source].update(int(x) for x in r['physical_pages'].split(',') if x)
        selections={};sources={}
        def add(n,reason):
            if 1<=n<=len(doc):selections.setdefault(n,set()).add(reason)
        first=min(scans.values());last=max((max(v) for v in link_pages.values() if v),default=len(doc))
        for n in range(1,first+1):add(n,'front matter and first source')
        for fraction in [.18,.36,.54,.72,.90]:add(round(first+(last-first)*fraction),'spread sample')
        for n in [last,last+1,last+2,len(doc)-1,len(doc)]:add(n,'last source or end tables')
        for i,row in enumerate(meta):
            source=row['page'];start=scans[source]
            end=scans[meta[i+1]['page']]-1 if i+1<len(meta) else max(link_pages[source] or {start})
            for n in range(start,end+1):sources.setdefault(n,[]).append(source)
            if source in repaired:
                for n in range(start,end+1):add(n,'local repair: '+source)
            if row['book_status']=='omission notice':add(start,'omission notice: '+source)
        image_dir=OUT/'renders/final'/edition;image_dir.mkdir(parents=True,exist_ok=True)
        image_rows=[]
        for n in sorted(selections):
            im=image_dir/f'p{n:04d}.png'
            doc[n-1].get_pixmap(matrix=fitz.Matrix(a.dpi/72,a.dpi/72),alpha=False).save(im)
            image_rows.append({'physical_page':n,'source_pages':sources.get(n,[]),'reasons':sorted(selections[n]),'render':str(im.relative_to(OUT)),'render_sha256':hashlib.sha256(im.read_bytes()).hexdigest(),'sheet_points':list(doc[n-1].rect)})
        sheets=[]
        for batch in range(math.ceil(len(image_rows)/6)):
            selected=image_rows[batch*6:batch*6+6]
            sheet=Image.new('RGB',(1240,2700),'#e7e7e7');draw=ImageDraw.Draw(sheet)
            for j,row in enumerate(selected):
                im=Image.open(OUT/row['render']).convert('RGB');im.thumbnail((590,840))
                x=20+(j%2)*620;y=40+(j//2)*900
                sheet.paste(im,(x+(590-im.width)//2,y))
                draw.text((x,y-24),f"{edition} | PDF {row['physical_page']} | {', '.join(row['source_pages'])}",fill='black')
            dest=image_dir/f'contact_{batch+1:02d}.jpg';sheet.save(dest,quality=90)
            sheets.append({'image':str(dest.relative_to(OUT)),'physical_pages':[r['physical_page'] for r in selected]})
        plan={'edition':edition,'pdf_sha256':digest,'physical_pages':len(doc),'dpi':a.dpi,'rendered_count':len(image_rows),'selection':'front matter; five spread positions; end tables; every source span with a local repair, including continuations; each omission notice','pages':image_rows,'contact_sheets':sheets,'review_status':'rendered; visual review not yet recorded'}
        (out/(edition+'.json')).write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
        print(edition,len(image_rows),'pages rendered; pending visual inspection',flush=True)

if __name__=='__main__':main()
