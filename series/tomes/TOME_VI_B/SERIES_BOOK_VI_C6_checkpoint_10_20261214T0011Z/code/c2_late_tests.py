from c2_diff_late import *
from itertools import product
from math import comb
M=collections.Counter()
# C_q geometric sums at all characters, via polynomial arithmetic over Z[x]/Phi_q.
def quotient(v,poly):
 v=list(v)
 for i in range(len(v)-1,len(poly)-2,-1):
  x=v[i]
  for j,y in enumerate(reversed(poly)):v[i-j]-=x*y
 return v[:len(poly)-1]
for p in (2,3,5,7,11):
 for n in range(1,10):
  # f_{n+1} u_n=f_n, evaluated on common exponent 1/p^{n+1}.
  a=p**(n+1)
  poly=lambda terms:{e:c for e,c in terms.items() if c}
  def times(A,B):
   t=collections.Counter()
   for j,v in A.items():
    for k,w in B.items():t[j+k]+=v*w
   return poly(t)
  def f(n):return {0:-1,n:1}
  def upper(i):return {j:1 for j in range(i)}
  def v(n,q):return times({a*j:(-1)**(n-j)*comb(n,j)for j in range(n+1)},f(q))
  assert times(f(a),v(n,p))==times(v(n+1,1),upper(p));M['ladder_squares']+=1
  assert times(f(a),v(n,p))!=times(v(n+1,1),upper(p-1));M['wrong_last_translate']+=1
  assert all(comb(p,t)%p==0 for t in range(1,p));M['frobenius']+=1
 for n in range(1,9):
  h=p**n
  if h>640:break
  # geometric sum over cyclic index h; reduce in primitive p^r-th root for character s.
  import math
  for s in range(h):
   r=h//math.gcd(h,s)
   if r==1:assert sum(1 for j in range(h))==h;M['augmentation']+=1;continue
   pol=[int(i%(r//p)==0) for i in range(r-r//p+1)]
   v0=[0]*r
   for j in range(h):v0[s//(h//r)*j%r]+=1
   assert not any(quotient(v0,pol));M['nontrivial_character']+=1
   v0[0]-=1;assert any(quotient(v0,pol));M['omit_identity_fails']+=1
# Exact affine commutators. In the semidirect product F_l by F_l^*, replacing a lift
# with multiplier 1 can change no commutator when the other multiplier is also 1.
for l in (3,5,7,11,13):
 def mul(a,b):return (a[0]*b[0]%l,(a[1]+a[0]*b[1])%l)
 def iv(a):
  z=pow(a[0],-1,l);return z,-z*a[1]%l
 def comm(a,b):return mul(mul(a,b),iv(mul(b,a)))
 for x,y,u,v in product(range(l),repeat=4):
  g,h=(1,x),(1,y);i,j=(1,u),(1,v)
  assert comm(mul(i,g),mul(j,h))==comm(g,h)
  M['commutator_lifts']+=1
  if u:
   assert comm(mul(i,g),(2,y))!=comm(g,(2,y));M['wrong_multiplier_fails']+=1
for m in range(1,16):
 steps=[m-1+sum(w) for w in product(range(2),repeat=m)]
 assert steps.count(m-1)==1 and min(steps[1:])==m
 M['tensor_terms']+=len(steps)
 assert min(steps)+4*m==5*m-1;M['bottom_degree']+=1
assert M['ladder_squares'] and M['nontrivial_character']==M['omit_identity_fails']
(late/'norm_tests.json').write_text(json.dumps(dict(tests=M,at=now,author=who),indent=2))
print(M)
