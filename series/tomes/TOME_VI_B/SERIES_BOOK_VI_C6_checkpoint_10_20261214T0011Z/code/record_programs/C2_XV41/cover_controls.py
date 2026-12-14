"""Finite tests on group actions and thin groupoids for the left polar of coverings."""
from itertools import permutations, product
from math import gcd
def power(p,k):
 r=list(range(len(p)))
 for _ in range(k):r=[p[j] for j in r]
 return tuple(r)
def fixed(p):
 return {j for j,v in enumerate(p)if j==v}
def all_actions(m):
 for k in range(m+1):
  for p in permutations(range(k)):
   if power(p,m)==tuple(range(k)):yield p
n=t=miss=0
for m in range(1,6):
 a=list(all_actions(m))
 for d in range(1,9):
  for x in range(m):
   if d*x%m:continue
   n+=1
   full=gcd(x,m)==1
   extend=all(fixed(power(p,x))==fixed(p)for p in a)
   assert extend==full
   if full and d!=m:t+=1
   if not extend:miss+=1
print('Cyclic maps',n,'nonfaithful positive',t,'nonfull rejected',miss)
assert t>0 and miss>0
# Disjoint unions of contractible groupoids. Vary both empty and two-point fibres.
n=t=0
for b in range(4):
 for a in range(4):
  for f in product(range(b),repeat=a):
   ext=True
   for sizes in product(range(3),repeat=b):
    target=set(product(*(range(s) for s in sizes)))
    source=set(product(*(range(sizes[i])for i in f)))
    if source!={tuple(y[i]for i in f)for y in target}:ext=False
   assert ext==(a==b==len(set(f)))
   n+=1;t+=ext
print('Component functions',n,'positive',t)
