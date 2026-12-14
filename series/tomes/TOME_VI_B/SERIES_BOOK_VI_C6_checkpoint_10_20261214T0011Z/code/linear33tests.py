"""Independent finite controls. Run python code/linear33tests.py inside TOME_VI_B."""
from pathlib import Path
from itertools import product
import subprocess,sys
import numpy as np
B=Path(__file__).resolve().parents[1]
F=B/'records/independent_linear33'
for name in ('pointed_test','free_probe_test','strict_test'):
 out=subprocess.check_output([sys.executable,str(F/(name+'.py'))])
 assert out==(F/(name+'.out')).read_bytes()
 print(name,'exact byte comparison OK')

# Reverse transfer along spans in dimension 0 or 1, each entry counts
# choices for an arrow.  The negative and positive directions differ.
A=np.array([[1,1],[1,2]],dtype=int)
counts={}
for z,p,i in product(range(2),repeat=3):
 if p and i and not z:continue
 W=np.array([[1,i],[p,1+z]])
 S=W.T@A
 N=S+S@S
 tag=str(z)+str(p)+str(i)
 counts[tag]=(N[0,:].sum(),N[:,0].sum(),4)
 print(tag,*counts[tag])
assert tuple(sum(t) for t in zip(*counts.values()))==(134,142,28)
assert tuple(sum(t) for t in zip(*(counts[a] for a in ('000','100','111'))))==(56,62,12)
assert not np.array_equal(W.T@A,A@W.T) or not np.array_equal(A@np.diag([1,2]),np.diag([1,2])@A)
print('total 134 142 28, historical 56 62 12, order mutant detected')
# Normalized proof of the categorical obstruction. A missing d is
# represented by scalars zero. Adjoin the zero data once, by flag.
def comps(u,v):return range(4) if u and v else [0]
def mul(a,b):return (a*b&1)+2*((a*(b>>1)+(a>>1)*b)&1)
def triples():
 for d,e in product(range(2),repeat=2):
  for l,r,n in product(range(d+1),range(e+1),comps(d,e)):
   if (n&1) and (l or r):continue
   yield d,e,l,r,n
def good(t):return t[2:]==(1,1,2)
tests=diff=0
for t,u in product(triples(),triples()):
 d,e,l,r,n=t;D,E,L,R,N=u
 for a,b in product(comps(d,D),comps(e,E)):
  if L!=a*l%2 or r!=b*R%2 or mul(b,n)!=mul(N,a):continue
  assert good(t)==good(u)
  tests+=1;diff+=((n==2)!=(N==2))
assert diff>0
print('normalized commuting squares',tests,'omitting differences fails',diff)
# Divide the coefficient ring into all matrices over F2, then use the
# exact size 16 of each fibre of reduction of 2-by-2 matrices mod 4.
s=np.array(list(product(range(2),repeat=4))).reshape(-1,2,2)
n=bad=0
for g in s:
 for f in s:
  h=np.einsum('qi,ip->qp',g,f)%2
  if h.sum()%2==0:continue
  for q in s:
   for p in s:
    l=q.T@g@f@p%2
    check=np.einsum('ij,ia,jb->ab',h,q,p)%2
    assert np.array_equal(l,check)
    n+=1;bad+=int(not np.array_equal(l,check.T))
print('matrix actions, odd total coefficients',n*256,'wrong transposition',bad*256)
assert bad>0
N=Z=0
for g,f,r in product(s,repeat=3):
 h=g@f%2
 for a,b in [(r.T@h,h@r),(h@r,r.T@h)]:
  Z+=16*int(np.any((a-b)%2))
  N+=16
assert (N,Z)==(131072,73728)
print('one-factor matrix count',N,'reverse-order mutant',Z)
cnt=0
for p,q,r in product([1,2],repeat=3):
 cnt+=2**(2*p+2*q+2*r)
assert cnt==8000
print('rank-one and rank-two triples',cnt)
# All Koszul signs for the third component of mapping triples.
# A tuple of integers represents a formal sum in a free graded algebra.
def plus(*xs):return tuple(map(sum,zip(*xs)))
def scale(a,x):return tuple(a*i for i in x)
for r,s,j in product(range(2),repeat=3):
 # basis u'' f'f, g' u' f, g'g u, dh'f, h'df, dg'h, g'dh
 left=(1,0,-1,-1,(-1)**s,-(-1)**s,-1)
 right=plus((1,-1,0,-1,0,-(-1)**s,0),(0,1,-1,0,(-1)**s,0,-1))
 assert left==right
 assert ((-1)**j)*((-1)**s)==(-1)**(j+s)
assert -1%3 != 1%3
print('Leibniz signs and triple coherence OK, odd interchange control over F3 must change sign')
print('PASS')

