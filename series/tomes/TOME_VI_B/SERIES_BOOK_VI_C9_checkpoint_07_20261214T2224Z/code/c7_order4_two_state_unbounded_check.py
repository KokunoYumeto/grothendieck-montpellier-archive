#!/usr/bin/env python3
"""Literal integral resolution and finite normalized-nerve controls."""
from datetime import datetime,timezone
from pathlib import Path
from itertools import product
from hashlib import sha256
import json
import numpy as np

OUT=Path(__file__).resolve().parents[1]/'work_notes/c7_order4_two_state_unbounded_check.json'
M=[[0,1,2,3],[1,1,1,1],[2,2,2,2],[3,1,1,1]]
F=[(0,1),(0,0),(0,0),(0,0)]

def rankmod(a,p=101):
 a=a.copy()%p; piv=[];k=0
 for j in range(a.shape[1]):
  hits=np.flatnonzero(a[k:,j])
  if not len(hits):continue
  u=k+int(hits[0]);a[[u,k]]=a[[k,u]]
  a[k]=a[k]*pow(int(a[k,j]),-1,p)%p
  for i in range(a.shape[0]):
   if i!=k and a[i,j]:a[i]=(a[i]-a[i,j]*a[k])%p
  piv.append(j);k+=1
  if k==a.shape[0]:break
 return k,piv

def bases(m,n):
 if n==0:return [('v',0),('v',1)]
 return [('m',x) for x in product(range(1,m),repeat=n)]+[('s',x,s) for x in product(range(1,m),repeat=n-1) for s in (0,1)]

def boundary(mul,act,n):
 src=bases(len(mul),n);dst=bases(len(mul),n-1);idx={x:i for i,x in enumerate(dst)}
 mat=np.zeros((len(dst),len(src)),dtype=np.int64)
 for c,t in enumerate(src):
  mixed=t[0]=='s';word=t[1]
  for i in range(n+1):
   sign=(-1)**i
   if n==1:face=('v',1 if mixed and i==0 else 0)
   elif not mixed:
    if i==0:w=word[1:]
    elif i==n:w=word[:-1]
    else:
     a=mul[word[i]][word[i-1]]
     if a==0:continue
     w=word[:i-1]+(a,)+word[i+1:]
    face=('m',w)
   else:
    state=t[2]
    if i==n:face=('m',word)
    elif i==0:face=('s',word[1:],state)
    elif i==n-1:face=('s',word[:-1],act[word[-1]][state])
    else:
     a=mul[word[i]][word[i-1]]
     if a==0:continue
     face=('s',word[:i-1]+(a,)+word[i+1:],state)
   mat[idx[face],c]+=sign
 return mat

def nerve_case(mul,act):
 ds={n:boundary(mul,act,n) for n in range(1,6)}
 for n in range(2,6):assert not np.any(ds[n-1]@ds[n])
 ranks={n:rankmod(a) for n,a in ds.items()}
 return dict(chain_dimensions={n:len(bases(len(mul),n)) for n in range(6)},
   integral_boundary_composites_zero=True,
   ranks_mod_101={n:r[0] for n,r in ranks.items()},pivot_columns_mod_101={n:r[1] for n,r in ranks.items()},
   homology_dimensions_mod_101={n:len(bases(len(mul),n))-ranks[n][0]-ranks[n+1][0] for n in range(1,5)},
   boundary_hashes={n:sha256(json.dumps(a.tolist(),separators=(',',':')).encode()).hexdigest() for n,a in ds.items()})

def main():
 start=datetime.now(timezone.utc).isoformat()
 for x,y,z in product(range(4),repeat=3):assert M[M[x][y]][z]==M[x][M[y][z]]
 for s,x,y in product(range(2),range(4),range(4)):assert F[y][F[x][s]]==F[M[x][y]][s]
 e=np.eye(4,dtype=np.int64);a,b,t=e[1],e[2],e[3];q=e[0]-a;v=b-a;w=t-a
 def left(m,u):
  out=np.zeros(4,dtype=np.int64)
  for x,c in enumerate(u):out[M[m][x]]+=c
  return out
 def lin(basis,coords):return sum((basis[i]*coords[i] for i in range(len(basis))),np.zeros(4,dtype=np.int64))
 P0=np.column_stack([a,b]);P=np.column_stack([q,w])
 actions0=[];actions=[]
 for m in range(4):
  u0=np.column_stack([left(m,a),left(m,b)])
  u=np.column_stack([left(m,q),left(m,w)])
  c0=u0[[1,2],:];c=u[[0,3],:]
  assert np.array_equal(P0@c0,u0) and np.array_equal(P@c,u)
  actions0.append(c0);actions.append(c)
 delta=np.array([[-1,0],[1,0]],dtype=np.int64);L=np.array([[0,0],[1,0]],dtype=np.int64)
 aug=np.array([[1,1]],dtype=np.int64)
 for m in range(4):
  assert np.array_equal(actions0[m]@delta,delta@actions[m])
  assert np.array_equal(actions[m]@L,L@actions[m])
  assert np.array_equal(aug@actions0[m],aug)
 assert not np.any(aug@delta) and not np.any(delta@L) and not np.any(L@L)
 # These unit entries give the literal integral kernels/images stated in the proof.
 assert delta.tolist()==[[-1,0],[1,0]] and L.tolist()==[[0,0],[1,0]]
 bad=delta@np.eye(2,dtype=np.int64)
 assert np.any(bad)
 actual=nerve_case(M,F);known=nerve_case([[0]],[(0,1)])
 assert actual['homology_dimensions_mod_101']=={1:0,2:1,3:1,4:1}
 assert known['homology_dimensions_mod_101']=={1:1,2:0,3:0,4:0}
 report=dict(started_at_utc=start,completed_at_utc=datetime.now(timezone.utc).isoformat(),success=True,
  scope='Literal example, its complete integral two-generator resolution maps, and normalized nerve boundaries through degree5. All-degree integral homology follows from the separately proved exact resolution; finite modular ranks are consistency controls.',
  multiplication=M,right_action=F,associativity_triples=64,action_equations=32,
  P0_basis=P0.tolist(),P_basis=P.tolist(),P0_left_actions=[x.tolist() for x in actions0],P_left_actions=[x.tolist() for x in actions],
  augmentation=aug.tolist(),first_differential=delta.tolist(),repeated_differential=L.tolist(),
  repeated_map_replaced_by_identity_rejected=True,nonzero_differential_composite=bad.tolist(),
  seven_arrow_example=actual,trivial_source_two_state_circle_control=known,
  program_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
 OUT.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:report[k] for k in ['success','started_at_utc','completed_at_utc','associativity_triples','action_equations','program_sha256']},indent=2))
 print('Actual H1..H4 over F101:',actual['homology_dimensions_mod_101'])
 print('Known circle H1..H4 over F101:',known['homology_dimensions_mod_101'])

if __name__=='__main__':main()
