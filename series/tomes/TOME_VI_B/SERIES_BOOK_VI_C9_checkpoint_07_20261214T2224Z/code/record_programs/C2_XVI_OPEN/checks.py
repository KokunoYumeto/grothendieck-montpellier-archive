"""Independent finite controls. Run from this directory with python checks.py."""
from itertools import combinations,product
from collections import Counter
from math import prod
from fractions import Fraction
def compare(a,b):return a<=b
cycle='abcd';poles='st'
S,T=map(frozenset,poles);V=list(map(frozenset,cycle))
edges=[V[i]|V[(i+1)%4]for i in range(4)];Y=V+edges
P=[S,T]+Y+[z|w for z in (S,T)for w in Y]
D=[(a,b)for a,b in product(Y,Y)if a<b]
F=[(a,b,c)for a,b,c in product(P,repeat=3)if a<b<c]
assert len(F)==48
# Test all extensions on the four-point target and the natural transformations to or from constant union.
R=[(a,b)for a in (0,2)for b in (1,3)]
n=0
for a,c in product(P,P):
 upper=[x for x in P if a<=x and c<=x]
 for b,d in product(upper,repeat=2):
  g=(a,b,c,d);h=(a,a|c,c,a|c)
  assert all(h[i]<=h[j]for i,j in R)and a|c in P
  assert all(k<=l and k<=a|c for k,l in zip(h,g))
  n+=1
assert n==1442
# Compute the pullback of the cochain of each maximal flag to the product by
# counting monotone bijections from a maximal chain of the product to that flag.
# Orient the square by the order on the two factors, then apply boundary signs.
Z=V[0]
def const(p):return dict.fromkeys(Y,p)
def above(p):return {y:y|p for y in Y}
paths=[const(S),above(S),above(frozenset()),above(T),const(T),const(T|Z),const(Z),const(S|Z),const(S)]
def integrate(f):
 out=Counter()
 for j in range(len(f)-1):
  pred=f[j];succ=f[j+1]
  up=all(pred[y]<=succ[y]for y in Y)
  if not up:pred,succ=succ,pred
  assert all(pred[y]<=succ[y]for y in Y)
  for a,b in D:
   sign=(1 if b==edges[V.index(a)]else -1)*(1 if up else -1)
   for c in F:
    if c[0]!=pred[a]or c[2]!=succ[b]:continue
    out[c]+=sign*((c[1]==pred[b])-(c[1]==succ[a]))
 return out
o=integrate(paths)
assert all(abs(o[c])==1 for c in F)
for a,b in product(P,P):
 if a<b:
  assert sum(v*((c[0]==a and c[1]==b)+(c[1]==a and c[2]==b)-(c[0]==a and c[2]==b))for c,v in o.items())==0
assert integrate(paths[::-1])==Counter({c:-o[c]for c in F})
assert all(x==0 for x in integrate(paths+paths[-2::-1]).values())
print('Square diagrams',n,'signed flags',Counter(o.values()),'reversed signs agree, null sweep cancels')
# Graded labels and a negative case: even denominator kills the unit.
primes=dict(zip(cycle+poles,[3,5,7,11,13,17]))
def primes_of(g):return {i for i,p in primes.items()if g%p==0}
for A in P:
 d=prod(primes[k]for k in A)
 for r in [0,1,3,5,17,99]:
  q=Fraction(1,d**r)
  assert q.denominator%2==1
  for x in primes:
   m=q/primes[x]**(1+r)
   assert (primes_of(m.denominator)<=A)==(x in A)
assert Fraction(1,2)*2==1
print('Odd support tests',len(P)*6*6,'prime 2 would give 1 twice another group element')
# Five-element lattice with a detecting functor. Verify meets and all transitions.
X,T,Y,Z,L=map(frozenset,['','a','ab','c','abc'])
ob=[X,T,Y,Z,L];size={X:1,T:2,Y:1,Z:1,L:3}
assert all(a&b in ob for a,b in product(ob,repeat=2))
def w(a,b):return a<=b and size[a]==size[b]
def univ(a,b):return all(w(a&t,b&t)for t in ob)
assert w(X,Y)and not univ(X,Y)and univ(X,Z)
def B(vals):
 return all(univ(a,b) for a,b in product(vals,repeat=2)if w(a,b))
assert B([Z,Y])and not B([Z,Y,X])
print('B transfer, marked pairs',[(ob.index(a),ob.index(b))for a,b in product(ob,repeat=2)if w(a,b)])
# The finite fork example. Enumerate all maps over A before adding the two copies.
A='olr';C='uwvlr'
def fibre(x):return x if x in 'lr'else 'o'
def le(a,b):return a==b or a+b in ['ol','or','uw','vw','ul','vr']
def over(U,V):
 return [f for f in (dict(zip(U,t))for t in product(V,repeat=len(U)))if all(fibre(f[x])==fibre(x)for x in U) and all(le(f[x],f[y]) for x,y in product(U,repeat=2)if le(x,y))]
assert [len(over(a,b))for a,b in product([A,C],repeat=2)]==[1,0,1,1]
for v in C:
 for a in A:
  if le(a,fibre(v)):
   assert any(fibre(w)==a and le(w,v)and all(le(z,w)==(le(fibre(z),a)and le(z,v))for z in C)for w in C)
print('Fork maps over base 1 0 1 1 and strict cartesian lifts verified')
# Integral cocycle degrees and sequence control. The extra test must disappear for connected targets.
for d in range(1,10):
 for i,j,k in product(range(2),repeat=3):
  if i<=j<=k:
   for r,s in product(range(-6,7),repeat=2):assert d**i*(r+d**(j-i)*s)==d**i*r+d**j*s
assert all(abs(2*u)!=1 for u in range(-500,501))
print('Cocycle compatibility 6084. The integer 1 is omitted at degree two, attained at degree one')
# A good fibre need not stay good: over two points alternate a proper interval of sizes 1 and 2,
# with every transition constant to zero on each fibre. At the limit both fibres are singletons.
series=[(1,2) if k%2==0 else (2,1)for k in range(24)]
assert all(max(g)>1 for g in series)
for j in range(2):
 assert len([i for i,g in enumerate(series) if g[j]==1])==12
 for i in range(23):assert len({0 for x in range(series[i][j])})==1
print('Moving base control, 24 alternating stages, 12 good for each point, no stage good for both')
