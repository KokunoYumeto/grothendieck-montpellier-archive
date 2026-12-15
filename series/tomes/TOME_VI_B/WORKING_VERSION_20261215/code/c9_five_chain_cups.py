#!/usr/bin/env python3
"""Independent exhaustive typed-table check for the original B761 computation.

Every cardinality profile surviving the proved top-face obstruction is
generated from scratch. Products are assigned without associativity propagation.
All typed associativity equations, normalized differentials, full H2 bases,
and explicit primitives for all ordered basis products are checked.
No input from the unavailable historical generator or its output is used.
"""
from collections import Counter
from itertools import combinations,combinations_with_replacement,product,permutations
from pathlib import Path
import hashlib,json

PAIRS=list(combinations(range(5),2))
TRIPLES=list(combinations(range(5),3))

def weak_compositions(total,n):
 if n==1:
  yield (total,);return
 for first in range(total+1):
  for rest in weak_compositions(total-first,n-1):yield (first,)+rest

def xor_all(xs):
 y=0
 for x in xs:y^=x
 return y

def span_basis(vectors):
 d={}
 for v in vectors:
  while v:
   p=v.bit_length()-1
   if p not in d:d[p]=v;break
   v^=d[p]
 return d

def reduce_with(v,d):
 while v:
  p=v.bit_length()-1
  if p not in d:return v
  v^=d[p]
 return 0

def kernel(rows,n):
 r=list(rows);piv=[];at=0
 for col in range(n):
  found=next((j for j in range(at,len(r)) if (r[j]>>col)&1),None)
  if found is None:continue
  r[at],r[found]=r[found],r[at]
  for j in range(len(r)):
   if j!=at and (r[j]>>col)&1:r[j]^=r[at]
  piv.append(col);at+=1
 free=[i for i in range(n) if i not in piv]
 return [(1<<f)|sum((((r[j]>>f)&1)<<p) for j,p in enumerate(piv)) for f in free]

def transposed(columns,nrows):
 return [sum(((v>>i)&1)<<j for j,v in enumerate(columns)) for i in range(nrows)]

def solve_from_columns(columns,target):
 basis={}
 for j,col in enumerate(columns):
  v=col;pre=1<<j
  while v:
   p=v.bit_length()-1
   if p not in basis:basis[p]=(v,pre);break
   a,b=basis[p];v^=a;pre^=b
 v=target;pre=0
 while v:
  p=v.bit_length()-1
  assert p in basis,('nonexact product',target)
  a,b=basis[p];v^=a;pre^=b
 assert xor_all(c for j,c in enumerate(columns) if (pre>>j)&1)==target
 return pre

def check(h,slots,values):
 table=dict(zip(slots,values))
 def comp(i,j,k,a,b):
  if i==j:return b
  if j==k:return a
  return table[i,j,k,a,b]
 assoc=0
 for i,j,k,l in combinations_with_replacement(range(5),4):
  for a,b,c in product(range(h[i,j]),range(h[j,k]),range(h[k,l])):
   assoc+=1
   if comp(i,k,l,comp(i,j,k,a,b),c)!=comp(i,j,l,a,comp(j,k,l,b,c)):
    return None
 chains={0:[((i,),()) for i in range(5)]}
 for n in range(1,5):
  chains[n]=[(ob,ar) for ob in combinations(range(5),n+1)
    for ar in product(*(range(h[ob[j],ob[j+1]]) for j in range(n)))]
 ids={n:{x:i for i,x in enumerate(xs)} for n,xs in chains.items()}
 d={}
 for n in range(1,5):
  cols=[]
  for ob,ar in chains[n]:
   faces=[(ob[1:],ar[1:]),(ob[:-1],ar[:-1])]
   for j in range(1,n):
    new=comp(ob[j-1],ob[j],ob[j+1],ar[j-1],ar[j])
    faces.append((ob[:j]+ob[j+1:],ar[:j-1]+(new,)+ar[j+1:]))
   cols.append(xor_all(1<<ids[n-1][x] for x in faces))
  d[n]=cols
  if n>1:
   assert all(xor_all(d[n-1][j] for j in range(len(d[n-1])) if (v>>j)&1)==0 for v in cols)
 boundaries=transposed(d[2],len(chains[1]))
 span=span_basis(boundaries);h2=[]
 for z in kernel(d[3],len(chains[2])):
  v=reduce_with(z,span)
  if v:h2.append(z);span[v.bit_length()-1]=v
 delta3=transposed(d[4],len(chains[3]))
 cert=[]
 for zi,z in enumerate(h2):
  for wi,w in enumerate(h2):
   cup=0
   for j,(ob,ar) in enumerate(chains[4]):
    front=ids[2][ob[:3],ar[:2]];back=ids[2][ob[2:],ar[2:]]
    if ((z>>front)&1) and ((w>>back)&1):cup|=1<<j
   primitive=solve_from_columns(delta3,cup)
   cert.append({'left':zi,'right':wi,'cup':cup,'primitive':primitive})
 rank=[len(span_basis(d[n])) for n in range(1,5)]
 return {'associativity_equations':assoc,'chain_dimensions':[len(chains[n]) for n in range(5)],
  'boundary_ranks':rank,'H2_basis':h2,'ordered_products':cert,'composition':list(values)}

def orbit_key(h,slots,values):
 best=None
 for ps in product(*(list(permutations(range(h[p]))) for p in PAIRS)):
  p=dict(zip(PAIRS,ps));new={}
  for (i,j,k,a,b),c in zip(slots,values):
   new[i,j,k,p[i,j][a],p[j,k][b]]=p[i,k][c]
  key=tuple(new[s] for s in slots)
  if best is None or key<best:best=key
 return best

def main():
 levels={}
 for total in (18,19):
  profiles=[];raw=0;good=0;assoc=0;certs=[];orbitset=set();products=0
  for excess in weak_compositions(total-15,10):
   h=dict(zip(PAIRS,(x+1 for x in excess)));h.update({(i,i):1 for i in range(5)})
   if not (h[0,1]>=2 and h[3,4]>=2 and (h[1,2]>1 or h[2,3]>1)):continue
   profile=tuple(h[p] for p in PAIRS);profiles.append(profile)
   slots=[(i,j,k,a,b) for i,j,k in TRIPLES for a in range(h[i,j]) for b in range(h[j,k])]
   choices=[range(h[i,k]) for i,j,k,a,b in slots]
   for values in product(*choices):
    raw+=1;r=check(h,slots,values)
    if r is None:continue
    good+=1;assoc+=r['associativity_equations'];products+=len(r['ordered_products'])
    key=orbit_key(h,slots,values);orbitset.add((profile,key))
    r['profile']=profile;r['orbit_key']=key;certs.append(r)
  levels[str(total)]={'profiles':profiles,'profile_count':len(profiles),'raw_assignments':raw,
    'associative_tables':good,'hom_set_permutation_orbits':len(orbitset),
    'typed_associativity_equations':assoc,'ordered_basis_products':products,'certificates':certs}
 # These source counts are compared only after the exhaustive calculation.
 assert [levels[str(n)]['profile_count'] for n in (18,19)]==[2,19]
 assert [levels[str(n)]['raw_assignments'] for n in (18,19)]==[2,167]
 assert [levels[str(n)]['associative_tables'] for n in (18,19)]==[2,67]
 assert [levels[str(n)]['hom_set_permutation_orbits'] for n in (18,19)]==[2,31]
 assert sum(x['ordered_basis_products'] for x in levels.values())==8
 # The linear algebra must detect a deliberately unfillable nonzero class.
 try:solve_from_columns([0],1)
 except AssertionError:negative=True
 else:raise AssertionError('negative exactness control was not rejected')
 out={'status':'PASS','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C9',
  'scope':'All profiles surviving the separately proved top-face obstruction through19 arrows; no H1/H2-rank filter. Full F2 cohomology basis and all ordered products. No integral divisibility conclusion.',
  'method':'Fresh independent Cartesian assignment enumeration, explicit typed associativity including identities, normalized bar differentials, and exact F2 primitives. Historical code unavailable and not claimed rerun.',
  'pair_order':PAIRS,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  'negative_exactness_control':negative,'levels':levels}
 dest=Path(__file__).resolve().parents[1]/'work_notes/c9_five_chain_cups.json'
 dest.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({n:{k:v for k,v in x.items() if k not in ('certificates','profiles')} for n,x in levels.items()},indent=2))
 print(dest)

if __name__=='__main__':main()
