"""Independent saturation test: enumerate antichains of supports on rectangle labels."""
from itertools import combinations,permutations
from functools import lru_cache
from collections import Counter
from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
@lru_cache(None)
def supports(b,n):
    # Sort distinct bit masks, discard inclusions, require at least two hits per rectangle.
    good=[]
    def build(t,choices,once,twice):
        needed=n-len(t)
        if len(choices)<needed:return
        if needed==0:
            if twice==2**b-1:good.append(t)
            return
        if needed==1 and once!=2**b-1:return
        for i,m in enumerate(choices):
            build(t+(m,),[z for z in choices[i+1:] if z&m!=m],once|m,twice|(once&m))
    build((),list(range(1,2**b-1)),0,0)
    return good
def first(b,fam):
    seen=set()
    for f in fam:
        if f in seen:continue
        for p in permutations(range(b)):
            seen.add(tuple(sorted(sum(1<<p[i] for i in range(b) if x>>i&1) for x in f)))
        yield f
    assert len(fam)==len(seen)
def test(b,left,right):
    rows=[]
    for k in range(b):
        u=[i for i,x in enumerate(left) if x>>k&1]
        v=[j for j,x in enumerate(right) if x>>k&1]
        # Zero second differences, using one corner of each rectangle.
        for i in u[1:]:
            for j in v[1:]:
                rows.append({(i,j):1,(u[0],j):-1,(i,v[0]):-1,(u[0],v[0]):1})
    rank=0
    while rows:
        pivot=next(((r,k,z) for r,x in enumerate(rows) for k,z in x.items() if abs(z)==1),None)
        if pivot is None:break
        r,k,z=pivot;w=rows.pop(r);w.pop(k);rank+=1
        for l in rows:
            coef=l.pop(k,0)*z
            if not coef: continue
            for h,m in w.items():
                a=l.get(h,0)-coef*m
                if a:l[h]=a
                else:l.pop(h,None)
        rows=[l for l in rows if l]
    if not rows:return rank,()
    from sympy import Matrix,ZZ
    from sympy.matrices.normalforms import smith_normal_form
    keys=sorted(set().union(*[set(l) for l in rows]))
    res=smith_normal_form(Matrix([[l.get(k,0) for k in keys] for l in rows]),domain=ZZ)
    diag=[abs(int(res[i,i])) for i in range(min(res.shape)) if res[i,i]]
    return rank+len(diag),tuple(z for z in diag if z!=1)

C=list(combinations(range(4),2))
U=[sum(1<<i for i,p in enumerate(C) if a in p) for a in range(4)]
F=[sum(1<<i for i,p in enumerate(C) if len(set(p)&{0,a})==1) for a in range(1,4)]
control=[test(6,U,F),test(5,U,F),test(6,U[1:],F)]
assert control[0][1]==(2,) and not any(t for r,t in control[1:])
out=[]
for b in range(1,7):
 for a in range(3,(12-b)//2+1):
  for c in range(a,13-b-a):
   L=supports(b,a);R=supports(b,c)
   if not L or not R:continue
   W=list(first(b,L));stats=Counter()
   for x in W:
    for y in R:
     n,tors=test(b,x,y)
     assert not tors,(x,y,n,tors)
     stats[n]+=1
   out.append(dict(shape=[a,b,c],families=[len(L),len(R)],left_orbits=len(W),tests=sum(stats.values()),ranks=dict(stats)))
print(json.dumps(dict(utc=datetime.now(timezone.utc).isoformat(),algorithm_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),shapes=out,total=sum(x['tests'] for x in out),controls=control),indent=2))

