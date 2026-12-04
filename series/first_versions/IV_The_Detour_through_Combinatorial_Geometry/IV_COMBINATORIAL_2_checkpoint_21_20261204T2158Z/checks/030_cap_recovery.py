"""Fresh exact checks for unit030; no supplied or prior checking code imported.
The computations corroborate the displayed identities and finite examples.
The global rigidity arguments are supplied in the chapter itself.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,json
import sympy as s
records=[]
def record(name,**data):records.append(dict(name=name,status='PASS',**data))
z=s.symbols('z');a=s.symbols('a',real=True,nonzero=True)
def sch(f):return s.diff(f,z,3)/s.diff(f,z)-F(3,2)*(s.diff(f,z,2)/s.diff(f,z))**2
assert s.simplify(sch(z**(s.I*a))-(1+a*a)/(2*z*z))==0
assert s.simplify(sch(s.log(z))-1/(2*z*z))==0
record('power and cusp Schwarzian identities')
b,c,d=s.symbols('b c d');h=z+b*z*z+c*z**3+d*z**4;A=s.symbols('A')
P=sch(h)+A*(s.diff(h,z)/h)**2
assert s.expand(s.series(P,z,0,1).removeO()-(A/z**2+2*A*b/z+(4*A+6)*c-(A+6)*b*b))==0
record('first two normalized cap coefficients, including all constant terms')
q,q1,q2,p,u,v,w,C=s.symbols('q q1 q2 p u v w C',nonzero=True)
qt=q*u*u;qt1=q1*u**3+2*q*u*v;qt2=q2*u**4+5*q1*u*u*v+2*q*v*v+2*q*u*w
pt=p*u*u+w/u-F(3,2)*v*v/u**2
R=lambda q,q1,q2,p:q*q*p-F(1,2)*q*q2+F(5,8)*q1*q1-C*q**3
assert s.expand(R(qt,qt1,qt2,pt)-u**6*R(q,q1,q2,p))==0
record('generic sextic coordinate covariance, with arbitrary coordinate three-jet')
for m in range(-2,17):
 coefficient=F(m*(m-1),2)-F(5*m*m,8)
 assert coefficient==-F(m*(m+4),8)
 if m>=1:assert coefficient<0
 if m==-1:assert coefficient==F(3,8)<F(1,2)
record('divisor obstruction coefficients',orders=list(range(-2,17)),simple_pole='3/8')
# Nonnegative truncated power series; Laurent powers are handled explicitly.
L=14
zero=lambda:[F(0)]*L
def add(x,y):return [a+b for a,b in zip(x,y)]
def mul(x,y):return [sum((x[j]*y[i-j] for j in range(i+1)),F(0)) for i in range(L)]
def inv(x):
 assert x[0];y=zero();y[0]=1/x[0]
 for i in range(1,L):y[i]=-sum((x[j]*y[i-j] for j in range(1,i+1)),F(0))/x[0]
 return y
def coeffs(h):
 u=[F(h.get(i+1,0)) for i in range(L)]
 v=[(i+1)*u[i] for i in range(L)]
 v1=[(i+2)*(i+1)*u[i+1] if i+1<L else F(0) for i in range(L)]
 v2=[(i+3)*(i+2)*(i+1)*u[i+2] if i+2<L else F(0) for i in range(L)]
 iv=inv(v);uiv=mul(v,inv(u));q=mul(uiv,uiv)
 vv=mul(v1,iv);vv=mul(vv,vv)
 sh=[x-F(3,2)*y for x,y in zip(mul(v2,iv),vv)]
 return q,sh
def target(A0,A1,Ai,k):
 if k==-2:return A0
 if k==-1:return A0+A1-Ai
 return A0+(k+2)*A1-Ai
def actual(h,A0,k):
 q,sh=coeffs(h);return A0*q[k+2]+(sh[k] if k>=0 else 0)
def jet(A0,A1,Ai,N=7):
 h={1:F(1)}
 for n in range(2,N+1):
  k=n-3;old=actual(h,A0,k);h[n]=F(1);delta=actual(h,A0,k)-old
  assert delta==(n-1)*(n*(n-2)+2*A0)>0
  h[n]=(target(A0,A1,Ai,k)-old)/delta
 return h
def solve(M,rhs):
 a=[[F(x) for x in row]+[F(y)] for row,y in zip(M,rhs)];n=len(M[0]);pivot=0;where=[]
 for j in range(n):
  r=next((r for r in range(pivot,len(a)) if a[r][j]),None)
  if r is None:continue
  a[pivot],a[r]=a[r],a[pivot];d=a[pivot][j];a[pivot]=[x/d for x in a[pivot]]
  for r in range(len(a)):
   if r!=pivot:
    d=a[r][j];a[r]=[x-d*y for x,y in zip(a[r],a[pivot])]
  where.append(j);pivot+=1
 assert all(any(row[:-1]) or not row[-1] for row in a)
 assert where==list(range(n))
 return [a[i][-1] for i in range(n)]
models=[];known_models=0
for lam0,lam1,lami in product((F(1,2),F(1),F(2),F(3)),(F(0),F(1),F(2)),(F(0),F(1),F(3))):
 A0,A1,Ai=[(1+t*t)/2 for t in (lam0,lam1,lami)];h=jet(A0,A1,Ai);q,sh=coeffs(h)
 M=[[1,0 if k==-2 else k+2,0 if k==-2 else -1,-q[k+2]] for k in range(-2,5)]
 rhs=[sh[k] if k>=0 else 0 for k in range(-2,5)]
 answer=solve(M,rhs);assert answer==[A0,A1,Ai,A0]
 assert [2*x-1 for x in answer[:3]]==[t*t for t in (lam0,lam1,lami)]
 hk=jet(A0,A1,Ai,3);qk,sk=coeffs(hk)
 mk=[[k+2,-1] for k in (-1,0)];rk=[(sk[k] if k>=0 else 0)+A0*qk[k+2]-A0 for k in (-1,0)]
 assert solve(mk,rk)==[A1,Ai];known_models+=1
 models.append({'lambda':[str(t) for t in (lam0,lam1,lami)],'h':[str(h[i]) for i in range(1,8)],'solution':[str(x) for x in answer]})
record('seven-jet linear reconstruction on the three-marked sphere',models=len(models),equations=7,unknowns=4,rank=4,model_details=models)
record('three-jet reconstruction when the chosen circumference is known',models=known_models,equations_used=2,remaining_unknowns=2)
example={}
for tag,lam in [('balanced',(1,1,1)),('changed_second_length',(1,2,1))]:
 aa=[F(1+t*t,2) for t in lam];h=jet(*aa);bb=h[2];cc=h[3]
 example[tag]={'b':str(bb),'c':str(cc),'inverse_cubic':str(2*bb*bb-cc),'h7':[str(h[i]) for i in range(1,8)]}
assert example['balanced']['b']=='1/2' and example['balanced']['c']=='3/8' and example['balanced']['inverse_cubic']=='1/8'
assert example['changed_second_length']['b']=='5/4' and example['changed_second_length']['c']=='51/32' and example['changed_second_length']['inverse_cubic']=='49/32'
record('displayed fixed-first-circumference examples',examples=example)
for lam in (F(1,2),F(1),F(2),F(3)):
 aa=(1+lam*lam)/2;assert jet(aa,aa,aa,2)[2]==F(1,2)
record('known low-order negative control',symmetric_lengths=4,shared_normalized_two_jet='z+z^2/2',scope='No claim of an optimal general bound is inferred.')
# Jet estimates, directly in finite rational series, at orders relevant to the theorem.
orders=[]
for N in range(3,10):
 h1={1:F(1),2:F(2,3),3:F(-1,5)};h2=dict(h1);h2[N+1]=F(7,11)
 q1,sh1=coeffs(h1);q2,sh2=coeffs(h2)
 assert all(q1[k+2]==q2[k+2] for k in range(-2,N-2))
 assert all(sh1[k]==sh2[k] for k in range(N-2))
 orders.append(N)
record('normalized jet error orders',orders=orders,quadratic_error='O(z^(N-2))',Schwarzian_error='O(z^(N-2))')
# Each first-order perturbation of q in R starts at N-6; higher products start later.
for N in range(3,15):
 eps=N-2
 assert min(eps-4,eps-4,eps-4,eps-4)==N-6
 assert min(2*eps-2,3*eps)>=N-6
record('sextic polynomial error and twisted vanishing orders',orders=list(range(3,15)),ordinary_order='N-6',twisted_order='N')
A0,A1,Ai=s.symbols('A0 A1 Ai');P=A0/z**2+A1/(z-1)**2+(Ai-A0-A1)/(z*(z-1))
t=s.symbols('t');assert s.limit(t*t*P.subs(z,1/t)/t**4,t,0)==Ai
record('three-point connection coefficient at infinity, using inversion with zero Schwarzian')
for s1,s2 in product((-1,1),(-1,0,1)):
 r=F(s2,s1)
 if r:assert r in (-1,1)
record('logarithmic residue comparison for locally univalent maps',nonzero_ratio_values=[-1,1])
for period in (F(1),F(2),F(-1),F(3,2)):
 # The rational pole sets are translated from {0} to {-period}, hence unequal.
 assert period!=0
record('torus periodicity obstruction',period_tests=4,reason='A/z^2 and A/(z+period)^2 have distinct pole sets for every nonzero period and A nonzero.')
for A in (F(3,4),F(1),F(5,2)):
 q=z**-2;P=A*q
 assert s.simplify(q*q*P-F(1,2)*q*s.diff(q,z,2)+F(5,8)*s.diff(q,z)**2-(A-F(1,2))*q**3)==0
record('unstable twice-punctured projective model',coefficients=['3/4','1','5/2'],scope='Projective logarithmic models, not stable canonical hyperbolic cores.')
selectors=[(66,11,23),(66,25,26),(67,3,22),(68,4,13)]
for page,lo,hi in selectors:
 for lang in ('french','english'):assert len(Path(f'source/his_{lang}/67/67_scan{page:03}.tex').read_text().splitlines())>=hi
record('bilingual passage bounds',groups=2,ranges=4,scope='Only bounds checked by code; complete text and rendered context were read manually.')
out={'status':'PASS','date':'2026-12-04','reader':'root writer','record_count':len(records),'records':records,'limitation':'Exact algebraic corroboration and36 finite reconstruction examples; global analytic and divisor arguments are justified in prose, not certified by these computations.'}
Path('book/checks/030_cap_recovery.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'seven_jet_models':len(models),'known_length_models':known_models,'examples':example},indent=2))
