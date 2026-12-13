"""Additional independent tests for the post-41 recovery, Doc03, lines 3885–89."""
import itertools,sys,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'records/independent_POG41'))
os.environ['POG41_SOURCE']=str(root.parents[1]/'input/pog')
from verify import Cat,words_category,ident
from collections import defaultdict
from itertools import product,combinations
from math import factorial
def perm(x):return tuple(int(z)-1 for z in x)
a=perm('21435');b=perm('32541')
def mul(u,v):return tuple(u[t] for t in v)
def power(u,n):
 v=tuple(range(5))
 for i in range(n):v=mul(u,v)
 return v
i=power(a,0);c=mul(power(b,2),a)
assert a!=i and power(a,2)==power(b,3)==power(c,5)==i and c!=i
h={i}
while True:
 z=h|{mul(x,g) for x in h for g in (a,b)}
 if h==z:break
 h=z
assert len(h)==60
A=words_category(['aaBBB','aaAbAbAbAbAb'])
assert len(A.v)==39 and len(A.a)==179
assert A.chains()['betti_numbers']==[1,0,0]
neg=words_category(['aaBBB']*2)
# Unit pivots are not a necessary test of primitivity. Compute negative control over F2 alone.
import verify
old=verify.control_boundaries
verify.control_boundaries=verify.rankbit
negative=neg.chains()["betti_numbers"]
verify.control_boundaries=old
assert negative==[1,1,1]
print('A5 order',len(h),'second presentation',len(A.v),len(A.a),A.chains()['betti_numbers'],'duplicated relation',negative)
# Collage of the cone on A with a general T along a unique crossing from each non-apex of A to each t.
def change(A,T):
 C=A.cones('tip')
 return Cat(C.v|T.v,C.a|T.a|{x+'#'+y:(x,y)for x in A.v for y in T.v},lambda g,f:C.c[g,f] if g in C.a else T.c[g,f])
pt=Cat({'p'},{});two=Cat({'p','q'},{});par=Cat(two.v,{'f':('p','q'),'g':('p','q')})
for name,T in [('empty',Cat(set(),{})),('point',pt),('two',two),('parallel',par),('extra',Cat(two.v|{'w'},par.a))]:
 X=change(A,T)
 z=X.chains()['betti_numbers'];assert z[0]==1 and not any(z[1:]);print(name,len(X.v),len(X.a),z)
for T,want in [(pt,[1,1]),(par,[1,1,1])]:
 z=change(Cat({'u','v'},{}),T).chains()['betti_numbers']
 while z[-1]==0:z.pop()
 assert z==want
 print('disconnected input',z)
def components(V,E):
 p={x:x for x in V}
 def find(x):
  while x!=p[x]:x=p[x]
  return x
 for a,b in E:
  if a in p and b in p:p[find(a)]=find(b)
 return len({find(x)for x in p})
V=set(range(23));E={(i,i+1) for i in range(22)}
assert components(V,E)==1 and all(components(V-{i},E)==2 for i in range(1,22))
assert all(components(V,E-{e})==2 for e in E)
print('fence',len(V),'interior deletions',21,'edge deletions',22)
for n in [3,4,5]:
 v=set(range(1,2**n-1));B=Cat({str(x) for x in v},{str((x,y)):(str(x),str(y))for x in v for y in v if x!=y and (x|y)==y})
 z=B.chains()['betti_numbers'];assert z==[1]+[0]*(n-3)+[1];print('sphere',n,z)
# Free paths. Suffix deletion strictly lowers length and sends the input through its first letter.
v={(w,x)for j in range(10)for w in product((0,1),repeat=j)for x in range(3)}
e=[((w,x),(w[1:],(x+1)%3 if w[0] else 0))for w,x in v if w]
assert len(v)==3069 and len(e)==3066 and components(v,e)==3
f=lambda x:((0,0),0) if x==((1,0),0)else x
u=set(map(f,v));d=[(f(x),f(y))for x,y in e]
assert len(d)-len(u)+components(u,d)==1
print('free paths',len(v),len(e),'cycle rank after relation',1)
maps=bij=0
for n,m in product(range(5),repeat=2):
 for t in product(range(m),repeat=n):
  maps+=1;bij+=all(t.count(y)==1 for y in range(m))
assert (maps,bij,maps-bij)==(499,34,465)
for k in range(2,6):
 v=set(range(2*k));e={(j,k+(j+s)%k)for s in [0,1] for j in range(k)}
 assert components(v,e)==1 and len(e)==2*k and all(sum(i in a for a in e)==2 for i in v)
print('finite maps',maps,bij,maps-bij,'parallel connected cyclic covers',list(range(2,6)))
