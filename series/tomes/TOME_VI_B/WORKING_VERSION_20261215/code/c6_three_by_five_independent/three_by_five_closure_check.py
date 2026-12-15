#!/usr/bin/env python3
"""Exact closure certificate for the 214 supplied 3x5 form-space orbits."""
import json,importlib.util
from fractions import Fraction as Q
from itertools import permutations
from collections import Counter
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('own35',ROOT/'three_by_five_independent_check.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
_relative_neutral=Path('code/c6_three_by_five/three_by_five_neutral_spaces.json')
_neutral_candidates=[ancestor/_relative_neutral for ancestor in ROOT.parents]
_neutral_candidates.append(ROOT.parent/'SERIES_BOOK_VI_C6/TOME_VI_B'/_relative_neutral)
NEUTRAL=next(path for path in _neutral_candidates if path.is_file())
OUT=ROOT/'three_by_five_closure_output.json'
data=json.loads(NEUTRAL.read_text())['candidate_form_spaces']
forms={x['name']:m.rref([[Q(c) for c in row] for row in x['row_major_forms']],8) for x in data}
PR=list(permutations(range(3)));PC=list(permutations(range(5)))
rindex={f:i for i,f in enumerate(m.ROWS)};cindex={f:i for i,f in enumerate(m.COLS)}
rmap=[]
for p in PR:
 inv=[p.index(i) for i in range(3)]
 rmap.append(np.array([rindex[tuple(p[f[inv[i]]] for i in range(3))] for f in m.ROWS],dtype=np.int32))
cmap=[]
for q in PC:
 inv=[q.index(i) for i in range(5)]
 cmap.append(np.array([cindex[tuple(q[f[inv[i]]] for i in range(5))] for f in m.COLS],dtype=np.int32))

relabel={};stabilizers={}
for count,(name,f) in enumerate(forms.items(),1):
 st=[]
 for i,p in enumerate(PR):
  for j,q in enumerate(PC):
   z=m.form_transform(f,p,q)
   if z in relabel:assert relabel[z]==name,('duplicate candidate orbits',name,relabel[z])
   relabel[z]=name
   if z==f:st.append((i,j))
 stabilizers[name]=st
 if count%10==0:print('relabelings',count,'/214','distinct_spaces',len(relabel),flush=True)
assert len(forms)==214 and len(forms[0])==8

def target(z):
 if not z:return -1
 assert z in relabel,('missing intersection',[[str(c) for c in row] for row in z])
 return relabel[z]

def modular_full_column_rank(arr,prime=101):
 """Only declares full rank when a nonzero minor is certified modulo prime."""
 active=np.arange(len(arr));a=np.mod(arr,prime).copy()
 for j in range(arr.shape[2]):
  nz=a[:,j:,j]!=0
  good=np.any(nz,axis=1)
  active=active[good];a=a[good];nz=nz[good]
  if not len(active):break
  piv=j+np.argmax(nz,axis=1)
  rr=np.arange(len(a))
  temp=a[:,j,:].copy();a[:,j,:]=a[rr,piv,:];a[rr,piv,:]=temp
  inv=np.array([pow(int(x),-1,prime) for x in a[:,j,j]],dtype=np.int64)
  a[:,j,:]=np.mod(a[:,j,:]*inv[:,None],prime)
  for r in range(j+1,a.shape[1]):
   a[:,r,:]=np.mod(a[:,r,:]-a[:,r,j,None]*a[:,j,:],prime)
 return active

records=[];actual_exact=0;plane_kernel_directions=0
for position,(name,f) in enumerate(forms.items(),1):
 fi=tuple(tuple(Q(c) for c in m.primitive(row)) for row in f)
 ints=np.array(fi,dtype=np.int64)
 assert int(np.max(np.abs(ints)))<10000
 dim=len(f);counts=Counter();details={}
 if dim==1:
  vals=m.OPS@ints.T
  stay=int(np.count_nonzero(np.all(vals==0,axis=(1,2))))
  counts[name]=stay;counts[-1]=84375-stay
  details={'method':'line: intersection is itself or zero','exact_nullspace_tests':0}
 elif dim==2:
  vals=m.OPS@ints.T
  nz=np.any(vals!=0,axis=2);nonzero=np.any(nz,axis=1)
  first=np.argmax(nz,axis=1);ii=np.arange(len(vals))
  a=vals[ii,first,0];b=vals[ii,first,1]
  rankone=nonzero & np.all(vals[:,:,0]*b[:,None]-vals[:,:,1]*a[:,None]==0,axis=1)
  counts[name]=int(np.count_nonzero(~nonzero))
  counts[-1]=int(np.count_nonzero(nonzero & ~rankone))
  ab=np.stack((a[rankone],b[rankone]),axis=1)
  if len(ab):
   gg=np.gcd(np.abs(ab[:,0]),np.abs(ab[:,1]))
   ab=ab//gg[:,None]
   signs=np.where(ab[:,0]!=0,np.sign(ab[:,0]),np.sign(ab[:,1]))
   ab=ab*signs[:,None]
   directions,multiplicity=np.unique(ab,axis=0,return_counts=True)
   for (u,v),weight in zip(directions,multiplicity):
    z=m.rref([[-int(v)*fi[0][j]+int(u)*fi[1][j] for j in range(8)]],8)
    counts[target(z)]+=int(weight)
   plane_kernel_directions+=len(directions)
  else:directions=[]
  details={'method':'exact two-column minors and primitive kernel directions',
           'proper_kernel_directions':len(directions),'exact_nullspace_tests':0}
 else:
  canon=np.arange(84375,dtype=np.int32)
  for i,j in stabilizers[name]:
   mapped=(rmap[i][:,None]*m.NC+cmap[j][None,:]).reshape(-1)
   canon=np.minimum(canon,mapped)
  reps,weights=np.unique(canon,return_counts=True)
  restrictions=m.OPS[reps]@ints.T
  zero=np.all(restrictions==0,axis=(1,2))
  counts[name]=int(sum(weights[zero]))
  remain=np.flatnonzero(~zero)
  full_local=modular_full_column_rank(restrictions[remain])
  full=remain[full_local]
  counts[-1]=int(sum(weights[full]))
  work=sorted(set(map(int,remain))-set(map(int,full)))
  cache={};tested=0
  for index in work:
   c=tuple(map(tuple,restrictions[index].tolist()))
   if c not in cache:
    ker=m.nullspace(c,dim)
    z=m.rref([[sum(x[i]*fi[i][j] for i in range(dim)) for j in range(8)] for x in ker],8)
    cache[c]=target(z);tested+=1
   counts[cache[c]]+=int(weights[index])
  actual_exact+=tested
  details={'method':'actor stabilizer orbits; full-rank minors modulo101; exact remaining kernels',
           'stabilizer_order':len(stabilizers[name]),'actor_orbits':len(reps),
           'exact_nullspace_tests':tested,'full_rank_orbits_certified_mod101':len(full)}
 assert sum(counts.values())==84375
 rec={'name':name,'dimension':dim,'transitions':dict(counts),**details}
 records.append(rec)
 print('closure',position,'/214','space',name,'dim',dim,'exact',details['exact_nullspace_tests'],flush=True)
 result={'candidate_count':214,'relabelled_space_count':len(relabel),
         'nominal_intersections_covered':position*84375,
         'exact_higher_dimensional_nullspaces':actual_exact,
         'plane_kernel_directions':plane_kernel_directions,
         'spaces':records}
 OUT.write_text(json.dumps(result,separators=(',',':'))+'\n')
assert result['nominal_intersections_covered']==18056250
print('Complete closure certificate saved',OUT,flush=True)

