#!/usr/bin/env python3
"""Root verification from frozen matrices, with a separate determinant routine.

Does not modify any worker freeze or its verification record. Reconstructs the
published polynomial-Jacobian evaluation formula for sizes 17 and 24, then
checks the selected square minor in reversed row and column order.
"""
from pathlib import Path
import datetime, hashlib, json
import numpy as np
from gct_four_row_jet_rank import inverse_det

B=Path(__file__).resolve().parents[1];R=B/'records';I=R/'independent'
out=R/'GCT_ROOT_CERTIFICATE_VERIFICATION_01.json'
if out.exists():raise SystemExit('Refusing to replace existing root receipt')
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=['GCT_FOUR_ROW_ISOLATED_JET3_CERTIFICATES.json',
       'GCT_FOUR_ROW_ISOLATED_JET3_BOUNDARY_CERTIFICATES.json',
       'GCT_FOUR_ROW_ISOLATED_JET3_EXTENSION_CERTIFICATES.json']
stored={}
for name in files:
 for w in json.loads((I/name).read_text())['witnesses']:
  assert w['n'] not in stored
  stored[w['n']]=w

def determinant_square(matrix,p):
 """Column elimination with diagonal pivots; independent of saved pivot path."""
 a=matrix.copy()%p;n=len(a);assert a.shape==(n,n)
 determinant=1
 for j in range(n):
  candidates=np.flatnonzero(a[j,j:])
  if not len(candidates):return 0
  k=j+int(candidates[0])
  if k!=j:
   a[:,[j,k]]=a[:,[k,j]];determinant=-determinant
  v=int(a[j,j]);determinant=determinant*v%p
  if j+1<n:
   factors=a[j,j+1:]*pow(v,-1,p)%p
   a[j:,j+1:]=(a[j:,j+1:]-a[j:,j,None]*factors[None,:])%p
 return determinant%p

p=1000003
assert all(p%d for d in range(2,1001))
assert determinant_square(np.array([[2,3],[5,7]],dtype=np.int64),p)==p-1
assert determinant_square(np.array([[1,2],[2,4]],dtype=np.int64),p)==0
results=[]
for n in (17,24):
 old=stored[n];assert old['p']==p
 a0,a1,a2,b=[np.array(a,dtype=np.int64) for a in old['matrices']]
 assert 4*n*n*(p-1)**2<2**63
 layers=[[] for _ in range(4)]
 for x in range(n+1):
  for y in range(n+1-x):
   inverse,det=inverse_det((a0+x*a1+y*a2)%p,p)
   t=inverse@b%p;t2=t@t%p;t3=t2@t%p
   tr1=int(np.trace(t))%p;tr2=int(np.trace(t2))%p;tr3=int(np.trace(t3))%p
   e2=(tr1*tr1-tr2)*pow(2,-1,p)%p
   e3=(tr1**3-3*tr1*tr2+2*tr3)*pow(6,-1,p)%p
   eye=np.eye(n,dtype=np.int64)
   adjterms=[eye,(tr1*eye-t)%p,(e2*eye-tr1*t+t2)%p,
             (e3*eye-e2*t+tr1*t2-t3)%p]
   cofs=[(det*((v@inverse)%p).T%p).reshape(-1) for v in adjterms]
   for k in range(4):
    if x+y<=n-k:
     layers[k].append(np.concatenate((cofs[k],x*cofs[k]%p,y*cofs[k]%p,
                    cofs[k-1] if k else np.zeros(n*n,dtype=np.int64))))
 jac=np.vstack([row for layer in layers for row in layer])
 digest=hashlib.sha256(jac.astype('<i8').tobytes()).hexdigest()
 assert digest==old['jacobian_sha256']
 columns=[v[1] for v in old['certificate']['pivots']]
 assert len(columns)==2*n*n+2==jac.shape[0] and len(set(columns))==len(columns)
 minor=jac[:,columns]
 actual=determinant_square(minor[::-1,::-1],p)
 expected=old['certificate']['selected_columns_minor_det_mod_p']
 assert actual==expected and actual!=0
 corrupted=minor.copy();corrupted[-1]=corrupted[0]
 assert determinant_square(corrupted,p)==0
 results.append(dict(size=n,rows=jac.shape[0],columns=jac.shape[1],
  jacobian_sha256=digest,selected_columns=columns,minor_mod_p=actual,
  reversed_order_column_elimination='PASS',duplicate_row_must_fail='PASS'))
 print(json.dumps({'size':n,'minor_mod_p':actual,'result':'PASS'}),flush=True)
receipt=dict(start_utc=start,end_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B; root',
 source_file_hashes={f:sha(I/f) for f in files},script_sha256=sha(Path(__file__)),
 reused_component='Audited inverse_det from worker code; Jacobian construction uses explicit coefficients through degree three; square determinant routine is separate.',
 mathematical_bridge='A nonzero selected modular minor of the integer polynomial Jacobian proves characteristic-zero dominance at each specified size. Highest-weight lemmas give all-coordinate-degree consequences only at those sizes.',
 results=results,no_inference_to_untested_sizes=True,not_a_lean_certificate=True,
 old_freezes_modified=False)
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'root_receipt':str(out),'sha256':sha(out)},indent=2))
