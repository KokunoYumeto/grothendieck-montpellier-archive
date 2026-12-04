"""List leaves with no explicit archive reference in their labelled unit or its shared proof."""
from pathlib import Path
import csv,re,collections
ed=Path('work/editorial')
def refs(s):
 d=collections.defaultdict(set)
 for cote,ranges in re.findall(r'\\arch\{([^}]+)\}\{([^}]+)\}',s):
  for a,b in re.findall(r'(\d+)(?:\s*[-–]+\s*(\d+))?',ranges):
   d[cote].update(range(int(a),int(b or a)+1))
 return d
fs={p.stem:refs(p.read_text()) for p in (ed/'chapters').glob('*.tex')}
missing=collections.defaultdict(list)
for r in csv.DictReader((ed/'audit/PAGE_CROSSWALK.tsv').open(),delimiter='\t'):
 c=r['cote'];n=int(r['physical_page'].split('scan')[-1][:-4]);ids=r['source_units'].split()
 if ids and all(n not in fs.get(i,{}).get(c,set()) for i in ids):missing[(' '.join(ids),c)].append(n)
for (ids,c),ns in missing.items():
 if any(i.startswith('T') or i in {'D%02d'%k for k in [*range(1,10),*range(59,64)]} for i in ids.split()):print(ids,c,','.join(map(str,ns)))
