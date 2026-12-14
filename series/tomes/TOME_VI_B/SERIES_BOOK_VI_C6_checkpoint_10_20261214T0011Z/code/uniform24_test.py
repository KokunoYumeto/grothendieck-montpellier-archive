"""Rebuild the chain quotient from generators alone, using disjoint sets.
No path coordinate formula is used. The false terminal shift is a control."""
from itertools import product,permutations
from collections import defaultdict
import json
def quotient(k):
 # Fixed vertices omitted since every shift acts identically. -1 is private. Component L has L+1 vertices.
 n=4*k+1
 X=[(i,l,t) for i in range(n) for l in range(-1,k) if l for t in range(1 if l==-1 else l+1)]
 ids={x:x for x in X}
 def root(x):
  while x!=ids[x]:
   ids[x]=ids[ids[x]]
   x=ids[x]
  return x
 def union(x,y):
  ids[root(x)]=root(y)
 for l in range(1,k):
  for t in range(l):
   for i in range(n):
    j=(i+1)%n
    union((i,l,t+int(i<=2*k)),(j,l,t+int(i>=2*k and i<4*k)))
 R=defaultdict(list)
 for i,l,t in X:R[root((i,l,t))].append((i,l,t))
 sh=defaultdict(set);hits=bad=0
 for L in R.values():
  assert len({i for i,l,t in L})==len(L)
  for (i,l,t),(j,h,u) in permutations(L,2):
   assert l==h and l>0
   sh[i,j].add(u-t)
   hits+=1
   if i<=2*k<j:
    a=i;b=4*k-j
    bad+=u-t!=a-b
 assert all(len(s)==1 for s in sh.values()) and bad>0
 return [k,len(sh),hits,bad]
T=[quotient(k) for k in range(3,22)]
# For a prescribed word, forward and reversed incidence maps
# operate on maps from every A_m by restriction of the corresponding shifts.
walks=[]
for m in range(1,161):
 f={i:i for i in range(m)}; g={i:i+1 for i in range(m)}
 r={f[i]:g[i] for i in f}
 j=0
 while j in r:j=r[j]
 assert j==m
 walks.append(j)

# Rotation obstruction on small cycles: equality of marginals alone is weaker.
orbits={}
for n in range(2,8):
 O=set()
 for p in permutations(range(n)):
  orbit={p[j:]+p[:j] for j in range(n)}
  assert len(orbit)==n
  O.add(min(orbit))
 assert len(set([0]*n))==1
 orbits[n]=len(O)
print(json.dumps(dict(k_pairs_hits_wrongend=T,rotation_orbits=orbits,source_lengths=[min(walks),max(walks)]),indent=2))

