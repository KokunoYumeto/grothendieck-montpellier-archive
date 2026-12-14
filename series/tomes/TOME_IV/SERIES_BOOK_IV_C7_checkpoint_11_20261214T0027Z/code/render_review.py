"""Render both current PDFs and record text bounds against the actual geometry."""
from pathlib import Path
import hashlib
import json
import os
import fitz
from PIL import Image,ImageOps,ImageDraw

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'work_analysis/pdf_review'
OUT.mkdir(parents=True,exist_ok=True)
report={}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    pdf=ROOT/(stem+'.pdf')
    document=fitz.open(pdf)
    pages=[];violations=[]
    for number,page in enumerate(document,1):
        path=OUT/f'{stem}_{number:03d}.png'
        page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(path)
        pages.append(path)
        right=page.rect.width-20*72/25.4
        for word in page.get_text('words'):
            x0,y0,x1,y1,wordtext,*_=word
            if 45<y0 and y1<page.rect.height-40 and x1>right+4:
                violations.append({'page':number,'text':wordtext,'excess_pt':round(x1-right,3)})
    for start in range(0,len(pages),4):
        tiles=[]
        for path in pages[start:start+4]:
            pic=Image.open(path).convert('RGB')
            pic.thumbnail((625,890))
            tile=Image.new('RGB',(645,925),'#d0d0d0')
            tile.paste(pic,((645-pic.width)//2,25))
            ImageDraw.Draw(tile).text((12,8),path.stem,fill='black')
            tiles.append(tile)
        sheet=Image.new('RGB',(1290,1850),'#d0d0d0')
        for index,tile in enumerate(tiles):
            sheet.paste(tile,((index%2)*645,(index//2)*925))
        sheet.save(OUT/f'{stem}_contact_{start+1:03d}.png')
    report[stem]={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
                  'pages':len(document),'text_right_edge_above_4pt':violations,
                  'render_scale':1.3,'visual_review':'Not inferred by this program; reviewer records inspected page images separately.'}
(ROOT/'records/build/PAGE_BOUNDS.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
