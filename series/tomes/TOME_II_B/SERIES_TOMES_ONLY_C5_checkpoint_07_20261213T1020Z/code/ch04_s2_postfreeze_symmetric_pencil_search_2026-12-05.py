"""Full Boolean middle-sector polynomial pencils for symmetric S2 prefixes.
This tests nontrivial symmetry sectors as well as the invariant binary line.
An entire second orbit is parameterized by z in [0,1], with z=1 its exact
one-coordinate scalar-cone boundary. Candidate roots are checked against the
actual full primitive Gram matrix. All results are numerical until certified.
"""
from pathlib import Path
from itertools import combinations,product
import json,math
import numpy as np
from scipy.linalg import eigvals,null_space
basepath=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
src=(basepath/'code/ch04_s2_postfreeze_symmetric_orbit_search_2026-12-05.py').read_text()
exec(compile(src.split('\nbetas=')[0],'<own diagonal definitions>','exec'))

def add(A,B):
 C=A.copy()
 for I,c in B.items():C[I]=C.get(I,0)+c
 return C

def mulpair(A,i):
 return {tuple(sorted((*I,i))):c for I,c in A.items()if i not in I}

results=[]
for r in [3,4]:
 d=5+2*r;bs=list(combinations(range(d),2));N=len(bs);alls=set(range(d))
 cache=[(i,j,tuple(sorted(alls-set(I)-set(J))))for i,I in enumerate(bs)for j,J in enumerate(bs)if not set(I)&set(J)]
 L=np.array([[int(j in I)for j in range(d)]for I in bs],dtype=float)
 def matrix(A):
  H=np.zeros((N,N))
  for i,j,K in cache:H[i,j]=A.get(K,0)
  return H
 def primitive_min(H):
  Z=null_space(L.T@H,rcond=1e-10)
  e=np.linalg.eigvalsh(Z.T@H@Z);scale=max(abs(np.linalg.eigvalsh(H)))
  nz=e[abs(e)>1e-9*scale]
  return float(min(nz)/scale)if len(nz)else 0
 minval=1e100;winner=None;rootcases=0;totalroots=0
 grid=list(product([1/16,1/4,1,4,16,64],[.5,.9,.99],[1/16,1/4,1,4,16,64]))
 for iteration,(ba,ta,bb)in enumerate(grid):
  A={(i,):1. for i in range(d)};va=np.array([ba]*r+[1.]*(d-r))
  da=-ta*evalp(A,va,d)/evalp(A,va,d,0)
  for i in range(r):
   th=va.copy();th[i]+=da;A=wedge(A,th)
   scale=max(abs(x)for x in A.values());A={I:c/scale for I,c in A.items()}
  vb=np.array([bb]*r+[1.]*(d-r));db=-evalp(A,vb,d)/evalp(A,vb,d,0)
  polys=[A]
  for i in range(r):
   new=[{}for _ in range(len(polys)+1)]
   for j,T in enumerate(polys):
    new[j]=add(new[j],wedge(T,vb))
    new[j+1]=add(new[j+1],mulpair(T,i))
   polys=new
  mats=[matrix(T)*(db**j)for j,T in enumerate(polys)]
  common=max(np.max(abs(H))for H in mats);mats=[H/common for H in mats]
  M=np.zeros((r*N,r*N));K=np.zeros_like(M)
  M[:(r-1)*N,N:]=np.eye((r-1)*N);K[:(r-1)*N,:(r-1)*N]=np.eye((r-1)*N)
  for j in range(r):M[(r-1)*N:,j*N:(j+1)*N]=-mats[j]
  K[(r-1)*N:,(r-1)*N:]=mats[r]
  ev=eigvals(M,K);rr=sorted(float(z.real)for z in ev if np.isfinite(z)and abs(z.imag)<1e-6 and 1e-6<z.real<1-1e-6)
  roots=[]
  for z in rr:
   if not roots or abs(z-roots[-1])>1e-5:roots.append(z)
  if roots:rootcases+=1;totalroots+=len(roots)
  points=[0,.5,.9,.999999]
  if roots:
   ed=[0,*roots,1];points.extend((x+y)/2 for x,y in zip(ed,ed[1:]))
  for z in points:
   H=sum(H*(z**j)for j,H in enumerate(mats));val=primitive_min(H)
   if val<minval:minval=val;winner={'beta_A':ba,'t_A':ta,'beta_B':bb,'z_B':z,'delta_A':da,'boundary_delta_B':db,'roots_in_admissible_interval':roots}
   if val< -1e-7:break
  if minval< -1e-7:
   print('FULL_BOOLEAN_S2_CANDIDATE',r,iteration,minval,json.dumps(winner),flush=True);break
 item={'r':r,'d':d,'prefix_length':d-4,'n':4,'full_boolean_pair_dimension':N,'parameter_cases':iteration+1,'cases_with_numerical_roots_in_0_1':rootcases,'distinct_numerical_roots_in_0_1':totalroots,'minimum_nonzero_normalized_primitive_eigenvalue':minval,'worst_data':winner}
 results.append(item);print(json.dumps(item),flush=True)
 (basepath/'records/ch04_s2_postfreeze_symmetric_pencil_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
 if minval< -1e-7:break
