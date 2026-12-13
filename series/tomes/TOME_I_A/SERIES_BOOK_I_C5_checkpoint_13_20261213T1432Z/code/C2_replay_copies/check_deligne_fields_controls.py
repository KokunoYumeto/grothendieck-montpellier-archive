#!/usr/bin/env python3
"""Definition-based finite polynomial and squarefree-ring controls, not a theorem certificate."""
from pathlib import Path
from itertools import product
import sympy as sp
import datetime,hashlib,json
R=Path('/tmp/series_book_i_c2/work/SERIES_BOOK_I/TOME_I_A/records/C2_INTEGRATION/COMPUTATION_REPLAY/check_deligne_fields_controls'); out=R/'records/DELIGNE_FIELDS_CONTROL.json'
assert not out.exists()
start=datetime.datetime.now(datetime.timezone.utc)
x,y,e,u,v=sp.symbols('x y e u v')
def rank_mod(rows,p):
 a=[list(q) for q in rows]; rank=0
 if not a:return 0
 for j in range(len(a[0])):
  k=next((i for i in range(rank,len(a)) if a[i][j]%p),None)
  if k is None:continue
  a[rank],a[k]=a[k],a[rank]
  z=pow(int(a[rank][j])%p,-1,p);a[rank]=[(c*z)%p for c in a[rank]]
  for i in range(len(a)):
   if i!=rank:
    z=a[i][j]%p;a[i]=[(c-z*d)%p for c,d in zip(a[i],a[rank])]
  rank+=1
 return rank
def standard_monomials(G):
 lm=[tuple(q.LM(order=G.order).exponents) for q in G.polys]
 bounds=[]
 for i in range(3):
  powers=[a[i] for a in lm if a[i]>0 and sum(a)==a[i]]
  assert powers,'quotient not verified zero-dimensional'
  bounds.append(min(powers))
 return [a for a in product(*(range(d) for d in bounds)) if not any(all(a[i]>=b[i] for i in range(3)) for b in lm)]
def normal_vector(G,f,basis):
 rem=sp.Poly(G.reduce(f)[1],x,y,e,modulus=2)
 return [int(rem.coeff_monomial(x**a*y**b*e**c))%2 for a,b,c in basis]
# Residue tower: F_4=F_2[x]/(x^2+x+1), and y^2+y+x has no root in F_4.
def add4(a,b):return a^b
def mul4(a,b):
 c=0
 for i in range(2):
  for j in range(2):
   if ((a>>i)&1) and ((b>>j)&1):c^=1<<(i+j)
 if c&4:c^=7
 return c
values=[add4(add4(mul4(a,a),a),2) for a in range(4)]
assert all(values)
cases=[]
for n in (2,3):
 for c,d in product((0,1),repeat=2):
  f=x*x+x+1+e*(c*x**3+d*y**3)
  g=y*y+y+x+e*(x**4+c*y**3)
  G=sp.groebner([e**n,f,g],x,y,e,modulus=2,order='lex')
  basis=standard_monomials(G)
  proposed=[e**a*x**b*y**c0 for a in range(n) for b in range(2) for c0 in range(2)]
  vectors=[normal_vector(G,h,basis) for h in proposed]
  rank=rank_mod(vectors,2)
  assert len(basis)==rank==4*n
  assert all(G.reduce(h)[1]==0 for h in [e**n,f,g])
  cases.append({'nilpotence_exponent':n,'error_coefficients':[c,d],'quotient_F2_dimension':len(basis),'reduced_monomial_rank':rank,'free_A_rank':4,'nonmonic_or_forward_perturbations':bool(c or d),'groebner_basis':[str(q.as_expr()) for q in G.polys]})
# Adverse omitted punctured-spectrum condition, without any degree truncation.
f=x-u*x*x;g=y-u*x*y-v*x
G=sp.groebner([f,g],y,x,v,u,modulus=2,order='lex')
idempotent=u*x
assert G.reduce(idempotent**2-idempotent)[1]==0
assert G.reduce(v*idempotent)[1]==0
surviving=G.reduce(idempotent)[1]
assert surviving!=0
# Evaluate in F_2(u): v=0, x=1/u, y=0. All defining relations vanish and e=1.
assert sp.cancel(f.subs({v:0,x:1/u,y:0}))==0
assert sp.cancel(g.subs({v:0,x:1/u,y:0}))==0
assert sp.cancel(idempotent.subs({v:0,x:1/u,y:0}))==1
# Adverse nil is not T-nil: squarefree polynomial ring in characteristic two.
def monomial_product(a,b):return None if a&b else a|b
squarefree=[]
for n in range(1,13):
 z=0
 for i in range(n):
  z=monomial_product(z,1<<i);assert z is not None
 assert z==(1<<n)-1
 assert all(monomial_product(z,1<<i) is None for i in range(n))
 squarefree.append({'number_of_distinct_variables':n,'nonzero_product_mask':z,'repeating_any_factor_kills':True})
end=datetime.datetime.now(datetime.timezone.utc)
data={'started_at':start.isoformat(),'finished_at':end.isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / integrate_tome_a; inherited program replay','program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'method':'Polynomial quotient ideals over F_2, Groebner reduction, independent modular rank of the specified reduced monomials; no imposed degree truncation. Squarefree monomials represented by their exponent supports.','residue_field_minimal_polynomial_values':values,'finite_nilpotent_lifting_cases':cases,'known_case':'The zero-error monic tower has the same reduced-monomial basis; the perturbed examples allow a relation to depend on later variables and to lose monicity.','nonflat_adverse':{'relations':[str(f),str(g)],'idempotent_remainder':str(surviving),'v_annihilates_idempotent':True,'nonzero_witness':'Map to F_2(u) with v=0, x=1/u, y=0 sends the idempotent to1. It extends over A=F_2[u,v]_(u,v). Since v is nonzero in the domain A, this is nonzero torsion and obstructs A-flatness.'},'nil_not_T_nil_adverse':squarefree,'infinite_adverse_argument':'For A=F_2[z_1,z_2,...]/(z_i^2), the ideal of all z_i is nil: every element squares to0. Every product of distinct z_i is a nonzero squarefree basis monomial, so the ideal is not T-nilpotent. The countable lifted equations T_i-z_i*T_(i+1) give the nonfree flat algebra by the separately proved direct-limit argument. The finite enumeration does not certify that infinite argument.','limits':'These are finite definition-based controls, not proofs of the arbitrary-ring classifications, not a formal certificate, and not human expert review.','formal_certificate':False}
out.write_text(json.dumps(data,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'started_at':start.isoformat(),'finished_at':end.isoformat(),'finite_lifting_cases':len(cases),'squarefree_adverse_cases':len(squarefree),'nonflat_adverse_passed':True,'receipt_sha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))
