"""Independent finite scope checks for endpoint_supplements.tex; SERIES_BOOK_VI B, GPT-6 Astra, root."""
from itertools import product,combinations
from collections import Counter
from datetime import datetime,timezone
import json
from pathlib import Path
B=Path(__file__).resolve().parents[1]
def chains(k):
 cells=[(n,c) for n in range(1,7) for c in combinations(range(n),k)]
 # relations from every increasing injection
 eq={u:{u} for u in cells}
 arrows=0
 for n,c in cells:
  for m in range(n,7):
   for v in combinations(range(m),n):
    a=(n,c);b=(m,tuple(v[t] for t in c));U=eq[a]|eq[b]
    for p in U:eq[p]=U
    arrows+=1
 assert len({frozenset(v) for v in eq.values()})==1
 return dict(degree=k,cells=len(cells),arrows=arrows,classes=1)
def mul(a,b):
 if 0 in (a,b):return a or b
 return 1+2*((a-1)//2)+(b-1)%2
R=range(5)
assert all(mul(mul(a,b),c)==mul(a,mul(b,c)) for a,b,c in product(R,repeat=3))
assert all((mul(i,j)==0)==(i==j==0) for i,j in product(R,repeat=2))
def d(A):
 z=Counter()
 for x,c in A.items():
  for i in range(len(x)):z[x[:i]+x[i+1:]]+=(-1)**i*c
 return z
def s(A):
 z=Counter()
 for x,c in A.items():
  for i in range(2):z[(i,)+x]+=c
 return z
ct=0
for n in range(10):
 for x in product(range(2),repeat=n):
  a=Counter([x]);v=d(s(a));v.update(s(d(a)))
  assert v==Counter({x:2})
  tr=lambda y:tuple(1-i for i in y)
  assert Counter({tr(y):z for y,z in s(a).items()})==s(Counter([tr(x)]))
  ct+=1
sp=0
def path(w,f):
 return all((f[i+1]-f[i])*a>=0 for i,a in enumerate(w))
for n in range(1,8):
 for w in product((1,-1),repeat=n):
  for u in product(range(2),repeat=n-1):
   f=(0,)+u+(1,)
   if not path(w,f):continue
   for i in range(n):
    g=w[:i+1]+w[i:]
    l=tuple(range(i+1))+tuple(range(i,n+1))
    r=tuple(range(i+2))+tuple(range(i+1,n+1))
    assert l!=r
    a,b=[tuple(f[k] for k in h) for h in (l,r)]
    c=tuple(map(min,a,b))
    assert all(path(g,z) and z[0]==0 and z[-1]==1 for z in (a,b,c))
    sp+=1
out=dict(utc=datetime.now(timezone.utc).isoformat(),coordinates=[chains(k) for k in range(7)],associativity=125,unit_pairs=25,C2_augmented=ct,splits=sp)
(B/'records/endpoint_supplements/finite.json').write_text(json.dumps(out,indent=1)+'\n')
print(out)

