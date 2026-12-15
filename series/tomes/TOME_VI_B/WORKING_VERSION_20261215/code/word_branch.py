"""Verify the exact integral kernels in the two Sweeney resolutions and the r-branch variant."""
import json,itertools
from pathlib import Path
from datetime import datetime,timezone
from sympy import Matrix,zeros,eye,ZZ
from sympy.matrices.normalforms import smith_normal_form
if not __debug__:raise RuntimeError
def invariants(T):
 D=smith_normal_form(T,domain=ZZ)
 return [int(abs(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
def exact(f,g):
 return (f.cols==g.rows and (f*g).is_zero_matrix and f.rank()+g.rank()==f.cols and all(i==1 for i in invariants(g)))
def together(*L):return Matrix.hstack(*L)
def direct(*L):return Matrix.diag(*L)
test=[]
for r in range(5):
 n=5+r
 # unit at 4, exceptional letters starting at 5, x_ij indexed by 2*i+j
 def row(i):return i//2 if i<4 else 0
 def col(i):return i%2 if i<4 else 0
 def m(i,j):return j if i==4 else i if j==4 else 2*row(i)+col(j)
 assert all(m(m(i,j),k)==m(i,m(j,k)) for i,j,k in itertools.product(range(n),repeat=3))
 E=eye(n)
 mult=lambda j:together(*(E[:,m(i,j)] for i in range(n)))
 P=E[:,[0,2]];proj=P.T
 D=proj*(mult(0)-mult(2))
 assert exact(Matrix([[1,1]]),D)
 if r==1:
  T=together(mult(1)*P,mult(5))
  S=together((mult(2)-mult(3))*P,mult(0)-mult(5))
  assert exact(D,T)
  assert exact(T,zeros(2,T.cols).col_join(S))
  assert exact(S,zeros(2,T.cols).col_join(T))
  assert not exact(D,together(mult(0)*P,mult(5)))
 V=together(mult(1)*P,P,*(mult(5+i) for i in range(r)))
 assert exact(D,V)
 W=zeros(V.cols,V.cols*r)
 for i in range(r):
  start=i*V.cols;last=start+V.cols
  W[2:4,start:last]=proj*mult(0)*V
  W[4+i*n:4+(i+1)*n,start:last]=-V
 assert exact(V,W)
 if r:
  assert exact(W,direct(*([W]*r)))
  assert not exact(V,W[::,:-V.cols])
  a=Matrix([[1]*(r+2)])
  simple=zeros(r+2,r*(r+2))
  for i in range(r):
   simple[1,i*(r+2):(i+1)*(r+2)]=a
   simple[2+i,i*(r+2):(i+1)*(r+2)]=-a
  assert invariants(simple)==[1]*r and (a*simple).is_zero_matrix
  assert a.cols-a.rank()-simple.rank()==1
  if r==2:
   assert simple[[1,2,3],[0,4,1,2,3,5,6,7]]==Matrix([[1]*8,[-1,0,-1,-1,-1,0,0,0],[0,-1,0,0,0,-1,-1,-1]])
 test.append(dict(r=r,order=n,triples=n**3,blocks=r,boundary_shape=W.shape,smith=invariants(W),tensor_smith=([1]*r)))
data=dict(at=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',checks=test,controls='Replacing column one with column zero fails in the periodic resolution; dropping a whole successor fails for each positive r.',scope='Integral kernel test by composition zero, complementary ranks and saturated image. Sweeney, Example 5.3, first displayed tensor matrix compared after ordering the eight columns. The test for r zero is only the base resolution.')
(Path(__file__).resolve().parents[1]/'records/residue/BRANCHING.json').write_text(json.dumps(data,indent=2)+'\n')
print(data)

