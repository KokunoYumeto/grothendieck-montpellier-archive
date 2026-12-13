"""Finite verification for the two-set example, by forming each coordinate quotient."""
import itertools as it
def arrows(n,m):
 return it.product(range(m),repeat=n)
def push(f,y):
 # First copy of the domain is the common part. Keep a set partition
 # and identify each original member with its given image.
 n=len(f);parts=[{a}for a in range(2*n+y)]
 for i,b in enumerate(f):
  x=next(u for u in parts if i in u);z=next(u for u in parts if 2*n+b in u)
  if x!=z:parts.remove(x);parts.remove(z);parts.append(x|z)
 incl=[next(i for i,a in enumerate(parts) if n+j in a)for j in range(n)]
 r=[*f,*f,*range(y)]
 p=[]
 for a in parts:
  values={r[i]for i in a};assert len(values)==1
  p.append(values.pop())
 assert tuple(p[i]for i in incl)==f and len(set(incl))==n
 return p
def weak(u,v,y,z):
 cod=set(it.product(range(y),range(z)))
 images=list(it.product(u,v))
 return len(set(images))==len(images) and set(images)==cod
ns=0;bad=0
for n,y,z in it.product(range(5),repeat=3):
 for f in arrows(n,y):
  first=push(f,y);second=push((),z)
  assert weak(list(range(n))*2,[],n,0)
  test=weak(first,second,y,z)
  assert test==(n==0 or z==0)
  bad+=not test;ns+=1
print('Pushouts over all functions from (n,0) into (y,z) through cardinality four',ns,'failed weak projections',bad)
for n in (1,2):
 p=push((0,)*n,1);q=push((),1)
 candidates=[(a,b)for a,b in it.product(range(6),repeat=2) if n<=a and weak([0]*a,[0]*b,1,1)]
 assert len(p)==n+1 and len(q)==1
 assert candidates==([(1,1)]if n==1 else [])
 print('Source size',n,'cylinder size',(len(p),len(q)),'possible middle sizes through five',candidates)
