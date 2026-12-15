"""Exact corner checks for Grothendieck's five-object Phi_2 grid.
No approximation or enumeration of unrelated categories.
"""
from itertools import product
from pathlib import Path
import json

def line_le(x,y):
 return x==y or (x%2==0 and abs(x-y)==1)
def le(x,y):return line_le(x[0],y[0]) and line_le(x[1],y[1])
X=set(product(range(5),repeat=2))
U={x for x in X if 0 in x or 4 in x}
V={(0,0),(1,0),(0,1)}
S=V|{(1,1)}
def test_dual_dwyer(A,B):
 cosieve=all(y in A for x in A for y in B if le(x,y))
 W={w for w in B if any(le(w,a) for a in A)}
 records=[];r={}
 for w in sorted(W):
  ups={a for a in A if le(w,a)}
  least=[a for a in ups if all(le(a,b) for b in ups)]
  assert len(least)==1
  r[w]=least[0]
  if w not in A:records.append({'source_object':w,'comma_objects':sorted(ups),'initial_object':least[0]})
 adjunction=all(le(r[w],a)==le(w,a) for w in W for a in A)
 monotonic=all(le(r[w],r[z]) for w in W for z in W if le(w,z))
 retraction=all(r[a]==a for a in A)
 assert cosieve and adjunction and monotonic and retraction
 return {'A_objects':len(A),'B_objects':len(B),'generated_sieve_objects':len(W),'cosieve':cosieve,'left_adjoint_unit_counit_verified':adjunction and monotonic and retraction,'outside_comma_categories':records}
closure={x for x in X if any(le(u,x) for u in U)}
slices=[]
for t in sorted(closure-U):
 objs={u for u in U if le(u,t)}
 edges={(a,b) for a in objs for b in objs if a!=b and le(a,b)}
 # Here each nontrivial nerve is a one-dimensional tree.
 assert not any(a!=b and b!=c and le(a,b) and le(b,c) for a in objs for b in objs for c in objs)
 reached={next(iter(objs))}
 while True:
  new=reached|{b for a,b in edges if a in reached}|{a for a,b in edges if b in reached}
  if new==reached:break
  reached=new
 tree=len(reached)==len(objs) and len(edges)==len(objs)-1
 assert tree
 slices.append({'point':t,'objects':sorted(objs),'nonidentity_arrows':len(edges),'nerve_is_tree':tree})
assert all(x in U for y in U for x in X if le(x,y))
assert X-closure=={(2,2)}
assert not any(le(u,(2,2)) for u in U)
result={'scope':'Phi_2 x Phi_2, Phi_2 = 0->1<-2->3<-4; source157-3 scans348–350. Source157-2 scan003 uses [-n,n], so arbitrary parity is not silently generalized.','grid_objects':len(X),'boundary_objects':len(U),'generated_cosieve_objects':len(closure),'boundary_is_sieve':True,'objects_outside_generated_cosieve':sorted(X-closure),'fork_into_boundary':test_dual_dwyer(V,U),'square_into_grid':test_dual_dwyer(S,X),'boundary_slices_in_generated_cosieve':slices,'result':'PASS'}
out=Path(__file__).with_name('grid_corner_checks.json');out.write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False))
