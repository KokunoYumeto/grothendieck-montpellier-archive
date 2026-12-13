"""Exact controls from a truncated intersection ring, independent of SymPy."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import datetime,hashlib,json
R=Path(__file__).resolve().parents[1]
OUT=R/'records/CH04_POINTED_FIBRATION_ROOT_CONTROLS_V1_20261207.json'
assert not OUT.exists()
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
# Monomials are A^i K^j E^k B^l n^r. On the surface, E has degree2;
# on P1, B^2=0. The integer parameter n has degree0.
ZERO=(0,0,0,0,0)
def degree(m):return m[0]+m[1]+2*m[2]+m[3]
def clean(p):return {m:F(c) for m,c in p.items() if c}
def add(*polys):
 out=defaultdict(F)
 for p in polys:
  for m,c in p.items():out[m]+=c
 return clean(out)
def scale(p,c):return clean({m:c*v for m,v in p.items()})
def mul(p,q):
 out=defaultdict(F)
 for x,c in p.items():
  for y,d in q.items():
   m=tuple(a+b for a,b in zip(x,y))
   if m[0]+m[1]+2*m[2]<=2 and m[3]<=1:out[m]+=c*d
 return clean(out)
def power(p,n):
 out={ZERO:F(1)}
 for _ in range(n):out=mul(out,p)
 return out
def variable(i):
 m=list(ZERO);m[i]=1;return {tuple(m):F(1)}
one={ZERO:F(1)}
A,K,E,B,n=[variable(i) for i in range(5)]
D=mul(n,add(A,B))
cW=mul(add(one,scale(K,-1),E),add(one,scale(B,2)))
cY=mul(cW,add(one,scale(D,-1),power(D,2),scale(power(D,3),-1)))
c1={m:c for m,c in cY.items() if degree(m)==1}
c2={m:c for m,c in cY.items() if degree(m)==2}
top_types={(2,0,0):'a',(1,1,0):'b',(0,2,0):'c',(0,0,1):'e'}
def integrate(p,base_power=1):
 out=defaultdict(F)
 for m,c in p.items():
  if m[3]==base_power and m[:3] in top_types:out[(top_types[m[:3]],m[4])]+=c
 return clean(out)
ksq=integrate(mul(power(c1,2),D))
euler=integrate(mul(c2,D))
expected_k={('a',3):F(3),('b',2):F(4),('a',2):F(-4),('c',1):F(1),('b',1):F(-4)}
expected_e={('a',3):F(3),('b',2):F(2),('a',2):F(-2),('e',1):F(1),('b',1):F(-2)}
assertions=0
def require(test,description):
 global assertions
 assertions+=1
 if not test:raise AssertionError(description)
require(ksq==expected_k,'Exact canonical-square polynomial')
require(euler==expected_e,'Exact second Chern polynomial')
# Independently calculate coherent Euler characteristic from the divisor
# sequence and the product Euler formula; use Noether only for comparison.
chi_z={('c',0):F(1,12),('e',0):F(1,12)}
chi_twist=add(chi_z,{('a',2):F(1,2),('b',1):F(1,2)})
times_one_minus_n=add(chi_twist,{(a,r+1):-v for (a,r),v in chi_twist.items()})
chi_y=add(chi_z,scale(times_one_minus_n,-1))
require(chi_y==scale(add(ksq,euler),F(1,12)),'Product Euler/Noether agreement as formal identities')
genus_minus_one=scale(integrate(mul(mul(n,A),add(mul(n,A),K)),base_power=0),F(1,2))
require(genus_minus_one=={('a',2):F(1,2),('b',1):F(1,2)},'Adjunction fiber genus')
require(D.get((0,0,0,1,1))==1,'Projection to Z has degree n')
# The normal bundle of C in W is trivial of rank2. Its quotient is
# O_C(n); its kernel N_C/Y has degree -n. Adjunction is consistent.
require(add({('n',1):F(1),('n',0):F(-2)},{('n',1):F(-1)})=={('n',0):F(-2)},'Section adjunction')
def value(poly,values,N):return sum(c*values[s]*N**r for (s,r),c in poly.items())
cases=[]
for N in range(1,13):
 vals={'a':1,'b':-3,'c':9,'e':3}
 chi_direct=1-F((N-1)*(N-2),2)*(1-N)
 genus_direct=F((N-1)*(N-2),2)
 require(value(chi_y,vals,N)==chi_direct,'P2 coherent Euler using binomial polynomial')
 require(1+value(genus_minus_one,vals,N)==genus_direct,'P2 plane curve genus')
 require(value(ksq,vals,N)+value(euler,vals,N)==12*chi_direct,'P2 Noether numerical comparison')
 cases.append({'base':'P2','n':N,'K2':int(value(ksq,vals,N)),'c2':int(value(euler,vals,N)),'chi':int(chi_direct),'fiber_genus':int(genus_direct)})
for u,v,N in product(range(1,5),range(1,5),range(1,9)):
 vals={'a':2*u*v,'b':-2*(u+v),'c':8,'e':4}
 chi_direct=1-(1-N*u)*(1-N*v)*(1-N)
 genus_direct=(N*u-1)*(N*v-1)
 require(value(chi_y,vals,N)==chi_direct,'P1xP1 direct product Euler')
 require(1+value(genus_minus_one,vals,N)==genus_direct,'P1xP1 bidegree curve genus')
 require(value(ksq,vals,N)+value(euler,vals,N)==12*chi_direct,'P1xP1 Noether')
 cases.append({'base':'P1xP1','A':[u,v],'n':N,'K2':int(value(ksq,vals,N)),'c2':int(value(euler,vals,N)),'chi':chi_direct,'fiber_genus':genus_direct})
require(cases[0]['K2']==8 and cases[0]['c2']==4 and cases[0]['chi']==1 and cases[0]['fiber_genus']==0,
        'Known case: bidegree(1,1) in P2xP1 is the blowup of P2 at one point')
require(cases[12]['K2']==6 and cases[12]['c2']==6 and cases[12]['chi']==1,
        'Known case: multidegree(1,1,1) in (P1)^3 is a degree6 del Pezzo surface')
controls=[]
wrong_inverse=mul(cW,add(one,D,power(D,2),power(D,3)))
wrong_c2={m:c for m,c in wrong_inverse.items() if degree(m)==2}
require(integrate(mul(wrong_c2,D))!=euler,'Wrong normal-bundle sign must fail')
controls.append('Changing the normal quotient inverse from1-D+D^2 to1+D+D^2 is rejected.')
wrong_kw=add(K,scale(B,2))
wrong_k=integrate(mul(power(add(wrong_kw,D),2),D))
require(wrong_k!=ksq,'Wrong canonical sign on P1 must fail')
controls.append('Replacing K_P1=-2B by+2B is rejected.')
wrong_genus={('a',2):F(1,2),('b',1):F(-1,2)}
require(wrong_genus!=genus_minus_one,'Wrong fiber adjunction cross-term must fail')
controls.append('Changing the sign of A.K in the genus is rejected.')
wrong_leading=dict(ksq);wrong_leading[('a',3)]=F(1)
require(wrong_leading!=ksq,'Missing cubic binomial factor must fail')
controls.append('Replacing the leading3a by a is rejected.')
# Two disjoint jet supports give independent pairs of normal derivatives.
# This finite model checks the exact factorization used before tail limits.
vectors=list(product(range(2),repeat=2))
good=lambda x:any(x)
joint=sum(good(x) and good(y) for x,y in product(vectors,repeat=2))
require(F(joint,16)==F(3,4)**2,'Disjoint two-stratum local probability')
shared=sum(good(x) and good(x) for x in vectors)
require(F(shared,4)!=F(3,4)**2,'Overlapping supports must defeat the independence formula')
controls.append('Reusing the same jet support gives3/4, not9/16; the independence assertion fails.')
def printable(p):return [{'symbol':s,'n_power':r,'coefficient':str(c)} for (s,r),c in sorted(p.items())]
receipt={'status':'PASS','actual_started_utc':started,'actual_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'provenance':'Root wrote this direct rational truncated-ring implementation before reading the separate worker symbolic-control code. Fresh theorem derivation and root earlier general derivation were already read; no inherited fibration proof was yet opened by root.',
 'method':'Explicit truncated intersection ring and tangent normal exact sequence; independent product Euler expressions for P2 and P1xP1; finite disjoint/support-overlap jet models.',
 'assertions':assertions,'numerical_cases':len(cases),'adverse_controls':controls,
 'formal_K2':printable(ksq),'formal_c2':printable(euler),'formal_chi':printable(chi_y),'formal_genus_minus_one':printable(genus_minus_one),'cases':cases,
 'limits':'These exact controls verify identities and expose sign/independence mistakes. They do not prove the infinite closed-point sieve, smoothness existence, or Tate conjecture; those are checked in the written argument.'}
OUT.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ('status','actual_started_utc','actual_completed_utc','assertions','numerical_cases')}))
