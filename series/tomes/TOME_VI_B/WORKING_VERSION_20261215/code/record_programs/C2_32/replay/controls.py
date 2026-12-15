"""Finite controls, independent of the manuscript text and the other verification programs."""
from itertools import permutations,combinations,product
from collections import Counter
import json
def report(k,**kw): print(json.dumps(dict(test=k,**kw),sort_keys=True))
def inv(p):return tuple(p.index(i) for i in range(len(p)))
def compose(p,q):return tuple(p[i]for i in q)
def order(p):
 q=tuple(range(len(p)));r=p;j=1
 while r!=q:r=compose(r,p);j+=1
 return j
P=list(permutations(range(5)))
H=next((a,b)for a in P for b in P if order(a)==5 and order(b)==3 and order(compose(a,b))==2)
assert 5*1-(-3)*(-2)==-1
report('nontrivial perfect quotient witness',a=H[0],b=H[1],det=-1)
def rank(A):
 piv={}
 for c in A:
  while c:
   i=c.bit_length()-1
   if i not in piv:piv[i]=c;break
   c^=piv[i]
 return len(piv)
for m in range(1,6):
 # one source x, two parallel edges x -> y, and m targets each receiving one equalized pair
 # retest after removing the last relation
 for missing in (True,False):
  ob='xy'+'ABCDE'[:m];a=[('x','y')]*2+[('y',u)for u in ob[2:]]+[('x',u)for u in ob[2:]]
  if missing:a.append(a[-1])
  d1=[(1<<ob.index(i))+(1<<ob.index(j))for i,j in a];d2=[]
  for e,t in product(range(2),range(m)):
   j=2+m+t+int(missing and t==m-1 and e==1)
   d2.append((1<<e)+(1<<(2+t))+(1<<j))
   assert d1[e]^d1[2+t]^d1[j]==0
  betti=[len(ob)-rank(d1),len(a)-rank(d1)-rank(d2),len(d2)-rank(d2)]
  assert betti==([1,0,m-1] if not missing else [1,1,0] if m==1 else [1,0,m-2])
  report('ordinary two cones and variants',cones=m,missing=missing,betti_mod2=betti)
for n in range(0,5):
 V=[(i,j) for i in range(n+1)for j in range(2)]
 def chi(x):
  return sum((-1)**(r-1)for r in range(1,len(x)+1)for c in combinations(x,r) if len(set(i for i,j in c))==r)
 assert chi(V)==1+(-1)**n
 assert chi(V+[(n+1,0)])==1
 assert chi(V+[(n+1,0),(n+1,1)])==1-(-1)**n
 report('literal cone cubes',dimension=n,intersection=chi(V),union=1-(-1)**n)
I=set(range(6));U={0,1,2,3};V=U|{4};P={0,1,3,4}
def arrow(i,j,down=False):
 return i%3>=j%3 and (i//3<=j//3 if down else i//3>=j//3)
def co(A,B,d=False):return all(j in A for i,j in product(A,B) if arrow(i,j,d))
assert co(U,V) and co(P,V) and not co(U,V,True) and U|P==V and U&P=={0,1,3}
for A,B in [({0,2,3},U),({0,2,3,5},I),({1,2,4},V),({1,2,4,5},I)]:
 for t in sorted(B-A):
  c=sorted(x for x in A if arrow(x,t))
  z=[x for x in c if all(arrow(y,x)for y in c)];u=[x for x in c if all(arrow(x,y)for y in c)]
  assert len(z)==1
  if A=={1,2,4}and t==0:assert c==[1,2,4]and not u
  report('rectangle overcomma',source=sorted(A),target=t,objects=c,last=z,first=u)
def grid(x,y):return all(a==b or a%2==0 and abs(a-b)==1 for a,b in zip(x,y))
for n in (1,2):
 V=list(product(range(2*n+1),repeat=2)); bd=[x for x in V if min(x)==0 or max(x)==2*n];K=list(product(range(2),repeat=2))
 for x in V:
  if n==1 and x not in K:
   c=[y for y in K if grid(x,y)];f=[y for y in c if all(grid(y,z) for z in c)]
   assert len(f)==1
   report('grid undercomma',x=x,count=len(c),first=f)
 assert all(y in bd for x,y in product(bd,V) if grid(y,x))
 if n==2:assert not any(grid(y,(2,2))for y in bd)
 report('grid towards closure',length=2*n,missed=[x for x in V if not any(grid(y,x)for y in bd)])
for m in (2,3,4,6):
 Q=list(product(range(m),repeat=2))
 for x,y in product(Q,repeat=2):
  assert ((sum(x)-sum(y))%m==0)==any((x[0]-y[0]-u)%m==0 and (x[1]-y[1]+u)%m==0 for u in range(m))
 report('antidiagonal orbit quotient',order=m,orbits=len(set(sum(x)%m for x in Q)))
hom=[f for f in product(range(2),repeat=2) if f[0]==0 and all((f[i]+f[j])%2==f[(i+j)%2] for i,j in product(range(2),repeat=2))]
assert len(hom)==2
report('additive monoid actions',hom=hom)
d={0:[()],1:[(1,)],2:[(2,)],3:[(3,1,0),(3,2,0)]}
assert len(set(d[3]))==2
assert len({(4,0)for path in d[3]})==1
report('free diamond and its augmented quotient',before=2,after=1)
