"""Exhaustive controls for D.22(4). Run with Python 3, no additional packages."""
from itertools import product,combinations
from pathlib import Path
import collections
V=list('abcpqt')
edges=[('a','p'),('c','p'),('c','q'),('b','q'),('p','t'),('q','t')]
le={(a,a) for a in V}|set(edges)
while True:
 new=le|{(a,d) for a,b in le for c,d in le if b==c}
 if new==le:break
 le=new
ids={(v,v) for v in V}
w=ids|{('c','p'),('c','q')}
col=dict(zip(V,'abmmmt'))
assert w=={(a,b) for a,b in le if col[a]==col[b]}
assert not any(all((a,b) in le for b in V) for a in V)
def join(a,b):
 ups=[c for c in V if (a,c) in le and (b,c) in le]
 j,=[v for v in ups if all((v,x) in le for x in ups)]
 return j
J={(x,y):join(x,y) for x,y in product(V,repeat=2)}
intr={(a,b) for a,b in le if all((J[b,x],J[b,y]) in w for x,y in w if (a,x) in le)}
assert intr==le-{('c','p'),('c','q')}
assert all(any((x,t) in intr and (t,y) in w for t in V) for x,y in le)
print('arrows',len(le),'weak',len(w),'joins',len(J),'intrinsic',len(intr),'failures',sorted(le-intr))
types={(col[x],col[y],col[z]) for x,y,z in product(V,repeat=3) if (x,z) in le and (y,z) in le}
colors=set(col.values())
cle={(col[x],col[y]) for x,y in le}
coherent={(x,y,z) for x,y,z in product(colors,repeat=3) if (x,z) in cle and (y,z) in cle}
assert coherent-types=={('a','b','m'),('b','a','m')}
print('strict colors',len(types),'coherent',len(coherent),'missing',sorted(coherent-types))
# Adjoin an initial vertex. Its cobase changes must also pass the test.
L=le|{('0',t) for t in V+['0']}
W=w|{('0','0')}
def adjjoin(x,y):
 if x=='0':return y
 if y=='0':return x
 return J[x,y]
I={(a,b) for a,b in L if all((adjjoin(b,x),adjjoin(b,y)) in W for x,y in W if (a,x) in L)}
failure={(x,y) for x,y in L if not any((x,t) in I and (t,y) in W for t in V+['0'])}
assert ('0','a') in failure and ('0','b') in failure
print('control adjoining initial object, no factorization',sorted(failure))
# Independent shape check on all naturally ordered posets through six points.
for n in range(1,7):
 P=range(n);pairs=list(combinations(P,2));freq=collections.Counter()
 for bits in range(1<<len(pairs)):
  R={(i,i) for i in P}|{uv for j,uv in enumerate(pairs) if (bits>>j)&1}
  if any((x,v) not in R for x,y in R for u,v in R if y==u):continue
  m={x for x in P if all(y==x or (y,x) not in R for y in P)}
  components=[{a} for a in P]
  for a,b in R:
   if components[a]!=components[b]:
    merged=components[a]|components[b]
    for c in merged:components[c]=merged
  good=all(len(A&m)==1 for A in components)
  r=next(((a,b,c) for a,b in combinations(sorted(m),2) for c in P if (a,c) in R and (b,c) in R),None)
  assert good==(r is None)
  if r:
   a,b,c=r
   retraction={i:a if i==a else b if i==b else c for i in P}
   Q={(a,a),(b,b),(c,c),(a,c),(b,c)}
   assert all((retraction[x],retraction[y]) in Q for x,y in R)
   assert all(retraction[i]==i for i in r)
  freq['least' if good else 'retract']+=1
 print(n,dict(freq))
print('PASS')
