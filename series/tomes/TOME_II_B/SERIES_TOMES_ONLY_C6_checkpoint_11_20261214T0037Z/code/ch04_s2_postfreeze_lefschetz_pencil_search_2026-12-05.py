"""Targeted search for a higher Lefschetz singularity inside a scalar cone.
For a prefix A of residual degree m and k=m-1, compare roots of
 det Q_{A(R+t h)}^k with the largest root of P_A(R+t h).
A real matrix-pencil root above the scalar boundary is an S2 candidate.
"""
from pathlib import Path
base=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
src=(base/'code/ch04_s2_postfreeze_full_quaternionic_search_2026-12-05.py').read_text()
exec(compile(src.split('\nresults=[]')[0],'<own previously written exterior code>','exec'))
from scipy.linalg import eigvals
rng=np.random.default_rng(202612054)
results=[]
for d,s,count in [(5,1,100),(6,2,200),(7,3,200),(7,2,20)]:
 E=Exterior(d);m=d-s;k=m-1;worst=-1e100;winner=None;max_nonreal=0
 for it in range(count):
  A=E.h.copy();factors=[A.copy()]
  for a in range(1,s):
   v=E.sample(A,a);factors.append(v.copy());A=E.mul2(v,A,2*a)
  R=E.random_real2();R/=np.linalg.norm(R)/np.sqrt(d)
  pol=E.polyshift(A,s,R);rr=np.roots(pol);bd=max(rr.real)
  Hh=E.gram(E.mul2(E.h,A,2*s),k);Hr=E.gram(E.mul2(R,A,2*s),k)
  ev=eigvals(-Hr,Hh);isreal=abs(ev.imag)<1e-7*max(1,max(abs(ev)))
  nonreal=int(sum(~isreal));max_nonreal=max(max_nonreal,nonreal)
  largeroot=max(ev[isreal].real);margin=float(largeroot-bd)
  if margin>worst:
   worst=margin;winner={'factors':[[[float(c.real),float(c.imag)]for c in f]for f in factors],'R':[[float(c.real),float(c.imag)]for c in R],'scalar_boundary':float(bd),'largest_real_lefschetz_root':float(largeroot),'nonreal_generalized_eigenvalues':nonreal}
  if margin>1e-6:
   print('INTERIOR_LEFSCHETZ_SINGULARITY_CANDIDATE',d,s,it,margin,flush=True);break
 item={'d':d,'prefix_length':s,'residual_degree':m,'tested_exterior_degree':k,'samples':it+1,'maximum_excess_over_scalar_boundary':worst,'maximum_nonreal_pencil_roots':max_nonreal,'closest_data':winner}
 results.append(item);print(json.dumps({a:b for a,b in item.items()if a!='closest_data'}),flush=True)
 (base/'records/ch04_s2_postfreeze_lefschetz_pencil_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
