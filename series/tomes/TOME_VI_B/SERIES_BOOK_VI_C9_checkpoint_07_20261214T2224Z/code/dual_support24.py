"""Dual tests via supports, no bit matrices or maps on packed words."""
import itertools as it
import json
from pathlib import Path
Q=set(range(1,8))
S=[frozenset((i,j,i^j)) for i,j in it.combinations(Q,2) if i^j>j]
assert len(S)==7
# dual supports, with 0 and plane kernels removed
W=[Q-z for z in S]
def restriction(w,a,drop=True):
 result=[]
 for t in w:
  y=frozenset(i for i,x in enumerate(a,1) if x in t)
  if y or not drop:result.append(y)
 return result
def ords():
 for u in it.permutations(Q):
  d={x:i for i,x in enumerate(u,1)}
  if all(set(d[x] for x in z) in S for z in S):yield u
n=missing=untrim=0
for g in ords():
 s=restriction(W,[g.index(i)+1 for i in range(1,8)])
 for z in S:
  for a in it.permutations(z):
   b=sorted(g.index(x)+1 for x in a)
   k=[b.index(g.index(x)+1)+1 for x in a]
   r=restriction(s,a)
   t=restriction(W,b)
   assert len(r)==6 and r==restriction(t,k) and len(set(r))==3
   n+=1;missing+=r!=t;untrim+=r!=restriction(restriction(W,b,False),k,False)
assert (n,missing,untrim)==(7056,5880,7056)
m=len({tuple(restriction(W,sorted(z))) for z in S})
assert m>1
print(json.dumps(dict(checked=n,wrong_without_reordering=missing,wrong_without_deletion=untrim,distinct_raw_standard_margins=m)))

