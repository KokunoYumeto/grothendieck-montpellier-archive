"""Paths in the universal integer fence: independent finite check by lifts."""
from itertools import product
from pathlib import Path
import json
def le(a,b):return a==b or (a%2==0 and abs(a-b)==1)
def base(a,b):return a%4==b%4 or (a%2==0 and b%2==1)
for a,b in product(range(4),repeat=2):
 assert sum(le(a,z) and z%4==b for z in range(a-1,a+2))==base(a,b)
 assert sum(le(z,a) and z%4==b for z in range(a-1,a+2))==base(b,a)
def edge(a,b,j):return le(b,a) if j%2 else le(a,b)
paths=[(0,)]
for j in range(6):
 paths=[p+(t,) for p in paths for t in range(p[-1]-1,p[-1]+2) if edge(p[-1],t,j)]
paths=[p for p in paths if p[-1]%4==0]
assert len(paths)==len({tuple(t%4 for t in p) for p in paths})
ladders=[(p,q) for p,q in product(paths,repeat=2) if all(base(a,b) for a,b in zip(p,q))]
assert all(p[-1]==q[-1] and all(le(a,b) for a,b in zip(p,q)) for p,q in ladders)
for n in range(1,17):
 path=[min(i,8*n-i) for i in range(8*n+1)]
 assert all(edge(a,b,j) for j,(a,b) in enumerate(zip(path,path[1:])))
 assert path[-1]==0 and path[4*n]==4*n
print(json.dumps(dict(length=6,paths=len(paths),ladders=len(ladders),lift_endpoints=sorted(set(p[-1] for p in paths)),turns=16)))

