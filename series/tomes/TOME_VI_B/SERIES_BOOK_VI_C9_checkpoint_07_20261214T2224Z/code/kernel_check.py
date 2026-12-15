"""Check the 30 full-dual certificates by their plane kernels.
Uses no search code or precomputed T-matrices. Python 3 with integers.
Run as python kernel_check.py DIRECTORY, with the mass files in DIRECTORY.
"""
from pathlib import Path
from collections import defaultdict
from itertools import combinations,permutations
from math import gcd
import sys,hashlib,json
if not __debug__:raise RuntimeError('Assertions required')
source=Path(sys.argv[1])
digits='1234567'
# Construct the Fano lines in the primal plane from incidence alone
# by hand, labelling the dual by its entire rank-two kernel.
dual={1:'246',2:'145',3:'347',4:'123',5:'257',6:'167',7:'356'}
# 3 has equation x1+x2=0, 5 has x1+x3=0, and so on.
assert all(set(l)=={str(k) for k in range(1,8) if bin(j&k).count('1')%2==0} for j,l in dual.items())
lines=set(map(frozenset,dual.values()))
assert len(lines)==7 and all(sum(set(p)<=l for l in lines)==1 for p in combinations(digits,2))
# The 168 linear permutations are exactly the incidence automorphisms:
# they determine the third point on each line, hence every sum.
changes=[dict(zip(digits,t)) for t in permutations(digits) if {frozenset(t[int(j)-1] for j in l) for l in lines}==lines]
assert len(changes)==168
remain=set(''.join(t) for t in permutations(digits))
orbits=[]
while remain:
 rep=min(remain)
 orbit={''.join(g[x] for x in rep) for g in changes}
 assert len(orbit)==168 and orbit<=remain
 remain-=orbit;orbits.append(rep)
assert sorted(f.stem[4:] for f in source.glob('mass???????.json'))==orbits
def nodup(pairs):
 d=dict(pairs);assert len(d)==len(pairs)
 return d
def compress(W,L):
 # Functional digit z vanishes on its Fano line dual[z].
 # Where this line meets L in a single point, store its position.
 ans=[]
 for z in W:
  p=[j for j,x in enumerate(L) if x in dual[int(z)]]
  assert len(p) in (1,3)
  if len(p)==1:ans.extend(p)
 assert sorted(ans)==[0,0,1,1,2,2]
 return tuple(ans)
def signature(w,ls):
 return tuple(compress(w,l) for l in ls)
def audit(mu,ls):
 vals=[defaultdict(int) for _ in range(7)]
 assert mu and all(type(k)==int and k!=0 for k in mu.values())
 for w,b in mu.items():
  assert sorted(w)==list(digits)
  for v,t in zip(vals,signature(w,ls)):v[t]+=b
 return [{k:v for k,v in d.items() if v} for d in vals]
answer={}
for typ in orbits:
 path=source/('mass'+typ+'.json')
 mu=json.loads(path.read_text(),object_pairs_hook=nodup)
 ls=[t for t in combinations(typ,3) if frozenset(t) in lines]
 assert len(ls)==7
 vs=audit(mu,ls);m=sum(mu.values())
 assert len(vs)==7 and all(v==vs[0] and sum(v.values())==m for v in vs)
 assert m%4 and gcd(m,16) in (1,2)
 # Transfer one unit from one list to another, keeping total mass.
 for x,y in combinations(mu,2):
  nu=mu.copy();nu[x]+=1;nu[y]-=1
  mutated=audit({k:v for k,v in nu.items() if v},ls)
  if any(z!=mutated[0] for z in mutated):break
 else:raise AssertionError(typ)
 assert sum(nu.values())==m
 if typ==digits:
  assert m%3==0
  # Three planes 123,145,167: choose the first and last positions
  # detecting 1. The other two evaluations agree on exactly one plane.
  assert set(''.join(t) for t in ls if '1' in t)=={'123','145','167'}
  for w in mu:
   u,v=[z for z in w if '1' not in dual[int(z)]][::3]
   assert sum((j in dual[int(u)])==(j in dual[int(v)]) for j in '246')==1
 d=gcd(m,16);a=next(i for i in range(16) if (d-i*m)%16==0)
 b=(d-a*m)//16
 assert a*m+b*16==d
 answer[typ]=dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),support=len(mu),mass=m,gcd=d,a=a,b=b,negative_control=[x,y])
assert len(answer)==30
assert {k for k,x in answer.items() if x['gcd']==1}=={'1243675','1245736'}
print(json.dumps(answer,indent=1))
