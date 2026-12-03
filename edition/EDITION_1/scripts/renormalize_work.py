#!/usr/bin/env python3
from pathlib import Path
import sys,csv
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));import normalize
rows=[]
for f in sorted((ROOT.parent/'work/pages').glob('*/*/*.tex')):
 old=f.read_text();new,log=normalize.normalize(old)
 again,lg=normalize.normalize(new)
 assert again==new and not lg,(f,lg)
 if new!=old:
  f.write_text(new);out=ROOT/'pages_changed'/f.relative_to(ROOT.parent/'work/pages');out.parent.mkdir(exist_ok=True,parents=True);out.write_text(new)
 for rule,line,before,after in log:rows.append(('pages/'+str(f.relative_to(ROOT.parent/'work/pages')),line,before,after,rule))
with (ROOT/'NORMALIZED.tsv').open('a',newline='') as h:csv.writer(h,delimiter='\t',lineterminator='\n').writerows(rows)
print('additional normalizations',len(rows))
