#!/usr/bin/env python3
"""Finite p-basis controls from multiplication tables and linear algebra.
No symbolic differentiation or copied source program. This is not a universal proof.
"""
from itertools import product,combinations
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,math
import numpy as np

D=Path(__file__).resolve().parents[1]
checks=[]; controls=[]
def ensure(ok,label,**data):
 if not ok: raise AssertionError((label,data))
 checks.append({'name':label,**data})
def mm(a,b,p):return (a@b)%p
def pw(a,n,p):
 r=np.eye(a.shape[0],dtype=np.int64)
 while n:
  if n&1:r=mm(r,a,p)
  a=mm(a,a,p);n//=2
 return r

def rank(a,p):
 a=a.copy()%p;r=0
 for c in range(a.shape[1]):
  piv=next((k for k in range(r,a.shape[0])if a[k,c]),None)
  if piv is None:continue
  a[[r,piv]]=a[[piv,r]];a[r]=(a[r]*pow(int(a[r,c]),-1,p))%p
  for k in range(a.shape[0]):
   if k!=r and a[k,c]:a[k]=(a[k]-a[k,c]*a[r])%p
  r+=1
  if r==a.shape[0]:break
 return r

class Model:
 def __init__(self,p,n,constants,dual):
  self.p=p;self.n=n;self.dual=dual;self.constants=constants
  self.mons=list(product(range(p),repeat=n));self.basis=list(product(range(2 if dual else 1),self.mons));self.ix={x:i for i,x in enumerate(self.basis)}
  self.N=len(self.basis);self.I=np.eye(self.N,dtype=np.int64)
  self.one=self.vec(0,(0,)*n);self.x=[];self.der=[]
  for i in range(n):
   x=np.zeros((self.N,self.N),dtype=np.int64);der=x.copy()
   for j,(e,alpha)in enumerate(self.basis):
    beta=list(alpha);beta[i]+=1;ee=e;coef=1
    if beta[i]==p:
     beta[i]=0;v=constants[i]
     if v=='eps':ee+=1
     else:coef=int(v)
    if ee<(2 if dual else 1):x[self.ix[(ee,tuple(beta))],j]=coef%p
    if alpha[i]:
     beta=list(alpha);beta[i]-=1;der[self.ix[(e,tuple(beta))],j]=alpha[i]
   self.x.append(x);self.der.append(der)
  self.eps=np.zeros_like(self.I)
  if dual:
   for j,(e,alpha)in enumerate(self.basis):
    if e==0:self.eps[self.ix[(1,alpha)],j]=1
  self.mult_mons={}
  for alpha in self.mons:
   a=self.I.copy()
   for i,e in enumerate(alpha):a=mm(a,pw(self.x[i],e,p),p)
   self.mult_mons[alpha]=a
 def vec(self,e,alpha):
  r=np.zeros(self.N,dtype=np.int64);r[self.ix[(e,alpha)]]=1;return r
 def mult(self,v):
  r=np.zeros_like(self.I)
  for c,(e,alpha)in zip(v,self.basis):
   if c:r=(r+c*mm(pw(self.eps,e,self.p),self.mult_mons[alpha],self.p))%self.p
  return r
 def d(self,q):
  src=list(combinations(range(self.n),q));tgt=list(combinations(range(self.n),q+1));ti={x:i for i,x in enumerate(tgt)}
  out=np.zeros((len(tgt)*self.N,len(src)*self.N),dtype=np.int64)
  for a,s in enumerate(src):
   for i in range(self.n):
    if i in s:continue
    t=tuple(sorted((i,)+s));sgn=(-1)**sum(j<i for j in s);b=ti[t]
    out[b*self.N:(b+1)*self.N,a*self.N:(a+1)*self.N]=sgn*self.der[i]
  return out%self.p

models=[]
for p in (2,3,5):
 for n in (1,2):
  for constants,dual in [([0]*n,False),([1]*n,True),(['eps']*n,True)]:
   m=Model(p,n,constants,dual);N=m.N;tag=f'p={p},n={n},a={constants},dual={dual}'
   for i in range(n):
    expected=m.eps if constants[i]=='eps' else int(constants[i])*m.I
    ensure(np.array_equal(pw(m.x[i],p,p),expected%p),'pth_power_relation',model=tag,i=i)
    ensure(not np.any(pw(m.der[i],p,p)),'coordinate_p_nilpotence',model=tag,i=i)
    for j in range(n):ensure(np.array_equal((mm(m.der[i],m.x[j],p)-mm(m.x[j],m.der[i],p))%p,m.I if i==j else np.zeros_like(m.I)),'weyl_relation',model=tag,i=i,j=j)
   P=m.I.copy()
   for i in range(n):
    Pi=np.zeros_like(P)
    for r in range(p):Pi=(Pi+((-1)**r)*pow(math.factorial(r),-1,p)*mm(pw(m.x[i],r,p),pw(m.der[i],r,p),p))%p
    P=mm(P,Pi,p)
   expectedP=np.zeros_like(P)
   for e in range(2 if dual else 1):j=m.ix[(e,(0,)*n)];expectedP[j,j]=1
   ensure(np.array_equal(P,expectedP),'constant_projector',model=tag)
   for beta in m.mons:
    db=m.I.copy();fact=1
    for i,b in enumerate(beta):db=mm(db,pw(m.der[i],b,p),p);fact*=math.factorial(b)
    Q=pow(fact,-1,p)*mm(P,db,p)%p
    for alpha in m.mons:
     E=mm(m.mult_mons[alpha],Q,p);want=np.zeros_like(E)
     for e in range(2 if dual else 1):want[m.ix[(e,alpha)],m.ix[(e,beta)]]=1
     ensure(np.array_equal(E,want),'matrix_unit',model=tag,alpha=alpha,beta=beta)
   ds=[m.d(q)for q in range(n)];ranks=[rank(a,p)for a in ds]
   for q in range(n+1):
    h=math.comb(n,q)*N-(ranks[q-1]if q else 0)-(ranks[q]if q<n else 0)
    ensure(h==(2 if dual else 1)*math.comb(n,q),'cohomology_rank',model=tag,degree=q,dimension=h)
   for q in range(n-1):ensure(not np.any(mm(ds[q+1],ds[q],p)),'d_squared_zero',model=tag,q=q)
   # Varied coefficient choices, pth powers by matrix multiplication.
   samples=[m.one, m.mult_mons[tuple([p-1]+[0]*(n-1))]@m.one]
   if dual:samples.append(m.eps@m.one)
   samples.append(np.array([(j*j+2*j+1)%p for j in range(N)],dtype=np.int64))
   for k,c in enumerate(samples):
    C=m.mult(c);T=(m.der[0]+C)%p
    expected=(pw(C,p,p)+m.mult(pw(m.der[0],p-1,p)@c%p))%p
    ensure(np.array_equal(pw(T,p,p),expected),'rank_one_pcurvature_matrix',model=tag,sample=k)
   if n==2:
    f=mm(m.x[0],m.x[1],p)@m.one%p
    cs=[a@f%p for a in m.der];Ts=[(a+m.mult(c))%p for a,c in zip(m.der,cs)]
    ensure(not np.any((mm(Ts[0],Ts[1],p)-mm(Ts[1],Ts[0],p))%p),'exact_connection_flat',model=tag)
    aa=[(m.x[0]@m.one+m.one)%p,(m.x[1]@m.one+m.one)%p]
    xi=sum((mm(m.mult(a),di,p)for a,di in zip(aa,m.der)),np.zeros_like(m.I))%p
    nx=sum((mm(m.mult(a),ti,p)for a,ti in zip(aa,Ts)),np.zeros_like(m.I))%p
    xip=pw(xi,p,p)
    coeff=[xip@(x@m.one)%p for x in m.x]
    restricted=sum((mm(m.mult(b),ti,p)for b,ti in zip(coeff,Ts)),np.zeros_like(m.I))%p
    lhs=(pw(nx,p,p)-restricted)%p
    rhs=sum((mm(pw(m.mult(a),p,p),pw(ti,p,p),p)for a,ti in zip(aa,Ts)),np.zeros_like(m.I))%p
    ensure(np.array_equal(lhs,rhs),'intrinsic_coordinate_test',model=tag)
   # Decisive false controls.
   ensure(np.array_equal(pw((m.der[0]+m.I)%p,p,p),m.I),'nonzero_pcurvature_of_exact_form',model=tag)
   controls.append({'model':tag,'false_rule':'flat or exact connection form implies zero p-curvature','rejected':True})
   models.append({'model':tag,'fp_dimension':N,'de_rham_differential_ranks':ranks})
# Universal cycle prescription fails before quotienting by boundaries.
for p in (2,3,5):
 m=Model(p,1,[0],False);c=(pw((m.x[0]+m.I)%p,p-1,p)@m.one-pw(m.x[0],p-1,p)@m.one)%p
 ensure(bool(np.any(c)),'cycle_additivity_defect_nonzero',p=p)
 ensure(rank(np.column_stack([m.der[0],c]),p)==rank(m.der[0],p),'cycle_additivity_defect_exact',p=p)
 controls.append({'p':p,'false_rule':'all Cartier cycle prescriptions form an additive map into cycles','rejected':True})
 ensure(not np.any(pw(m.x[0],p,p)) and bool(np.any(m.x[0])),'nonreduced_twist_control',p=p)
 controls.append({'p':p,'false_rule':'finite flat over reduced base forces reduced Frobenius twist','rejected':True})
# Polynomial characteristic-three matrix checked by coefficient arithmetic, no derivative.
import sympy as sp
s=sp.Symbol('s');T=sp.Matrix([[0,s+1,0],[0,0,s-1],[1,0,0]])
res=T**3-(s*s-1)*sp.eye(3)
ensure(all(sp.Poly(x,s,modulus=3).is_zero for x in res),'p3_polynomial_matrix_cube')
controls.append({'false_rule':'Cartier-fixed difference form forces zero new curvature for an arbitrary flat reference','rejected':True,'witness':'omega=0, reference=d+dx; computed p-curvature identity above'})
out={'completed_utc':datetime.now(timezone.utc).isoformat(),'result':'PASS','method':'Explicit finite multiplication tables and derivative matrices; exact modular Gaussian elimination; no symbolic differentiation. One final polynomial matrix multiplication uses SymPy.','models':models,'checks_passed':len(checks),'adverse_controls':controls,'limits':'Finite ring/model checks do not replace the universal proofs or certify historical/source attribution.','program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(D/'checks/chapter03_cartier_models.json').write_text(json.dumps(out,indent=2)+'\n')
(D/'checks/chapter03_cartier_model_details.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['models','adverse_controls']},indent=2))
