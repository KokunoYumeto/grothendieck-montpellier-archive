"""Read the displayed arrays. Reconstruct the incidence geometry independently."""
import re,itertools,json
from pathlib import Path
B=Path(__file__).resolve().parents[1]
F=B/'records/independent_lift_blind24/ALTERNATIVE.tex'
lines={'123','145','167','246','257','347','356'}
def natural(g):
 return sorted(''.join(sorted(g[int(i)-1] for i in h)) for h in lines)==sorted(lines)
out={}
for t in F.read_text().split(r'\begin{array}')[1:]:
 ref=re.search(r'order \}(\d{7})',t)[1]
 planes=re.findall(r'\d{3}',t.split(r'\hline')[0].splitlines()[-1])
 assert set(''.join(sorted(k)) for k in planes)==lines
 assert all(''.join(x for x in ref if x in s)==s for s in planes)
 d={s:dict.fromkeys(map(''.join,itertools.permutations('123')),0) for s in planes}
 rows=re.findall(r'([+-]1)&(\d{7})&([\d&]+)',t)
 assert len(rows)==5
 for a,g,u in rows:
  assert natural(g)
  for s,v in zip(planes,u.split('&'),strict=True):
   assert ''.join(s[int(i)-1] for i in v)==''.join(x for x in g if x in s)
   d[s][v]+=int(a)
 assert all(sum(w.values())==1 and w==d[planes[0]] for w in d.values())
 altered=dict(d[planes[-1]])
 altered['321']-=1;altered['312']+=1
 assert sum(altered.values())==1 and altered!=d[planes[0]]
 out[ref]=d[planes[0]]
assert len(out)==2
print(json.dumps(out,indent=2))

