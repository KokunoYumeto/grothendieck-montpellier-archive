"""Render each final page and assemble optical proof sheets outside publication folder."""
import argparse,json,hashlib
from pathlib import Path
import fitz
from PIL import Image,ImageDraw,ImageFont
args=argparse.ArgumentParser()
args.add_argument('pdf',type=Path)
args.add_argument('out',type=Path)
cfg=args.parse_args()
cfg.out.mkdir(parents=True,exist_ok=True)
doc=fitz.open(cfg.pdf)
stats=[]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
size=(370,498)
for i,page in enumerate(doc):
    if i%9==0:sheet=Image.new('RGB',(3*(size[0]+16),3*(size[1]+34)),(222,225,226))
    pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    full=cfg.out/f'page-{i+1:03}.png'
    im.save(full,optimize=False)
    im.thumbnail(size,Image.Resampling.LANCZOS)
    x=8+(i%3)*(size[0]+16);y=25+(i%9//3)*(size[1]+34)
    sheet.paste(im,(x,y))
    ImageDraw.Draw(sheet).text((x,y-19),str(i+1),font=font,fill=(35,45,51))
    boxes=page.get_text('blocks')
    clip=[list(b[:4]) for b in boxes if b[0]<-1 or b[1]<-1 or b[2]>page.rect.width+1 or b[3]>page.rect.height+1]
    t=page.get_text()
    stats.append(dict(physical=i+1,label=page.get_label(),characters=len(t),clipped=clip,question_pairs=t.count('??'),image_sha256=hashlib.sha256(full.read_bytes()).hexdigest()))
    if i%9==8 or i==len(doc)-1:sheet.save(cfg.out/f'proof-{i//9*9+1:03}-{i+1:03}.jpg',quality=88)
(cfg.out/'inspection.json').write_text(json.dumps(dict(pdf_sha256=hashlib.sha256(cfg.pdf.read_bytes()).hexdigest(),pages=stats),indent=1))
print(str(cfg.pdf),len(doc),'pages;',sum(not x['characters'] for x in stats),'empty text pages;',sum(len(x['clipped']) for x in stats),'out-of-bounds blocks;',sum(x['question_pairs'] for x in stats),'double question marks')
