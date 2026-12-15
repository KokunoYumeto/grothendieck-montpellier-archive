"""Small independent controls following the negative-unit witness of TORSION.md."""
from itertools import permutations, combinations, product
from math import comb
from fractions import Fraction
from pathlib import Path
import hashlib, json
B=Path(__file__).resolve().parents[1]
def regular(v):
 return [[v[(i-j)%5] for j in range(5)] for i in range(5)]
def product_int(xs):
 p=1
 for a in xs:p*=a
 return p
def determinant(a):
 return sum((-1)**sum(i>j for i,j in combinations(t,2))*product_int(a[i][j] for i,j in enumerate(t)) for t in permutations(range(5)))
def mul(a,b):
 return [sum(i*j for i,j in zip(r,b)) for r in regular(a)]
v=[2,-1,-3,-1,2];w=[-1,-1,2,-3,2];u=[comb(4,i)-3 for i in range(5)]
assert all(x==-y for x,y in zip(u,v))
assert mul(v,w)==[1,0,0,0,0] and determinant(regular(v))==-1
assert determinant(regular(u))==1
wrong=[comb(4,i)-2 for i in range(5)]
assert abs(determinant(regular(wrong)))!=1
print('v, -v and wrong 2-control:',[determinant(regular(a)) for a in [v,u,wrong]],mul(v,w))
def verify(pairs):
 pairs=set(pairs)
 while True:
  new=pairs|{(a,d) for a,b in pairs for c,d in pairs if b==c}
  if new==pairs:break
  pairs=new
 V=set(sum((list(p) for p in pairs),[]));assert not any((a,a) in pairs for a in V)
 edges={(a,b) for a,b in pairs if not any((a,x) in pairs and (x,b) in pairs for x in V)}
 assert all(sum(x==b for a,b in edges)!=1 and sum(x==a for a,b in edges)!=1 for x in V)
 faces={frozenset([x]) for x in V}|{frozenset(t) for t in pairs}|{frozenset((a,b,d)) for a,b in pairs for c,d in pairs if b==c}
 assert not any((b,c) in pairs for a,b in pairs for c,d in pairs)
 hist=[len([t for t in faces if len(t)==i]) for i in (1,2,3)]
 log=[]
 while len(faces)>1:
  for t in sorted(faces,key=lambda f:(-len(f),tuple(sorted(f)))):
   if len(t)==3:continue
   adj=[s for s in faces if t<s]
   if len(adj)==1:
    s=adj[0];faces.difference_update((t,s));log.append([sorted(t),sorted(s)]);break
  else:raise ValueError('no available collapse')
 assert len(log)==hist[1]
 print(hist,len(log),'free pairs')
 return log
def octa():
 faces=[x for x in range(1,64) if all(x&m!=m for m in (3,12,48)) and x not in (5,17,20,21)]
 assert len(faces)==22
 return [(a,b) for a,b in permutations(faces,2) if a&b==a]
def cube(n):
 a=[]
 for fix in range(3):
  for val in [0,1]:
   if (fix,val)==(0,0):continue
   m=8+2*fix+val
   for v in range(8):
    if (v>>fix)&1==val:
     a.append((v,m) if v.bit_count()%2==0 else (m,v))
 for m in [m for v,m in a if v==0]:
  a.extend((j,m) for j in range(14,14+n))
 return a
out={nam:verify(p) for nam,p in [('oct',octa()),('cube13',cube(0)),('cube22',cube(9))]}
(B/'records/test38/controls.json').write_text(json.dumps(out,separators=(',',':'))+'\n')

