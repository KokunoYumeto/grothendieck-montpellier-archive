"""Render selected current-build pages for an actual checkpoint visual review.

Usage: python code/render_checkpoint_review.py CHECKPOINT FIRST_ORIGINAL LAST_ORIGINAL
This program records selection and image hashes, never visual-inspection credit.
"""
from pathlib import Path
import csv,json,re,sys,hashlib
import fitz
from PIL import Image,ImageDraw
T=Path(__file__).resolve().parents[1]
checkpoint=int(sys.argv[1]);first=int(sys.argv[2]);last=int(sys.argv[3])
O=T/'records/build/current_review';O.mkdir(parents=True,exist_ok=True)
with (T/'INVENTORY.tsv').open() as f:
 rows=list(csv.DictReader(f,delimiter='\t'))
original=[r for r in rows if r['row_id'].startswith('IV-I-') and first<=int(r['row_id'].split('-')[-1])<=last]
labels=[r['printed_label'] for r in original];prefixes={x.split(':')[0] for x in labels}
result={}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 d=fitz.open(T/(stem+'.pdf'))
 offset=next(x['startpage'] for x in d.get_page_labels() if x.get('style')=='D' and x.get('firstpagenum')==1)
 aux=(T/(stem+'.aux')).read_text()
 page_labels={m[1]:int(m[2]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{[^{}]*\}\{(\d+)\}',aux)}
 target_labels=set(labels)|{l for l in page_labels if l.split(':')[0] in prefixes and 'proof' in l and (l.split(':')[0]!='io' or l in {'io:thm-two-retractions:proof','io:prop-product-defect:proof'})}
 selected={1,12,offset+1,len(d)-3}
 selected.update(page_labels[l]+offset for l in target_labels if l in page_labels)
 log=(T/(stem+'.log')).read_text();minor=set()
 for m in re.finditer(r'Overfull \\[hv]box \((\d+(?:\.\d+)?)pt',log):
  prior=list(re.finditer(r'\[(\d+)\]',log[:m.start()]))
  if prior:
   n=int(prior[-1][1]);minor.update([n+offset,n+offset+1])
 selected.update(minor)
 # Both neighbours of the concrete lines repaired in this build are included.
 for l in ['qac:sec-axiom-comparisons','qi:thm-optional-towers','qi:prop-interface-squares','tqp:prop-even-action','tqp:sf-triple-invariants','ctd:thm-paired-dual']:
  if l in page_labels:
   n=page_labels[l]+offset;selected.update([n,n+1])
 if checkpoint==5:
  # Concrete repaired displays, code names, four-digit contents and SHA strings.
  for l,count in [('io:thm-two-retractions',5),('qcc:sec-comparison',6),('rsc:resolution-scope',3),('fcp:proof-abelian-signature',3),('chd:sf-matrix-indices',3)]:
   if l in page_labels:
    n=page_labels[l]+offset;selected.update(range(n,n+count))
  selected.update(range(max(1,offset-8),offset+1))
  for i,page in enumerate(d,1):
   if 'd58928ff' in page.get_text():selected.add(i)
 if checkpoint==6:
  # Concrete syntax/width repairs and their neighbouring displayed equations.
  for l,count in [
   ('cm:sec-monoidal-descent',2),('cm:eq-three-arrow',2),
   ('sce:proof-endpoint-obstruction',7),
   ('ecd:proof-comparison-fiber',2),
   ('ecd:proof-perfect-product-duality',6),
   ('ptb:sec-pure-boundaries',3),
   ('ptb:thm-pure-boundaries',3),
   ('gco:sec-global-obstruction',2),
   ('etp:sec-product-reuses',2),
   ('chd:sf-infinitesimal-specialization',3)]:
   if l in page_labels:
    n=page_labels[l]+offset;selected.update(range(n,n+count))
 pages=sorted(n for n in selected if 1<=n<=len(d))
 for old in O.glob(stem+'_*.png'):old.unlink()
 sheets=[]
 for start in range(0,len(pages),4):
  canvas=Image.new('RGB',(1260,1810),'#d0d0d0');draw=ImageDraw.Draw(canvas)
  for j,n in enumerate(pages[start:start+4]):
   pix=d[n-1].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False)
   im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.thumbnail((610,865))
   x=(j%2)*630+(630-im.width)//2;y=(j//2)*905+28
   canvas.paste(im,(x,y));draw.text(((j%2)*630+10,(j//2)*905+8),stem+' physical '+str(n),fill='black')
  out=O/(stem+'_'+str(start//4+1).zfill(2)+'.png');canvas.save(out)
  sheets.append({'path':str(out),'physical_pages':pages[start:start+4],'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
 result[stem]={'pdf_sha256':hashlib.sha256((T/(stem+'.pdf')).read_bytes()).hexdigest(),'pages':pages,'minor_log_neighbours':sorted(minor),'sheets':sheets,'body_offset':offset,'visual_review':'Not inferred: a worker must actually view each selected sheet.'}
out=T.parent.parent/('cp'+str(checkpoint).zfill(2)+'_visual_selection.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'selection':str(out),'editions':{k:{'pages':len(v['pages']),'sheets':len(v['sheets'])} for k,v in result.items()}},indent=2))
