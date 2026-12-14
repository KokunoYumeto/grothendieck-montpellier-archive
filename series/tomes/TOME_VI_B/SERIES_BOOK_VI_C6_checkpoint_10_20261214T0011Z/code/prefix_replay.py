"""Independent finite witness. GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root."""
from itertools import product
from collections import Counter
import json
def words(k):
 return [w for i in range(k+1) for w in product((1,-1),repeat=i)]
def edge(v,x,y):
 if x==y:return True
 return all(a==(1 if y>x else -1) for a in v[min(x,y):max(x,y)])
def marked(v,x,y):return x>=y and edge(v,x,y)
def prefix(h):
 return tuple(max(h[:i+1]) for i in range(len(h)))
def paths(u,v):
 h=[0]
 def extend():
  if len(h)==len(u)+1:
   if h[-1]==len(v):yield tuple(h)
   return
  for j in range(len(v)+1):
   if (edge(v,h[-1],j) if u[len(h)-1]==1 else marked(v,j,h[-1])):
    h.append(j)
    yield from extend()
    h.pop()
 yield from extend()
def le(v,h,g):return all(edge(v,x,y) for x,y in zip(h,g))
def allocation(h):
 return tuple(next(i for i,x in enumerate(h) if x>=j) for j in range(1,h[-1]+1))
C=Counter()
P={(u,v):list(paths(u,v)) for u,v in product(words(4),repeat=2)}
for (u,v),ps in P.items():
 C['words']+=1
 T={p for p in ps if p==prefix(p)}
 for p in ps:
  C['paths']+=1; C['nonmonotone']+=p!=prefix(p)
  assert prefix(p) in T
  assert all(marked(v,x,y) for x,y in zip(prefix(p),p))
  for q in ps:
   if not le(v,p,q):continue
   C['arrows']+=1
   C['marked']+=all(marked(v,x,y) for x,y in zip(p,q))
   assert le(v,prefix(p),prefix(q))
 if not ps: continue
 a={p:allocation(p) for p in T}
 m=tuple(map(min,zip(*a.values())))
 assert m in a.values()
 for p,q in product(T,repeat=2):
  assert le(v,p,q)==all(s*(i-j)>=0 for s,i,j in zip(v,a[p],a[q]))
  for k in range(len(v)+1):
   A=m[:k]+a[p][k:];Z=m[:k]+a[q][k:]
   assert A in a.values() and Z in a.values()
   if le(v,p,q):assert all(s*(i-j)>=0 for s,i,j in zip(v,A,Z))
   C['allocation']+=1
for r,u,v in product(words(3),words(3),words(4)):
 for j in P[r,u]:
  if prefix(j)!=j:continue
  for p in P[u,v]:
   C['source_target4']+=1
   C['source_target3']+=len(v)<=3
   assert prefix(tuple(p[i] for i in j))==tuple(prefix(p)[i] for i in j)
# Negative control: without requiring marked images a positive target edge can be retraced.
p=(0,1,0,1)
assert p not in P[(1,-1,1),(1,)]
assert not le((1,),prefix(p),p)
C['adverse']=1
print(json.dumps(dict(C),indent=2))

