"""Higher dimensional extension of direct full-quaternionic probes.
Uses only this worker's prior computational definitions, not a project proof.
"""
from pathlib import Path
base=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
src=(base/'code/ch04_s2_postfreeze_full_quaternionic_search_2026-12-05.py').read_text()
exec(compile(src.split('\nresults=[]')[0],'<own previously written exterior code>','exec'))
rng=np.random.default_rng(202612053)
results=[]
for d,s,count,bound in [(7,3,20,False),(7,4,50,False),(8,5,20,False),(7,3,20,True),(7,4,30,True)]:
 E=Exterior(d);n=d-s;worst=1e100;winner=None
 for it in range(count):
  theta=E.h.copy();factors=[theta.copy()]
  for a in range(1,s):
   v=E.sample(theta,a,boundary=bound and a==s-1);factors.append(v.copy());theta=E.mul2(v,theta,2*a)
  lam=E.sample(theta,s)
  eig,he,Z,L,H=E.test(theta,lam,n)
  scale=max(abs(he));tol=1e-8*scale;nonzero=eig[abs(eig)>tol]
  val=float(nonzero[0]/scale) if len(nonzero)else 0
  if val<worst:worst=val;winner={'factors':[[[float(c.real),float(c.imag)]for c in f]for f in factors],'lambda':[[float(c.real),float(c.imag)]for c in lam],'ambient_inertia':[int(sum(he>tol)),int(sum(he<-tol)),int(sum(abs(he)<=tol))],'primitive_inertia':[int(sum(eig>tol)),int(sum(eig<-tol)),int(sum(abs(eig)<=tol))]}
  if val < -1e-7:print('COUNTEREXAMPLE_CANDIDATE',d,s,bound,it,val,flush=True);break
 item={'d':d,'s':s,'n':n,'last_prefix_on_numerical_boundary':bound,'samples':it+1,'minimum_normalized_nonzero':worst,'worst_data':winner}
 results.append(item);print(json.dumps({k:v for k,v in item.items()if k!='worst_data'}),flush=True)
 (base/'records/ch04_s2_postfreeze_higher_full_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
