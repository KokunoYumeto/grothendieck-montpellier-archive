"""Run at the workspace root to locate comparable statements in the supplied literature."""
import csv,re,hashlib
from pathlib import Path
keys={'elementary':r'elementary (?:expansion|collapse)|(?:effondrement|expansion)s? élémentaire',
      'simple':r'simple[- ]homotop|torsion (?:de )?Whitehead|Whitehead torsion|homotopie simple',
      'poset':r'weak points?|beat points?|finite (?:posets|orders|topological spaces)|contiguity class',
      'loop':r'(?:Kan|simplicial) (?:loop group|group)|groupe (?:de lacets|simplicial)'}
rx=[re.compile(t,re.I) for t in keys.values()]
rows=[]
for dn in ['field','our_papers','library','ours','notes']:
 n=0;start=len(rows)
 for p in sorted((Path('input/B')/dn).rglob('*')):
  if not p.is_file() or p.suffix not in ('.tex','.txt','.md','.csv','.tsv'):continue
  n+=1
  b=p.read_bytes()
  text=' '.join(b.decode(errors='replace').split())
  hits=[len(t.findall(text)) for t in rx]
  if any(hits):rows.append([str(p),hashlib.sha256(b).hexdigest(),*hits])
 print(dn,n,len(rows)-start,[sum(r[j]>0 for r in rows[start:]) for j in range(2,6)],flush=True)
with open(Path(__file__).with_name('CANDIDATES.tsv'),'w')as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['path','sha256',*keys]);w.writerows(rows)
