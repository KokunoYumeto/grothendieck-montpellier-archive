#!/usr/bin/env python3
"""Render current checkpoint sample sheets, without claiming their inspection."""
from pathlib import Path
import argparse,hashlib,json,re,shutil
import fitz
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parents[1]
D=B/'records/build_current'
parser=argparse.ArgumentParser();parser.add_argument('--only',choices=['TOME','TOME_WITH_HIS_TEXT']);args=parser.parse_args()
stems=[args.only] if args.only else ['TOME','TOME_WITH_HIS_TEXT']
# Previous image receipts are kept outside this current-build directory;
# the image bytes themselves remain in their named earlier checkpoint.
for p in D.rglob('*'):
 if p.is_file() and p.suffix.lower() in ('.jpg','.png') and any(p.name.startswith(stem+'_') and (stem!='TOME' or not p.name.startswith('TOME_WITH_HIS_TEXT_')) for stem in stems):p.unlink()
if (D/'visual').exists():shutil.rmtree(D/'visual')
records=[]
if args.only and (D/'sample_manifest.json').exists():
 for item in json.loads((D/'sample_manifest.json').read_text()):
  if Path(item['pdf']).stem not in stems and (D/item['image']).exists() and hashlib.sha256((B/item['pdf']).read_bytes()).hexdigest()==item['pdf_sha256']:records.append(item)
for stem in stems:
 aux=(B/(stem+'.aux')).read_text()
 pdfdoc=fitz.open(B/(stem+'.pdf'))
 decimal_rules=[r for r in pdfdoc.get_page_labels() if r.get('style')=='D' and not r.get('prefix')]
 assert len(decimal_rules)==1,decimal_rules
 decimal_rule=decimal_rules[0]
 pdfdoc.close()
 def page(label):
  m=re.search(r'^\\newlabel\{'+re.escape(label)+r'\}\{\{[^}]*\}\{([^}]+)\}',aux,re.M)
  assert m,label
  return decimal_rule['startpage']+int(m[1])-decimal_rule['firstpagenum']+1
 # Sample every newly printed theorem from the preceding immutable note.
 import csv
 latest=max(int(re.search(r'checkpoint_(\d+)_delivery',q.name)[1]) for q in B.parent.glob('checkpoint_*_delivery.json'))
 prior=(B.parent/f'{B.parent.name}_checkpoint_{latest:02d}_out.md').read_text()
 prior_ids=set(re.findall(r'^\| (B-\d+) \|',prior,re.M))
 inv=list(csv.DictReader((B/'INVENTORY.tsv').open(),delimiter='\t'))
 targets=[]
 for row in inv:
  if row['source']=='index' and row['status']=='proved' and row['row_id'] not in prior_ids and 'C6 at ' in row['processing_state']:
   label=row['printed_label']
   if label and label not in targets:targets.append(label)
 selected=[]
 for label in targets:
  num=page(label)
  if num not in selected:selected.append(num)
 groups=[selected[k:k+6] for k in range(0,len(selected),6)]

 p=B/(stem+'.pdf');sha=hashlib.sha256(p.read_bytes()).hexdigest()
 with fitz.open(p) as doc:
  groups.append([1,len(doc)//2,3*len(doc)//4,page('thm:finmon-twentytwo-strongly-connected'),page('thm:finmon-two-column-graph-localization'),len(doc)])
  for n,pages in enumerate(groups,1):
   sheet=Image.new('RGB',(1800,1760),'#e6e6e6');draw=ImageDraw.Draw(sheet)
   for pos,num in enumerate(pages):
    pix=doc[num-1].get_pixmap(matrix=fitz.Matrix(1.05,1.05),alpha=False)
    im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples);im.thumbnail((580,830))
    x=(pos%3)*600+(600-im.width)//2;y=(pos//3)*880+30
    sheet.paste(im,(x,y));draw.text(((pos%3)*600+15,(pos//3)*880+8),f'{stem} PDF page {num}',fill='black')
   target=D/f'{stem}_sample_{n:02d}.jpg';sheet.save(target,quality=90)
   records.append({'image':target.name,'pdf':p.name,'pdf_pages':pages,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'pdf_sha256':sha})
  for tag,label,offset in [('strong_corner_retraction_detail','thm:finmon-twentytwo-strongly-connected',3),('small_corner_resolution_detail','rem:finmon-small-corner-higher-homology',0),('two_column_quotient_detail','thm:finmon-two-column-graph-localization',1),('corrected_comparison_paragraph','cor:finmon-small-opposite-p5-all-states',0),('inherited_small_overrun','eq:finmon-eight-image-definitions',0)]:
   num=page(label)+offset;target=D/f'{stem}_{tag}.png'
   doc[num-1].get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False).save(target)
   records.append({'image':target.name,'pdf':p.name,'pdf_pages':[num],'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'pdf_sha256':sha})
(D/'sample_manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
