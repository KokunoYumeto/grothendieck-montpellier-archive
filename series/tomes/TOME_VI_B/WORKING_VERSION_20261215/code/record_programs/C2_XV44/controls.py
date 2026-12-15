"""Independent checks of the marked components and coproduct projections in Chapter 44."""
from itertools import product
from collections import Counter
def fun(n,m):return product(range(m),repeat=n)
def comp(v,u):return tuple(v[i] for i in u)
def label(a,k):return None if len(set(a))<=k else a
def transport(f,x,k):return None if x is None else label(comp(f,x),k)
tests=Counter()
for k in [0,1,2]:
 for n,m,p in product(range(1,4),repeat=3):
  for a in fun(3,n):
   for f in fun(n,m):
    for g in fun(m,p):
     x=label(a,k)
     y=transport(f,x,k)
     z=transport(g,y,k)
     assert z==transport(comp(g,f),x,k)
     tests[k,'loss'if y is None and x is not None else 'survival' if z is not None else 'killed'if y else 'zero']+=1
     if y is not None and len(set(g))==m:assert z is not None
     if k>=n:assert x is None
print('Three-element label domain, composition and postcomposition cutoffs',sorted(tests.items()))
# Image-size test on homomorphisms of F2-vector spaces via all linear maps on two generators.
def lin(a,b):return (0,a,b,a^b)
V=[lin(a,b) for a,b in product(range(4),repeat=2)]
count=0
for k,a,f,g in product((1,2,3),V,V,V):
 assert transport(g,transport(f,label(a,k),k),k)==transport(comp(g,f),label(a,k),k)
 count+=1
assert label(lin(1,2),3) is not None and label(lin(1,2),4) is None
print('Linear postcomposition checks',count)
# Consider the first-coordinate argument with and without the nonempty-target proviso.
ok=bad=zero=0
for a,b,c in product(range(5),repeat=3):
 for u in fun(b,c):
  h=[u[j] for i in range(a) for j in range(b)]
  if sorted(h)!=list(range(c)):continue
  if b and a:assert a==1;ok+=1
  elif b==0 and a>=2:bad+=1
  elif not a:zero+=1
assert bad>0
print('Projection part of 9.9',ok,'nonempty cases,',bad,'failures if the second factor is empty,',zero,'empty first factors')
