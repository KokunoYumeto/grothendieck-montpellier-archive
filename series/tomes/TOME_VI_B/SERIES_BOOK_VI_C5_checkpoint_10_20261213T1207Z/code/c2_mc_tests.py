"""Independent checks for the comparison of functorial replacements. Stdlib only."""
import itertools as it, json, math
from pathlib import Path
from collections import Counter
def test_arrows(n):
 # In Arr(BC_n) an arrow between a,b consists of a pair of vertical sides l,r.
 # r+a=b+l. Evaluate both endpoint functors on each. h fixes objects.
 square=[(a,b,l,r) for a,b,l,r in it.product(range(n),repeat=4) if (r+a-b-l)%n==0]
 assert len(square)==n**3
 equalizers=[]
 for k in range(n): # group endomorphism acting by multiplication by k
  ok=all(k*(l-r)%n==0 for a,b,l,r in square)
  if ok:equalizers.append(k)
  if n>1 and math.gcd(k,n)==1:assert not ok
  if k==0:assert ok
 assert equalizers==[0]
 assert all((0,g,0,g) in square for g in range(n))
 return {'size':n,'squares':len(square),'post_equalizers':equalizers,'weak_post_equalizers':int(n==1)}
def insertion(n):
 letters=range(n);t=Counter();total=0
 for k in range(1,n):
  for keep in it.combinations(letters,k):
   missing=set(letters)-set(keep)
   # Each replacement acts on a finite set by adjoining one labelled element.
   # A map retains a pre-existing element by shifting its index.
   images=set()
   for seq in it.permutations(missing):
    src=list(keep);idx=list(range(len(src)+1))
    for a in seq:
     pos=sum(x<a for x in src)
     idx=[v+(v>=pos) for v in idx];src.insert(pos,a)
    images.add(tuple(idx));total+=1
   assert images=={keep+(n,)}
   t[k]+=1
 # second count via binary digits
 assert sum(t.values())==2**n-2
 if n==3:
  assert t=={1:3,2:3}
  # Two bracketings on a singleton deletion, two orders on two deletions.
  # Direct outer units and one-step inner units keep exactly the following indices.
  pair_images=[(0,1,3),(0,2,3),(1,2,3)]
  assert all(tuple(i for i in range(4) if i!=k)==pair_images[2-k] for k in range(3))
  assert (0,1,2)!=pair_images[0] # wrong attachment at rightmost missing unit
 return (n,dict(t),total)
def interchange(group,mul,e):
 assert all(mul(e,x)==x==mul(x,e) for x in group)
 fails=sum(mul(mul(a,b),mul(c,d))!=mul(mul(a,c),mul(b,d)) for a,b,c,d in it.product(group,repeat=4))
 return fails
def poset_tests(n):
 # Compute categories of elements of principal downsets over each finite order.
 ps=[(i,j) for i in range(n) for j in range(i+1,n)]
 count=0;cells=0;bad=0
 for bits in it.product([0,1],repeat=len(ps)):
  R={(i,i) for i in range(n)}|{p for p,b in zip(ps,bits) if b}
  if any((i,l) not in R for i,j in R for k,l in R if j==k):continue
  count+=1
  # A map of a chain m=2 into this order. P has objects (x,t) with p(x)<=t.
  for u,v in R:
   p=(u,v)
   for s in range(n):
    C=[(i,t) for i in (0,1) for t in range(n) if (p[i],t) in R and (t,s)in R]
    le=lambda x,y:x[0]<=y[0] and (x[1],y[1])in R
    for x in C:
     z=(x[0],p[x[0]])
     assert z in C and le(z,x)
     for y in C:
      if le(x,y):assert le(z,(y[0],p[y[0]]))
     cells+=1
     if not le(x,z):bad+=1 # reversed natural comparison must fail
 return dict(orders=count,checked_objects=cells,wrong_direction_failures=bad)
S=list(it.permutations(range(3)))
a=interchange(range(2),lambda x,y:(x+y)%2,0)
b=interchange(S,lambda x,y:tuple(x[i] for i in y),S[0])
assert a==0 and b>0
q=poset_tests(5);assert q['wrong_direction_failures']
data=dict(arr=[test_arrows(i)for i in range(1,13)],units=[insertion(i)for i in range(2,9)],interchange_failures=[a,b],comma=q)
def parity(n):
 tests=0;fail=0
 for a,b,c,d in it.product(range(n),repeat=4):
  if (a and not c) or (b and not d) or ((a+b-c-d)%2):continue
  tests+=1
  assert (a+3*b-c-3*d)%2==0
  fail+= (a+2*b-c-2*d)%2
 assert fail>0
 assert (0+3*0-1-3*1)%2==0 and (0+2*0-1-2*1)%2!=0
 return [tests,fail]
def raw():
 # S has two objects, two arrows a,b from 0 to 1. A=[1] selects a.
 # All image subsets occur via functors from discrete categories.
 subs=[set(t) for n in range(3) for t in it.combinations(range(2),n)]
 def upward(s,arrows):
  return s|{y for x,y in arrows if x in s}
 def induced(A,B):
  return [(x,y) for x in subs for y in subs if x<=y and upward(x,A)==upward(y,A) and upward(x,B)!=upward(y,B)]
 one=[(0,1)];parallel=one+one
 assert not induced(parallel,one)
 assert induced(one,[])==[({0},{0,1})]
 return dict(raw_failures=0,after_second_arrow=1)
data.update(parity=parity(13),raw=raw());print(json.dumps(data,indent=2))
