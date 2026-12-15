"""Fresh exact contact arithmetic from the already proved all-contact theorem.

No inherited candidate06 proof or control program is read. Integer residues are
machine data. This finite program supports, and never replaces, the deductions.
"""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import product
from pathlib import Path
import json, datetime

def factor(n):
 n=abs(n);out={};p=2
 while p*p<=n:
  while n%p==0:out[p]=out.get(p,0)+1;n//=p
  p=3 if p==2 else p+2
 if n>1:out[n]=out.get(n,0)+1
 return out

def vp(a,p):
 a=F(a);assert a
 n,d=abs(a.numerator),a.denominator;k=0
 while n%p==0:k+=1;n//=p
 while d%p==0:k-=1;d//=p
 return k

def mod(a,M):
 a=F(a);return a.numerator*pow(a.denominator,-1,M)%M

def log1(t,p,K):
 # t is divisible by p; in the dyadic use it is divisible by eight.
 M=p**K;total=0
 if not t:return 0
 v=vp(t,p)
 for k in range(1,4*K+16):
  w=vp(k,p)
  if k*v-w>=K:continue
  z=pow(t,k,p**(K+w))//(p**w)
  total+=(1 if k%2 else -1)*z*pow(k//p**w,-1,M)
 return total%M

def logp(a,p,K):
 if not a:raise ValueError('zero logarithm argument')
 a=F(a)/F(p)**vp(a,p)
 power=2 if p==2 else p-1
 extra=1 if p==2 else 0
 M=p**(K+extra+2)
 t=(pow(mod(a,M),power,M)-1)%M
 z=log1(t,p,K+extra)
 return z//2 if p==2 else z*pow(power,-1,p**K)%p**K

def nome_unit_log(a,p,K):
 a=F(a);r=a*a*(1-a)**2/(256*(a*a-a+1)**3)
 N=vp(r,p);assert N>0
 prec=N+K+3;M=p**prec;R=mod(r,M);q=R
 terms=prec//N+1
 sigmas=[0]+[sum(d**3 for d in range(1,n+1) if n%d==0) for n in range(1,terms+1)]
 for _ in range(terms+2):
  e4=1;delta=1
  for n in range(1,terms+1):
   qn=pow(q,n,M);e4=(e4+240*sigmas[n]*qn)%M
   delta=delta*pow((1-qn)%M,24,M)%M
  new=R*pow(e4,3,M)*pow(delta,-1,M)%M
  if new==q:break
  q=new
 else:raise AssertionError('nome fixed point did not stabilize')
 assert vp(q,p)==N
 return logp(q//p**N,p,K),N

def data(a,branch=None):
 a=F(a);pr=set(factor(a.numerator))|set(factor(a.denominator))|set(factor((1-a).numerator))
 P=sorted(pr-{2});m={q:vp(a,q) for q in P};n={q:vp(1-a,q) for q in P}
 m2,n2=vp(a,2),vp(1-a,2);h=max(abs(m2),abs(n2));T=([2] if h>=5 else [])+P
 return a,P,T,m,n,m2,n2,h,branch or (m2,n2)

def equations(a,p,level=1,branch=None):
 a,P,T,m,n,m2,n2,h,pair=data(a,branch)
 scale=2 if p==2 else 1;K=level+scale;M=p**level
 lp={q:logp(q,p,K)//p**scale for q in [2]+P}
 D,N=nome_unit_log(a,p,K);assert D%p**scale==0;D//=p**scale
 ca=cb=0;A={q:m.get(q,0)*lp[q] for q in T};B={q:n.get(q,0)*lp[q] for q in T}
 if h>=5:
  s=1 if m2>0 or n2>0 else -1
  ca=4*s*lp[2] if m2 else 0;cb=4*s*lp[2] if n2 else 0
  A[2]=(h-4)*s*lp[2] if m2 else 0;B[2]=(h-4)*s*lp[2] if n2 else 0
 else:ca,cb=pair[0]*lp[2],pair[1]*lp[2]
 mp,np=(m2,n2) if p==2 else (m[p],n[p])
 if mp>0:row1=B;c1=cb;row2={q:2*A[q]-(D if q==p else 0) for q in T};c2=2*ca-8*lp[2]
 elif np>0:row1=A;c1=ca;row2={q:2*B[q]-(D if q==p else 0) for q in T};c2=2*cb-8*lp[2]
 else:row1={q:B[q]-A[q] for q in T};c1=cb-ca;row2={q:-2*A[q]-(D if q==p else 0) for q in T};c2=-2*ca-8*lp[2]
 return {'a':str(a),'p':p,'level':level,'test_precision':K,'modulus':M,'variables':T,'h':h,'branch':list(pair),
         'logs_divided_by':p**scale,'log_coefficients':lp,'nome_valuation':N,'nome_unit_log_divided':D,
         'rows':[[row1[q]%M for q in T],[row2[q]%M for q in T]],'constants':[c1%M,c2%M]}

def unit_squares(M):
 u=[x for x in range(M) if gcd(x,M)==1];return u,{x*x%M for x in u}

def point_count(t,r):
 t%=r;return r+1+sum(0 if (z:=x*(x-1)*(x-t)%r)==0 else (1 if pow(z,(r-1)//2,r)==1 else -1) for x in range(r))

def test(a,p,level=1,branch=None,ordinary=(),good=None,frobenius=False,cap=None):
 e=equations(a,p,level,branch);a,P,T,m,n,m2,n2,h,pair=data(a,branch)
 M=e['modulus'];L=lcm(M,good-1) if good else M
 units,squares=unit_squares(L);components=[q**k for q,k in factor(L).items()]
 sets={d:unit_squares(d)[1] for d in components}
 options=[[1] if q in ordinary else units for q in T]
 if cap and __import__('math').prod(map(len,options))>cap:return dict(e,skipped_large=True,L=L)
 solutions=[];equation_count=0;unit_count=0;frob_count=0
 for vals in product(*options):
  if any((c+sum(k*v for k,v in zip(row,vals)))%M for row,c in zip(e['rows'],e['constants'])):continue
  valid=True
  for d in components:
   base=next(q for q in factor(d))
   force=bool(ordinary) or (base!=2 and h in (1,2,3)) or (h==4 and base==7)
   anchor=1 if force else vals[0]
   inv=pow(anchor,-1,d)
   if any(v*inv%d not in sets[d] for v in vals):valid=False;break
  if not valid:continue
  equation_count+=1
  if good:
   values=dict(zip(T,vals));aa,bb=pair
   if h>=5:
    contact=4+(h-4)*values[2]
    aa=contact if m2>0 else -contact if m2<0 else 0
    bb=contact if n2>0 else -contact if n2<0 else 0
   Ar=(1 if a>0 else -1)*pow(2,aa%(good-1),good)
   Br=(1 if 1-a>0 else -1)*pow(2,bb%(good-1),good)
   for q in P:
    Ar=Ar*pow(q,(m[q]*values[q])%(good-1),good)%good
    Br=Br*pow(q,(n[q]*values[q])%(good-1),good)%good
   if (Ar+Br)%good!=1:continue
   unit_count+=1
   if frobenius and point_count(Ar,good)!=point_count(mod(a,good),good):continue
   frob_count+=1
  if len(solutions)<20:solutions.append(list(vals))
 return dict(e,L=L,ordinary=list(ordinary),good_prime=good,frobenius=frobenius,
             contact_survivors=equation_count,unit_survivors=unit_count if good else equation_count,
             final_survivors=frob_count if good else equation_count,first_solutions=solutions)

if __name__=='__main__':
 out=[]
 for a in [F(288),F(11,50),F(3,17),F(2,19),F(10,23),F(35),F(36)]:
  _,P,T,m,n,m2,n2,h,pair=data(a)
  for branch in ([(2,0),(0,2),(-2,-2)] if h==2 else [None]):
   O=[]
   for step in range(len(T)):
    changed=False
    for p in T:
     if p in O:continue
     levels=[3] if p==2 else [1]
     for level in levels:
      r=test(a,p,level,branch,O,cap=3000000);out.append(r)
      if not r.get('skipped_large') and r['final_survivors']==0:
       O.append(p);changed=True;break
    if not changed:break
   print(json.dumps({'a':str(a),'branch':branch,'ordinary':O,'remaining':[p for p in T if p not in O],
                     'results':[{'p':r['p'],'level':r['level'],'ordinary':r.get('ordinary'),'survivors':r.get('final_survivors'),'matrix':r['rows'],'constant':r['constants']} for r in out if r['a']==str(a) and (branch is None or r['branch']==list(branch))]}))
 d=Path(__file__).resolve().parents[1]/'records/C3_root/coupled_examples_independent'
 f=d/'FIRST_FRESH_CONTACT_COMPUTATION.json';assert not f.exists()
 f.write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'inherited_candidate06_proof_read':False,'results':out},indent=2)+'\n')
