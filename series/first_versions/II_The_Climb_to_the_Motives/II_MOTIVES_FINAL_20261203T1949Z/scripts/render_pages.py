"""Render every page with Poppler and produce labelled four-page inspection sheets."""
from pathlib import Path
import subprocess,json,hashlib
from PIL import Image,ImageOps,ImageDraw
out=Path(__file__).resolve().parents[1]
render=out.parent/'render_work';render.mkdir(exist_ok=True)
sheets=out/'audit/page_sheets';sheets.mkdir(parents=True,exist_ok=True)
subprocess.run(['pdftoppm','-r','100','-png',str(out/'POST.pdf'),str(render/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
pages=sorted(render.glob('page-*.png'))
for first in range(0,len(pages),4):
    batch=pages[first:first+4]
    ims=[Image.open(p).convert('RGB') for p in batch]
    w=max(im.width for im in ims);h=max(im.height for im in ims);gap=24;labelh=30
    sheet=Image.new('RGB',(2*w+3*gap,2*(h+labelh)+3*gap),'#d9dde1');draw=ImageDraw.Draw(sheet)
    for i,im in enumerate(ims):
        x=gap+(i%2)*(w+gap);y=gap+(i//2)*(h+labelh+gap)
        draw.text((x+4,y+3),f'PDF page {first+i+1}',fill='black')
        sheet.paste(im,(x,y+labelh))
    sheet.save(sheets/f'pages_{first+1:03d}_{min(first+4,len(pages)):03d}.png')
report={'pdf_sha256':hashlib.sha256((out/'POST.pdf').read_bytes()).hexdigest(),'renderer':'Poppler pdftoppm;100dpi PNG','pages':len(pages),'contact_sheets':(len(pages)+3)//4,'rendered_files':[p.name for p in pages]}
(out/'audit/render_manifest.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
