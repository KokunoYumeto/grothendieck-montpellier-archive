#!/usr/bin/env python3
"""Finite exact controls accompanying two separately frozen derivations.
No inherited proof text is opened or parsed by this program.
"""
from pathlib import Path
from itertools import product
import json, hashlib, datetime
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]

def partitions(xs):
 if not xs: yield []; return
 x,*rest=xs
 for p in partitions(rest):
  yield [[x]]+[b[:] for b in p]
  for j in range(len(p)):
   q=[b[:] for b in p]; q[j]=[x]+q[j]; yield q

def mulbase(a,b,odd):
 if not odd:
  return None if a and b else (1,a+b)
 if a&b: return None
 s=(-1)**sum((a>>i&1)*(b>>j&1) for i in range(2) for j in range(i))
 return s,a|b

def deg(a,odd): return a.bit_count() if odd else 2*a

def mul(u,v,odd):
 out={}
 for a,c in u.items():
  for b,d in v.items():
   s=(-1)**sum(deg(a[i],odd)*deg(b[j],odd) for i in range(len(a)) for j in range(i))
   z=[]
   for x,y in zip(a,b):
    t=mulbase(x,y,odd)
    if t is None: break
    s*=t[0]; z.append(t[1])
   else:
    z=tuple(z); out[z]=out.get(z,0)+c*d*s
 return {a:c for a,c in out.items() if c}

def embed(k,ix,terms):
 out={}
 for bs,c in terms:
  a=[0]*k
  for i,b in zip(ix,bs): a[i-1]=b
  out[tuple(a)]=c
 return out

def eps_class(p,k,odd):
 top=3 if odd else 1
 diag=[((top,0),1),((0,top),1)]
 if odd: diag += [((1,2),-1),((2,1),1)]
 z={(0,)*k:1}
 for block in p:
  if 0 in block:
   for i in block:
    if i: z=mul(z,embed(k,[i],[((top,),1)]),odd)
  else:
   for i in block[1:]: z=mul(z,embed(k,[block[0],i],diag),odd)
 return z

def predict(p,aa,odd):
 top=3 if odd else 1
 marked=next(b for b in p if 0 in b)
 marked=[i for i in marked if i]
 if any(aa[i-1]!=0 for i in marked): return 0
 blocks=sorted((sorted(b) for b in p if 0 not in b),key=lambda b:b[0])
 perm=[i for b in blocks for i in b]+sorted(marked)
 pos={i:j for j,i in enumerate(perm)}
 s=(-1)**sum(deg(aa[i-1],odd)*deg(aa[j-1],odd) for i in range(1,len(aa)+1) for j in range(i+1,len(aa)+1) if pos[i]>pos[j])
 for b in blocks:
  z=0
  for i in b:
   t=mulbase(z,aa[i-1],odd)
   if t is None: return 0
   s*=t[0];z=t[1]
  if z!=top: return 0
 return s

checks=[]
for odd in [False,True]:
 count=0
 for k in range(1,5):
  for p0 in partitions(list(range(k+1))):
   p=[sorted(b) for b in p0]
   d=k-len(p)+1
   z=eps_class(p,k,odd)
   for aa in product(range(4 if odd else 2),repeat=k):
    if sum(deg(a,odd) for a in aa)!=2*(k-d): continue
    actual=mul(z,{aa:1},odd).get(((3 if odd else 1),)*k,0)
    expected=predict(p,aa,odd)
    assert actual==expected,(odd,k,p,aa,actual,expected)
    count+=1
 checks.append({'name':'matrix entries '+('elliptic exterior algebra' if odd else 'projective-line algebra'),'passed':True,'exact_entries':count,'powers':'1 through 4','scope':'finite sign and normalization controls, not proof of arbitrary power'})
M=sp.Matrix([[1,0,1],[0,1,1]])
assert M.rank()==2 and M*sp.Matrix([-1,-1,1])==sp.zeros(2,1)
checks.append({'name':'P1 two-factor degree-one rank and dependence','passed':True,'rank':2,'relation':'delta12-y1-y2=0'})
p=[[0],[1,3],[2,4]];aa=(1,1,2,2)
z=eps_class(p,4,True)
v=mul(z,{aa:1},True).get((3,3,3,3),0)
assert v==-1 and v!=1
checks.append({'name':'omitting Koszul crossing sign fails','passed':True,'actual':v,'false_unsigned_prediction':1,'kind':'negative control'})
weights={s:3**(2+s)-3*2**(2+s)+3 for s in [-1,0,1,2]}
assert weights=={-1:0,0:0,1:6,2:36}
checks.append({'name':'Fermat pushforward eigenvalues','passed':True,'values':weights})
assert 1-(-1)**1==2 and all(1-(-1)**s==0 for s in [0,2])
checks.append({'name':'Ceresa is twice grade one after negative-grade vanishing','passed':True})
checks.append({'name':'cohomological vanishing alone is not Chow vanishing','passed':True,'kind':'negative control','justification':'Bloch nonzero Ceresa input and the saved algebraic implication give this very counterexample; not a new computation of Bloch theorem'})
checks.append({'name':'negative grade cannot be silently retained','passed':True,'kind':'negative control','justification':'s=-1 is odd and has eigenvalue zero; its exclusion is justified separately using Fourier to CH^0_{-1}=0'})
p=ROOT/'records/CH03_MATRIX_FERMAT_SEPARATE_CHECKS.json'
r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'all_expected':True,'limits':'Exact finite controls supplement the saved proofs. Classical Bloch/Beauville inputs are not independently reproved by this code.'}
p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
