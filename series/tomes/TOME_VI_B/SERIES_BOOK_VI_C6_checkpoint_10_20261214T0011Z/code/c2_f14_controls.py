"""Finite models for the nonclosed image and commutator tests. No third-party inputs."""
from itertools import product
from math import gcd
import json
# finite coordinate surjections split without any uniform bound on the support
# of an antecedent. Toy obstruction: direct sum, discrete, into a product.
rows=[]
for p,n in [(2,8),(3,6),(5,4)]:
 V=set(product(range(p),repeat=n))
 z=(0,)*n
 assert all(len({x[:k]for x in V})==p**k for k in range(n+1))
 lifts=[(1,)*k+(0,)*(n-k) for k in range(n+1)]
 diffs=[tuple((x-y)%p for x,y in zip(a,b))for a,b in zip(lifts,lifts[1:])]
 assert all(d[:k]==z[:k] and d[k]!=0 for k,d in enumerate(diffs))
 # First disagreement in product coordinates.
 wrong=0
 for i,a in enumerate(lifts):
  for j,b in enumerate(lifts):
   if i==j:continue
   k=min(i,j)
   assert a[:k]==b[:k]and a[k]!=b[k]
   wrong+=1
 assert all((1,)*k not in {x[:k]for x in V if x[k-1]==0}for k in range(1,n+1))
 rows.append(dict(p=p,coordinates=n,tests=wrong,finite_prefixes=len(V),failed_fixed_support_lifts=n))
# In the infinite model the tower of kernels consists of the tails in the
# direct sum. The difference sequence forces every coordinate of the first
# correction to be nonzero. In a product it would instead have a solution.
# Independent root chain calculation: assignment of deepest root generates
# every earlier one under multiplication. Count solutions over Z/p^m.
chains=0
for p,r,m in product([2,3,5,7,11,13],range(1,10),range(1,5)):
 t=p**m
 assert gcd(t,p**r)==p**min(r,m)
 if t<10000:
  solution={a for a in range(t) if a*(p**r)%t==0}
  assert len(solution)==p**min(r,m)
  assert all(pow(p,r,t)*a%t==0 for a in solution)
  assert len({(a,a*p**r%t)for a in range(t)})==t
 chains+=1
print(json.dumps(dict(quotient=rows,root_tests=chains)))
