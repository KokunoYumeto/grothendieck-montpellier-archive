"""Separate calculations in orbit cochains and integral degree-one presentations."""
from fractions import Fraction
from itertools import product
from math import gcd
from collections import Counter
import json
from pathlib import Path
D=Path('b/records/C2_R26_28')
# Square-free exterior monomials at the two possible ranks. The differential in
# the mapping cone uses 1-g rather than g-1. Cancel units but retain even integers.
def cellular(r,characteristic):
 dims=Counter()
 for z in product(range(2),repeat=r):
  n=sum(z)
  v=1-(-1)**n
  if v==0 or (characteristic and v%characteristic==0):
   dims[n]+=1;dims[n+1]+=1
 return [dims[i]for i in range(r+2)]
assert cellular(1,0)==[1,1,0] and cellular(2,0)==[1]*4
assert cellular(1,2)==[1,2,1] and cellular(2,2)==[1,3,3,1]
# Check cyclic pullbacks by the endpoint lattice of the action, not a norm matrix.
checks=0
for a in range(1,12):
 for m in range(1,65):
  residue=0;edge=0
  for k in range(m):
   residue+=1;edge+=a
  assert edge//gcd(residue,edge)==a
  assert (a*residue)%edge==0
  for k in range(1,a):assert k*residue%edge
  checks+=1
# Euler orbit counts from the individual simplices of the octahedron
faces={tuple((j,v)for j,v in enumerate(t)if v) for t in product((-1,0,1),repeat=3) if any(t)}
circ=[(0,0),(0,1),(1,0),(1,1)]
orb=set()
for f in faces:
 for c in circ:
  g=tuple((j,-v)for j,v in f)
  orb.add(min((f,c),(g,(c[0],c[1]^c[0]))))
h=Counter(len(f)+c[0]-1 for f,c in orb)
assert [h[i] for i in range(4)]==[6,18,20,8]
# On cohomology use traces, including fixed cells on the reflected circle.
traces=[(i+2*j,(-1)**(i+j))for i,j in product(range(2),repeat=2)]
assert sorted(k for k,s in traces if s==1)==[0,3]
# Non-poset control for twisted arrows. In a one-object category of a monoid,
# post- and pre-composition lifts factor any pair independently of cancellation.
tw=0
for size in range(2,7):
 elems=range(size)
 def m(x,y):return min(size-1,x+y)
 for u,s,t,r in product(elems,repeat=4):
  assert m(m(t,r),m(u,s))==m(t,m(m(r,u),s))
  assert m(m(t,u),m(r,s))==m(t,m(m(u,r),s))
  tw+=1
# Boolean substitution in the two cubes
import csv
rows=list(csv.DictReader(open('b/records/C2_LATE_FLAGS/LINK_CUBES.tsv'),delimiter='\t'))
for x in rows:
 i,j=map(int,(x['i1'],x['j1']))
 def clauses(a,b,c,d):
  return [int(not(a*b*c)or d),int(not(b*c*d)or a),int(not(a*d)or b*c)]
 assert list(map(int,list(x.values())[2:8]))==clauses(1,i,1,j)+clauses(i,1,j,1)
print(json.dumps(dict(unipotent=checks,orbits=len(orb),cells=dict(h),traces=traces,twisted=tw,cubes=len(rows),rational=[cellular(k,0)for k in [1,2]],mod2=[cellular(k,2)for k in [1,2]])))
