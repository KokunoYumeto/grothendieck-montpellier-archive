"""Independent exact projective/exterior coefficient matrices and their controls."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib
from ch03_graph_and_pair_controls import partitions, edges, exact_rank

R=Path(__file__).resolve().parents[1]

def pmul(x,y,n):
 out=defaultdict(int)
 for a,ca in x.items():
  for b,cb in y.items():
   c=tuple(i+j for i,j in zip(a,b))
   if max(c,default=0)<=n:out[c]+=ca*cb
 return {a:c for a,c in out.items() if c}

def pcolumn(p,k,n):
 out={(0,)*k:1}
 for i,j in edges(p):
  d={}
  if i==0:
   a=[0]*k;a[j-1]=n;d[tuple(a)]=1
  else:
   for s in range(n+1):
    a=[0]*k;a[i-1]=s;a[j-1]=n-s;d[tuple(a)]=1
  out=pmul(out,d,n)
 return out

def pformula(p,k,n,shift=0):
 ans={}
 for a in product(range(n+1),repeat=k):
  good=True
  for b in p:
   if 0 in b:good=good and all(a[i-1]==n for i in b if i)
   else:good=good and sum(a[i-1] for i in b)==n*(len(b)-1)+shift
  if good:ans[a]=1
 return ans

def sign(a,b):
 return -1 if sum((b&((1<<i)-1)).bit_count() for i in range(a.bit_length()) if (a>>i)&1)%2 else 1

def wmul(x,y,signed=True):
 out=defaultdict(int)
 for a,ca in x.items():
  for b,cb in y.items():
   if not a&b:out[a|b]+=ca*cb*(sign(a,b) if signed else 1)
 return {a:c for a,c in out.items() if c}

def exterior_diagonal(g,i,j,method='difference',signed=True):
 q=2*g;full=(1<<q)-1
 if method=='gram':
  return {(a<<(q*(i-1)))|((full^a)<<(q*(j-1))):sign(full^a,a) for a in range(full+1)}
 z={0:1}
 for a in range(q):
  z=wmul(z,{1<<(q*(i-1)+a):1,1<<(q*(j-1)+a):-1},signed)
 return z

def acolumn(p,k,g,method='difference'):
 q=2*g;full=(1<<q)-1;out={0:1}
 for i,j in edges(p):
  z={full<<(q*(j-1)):1} if i==0 else exterior_diagonal(g,i,j,method)
  out=wmul(out,z)
 return out

def ranks(columns,k):
 return [exact_rank([v for p,v in columns if k-len(p)+1==d]) for d in range(k+1)]

def main():
 checks=[];tables=[];pc=ac=0
 for n in (1,2,3):
  for k in range(1,6):
   cols=[]
   for p in partitions(k+1):
    a=pcolumn(p,k,n);b=pformula(p,k,n)
    assert a==b,(n,k,p,a,b)
    pc+=1;cols.append((p,a))
   tables.append({'model':'projective','dimension':n,'power':k,'ranks':ranks(cols,k)})
 for g in (1,2,3):
  for k in range(1,5 if g<3 else 4):
   cols=[]
   for p in partitions(k+1):
    a=acolumn(p,k,g);b=acolumn(p,k,g,'gram')
    assert a==b,(g,k,p)
    ac+=1;cols.append((p,a))
   tables.append({'model':'abelian','dimension':g,'power':k,'ranks':ranks(cols,k)})
 expected={(1,4):[1,4,6,4,1],(2,4):[1,10,19,10,1],(3,4):[1,10,25,14,1]}
 for t in tables:
  key=(t['dimension'],t['power'])
  if t['model']=='projective' and key in expected:assert t['ranks']==expected[key]
 elliptic=next(t for t in tables if t['model']=='abelian' and t['dimension']==1 and t['power']==4)
 assert elliptic['ranks']==[1,10,20,10,1]
 # Exact restricted pairing, deliberately weaker than full ambient pairing.
 k=4;n=3;cols=[(p,pcolumn(p,k,n)) for p in partitions(k+1)]
 left=[v for p,v in cols if k-len(p)+1==1]
 right=[v for p,v in cols if k-len(p)+1==3]
 mat=[]
 for v in right:
  vec={}
  for j,w in enumerate(left):
   val=sum(c*w.get(tuple(n-i for i in a),0) for a,c in v.items())
   if val:vec[j]=val
  mat.append(vec)
 restricted=exact_rank(mat);fullrank=exact_rank(right)
 assert fullrank==14 and restricted<fullrank
 neg={
  'shifted_projective_block_exponent_rejected':pformula(((0,),(1,2)),2,2,1)!=pcolumn(((0,),(1,2)),2,2),
  'exterior_multiplication_without_Koszul_sign_rejected':exterior_diagonal(1,1,2,signed=False)!=exterior_diagonal(1,1,2,'gram'),
  'restricted_pairing_is_not_a_zero_detector':restricted<fullrank,
 }
 assert all(neg.values())
 out={'at_utc':datetime.now(timezone.utc).isoformat(),'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'projective_column_comparisons':pc,'abelian_column_comparisons':ac,'rank_rows':len(tables),'tables':tables,'source_displayed_rows_compared':4,'all_source_displayed_rows_pass':True,'restricted_pairing_P3_power4':{'full_degree3_rank':fullrank,'pairing_against_degree1_rank':restricted},'negative_controls':neg,'result':'all exact comparisons and expected negative controls passed','scope':'Finite cohomological coefficient calculations from definitions; not an enumeration of general Chow relations.'}
 (R/'records/CH03_EXPLICIT_MATRIX_CONTROLS.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:v for k,v in out.items() if k!='tables'},indent=2))

if __name__=='__main__':main()
