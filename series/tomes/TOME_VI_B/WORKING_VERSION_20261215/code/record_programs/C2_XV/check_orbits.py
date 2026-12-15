"""Finite tests of the two colimit rules. These do not test uncountability."""
from itertools import product
from collections import Counter
def controls(q):
 # Diamond, labels on 01,02,13,23. Add translations modulo q.
 good=bad=count=0
 for a,b,c,d in product(range(q),repeat=4):
  cones=[(u,v,w,z)for u,v,w,z in product(range(q),repeat=4)
    if (a+v-u)%q==(b+w-u)%q==(c+z-v)%q==(d+z-w)%q==0]
  if (a+c-b-d)%q:
   assert not cones;bad+=1;continue
  good+=1
  assert len(cones)==q
  for h in range(4):
   norm,=[cone for cone in cones if cone[h]==0]
   for cone in cones:
    assert len({(x-y)%q for x,y in zip(cone,norm)})==1
    # A disjoint union of torsors divided by the transition equations.
    classes=[{(i,t)for i in range(4)for t in range(q)if(t+norm[i])%q==v}for v in range(q)]
    assert all({(t+cone[i])%q for i,t in C}=={(j+cone[h])%q}for j,C in enumerate(classes))
    count+=1
 return good,bad,count
for q in [2,3,4,5]:print('modulus, consistent, inconsistent, normalized comparisons',q,*controls(q))
# An overlap and truncation test at a limit cut, including a new low value in each block.
def patch(n,fix):
 ans=[]
 for k in range(n):
  # k-th interval of length k+2. Each kth local function is identity apart from its first value.
  end=len(ans)+k+2
  block=[0]+list(range(len(ans)+1,end))
  ans.extend(max(k,x) if fix else x for x in block)
 return Counter(ans)[0]
for n in [2,16,120,512]:
 assert patch(n,True)==1 and patch(n,False)==n
 print('blocks, zero fibre patched and unpatched',n,patch(n,True),patch(n,False))
# Basis difference and decoding.
for b,c in product(range(6),repeat=2):
 for n in range(9):
  z=(1<<(b*9+n))^(1<<(c*9+n))
  if b!=c:
   assert next(i for i in range(9)if z==(1<<(b*9+i))^(1<<(c*9+i)))==n
  else:assert not z
print('324 binary basis tests')
