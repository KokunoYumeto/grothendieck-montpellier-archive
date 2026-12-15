"""Finite tests for XVI §4. Run in the directory of this file."""
from itertools import product,combinations
from fractions import Fraction
import hashlib, pathlib, csv, re
from math import gcd
f=pathlib.Path('fib.tex').read_text()
assert f.count('{')==f.count('}')
assert hashlib.sha256(pathlib.Path('FIRST.md').read_bytes()).hexdigest()==pathlib.Path('FIRST.sha256').read_text().split()[0]
print('Sealed first attempt checked. TeX braces balanced.')
# The pentagon. A strict arrow landing at a is the base point 0.
N=tuple(map(frozenset,['','a','ab','c','abc']))
o,a,b,c,t=N
def F(x):return range(2 if x==a else 1)
def image(x,y,v):return v if x==y else 0
for x,y,z in product(N,repeat=3):
 assert x&y in N
 if x<=y<=z:assert all(image(x,z,v)==image(y,z,image(x,y,v)) for v in F(x))
def W(x,y):return x<=y and len(F(x))==len(F(y)) and len({image(x,y,v) for v in F(x)})==len(F(y))
def universal(x,y):return all(W(x&z,y&z)for z in N)
def conditionB(L):return all(universal(x,y) for x,y in product(L,repeat=2) if W(x,y))
assert conditionB([b,c]) and not conditionB([o,b,c])
assert W(o,b) and universal(o,c) and not W(o&a,b&a)
print('Pentagon nonidentity marks',[(N.index(x),N.index(y))for x,y in product(N,repeat=2)if x!=y and W(x,y)])
# Posets as pairs of a list of vertices and a set of strict order comparisons.
def poset(names,*arrows):
 R=set(arrows)|{s+s for s in names}
 assert all(x+z in R for x,y,z in product(names,repeat=3) if x+y in R and y+z in R)
 return names,R
A=poset('olr','ol','or')
P=poset('uvwlr','uw','vw','ul','vr')
def joined(V,interval):
 return poset(V[0]+('0123' if interval else '02'),*V[1],*(['01','23'] if interval else []))
def over(x):return 'o' if x in 'uvw'else '0'if x in '02'else '1'if x in '13'else x
def maps(L,R):
 for tup in product(*[[y for y in R[0] if over(y)==over(x)] for x in L[0]]):
  d=dict(zip(L[0],tup))
  if all(d[x]+d[y] in R[1] for x,y in L[1]): yield d
for y in P[0]:
 for u in A[0]:
  if u+over(y) in A[1]:
   lifts=[x for x in P[0] if over(x)==u and x+y in P[1] and all(((z+x in P[1])==(z+y in P[1]and over(z)+u in A[1])) for z in P[0])]
   assert len(lifts)==1
for u in A[0]:
 R=[x for x in P[0]if over(x)==u]
 assert sum(all(z+y in P[1]for z in R)for y in R)==1
G0=joined(A,False);G1=joined(P,True);extra=joined(P,False)
D=[G0,G1,extra]
counts=[[len(list(maps(x,y))) for y in D] for x in D]
print('All hom counts over A + interval, ordered G0 G1 extra',counts)
assert counts==[[4,0,0],[0,4,0],[4,4,4]]
for R in D:
 weak=[m for m in maps(R,R) if m['0']!=m['2']]
 assert len(weak)==2 and all(len(set(m.values()))==len(R[0])for m in weak)
assert all(over(x)!='1' for x in extra[0])and sum(over(x)=='1' for x in G1[0])==2
print('Cartesian lifts, terminal fibres and both weak permutations verified.')
# Regular C2 action. Objects (i,x), x in the regular set.
# Arrows (i,j,g) on the base, label g. On the total x=g+y mod 2.
law=range(2)
B=[(i,j,g) for i,j,g in product(law,repeat=3) if i<=j and (i==0 or g==0)]
L=[((i,(y+g)%2),(j,y),g) for i,j,g in B for y in law]
assert len(B)==5 and len(L)==10
for a1,a2 in product(L,repeat=2):
 if a1[1]==a2[0]:assert(a1[0],a2[1],(a1[2]+a2[2])%2)in L
def components(vertices,edges):
 d={x:x for x in vertices}
 for x,y,_ in edges:
  if x in d and y in d:
   i,j=d[x],d[y];d={s:(i if t==j else t)for s,t in d.items()}
 return len(set(d.values()))
n=[components([(i,x)for x in law], L)for i in law]+[components(list(product(law,repeat=2)),L)]
assert n==[1,2,1]
print('Regular C2 action, arrow counts',len(B),len(L),'components over 0,1 and interval',n)
# Integral and rational edge restrictions. The fork gives the matrix [2,0,-1;0,2,-1].
M=[[2,0,-1],[0,2,-1]]
minor=[M[0][i]*M[1][j]-M[1][i]*M[0][j] for i,j in combinations(range(3),2)]
assert gcd(*minor)==2 and gcd(*sum(M,[]))==1
print('Fork relation matrix maximal minors',minor,'Smith factors 1,2')
test=0
for m in [1,2,3,-1,-2]:
 for i,j,k in product(law,repeat=3):
  if not i<=j<=k:continue
  for r,s,t in product(range(-4,5),repeat=3):
   assert (r+m**(j-i)*s)+m**(k-i)*t==r+m**(j-i)*(s+m**(k-j)*t)
   assert m**i*(r+m**(j-i)*s)==m**i*r+m**j*s
   assert Fraction(r,m)*m==r
   test+=1
print('Twisted associativity and additive weights',test)
# Edge cuts on finite alternating intervals, last endpoint fixed.
for n in range(1,31):
 J=range(n+1)
 def le(i,j):return i==j or (i%2==0 and abs(i-j)==1)
 for t0 in J:
  g=lambda i:max(i,t0)
  assert all(le(g(i),g(j))for i,j in product(J,repeat=2)if le(i,j))
  assert g(n)==n
  if t0<n:
   h=lambda i:max(i,t0+1)
   assert all(le(g(i),h(i))for i in J)or all(le(h(i),g(i))for i in J)
print('Endpoint-preserving cuts verified for interval lengths 1 to 30')

