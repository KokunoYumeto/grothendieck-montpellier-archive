"""Exact generated integer orders and a separate explicit corner certificate.

Written from the definitions after the frozen analytic derivation and before
opening inherited SL-09 proof/programs. No rational saturation is performed.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

R=Path(__file__).resolve().parents[1]
OUT=R/'records/CH04_CLASSICAL_ORDER_EXACT_2026-12-06.json'
assert not OUT.exists(), 'Preserve every executed result.'
started=datetime.now(timezone.utc).isoformat()

def definitions(n,unit=False):
 coords=[(i,b,a) for i in range(n+1) for b in range(n-i+1) for a in range(n-i+1)]
 lookup={t:j for j,t in enumerate(coords)};N=len(coords)
 zero=lambda:sp.zeros(N,1)
 I,L,D=zero(),zero(),zero();pi=[zero() for j in range(2*n+1)]
 for i in range(n+1):
  m=n-i
  for a in range(m+1):
   I[lookup[i,a,a]]=1;pi[i+2*a][lookup[i,a,a]]=1
   if a<m:L[lookup[i,a+1,a]]=1
   if a:D[lookup[i,a-1,a]]=1 if unit else a*(m-a+1)
 gens=[L,D]+pi
 def left_operator(g):
  T=sp.zeros(N,N)
  for out,(i,b,a) in enumerate(coords):
   for c in range(n-i+1):
    T[out,lookup[i,c,a]]=g[lookup[i,b,c]]
  return T
 return coords,lookup,I,gens,[left_operator(g) for g in gens]

def lattice_closure(I,gens,ops):
 B=hermite_normal_form(sp.Matrix.hstack(I,*gens));rounds=[]
 for step in range(100):
  C=hermite_normal_form(sp.Matrix.hstack(B,*[T*B for T in ops]))
  rounds.append({'round':step+1,'rank_before':B.cols,'rank_after':C.cols,
                 'index_after':int(abs(C.det())) if C.rows==C.cols else None})
  if C==B:return B,rounds
  B=C
 raise AssertionError('Closure did not stabilize within the declared bound')

def explicit_corner_basis(n,coords,lookup):
 N=len(coords);corners={}
 for pos,(i,b,a) in enumerate(coords):corners.setdefault((i+2*b,i+2*a),[]).append((pos,i,b,a))
 columns=[];descriptions=[]
 for (db,da),items in sorted(corners.items()):
  if len(items)==1:
   pos,i,b,a=items[0];m=n-i;weight=1
   if b<a:
    for r in range(b+1,a+1):weight*=r*(m-r+1)
   local=[(weight,)]
  elif len(items)==2:
   _,i,b,a=items[0];m=n-i
   if m==2:
    assert a==b==1
    local=[(1,1),(2,0)]
   elif m==3:
    assert a in (1,2) and b in (1,2)
    local=[(4,1),(12,0)] if (b,a)==(1,2) else [(1,1),(3,0)]
   else:raise AssertionError(items)
  else:raise AssertionError(items)
  for values in local:
   col=sp.zeros(N,1)
   for item,value in zip(items,values):col[item[0]]=value
   columns.append(col)
  descriptions.append({'target_degree':db,'source_degree':da,
       'coordinates':[[int(x) for x in item[1:]] for item in items],
       'basis':local})
 return sp.Matrix.hstack(*columns),descriptions

def integral(M):return all(x.q==1 for x in M)
results=[]
for n in range(4):
 coords,lookup,I,gens,ops=definitions(n)
 B,rounds=lattice_closure(I,gens,ops)
 assert B.rows==B.cols
 idx=int(abs(B.det()));expected=[1,1,32,483729408][n]
 assert idx==expected,(n,idx)
 C,corner_record=explicit_corner_basis(n,coords,lookup)
 assert hermite_normal_form(C)==B, 'Whole-lattice comparison, not just determinant'
 inverse=C.inv()
 assert integral(inverse*I)
 assert all(integral(inverse*g) for g in gens)
 assert all(integral(inverse*T*C) for T in ops), 'Explicit lattice must be generator-stable'
 # Run the same generated-ring algorithm on the normalized operator.
 _,_,Iu,gu,ou=definitions(n,unit=True)
 U,unit_rounds=lattice_closure(Iu,gu,ou)
 assert U==sp.eye(len(coords))
 control=None
 if n>=2:
  e=sp.zeros(len(coords),1);e[lookup[n-2,1,1]]=1
  control={'isolated_long_middle_diagonal_in_order':integral(B.inv()*e),
           'membership_coordinates':[str(x) for x in B.inv()*e if x]}
  assert not control['isolated_long_middle_diagonal_in_order']
 results.append({'n':n,'ambient_rank':len(coords),'index':idx,
  'factorization':{str(p):int(e) for p,e in sp.factorint(idx).items()},
  'closure_rounds':rounds,'complete_hnf':[[int(x) for x in row] for row in B.tolist()],
  'coordinate_order':coords,'explicit_corner_certificate':corner_record,
  'corner_hnf_equals_generated_hnf':True,'explicit_corner_identity_and_generators_contained':True,
  'explicit_corner_lattice_left_stable':True,'normalized_index':int(abs(U.det())),
  'normalized_rounds':unit_rounds,'adverse_control':control})
 print(json.dumps({'n':n,'rank':len(coords),'index':idx,'rounds':len(rounds),'normalized_index':1}),flush=True)
out={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
 'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B',
 'human_verification':False,'method':'integer lattice closure under left multiplication by the original generators, exact column HNF; no rational saturation',
 'independent_certificate':'explicit weighted-walk corner lattices; full HNF equality plus containment and generator stability',
 'known_cases':'n=0 and n=1 index one','negative_controls':'unit lowering has index one at n=2,3; isolated mixed-middle block idempotent fails weighted-order membership',
 'sympy_version':sp.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'initial_derivation_sha256':hashlib.sha256((R/'records/derivations/ch04_root_classical_order_indices_initial_2026-12-06.md').read_bytes()).hexdigest(),
 'results':results,'scope':'Exact small n=0..3 computations; no general-n index formula claimed.'}
OUT.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'output':str(OUT.relative_to(R)),'sha256':hashlib.sha256(OUT.read_bytes()).hexdigest()}))
