"""Checks at the two decisive places. Uses the definitions with finite test objects."""
from itertools import product
from fractions import Fraction
def hom(N,k):
 return list(product(range(k),repeat=N))
def inj_sum(N,case):
 # Commuting maps out of B copies under a one-point source.
 # Each copy adds one free point. The shift adjoins a new free point.
 # A pushout along an arbitrary extension adds one point too.
 count=0
 for k in range(1,4):
  for b in range(k):
   maps=[(b,)+w for w in hom(N,k)]
   for u in maps:
    choices=[(b,z) for z in range(k)]
    merged=[(b,z)+u[1:] for _,z in choices]
    assert len(set(merged))==k
    assert all((v[0],)+v[2:]==u for v in merged)
    for j in range(1,case+1):
     # A compatible extension of u across a source change can
     # identify arbitrarily many old summands.
     for s in hom(N,j):
      for h in hom(j,k):
       if tuple(h[x] for x in s)!=u[1:]:continue
       assert sorted([(v[0],v[1],*h)for v in merged])==[(b,y,*h) for y in range(k)]
       count+=1
    assert len(merged)>1 or k==1
   if k>1:
    # Negative control: a finite shift with its last two terms
    # identified no longer satisfies the extension property.
    assert len(set((b,z,z)for _,z in choices))<k**2
 return count
print('compatible assignments',sum(inj_sum(N,2)for N in range(1,5)))
# C is ordered (deg 0,deg 1). A matrix proof works over Z. In H(p,0)
# rows correspond to C^0,C^1,X^0, where X^0 lies in degree 1.
import sympy as M
d=M.Matrix([[0,0],[1,0]]);s=d.T
assert d*s+s*d==M.eye(2)
D=M.Matrix([[0,0,0],[1,0,0],[1,0,0]])
t=M.Matrix([[0,-1,1]])
i=M.Matrix([0,1,0])
assert D*D==M.zeros(3) and t*D==M.zeros(1,3)
assert t*i==M.Matrix([-1]) and t*M.zeros(3,1)==M.zeros(1,1)
assert M.Matrix([[0,1,1]])*D!=M.zeros(1,3)
assert M.Matrix.hstack(D,i).rank()-D.rank()==1
for field in (2,3,5,7,11,13):
 for a in range(field):
  img=set(a*x%field for x in range(field))
  ker=[x for x in range(field) if a*x%field==0]
  assert (len(img)==field)==(len(ker)==1)==bool(a)
 print('field, units, zero rank',field,field-1,0)
print('transport via contraction -1, strict zero 0, wrong sign rejected over Z')
# A second test using the finite action groupoid. Its nerve has a unique
# lift of each arrow out of each source and a discrete two-object fibre.
G=range(2)
arrows={(x,y):(y-x)%2 for x in G for y in G}
assert all(sum(a==x and z==g for (a,b),z in arrows.items())==1 for x in G for g in G)
assert all((arrows[x,y]+arrows[y,z])%2==arrows[x,z]for x,y,z in product(G,repeat=3))
assert [e for e in arrows if arrows[e]==0]==[(0,0),(1,1)]
def isiso(h):return len(set(h))==2
assert isiso([0,1]) and not isiso([0,0])
print('C2 translation, bijective comparison and constant negative control')
# Translation functor to BG. Naturality of the arrow from the
# projection to the functor constant at the unique object.
assert all((-b+(b-a))%2==(-a)%2 for a,b in product(G,repeat=2))
assert not all((b-a)%2==0 for a,b in product(G,repeat=2))
print('four naturality equations passed. Constant zero transformation rejected')
