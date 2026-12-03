#!/usr/bin/env python3
"""Lay out pending rendered-page images without marking any page as viewed."""
from pathlib import Path
import argparse,csv,json,textwrap
from PIL import Image,ImageDraw,ImageFont

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--plans',type=Path,required=True)
p.add_argument('--output',type=Path,required=True)
p.add_argument('--pdf',action='append',required=True)
p.add_argument('--ledger',type=Path,required=True)
a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);ledger=[]
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
for stem in a.pdf:
 with (a.plans/(stem+'_review_plan.tsv')).open(newline='')as f:rows=list(csv.DictReader(f,delimiter='\t'))
 pending=[r for r in rows if r.get('viewed')!='yes' or r.get('review_status','').upper().startswith(('NEEDS_','BLOCK'))]
 for start in range(0,len(pending),3):
  selected=pending[start:start+3];sheet=Image.new('RGB',(930*len(selected),1380),'white');draw=ImageDraw.Draw(sheet)
  for i,row in enumerate(selected):
   im=Image.open(row['image']).convert('RGB');im.thumbnail((900,1290))
   x=930*i;sheet.paste(im,(x+(930-im.width)//2,75))
   title=stem+' | physical '+row['physical_page']+' | '+row['reason']
   for n,line in enumerate(textwrap.wrap(title,width=115)[:4]):draw.text((x+8,4+n*16),line,font=font,fill='black')
  group=stem+'_'+str(start//3+1).zfill(3);dest=a.output/(group+'.jpg');sheet.save(dest,quality=93)
  ledger.append({'group':group,'stem':stem,'pages':[int(r['physical_page'])for r in selected],'image':str(dest),'viewed':False})
a.ledger.parent.mkdir(parents=True,exist_ok=True);a.ledger.write_text(json.dumps(ledger,indent=2)+'\n')
print(json.dumps({'contacts':len(ledger),'pages':sum(len(r['pages'])for r in ledger),'ledger':str(a.ledger)}))
