"""Compare rendered pages after local spacing/reference fixes; render every change."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
OLD=R/'records/layout/ch04_post20_final_20261206'
OUT=R/'records/layout/ch04_post20_spacing_final_20261206'
OUT.mkdir(parents=True,exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
result={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'Rendered comparisons only; changed contact sheets require actual viewing.','editions':{}}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 old=fitz.open(OLD/(stem+'.pdf'));new=fitz.open(R/(stem+'.pdf'))
 assert len(old)==len(new)
 comparisons=[];changed=[]
 for i in range(len(new)):
  a=old[i].get_pixmap(matrix=fitz.Matrix(1,1),colorspace=fitz.csGRAY,alpha=False)
  b=new[i].get_pixmap(matrix=fitz.Matrix(1,1),colorspace=fitz.csGRAY,alpha=False)
  ha=hashlib.sha256(a.samples).hexdigest();hb=hashlib.sha256(b.samples).hexdigest()
  comparisons.append({'physical_page':i+1,'printed_page':new[i].get_label(),'before_raster_sha256':ha,'after_raster_sha256':hb,'equal':ha==hb})
  if ha!=hb:changed.append(i+1)
 contacts=[]
 for start in range(0,len(changed),6):
  group=changed[start:start+6];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
  for j,pg in enumerate(group):
   p=new[pg-1];pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
   im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
   tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26));ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {p.get_label()}',fill=0)
   canvas.paste(tile,((j%2)*632,(j//2)*914))
  p=OUT/f'{stem}_{start//6+1:02d}.png';canvas.quantize(colors=16,dither=Image.Dither.NONE).save(p,optimize=True)
  contacts.append({'path':str(p.relative_to(R)),'physical_pages':group,'sha256':sha(p)})
 result['editions'][stem]={'old_pdf_sha256':sha(OLD/(stem+'.pdf')),'new_pdf_sha256':sha(R/(stem+'.pdf')),'pages':len(new),'changed_physical_pages':changed,'comparisons':comparisons,'contacts':contacts}
(OUT/'RENDER_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({stem:{'pages':d['pages'],'changed_pages':d['changed_physical_pages'],'contacts':len(d['contacts'])} for stem,d in result['editions'].items()},indent=2))
