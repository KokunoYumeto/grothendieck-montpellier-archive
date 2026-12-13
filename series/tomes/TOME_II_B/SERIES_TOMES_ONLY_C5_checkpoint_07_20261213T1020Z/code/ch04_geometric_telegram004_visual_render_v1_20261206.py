"""Render exact complete full-build PDFs: all new geometry, three supplements and a whole-book sample."""
from pathlib import Path
import datetime,hashlib,json,re,unicodedata
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
S=R/'records/CH04_GEOMETRIC_SUCCESSFUL_PAIR_STABILITY_V1_20261206/successful_pair_before_stability'
D=R/'records/layout/ch04_geometric_telegram004_v1_20261206';assert not D.exists();D.mkdir(parents=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(t):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',t).lower())
expected={'TOME':'8bd0920a8e83b89788b1a5d12419faf3fbabfedfae9453ec2357386396971b0b','TOME_WITH_HIS_TEXT':'a65a42e757c97ee7874efe56eb8d1f06a4285279ff0d76935cdb56f505c84bad'}
report={'actual_started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'Rendered; actual inspection pending','scope':'Exact complete full-build PDFs retained before subsequent stability attempts; canonical publication must match these identities.','editions':{}}
for stem,digest in expected.items():
 pdf=S/(stem+'.pdf');assert sha(pdf)==digest;doc=fitz.open(pdf);aux=(S/(stem+'.aux')).read_text();texts=[norm(p.get_text()) for p in doc]
 def phys(label):
  m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^{}]*\}\{([^{}]*)\}',aux);assert m,label
  a=[i+1 for i,p in enumerate(doc) if p.get_label()==m.group(1)];assert len(a)==1;return a[0]
 begin=phys('sec:ch04-axes-all-ample');ends=[i+1 for i,t in enumerate(texts) if norm('products of different ample operators') in t and i+1>=begin];assert len(ends)==1;end=ends[0]
 selected=set(range(begin,end+1));supplements={}
 for label,extent in [('thm:special-bivariant-equivalence',5),('cor:ch03-fixed-projective-trace',2),('prop:ch03-betti-cup-bound',2)]:
  p=phys(label);pages=list(range(max(1,p-1),min(len(doc),p+extent)+1));supplements[label]=pages;selected.update(pages)
 selected.update([1,3,7,9,12,50,100,200,250,300,350,400,450,len(doc)-1,len(doc)]);selected=sorted(selected);contacts=[]
 for start in range(0,len(selected),6):
  group=selected[start:start+6];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
  for j,pg in enumerate(group):
   p=doc[pg-1];pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False);im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
   tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26));ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {p.get_label()}',fill=0);canvas.paste(tile,((j%2)*632,(j//2)*914))
  p=D/f'{stem}_{start//6+1:02d}.png';canvas.quantize(colors=4,dither=Image.Dither.NONE).save(p,optimize=True);contacts.append({'path':str(p.relative_to(R)),'physical_pages':group,'bytes':p.stat().st_size,'sha256':sha(p)})
 report['editions'][stem]={'pdf_sha256':digest,'pdf_bytes':pdf.stat().st_size,'pages':len(doc),'geometric_range':[begin,end],'supplement_pages':supplements,'selected_pages':selected,'contacts':contacts}
report['actual_completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();(D/'RENDER_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({stem:{'pages':d['pages'],'selected':len(d['selected_pages']),'contacts':len(d['contacts']),'png_bytes':sum(r['bytes'] for r in d['contacts'])} for stem,d in report['editions'].items()},indent=2))
