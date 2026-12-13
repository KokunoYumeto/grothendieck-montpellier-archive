"""Render the actual final pair, all new pages, overflow pages and book samples."""
from pathlib import Path
import datetime,hashlib,json,re
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
D=R/'records/layout/ch04_surface_pointed_v1_20261207';assert not D.exists();D.mkdir(parents=True)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
expected={'TOME':'8b977abd2c4fc6ba54d913746f512995aae004736f5514767981a510b8f1184b',
 'TOME_WITH_HIS_TEXT':'5bcc3512d34ab171b9560beb4205266322b9f26b1d1ae81e575ae1b3fa3fb254'}
build=json.loads((R/'records/CH04_POINTED_FIBRATION_DUAL_BUILD_FIFTH_GC_20261207/AFTER_BUILD_REPORT.json').read_text())
report={'actual_started_utc':now(),'status':'RENDERED; actual visual inspection pending','editions':{},'before_after_build':build}
for stem,digest in expected.items():
 assert ident(R/(stem+'.pdf'))['sha256']==digest
 for key in ('horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'):assert not build[stem][key]
 doc=fitz.open(R/(stem+'.pdf'));aux=(R/(stem+'.aux')).read_text();log=(R/(stem+'.log')).read_text()
 labels={p.get_label():i+1 for i,p in enumerate(doc)}
 def physical(label):
  m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^{}]*\}\{([^{}]*)\}',aux);assert m,label
  return labels[m.group(1)]
 first=physical('cor:ch04-pointed-surface-tate-tests');last=physical('sec:ch04-incidence-picard')
 selected=set(range(max(1,first-1),min(len(doc),last+1)+1))
 overflow_labels=set();overflow_records=[]
 for name in ('current','before_layout_fix'):
  text=log if name=='current' else (R/'records/CH04_POINTED_FIBRATION_DUAL_BUILD_FIFTH_GC_20261207/before'/(stem+'.log')).read_text()
  shipments=list(re.finditer(r'\[(\d+)\]',text))
  for match in re.finditer(r'Overfull \\hbox \(([\d.]+)pt too wide\)',text):
   around=[]
   before=[s for s in shipments if s.start()<match.start()];after=[s for s in shipments if s.start()>match.start()]
   if before:around.append(before[-1].group(1))
   if after:around.append(after[0].group(1))
   overflow_labels.update(around);overflow_records.append({'log':name,'points':float(match.group(1)),'adjacent_printed_shipouts':around})
 for label in overflow_labels:
  if label in labels:selected.add(labels[label])
 # Early pages also cover the reader front-matter box, whose TeX counter is
 # reset before arabic pagination; exact whole-book samples are independent.
 selected.update([1,2,3,6,9,50,125,225,325,450,500,len(doc)-1,len(doc)])
 selected=sorted(x for x in selected if 1<=x<=len(doc));contacts=[]
 for start in range(0,len(selected),4):
  group=selected[start:start+4];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
  for j,pg in enumerate(group):
   page=doc[pg-1];pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
   im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
   tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
   ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {page.get_label()}',fill=0)
   canvas.paste(tile,((j%2)*632,(j//2)*914))
  out=D/f'{stem}_{start//4+1:02d}.png';canvas.quantize(colors=4,dither=Image.Dither.NONE).save(out,optimize=True)
  contacts.append({'path':str(out.relative_to(R)),'physical_pages':group,**ident(out)})
 report['editions'][stem]={'pdf':ident(R/(stem+'.pdf')),'aux':ident(R/(stem+'.aux')),'pages':len(doc),'last_printed_page':doc[-1].get_label(),
  'new_source_range':[first,last],'overflow_page_selection':overflow_records,'selected_pages':selected,'contacts':contacts}
report['actual_completed_utc']=now();(D/'RENDER_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({stem:{'pages':d['pages'],'last_printed':d['last_printed_page'],'new_range':d['new_source_range'],'selected':len(d['selected_pages']),'contacts':len(d['contacts']),'png_bytes':sum(r['bytes'] for r in d['contacts'])} for stem,d in report['editions'].items()},indent=2))
