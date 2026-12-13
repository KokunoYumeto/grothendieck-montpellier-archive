"""Render the repaired paragraphs, new normalization and a whole-book sample."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,unicodedata
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
OUT=R/'records/layout/ch04_post20_focused_20261206'
OUT.mkdir(parents=True,exist_ok=False)
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
needles=[
 'The evaluation matrix is a Vandermonde matrix',
 'have the following divisibilities',
 'identifies normalized divisor classes with actual homomorphisms',
 'Functoriality of the polarization gives the last identity',
 'The polynomial computes Euler characteristic at every integer',
 'For this h Lemma',
 'The field K need not be perfect',
 'Step 5 normalize the closed family',
]
out={'created_utc':datetime.now(timezone.utc).isoformat(),'status':'Rendered only; actual image viewing must be recorded separately.','editions':{}}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 doc=fitz.open(R/(stem+'.pdf'));aux=(R/(stem+'.aux')).read_text();texts=[norm(p.get_text()) for p in doc]
 def phys(label):
  m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^{}]*\}\{([^{}]*)\}',aux);assert m,label
  a=[i+1 for i,p in enumerate(doc) if p.get_label()==m.group(1)];assert len(a)==1
  return a[0]
 selected={1,3,9,10,45,100,155,210,265,len(doc)}
 selected.add(phys('ch:standard-conjectures'))
 matched={}
 for needle in needles:
  a=[i+1 for i,s in enumerate(texts) if norm(needle) in s];assert a,needle
  selected.update(a);matched[needle]=a
 for a,b in [('subsec:ch04-contraction-normalization','ch04-classical-order-section'),('thm:ch04-picalb-integral-correspondence','lem:ch04-picalb-normalized-divisors')]:
  selected.update(range(phys(a),phys(b)+1))
 for label in ['subsec:ch04-abelian-fibration-finite-group','prop:ch04-axes-gram-polynomial','prop:ch04-axes-coherent-full-orthogonal','prop:ch04-axes-moment-full-orthogonal','lem:ch04-axes-maximal-torus-open','prop:ch04-axes-density-and-spectrum','prop:ch04-axes-positive-diagrams']:
  selected.add(phys(label))
 selected=sorted(selected);contacts=[]
 for start in range(0,len(selected),6):
  group=selected[start:start+6];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
  for j,pg in enumerate(group):
   p=doc[pg-1];pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
   im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
   tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26));ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {p.get_label()}',fill=0)
   canvas.paste(tile,((j%2)*632,(j//2)*914))
  p=OUT/f'{stem}_{start//6+1:02d}.png';canvas.quantize(colors=16,dither=Image.Dither.NONE).save(p,optimize=True)
  contacts.append({'path':str(p.relative_to(R)),'physical_pages':group,'sha256':sha(p)})
 out['editions'][stem]={'pdf_sha256':sha(R/(stem+'.pdf')),'pages':len(doc),'selected_pages':selected,'needle_matches':matched,'contacts':contacts}
(OUT/'RENDER_RECEIPT.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({stem:{'pages':d['pages'],'selected':len(d['selected_pages']),'contacts':len(d['contacts'])} for stem,d in out['editions'].items()},indent=2))
