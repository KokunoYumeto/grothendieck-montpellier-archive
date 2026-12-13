"""Preserve a build and render the actual overflow pages or new proof ranges."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json,re,shutil,unicodedata
import fitz
from PIL import Image,ImageDraw

ap=argparse.ArgumentParser();ap.add_argument('phase',choices=['pre','final']);args=ap.parse_args()
R=Path(__file__).resolve().parents[1]
OUT=R/'records/layout'/('ch04_post20_'+args.phase+'_20261206')
OUT.mkdir(parents=True,exist_ok=False)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
def phys(doc,aux,label):
 m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^{}]*\}\{([^{}]*)\}',aux)
 assert m,label
 hits=[i+1 for i,p in enumerate(doc) if p.get_label()==m.group(1)]
 assert len(hits)==1,(label,m.group(1),hits)
 return hits[0]
checks=json.loads((R/'records/BUILD_REPORT.json').read_text())
shutil.copyfile(R/'records/BUILD_REPORT.json',OUT/'BUILD_REPORT.json')
result={'phase':args.phase,'created_utc':datetime.now(timezone.utc).isoformat(),'editions':{}}
needles=[
 'An abelian fibration and the full geometric fundamental',
 'Linear independence and the index follow',
 'Thus the six upper divisibilities',
 'Picard Albanese correspondences and mixed Lefschetz',
 'least denominator',
 'proves the integral divisor Hom identification',
 'The last identity is the line bundle pullback formula',
 'Here the Hilbert polynomial is valid also at negative integers',
 'Choose a very ample divisor h on S over k',
 'The extension K k is separably generated',
 'Step 5 closure and normalization of the family',
]
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 for ext in ['pdf','log','aux']:
  shutil.copyfile(R/f'{stem}.{ext}',OUT/f'{stem}.{ext}')
 doc=fitz.open(R/f'{stem}.pdf');aux=(R/f'{stem}.aux').read_text();texts=[norm(p.get_text()) for p in doc]
 selected=set();matched={}
 if args.phase=='pre':
  for needle in needles:
   n=norm(needle);hits=[i+1 for i,s in enumerate(texts) if n in s]
   matched[needle]=hits;selected.update(hits)
  # Include every page of the theorem with its long Hom and denominator displays.
  a=phys(doc,aux,'thm:ch04-picalb-integral-correspondence');b=phys(doc,aux,'lem:ch04-picalb-normalized-divisors')
  selected.update(range(a,b+1))
 else:
  ranges=[
   ('ch:standard-conjectures','sec:ch04-integral-operators'),
   ('subsec:ch04-contraction-normalization','sec:ch04-isogeny-denominators'),
   ('sec:ch04-integral-tate-isogeny','sec:ch04-affine-trace'),
   ('subsec:ch04-abelian-fibration-finite-group','sec:ch04-surface-simply-connected-model'),
   ('sec:ch04-surface-hilbert-alternative','cor:ch04-surface-hilbert-second-proof'),
   ('subsec:ch04-surface-cyclic-quotients','sec:ch04-incidence-picard'),
   ('subsec:ch04-codim-two-trace','sec:ch04-prescribed-axes'),
  ]
  # Range endpoints are verified against actual source labels before this phase.
  for a,b in ranges:
   first,last=phys(doc,aux,a),phys(doc,aux,b);assert first<=last,(a,b)
   selected.update(range(first,last+1))
  selected.update(range(1,12));selected.update([len(doc)-1,len(doc)])
  for p in range(45,len(doc),55):selected.update([p,min(p+1,len(doc))])
  for i,t in enumerate(texts):
   if any(norm(n) in t for n in ['results library 766.62','results library 766.77','results library 766.91','results library 766.104','results library 245.17','Bibliography']):selected.add(i+1)
 selected=sorted(selected);contacts=[];renders=[]
 for off in range(0,len(selected),6):
  group=selected[off:off+6];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
  for j,pg in enumerate(group):
   p=doc[pg-1];pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
   im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
   tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
   ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {p.get_label()}',fill=0)
   canvas.paste(tile,((j%2)*632,(j//2)*914));renders.append({'physical_page':pg,'printed_page':p.get_label(),'raster_sha256':hashlib.sha256(pix.samples).hexdigest()})
  p=OUT/f'{stem}_contact_{off//6+1:02d}.png';canvas.quantize(colors=16,dither=Image.Dither.NONE).save(p,optimize=True)
  contacts.append({'path':str(p.relative_to(R)),'physical_pages':group,'sha256':sha(p)})
 result['editions'][stem]={'pages':len(doc),'pdf_sha256':sha(R/f'{stem}.pdf'),'log_sha256':sha(R/f'{stem}.log'),'aux_sha256':sha(R/f'{stem}.aux'),'selected_pages':selected,'needle_matches':matched,'renders':renders,'contacts':contacts,'mechanical_checks':checks[stem]}
(OUT/'RENDER_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({stem:{'pages':d['pages'],'selected':len(d['selected_pages']),'contacts':d['contacts'],'unmatched_needles':[k for k,v in d['needle_matches'].items() if not v]} for stem,d in result['editions'].items()},indent=2))
