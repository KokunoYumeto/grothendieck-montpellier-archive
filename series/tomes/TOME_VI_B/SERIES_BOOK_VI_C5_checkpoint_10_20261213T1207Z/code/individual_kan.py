"""Pointwise versus individual Kan extension. SERIES_BOOK_VI, TOME_VI_B, GPT-6 Astra root."""
from itertools import product
from pathlib import Path
import json
from datetime import datetime,timezone
P='abuvets'
le={(x,x) for x in P}|{tuple(h) for h in ('au','bu','av','bv','ut','vt','us','es')}
while True:
 new=le|{(x,z) for x,y in le for r,z in le if y==r}
 if new==le:break
 le=new
assert all(x==y or (y,x) not in le for x,y in le)
def below(x,y):return all(h in le for h in zip(x,y))
def least(C):
 return [x for x in C if all(below(x,y) for y in C)]
Y=[p for p in product(P,repeat=3) if below(p[0]*2,p[1:])]
def restrict(q):return tuple(q)*2+(q[1],q[2])
def lan(F):return least([p for p in Y if below(F,restrict(p))])
def fib(x):return least([p for p in P if below(x,p*len(x))])
F=tuple('aaabbbve')
actual=lan(F)
local=fib('abv')
assert actual==[tuple('uts')] and local==['v'] and not fib('ab')
assert all(below(F,restrict(g))==below('uts',g) for g in Y)
assert all(below('abv',x*3)==below('v',x) for x in P)
allF=[u+v+w for u,v,w in product(Y,Y,product(P,repeat=2))]
report=dict(at=datetime.now(timezone.utc).isoformat(),order=sorted(''.join(h) for h in le),target_diagrams=len(Y),source_diagrams=len(allF),F=''.join(F),global_lan=actual,restriction=local,missing_near_initial_vertex=fib('ab'),no_global_adjoints_example=not lan(tuple('aaabbbtt')))
assert report['no_global_adjoints_example']
D=Path(__file__).resolve().parents[1]/'records/endpoint_supplements'
(D/'kan_single.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)

