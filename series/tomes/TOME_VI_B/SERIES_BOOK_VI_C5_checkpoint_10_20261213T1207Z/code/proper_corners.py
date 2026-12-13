"""All proper corner reductions on the unit-fixed catalogue."""
from pathlib import Path
from itertools import permutations
from collections import Counter
from datetime import datetime,timezone
import csv,json,hashlib
if not __debug__: raise RuntimeError('assertions needed')
D=Path(__file__).resolve().parents[1]/'records/residue'
tables=list(csv.DictReader((D/'BASE_TABLES.tsv').open(),delimiter='\t'))
di={};edges=[];term={};wild=[]
for x in tables:
 n=int(x['order']); w=x['row_major_zero_unit'];di[w]=(n,int(x['number']))
 group=True;dest=set()
 m=lambda i,j:int(w[i*n+j]);r=range(n)
 for a in r:
  if not any(m(a,b)==m(b,a)==0 for b in r):group=False
 for e in range(1,n):
  if m(e,e)!=e:continue
  C={m(e,m(a,e)) for a in r}
  assert C=={a for a in r if m(a,e)==a==m(e,a)} and 0 not in C
  tag=''.join(v for v,A in [('Me',{m(a,e) for a in r}),('eM',{m(e,a) for a in r})] if A==C)
  if not tag:
   wild.append((w,e,C));continue
  k,c=min((''.join(str(p.index(m(i,j))) for i in p for j in p),p) for a in permutations(sorted(C-{e})) for p in [(e,)+a])
  assert k in di and len(c)<n and c[0]==e
  edges.append([w,e,tag,''.join(map(str,c)),k]);dest.update(term[k])
 if not dest:
  assert group or x['principal_ideal']=='rectangular'
  dest.add(w)
 assert len(dest)==1
 term[w]=dest
f=D/'PROPER_CORNERS.tsv'
with f.open('w') as fo:
 wr=csv.writer(fo,delimiter='\t',lineterminator='\n');wr.writerow(['source','e','test','target_labels_in_source_order_of_new_labels','target']);wr.writerows(edges)
terminals=Counter(next(iter(z)) for z in term.values())
assert sorted(di[z][0] for z in terminals)==[1,2,3,4,4,5,5]
assert terminals['0123411133222443113342244']==1
assert any(w=='0123411133222443113342244' and C=={e} for w,e,C in wild)
assert any(a=='0111' and k=='0' for a,e,t,c,k in edges)
v=dict(at=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',tested=len(tables),edges=len(edges),irreducible=terminals,nonadmissible_pairs=len(wild),sha256=hashlib.sha256(f.read_bytes()).hexdigest())
(D/'PROPER_CORNERS.json').write_text(json.dumps(v,indent=2)+'\n')
print(v)

