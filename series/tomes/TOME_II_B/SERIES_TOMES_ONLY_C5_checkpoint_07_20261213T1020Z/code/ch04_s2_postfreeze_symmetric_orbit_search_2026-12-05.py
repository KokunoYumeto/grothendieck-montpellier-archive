"""Targeted S2 search inspired by an exact scalar-apolar obstruction.
The final diagonal prefix is invariant under two coordinate groups. A primitive
invariant binary quadratic then satisfies the full exterior primitive equation.
Each orbit block consists of beta*U+V+delta*p_i (i in U), with delta chosen in
an exact one-coordinate cone interval for the preceding symmetric prefix.
Floating discovery only; a candidate must be recomputed over rationals.
"""
from itertools import combinations
from pathlib import Path
import math,json
import numpy as np
rng=np.random.default_rng(202612056)

def wedge(A,v):
 B={}
 for I,c in A.items():
  for i,t in enumerate(v):
   if i not in I:
    J=tuple(sorted((*I,i)));B[J]=B.get(J,0)+c*t
 return B

def evalp(A,v,d,derivative=None):
 z=0.
 for I,c in A.items():
  if derivative is not None and derivative in I:continue
  val=c
  for i in range(d):
   if i not in I and i!=derivative:val*=v[i]
  z+=val
 return z

def invariant_data(A,d,r):
 c=np.zeros(5)
 for I,a in A.items():
  ua=sum(i not in I for i in range(r))
  c[ua]+=a*24
 # Basis differential operators X^2,XY,Y^2; c[j] coefficient X^j Y^(4-j).
 H=np.array([[c[4-i-j]*math.factorial(4-i-j)*math.factorial(i+j)for j in range(3)]for i in range(3)])
 L=np.array([[1,0],[1,1],[0,1]],dtype=float)
 F=L.T@H;v=np.cross(F[0],F[1])
 if np.linalg.norm(v)<1e-14:return None
 v/=np.linalg.norm(v)
 return c,H,v,float(v@H@v/max(abs(np.linalg.eigvalsh(H))))

betas=[1/64,1/16,1/4,1/2,1,2,4,16,64]
ts=[1/2,9/10,99/100,999/1000,1]
results=[]
for r,blocks,count in [(3,1,500),(4,1,500),(3,2,2000),(4,2,2000),(3,3,1000)]:
 d=5+blocks*r;s=1+blocks*r;worst=1e100;winner=None
 for it in range(count):
  A={(i,):1. for i in range(d)};params=[];valid=True
  for b in range(blocks):
   beta=float(rng.choice(betas));t=float(rng.choice(ts));base=np.array([beta]*r+[1.]*(d-r))
   P=evalp(A,base,d);D=evalp(A,base,d,0)
   if P<=0 or D<=0:valid=False;break
   delta=-t*P/D;params.append({'beta':beta,'t':t,'delta':delta})
   for i in range(r):
    th=base.copy();th[i]+=delta;A=wedge(A,th)
    if sum(A.values())<1e-10*sum(abs(x)for x in A.values()):valid=False;break
    scale=sum(abs(x)for x in A.values());A={I:c/scale for I,c in A.items()}
   if not valid:break
  if not valid:continue
  data=invariant_data(A,d,r)
  if data is None:continue
  c,H,v,val=data
  if val<worst:worst=val;winner={'parameters':params,'binary_coefficients_by_X_power':c.tolist(),'primitive_coefficients':v.tolist(),'H':H.tolist()}
  if val < -1e-7:
   print('S2_SYMMETRIC_CANDIDATE',r,blocks,d,it,val,json.dumps(winner),flush=True);break
 item={'r':r,'blocks':blocks,'d':d,'s':s,'n':4,'samples':it+1,'minimum_normalized_primitive_square':worst,'worst_data':winner}
 results.append(item);print(json.dumps({a:b for a,b in item.items()if a!='worst_data'}),flush=True)
 Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_postfreeze_symmetric_orbit_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
 if worst< -1e-7:break
