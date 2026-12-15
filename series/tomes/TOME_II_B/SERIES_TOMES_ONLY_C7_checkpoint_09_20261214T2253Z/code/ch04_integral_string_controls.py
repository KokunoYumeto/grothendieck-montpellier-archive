"""Definition-based controls for S3, before reading its inherited proof."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
import numpy as np
r=Path(__file__).resolve().parents[1]

def matrices(n,normalized=False):
 basis=[(m,a) for m in range(n+1) for a in range(m+1)]
 index={x:i for i,x in enumerate(basis)};z=len(basis)
 L=np.zeros((z,z),dtype=np.int64);D=L.copy()
 for m,a in basis:
  if a<m:L[index[m,a+1],index[m,a]]=1
  if a>0:D[index[m,a-1],index[m,a]]=a*(m-a+1) if normalized else 1
 return basis,index,L,D

def word_span_dimension(n,p,normalized=False):
 # Independent algorithm: close the identity under left multiplication by
 # the two generators, reducing actual block entries over the prime field.
 coords=[(m,i,j) for m in range(n+1) for i in range(m+1) for j in range(m+1)]
 idx={x:i for i,x in enumerate(coords)};q=len(coords)
 ident=[int(i==j) for m,i,j in coords];basis={};todo=[ident]
 def reduce(v):
  v=v[:]
  for k,b in sorted(basis.items()):
   c=v[k]
   if c:v=[(a-c*d)%p for a,d in zip(v,b)]
  return v
 def left(v,up):
  out=[0]*q
  for t,(m,i,j) in enumerate(coords):
   if not v[t]:continue
   if up and i<m:out[idx[m,i+1,j]]=(out[idx[m,i+1,j]]+v[t])%p
   if not up and i>0:
    c=i*(m-i+1) if normalized else 1
    out[idx[m,i-1,j]]=(out[idx[m,i-1,j]]+c*v[t])%p
  return out
 while todo:
  v=reduce(todo.pop())
  if not any(v):continue
  pivot=next(i for i,c in enumerate(v) if c);inverse=pow(v[pivot],-1,p);v=[c*inverse%p for c in v];basis[pivot]=v
  todo.extend([left(v,True),left(v,False)])
 return len(basis)

cases=[];unit_tests=0
for n in range(8):
 basis,index,L,D=matrices(n);I=np.eye(len(basis),dtype=np.int64);P=I-L@D
 powersL=[I];powersD=[I]
 for _ in range(n+1):powersL.append(powersL[-1]@L);powersD.append(powersD[-1]@D)
 for m in range(n+1):
  Q=P@powersD[m]@powersL[m]@P;Qnext=P@powersD[m+1]@powersL[m+1]@P;R=Q-Qnext
  for a in range(m+1):
   for b in range(m+1):
    actual=powersL[b]@R@powersD[a];wanted=np.zeros_like(I);wanted[index[m,b],index[m,a]]=1
    assert np.array_equal(actual,wanted),(n,m,a,b)
    rows,cols=np.nonzero(actual)
    assert all((n-basis[i][0]+2*basis[i][1])-(n-basis[j][0]+2*basis[j][1])==2*(b-a) for i,j in zip(rows,cols))
    unit_tests+=1
 target=sum((m+1)**2 for m in range(n+1))
 dimensions={str(p):word_span_dimension(n,p) for p in [2,3]}
 assert all(v==target for v in dimensions.values())
 cases.append({'n':n,'string_module_rank':len(basis),'product_algebra_rank':target,'word_span_dimensions':dimensions})
n=2;basis,index,L,D=matrices(n);I=np.eye(len(basis),dtype=np.int64);P=I-L@D
wanted=np.zeros_like(I);wanted[index[0,0],index[0,0]]=1
assert not np.array_equal(P,wanted)
bad=word_span_dimension(2,2,normalized=True);assert bad==7 and bad<14
result={'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','target':'S3 in sanitized Chapter4 statement packet','inherited_target_proof_read':False,'cases':cases,'exact_matrix_units_checked':unit_tests,'methods':['Integral actual matrices evaluate the endpoint-projector formula and compare with coordinate matrix units.','Independent modular word-span closure starts only from the generator definitions and identity, without using the projector formula.'],'arithmetic':'Integer matrices use int64; unit shift powers/projector products have entries0 or±1, with all dimensions≤36, so no overflow occurs. Modular closure uses Python integers and exact prime-field reduction.','negative_controls':[{'name':'Use threshold Q_m instead of exact-length R_m','n':2,'m':0,'result':'Fails: Q0=P also projects onto bottom vectors of the longer strings.'},{'name':'Replace unit lowering by normalized sl2 lowering a(m-a+1)','n':2,'prime':2,'generated_rank':bad,'required_rank':14,'result':'Fails; ordinary sl2 normalization does not give the asserted integral full product.'}],'scope_limit':'Finite controls corroborate normalization and projector identities. The all-n proof is the separate explicit matrix-unit derivation, not an extrapolation from these cases.'}
out=r/'records/CH04_INTEGRAL_STRING_CONTROLS.json'
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
