"""Render all newly integrated pages, overflow locations and spread samples."""
from pathlib import Path
from datetime import datetime,timezone
import json,re,hashlib
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
OUT=R/'records/layout/ch04_surface_integral_20261206';OUT.mkdir(exist_ok=False)
report=json.loads((R/'records/BUILD_REPORT.json').read_text())
result={'utc':datetime.now(timezone.utc).isoformat(),'visual_status':'pending actual root inspection',
 'render':'1.5x grayscale PDF raster; contact sheets reduced to 16 grayscale levels without dithering; full raster hashes retained',
 'editions':{}}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 checks=report[stem]
 assert not any(checks[k] for k in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'])
 pdf=R/(stem+'.pdf');doc=fitz.open(pdf)
 labels={m[1]:m[2] for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{[^}]*\}\{([^}]+)\}',(R/(stem+'.aux')).read_text())}
 physical={p.get_label():i+1 for i,p in enumerate(doc)}
 number=lambda l:physical[labels[l]]
 added=set()
 for first,last in [('sec:ch04-integral-universal-action','sec:ch04-isogeny-denominators'),
                    ('sec:ch04-integral-tate-isogeny','sec:ch04-affine-trace'),
                    ('sec:ch04-surface-reduction','sec:ch04-incidence-picard')]:
  added.update(range(number(first),number(last)+1))
 ch=number('ch:standard-conjectures');bib=next(i+1 for i,p in enumerate(doc) if p.get_text().strip().startswith('Bibliography'))
 sample=set(range(1,12))|{ch,ch+1,bib,bib+1,len(doc)-1,len(doc)}
 for p in range(49,len(doc),75):sample.update([p,p+1])
 for i,p in enumerate(doc):
  if 'Surface tests over the original finite field.' in p.get_text() or 'Integral actions and integral inverse denominators.' in p.get_text():sample.update([max(1,i),i+1,min(len(doc),i+2)])
 selected=sorted(added|sample);contacts=[];rendered=[]
 for off in range(0,len(selected),6):
  group=selected[off:off+6];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
  for j,pg in enumerate(group):
   page=doc[pg-1];pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
   im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
   tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
   ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {page.get_label()}',fill=0)
   canvas.paste(tile,((j%2)*632,(j//2)*914))
   rendered.append({'physical_page':pg,'printed_page':page.get_label(),'new_section':pg in added,'full_raster_sha256':hashlib.sha256(pix.samples).hexdigest()})
  dest=OUT/f'{stem}_contact_{off//6+1:02d}.png'
  canvas.quantize(colors=16,dither=Image.Dither.NONE).save(dest,optimize=True)
  contacts.append({'path':str(dest.relative_to(R)),'physical_pages':group,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'bytes':dest.stat().st_size})
 result['editions'][stem]={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'log_sha256':hashlib.sha256((R/(stem+'.log')).read_bytes()).hexdigest(),
   'pages':len(doc),'new_section_pages':sorted(added),'selected_pages':selected,'rendered':rendered,'contacts':contacts,'mechanical_checks':checks}
(OUT/'RENDER_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({stem:{'pages':v['pages'],'selected':len(v['selected_pages']),'new':len(v['new_section_pages']),'contacts':v['contacts']} for stem,v in result['editions'].items()},indent=2))
