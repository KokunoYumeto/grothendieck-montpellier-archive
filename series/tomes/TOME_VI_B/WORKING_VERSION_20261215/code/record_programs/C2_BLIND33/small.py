"""Classify cost-equality forks. The extra node 4 copies level j in
the chain 0<1<2<3<5. The common top is 5."""
from itertools import combinations,product
from collections import Counter
def classify(j):
 V=list(range(6))
 ranks=[0,1,2,3,j,4]
 L={(x,x) for x in V}|{(x,y) for x,y in combinations(V,2) if y!=4 or x<j}
 lo={x:{a for a,b in L if b==x} for x in V}
 meet={(x,y):max(lo[x]&lo[y],key=ranks.__getitem__) for x,y in product(V,repeat=2)}
 A=sorted((x,y) for x,y in L if x!=y)
 good=Counter()
 possible=[]
 for bits in product((0,1),repeat=len(A)):
  W={(x,x) for x in V}|{p for p,b in zip(A,bits) if b}
  if any(((x,4) in W)!=((x,j) in W) for x in range(j)):continue
  if any(sum(e in W for e in [(x,y),(y,z),(x,z)])==2 for y,z in A for x in lo[y]):continue
  good['two-three']+=1
  fail=False
  for z in V:
   P=lo[z]
   I={i for i in P if all((meet[i,a],meet[i,b]) in W for a,b in W if b in P)}
   if any((meet[a,t],meet[b,t]) not in W for a,b in W if a in I and b in I for t in P):
    fail=True;break
   # For each convex component of weak edges an intrinsic object
   # is necessary by the two-point-valued functor argument.
   for x in P:
    C={x}
    while True:
     D=C|{u for e in W if e[1] in P and C.intersection(e) for u in e}
     if D==C:break
     C=D
    if C.isdisjoint(I) and all(y in C for a in C for b in C for y in lo[b] if (a,y) in L):
     fail=True;break
   if fail:break
  if fail:continue
  good['necessary']+=1
  bad={x for x in V if not any((x,i) in W for i in I)}
  if not bad:continue
  possible.append((sorted(set(A)&W),sorted(I),sorted(bad)))
 print(j,good,len(possible))
 for p in possible[:25]:print(p)
for j in (1,2,3): classify(j)
