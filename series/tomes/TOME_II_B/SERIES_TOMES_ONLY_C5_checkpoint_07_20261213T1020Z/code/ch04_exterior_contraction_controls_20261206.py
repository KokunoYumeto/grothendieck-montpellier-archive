"""Exact exterior-algebra checks from bitset wedge and contraction definitions."""
from collections import defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from functools import lru_cache
from math import factorial
from pathlib import Path
import hashlib,json

R=Path(__file__).resolve().parents[1]
started=datetime.now(timezone.utc).isoformat()

def clean(v):return {m:a for m,a in v.items() if a}
def add(*terms):
 out=defaultdict(int)
 for scale,v in terms:
  for m,a in v.items():out[m]+=scale*a
 return clean(out)
def wedge_basis(a,b):
 if a&b:return None,0
 inversions=sum((b&((1<<j)-1)).bit_count() for j in range(a.bit_length()) if a>>j&1)
 return a|b,(-1 if inversions%2 else 1)
def wedge(v,w):
 out=defaultdict(int)
 for a,x in v.items():
  for b,y in w.items():
   m,e=wedge_basis(a,b)
   if e:out[m]+=x*y*e
 return clean(out)
def contract(j,v):
 out={}
 for m,a in v.items():
  if m>>j&1:
   e=-1 if (m&((1<<j)-1)).bit_count()%2 else 1
   out[m^(1<<j)]=e*a
 return clean(out)
def omega(n):return {3<<(2*i):1 for i in range(n)}
def L(n,v):return wedge(omega(n),v)
def C(n,v,reverse=False):
 terms=[]
 for i in range(n):
  first,second=(2*i+1,2*i) if reverse else (2*i,2*i+1)
  terms.append((1,contract(second,contract(first,v))))
 return add(*terms)
def H(n,v):return clean({m:(n-m.bit_count())*a for m,a in v.items()})
def power(op,r,v):
 for _ in range(r):v=op(v)
 return v
def equal(actual,expected,description):
 assert actual==expected,(description,actual,expected)

brackets=[]
for n in range(6):
 count=0
 for m in range(1<<(2*n)):
  v={m:1}
  equal(add((1,C(n,L(n,v))),(-1,L(n,C(n,v)))),H(n,v),(n,m,'[C,L]'))
  equal(add((1,H(n,L(n,v))),(-1,L(n,H(n,v)))),add((-2,L(n,v))),(n,m,'[H,L]'))
  equal(add((1,H(n,C(n,v))),(-1,C(n,H(n,v)))),add((2,C(n,v))),(n,m,'[H,C]'))
  count+=1
 brackets.append({'n':n,'basis_vectors':count,'bracket_equalities':3*count})

primitive=[];general_count=0
for n in range(7):
 for i in range(n+1):
  p={sum(1<<(2*j) for j in range(i)):1};m=n-i
  equal(C(n,p),{},(n,i,'primitive'))
  for r in range(m+1):
   lr=power(lambda v:L(n,v),r,p)
   coefficient=factorial(r)*factorial(m)//factorial(m-r)
   equal(power(lambda v:C(n,v),r,lr),add((coefficient,p)),(n,i,r,'factorial'))
   if r:
    equal(C(n,lr),add((r*(m-r+1),power(lambda v:L(n,v),r-1,p))),
          (n,i,r,'one-step'))
   for a in range(r+1):
    coefficient_a=(factorial(r)//factorial(r-a))*(factorial(m-r+a)//factorial(m-r))
    equal(power(lambda v:C(n,v),a,lr),
          add((coefficient_a,power(lambda v:L(n,v),r-a,p))),
          (n,i,r,a,'partial-iterate'))
    general_count+=1
   primitive.append({'n':n,'primitive_degree':i,'r':r,'coefficient':coefficient})

w=omega(2);vol={15:1}
equal(wedge(w,w),{15:2},'rank-four wedge square')
equal(C(2,w),{0:2},'rank-four first contraction')
equal(C(2,vol),w,'rank-four volume contraction')
equal(C(2,C(2,wedge(w,w))),{0:4},'rank-four top factorial')
unit_volume={m:Fraction(a,2) for m,a in w.items()}
assert any(a.denominator!=1 for a in unit_volume.values())

negatives=[]
def reject(name,actual,wrong):
 assert actual!=wrong,name
 negatives.append({'name':name,'expected_claim_rejected':True})
reject('reversed contraction order has the wrong [C,L] sign',
       C(2,L(2,{0:1}),reverse=True),H(2,{0:1}))
reject('weighted contraction is not coefficient-one lowering',C(2,w),{0:1})
reject('top coefficient is not one factorial',C(2,C(2,wedge(w,w))),{0:factorial(2)})
reject('omega squared is not the primitive volume',wedge(w,w),vol)
reject('unit lowering preserves the actual rank-four exterior lattice',
       all(a.denominator==1 for a in unit_volume.values()),True)

out=R/'records/CH04_EXTERIOR_CONTRACTION_CONTROLS_20261206.json'
assert not out.exists()
receipt={
 'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
 'author':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B root',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'initial_derivation_sha256':hashlib.sha256((R/'records/derivations/ch04_root_exterior_contraction_normalization_initial_20261206.md').read_bytes()).hexdigest(),
 'method':'Bitset exterior multiplication with permutation signs and contraction defined by lower occupied positions; no sl2 commutator is built into the operators.',
 'brackets':brackets,'all_basis_vectors':sum(x['basis_vectors'] for x in brackets),
 'all_bracket_equalities':sum(x['bracket_equalities'] for x in brackets),
 'primitive_cases':primitive,'primitive_case_count':len(primitive),
 'partial_iterate_cases':general_count,
 'rank_four':{'omega_squared_coefficient':2,'C_omega':2,'C_squared_L_squared':4,
              'unit_lowering_of_volume_coefficients':{str(m):str(a) for m,a in unit_volume.items()}},
 'negative_controls':negatives,'result':'PASS',
 'scope':'Exact finite controls supplement the integral universal calculation. Explicit primitive monomials are tested; a complete primitive-kernel basis is not claimed. No hard-Lefschetz decomposition over arbitrary rings is inferred.'}
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['all_basis_vectors','all_bracket_equalities','primitive_case_count','partial_iterate_cases','result']}))
print(json.dumps({'negative_controls':len(negatives),'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}))
