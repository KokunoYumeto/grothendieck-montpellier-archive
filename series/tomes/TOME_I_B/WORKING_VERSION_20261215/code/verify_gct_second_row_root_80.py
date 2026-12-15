#!/usr/bin/env python3
"""Fresh root controls from statements and root proofs77/79, before proof75/78 reading."""
from pathlib import Path
from datetime import datetime,timezone
from math import comb,prod
from fractions import Fraction
import json,hashlib,itertools
import sympy as sp
B=Path(__file__).resolve().parents[1];R=B/'records';O=R/'derived/GCT_SECOND_ROW_ROOT_CONTROLS_80'
O.mkdir(exist_ok=False)
started=datetime.now(timezone.utc).isoformat()
def ceildiv(x,y):return (x+y-1)//y
def gamma(q):return 6 if q==5 else (q-1)**2
def Q(m):
    assert m>=17
    return 8 if m<=20 else 9 if m<=25 else 10
def brion(q):
    g=ceildiv(comb(q+3,3),4)
    return {'q':q,'g':g,'value':3*(q-1)*(1+(q-1)*g)-g+1}
def control(m,n,d,a):
    K=3*a;lam=[n*d-K,a,a,a];mu=[m*d-K,a,a,a]
    L,b,a,c4=lam;t=L-d*(n-m)
    nt=[]
    for v in range(1,m+1):
        rv=ceildiv(v,2);qv=(m-1)//v;eps=int(v%2==0 and m%v==0)
        summands=[rv*m,-rv*(rv-1),rv-1,(qv+1)*m,-v*qv*(qv+1)//2,(v-1)*qv,eps,-1]
        nt.append({'v':v,'r':rv,'q':qv,'epsilon':eps,'summands':summands,'value':sum(summands)})
    jets={}
    for j in (2,3,4):
        h=lam[j-1];options=[]
        for p in range(j-1):
            q=j-2-p
            for u in range(h):
                v=h-1-u
                x=comb(m+p,p)*comb(5-j+u,u)
                y=comb(m+q,q)*comb(5-j+v,v)
                options.append({'p':p,'q':q,'u':u,'v':v,'left':x,'right':y,'value':x+y-1})
        val=min(z['value'] for z in options)
        jets[str(j)]={'minimum':val,'minimizers':[z for z in options if z['value']==val],'all_options':options}
    b2=2+(m-1)//ceildiv(d,2)
    C=1+(b-1)*ceildiv(min(d,K//2),2)
    box=m*d-b;c=max(c4,Q(m)+1);u=min(b,box-c-4);S=min(box,u+a+c4)
    M=1+(u-1)*ceildiv(min(d,S//2),2)
    # Exact tau certificate for the two even rectangular tails only; no general multiplicity claim.
    assert a in (58,80) and a%2==0
    tau=ceildiv(K,4)
    lower={'s':tau-1,'c':4,'h':K,'lower_degree':4*(tau-1)+1,'det_exponent':a,'invariant_dimension':1,'outer_degree':0}
    assert lower['lower_degree']<=K
    # At tau, c=2 contributes only even one-row degrees >= next even >2tau.
    upper={'s':tau,'pair_first_even':2*tau+2,'triple_first_degree':3*tau+1,'cardinality_four_first_degree':4*tau+1,'K':K}
    assert upper['pair_first_even']>a and upper['triple_first_degree']>2*a and upper['cardinality_four_first_degree']>K
    rho_o=min(b,K//2-int((K%2==0 and a>0) or (K%2==1 and c4>0)))
    rho=min(rho_o,tau)
    hopts=[{'q':q,'gamma':gamma(q),'value':1+ceildiv(d,q)*(max(rho,gamma(q))-1)} for q in range(5,d+1)]
    Hstar=min(z['value'] for z in hopts);Hdagger=min(Hstar,(d-1)**2)
    sopts=[{'q':q,'gamma':gamma(q),'triangular_loss':comb(d,2)-comb(q,2),'value':comb(d,2)-comb(q,2)+max(b,gamma(q))} for q in range(5,d)]
    sigma=min([gamma(d)]+[z['value'] for z in sopts])
    brec=gamma(5)
    recurrence=[{'d':5,'value':brec}]
    for j in range(6,d+1):
        brec=min(gamma(j),(j-1)+max(b,brec));recurrence.append({'d':j,'value':brec})
    assert brec==sigma
    Bfull=brion(d);Bhalf=brion(ceildiv(d,2))
    tests={
      'lambda_partition':all(lam[i]>=lam[i+1]>=0 for i in range(3)),
      'mu_partition':all(mu[i]>=mu[i+1]>=0 for i in range(3)),
      'sizes':sum(lam)==n*d and sum(mu)==m*d,
      'padding':lam[0]-mu[0]==d*(n-m) and lam[1:]==mu[1:],
      'm_ge_17':m>=17,'n_ge_m':n>=m,'n_square_strict':n*n>2*m*m-m+1,
      'd_ge_11':d>=11,'d_gt_Qm':d>Q(m),'d_gt_Qn':d>Q(n),
      'parametric':n<min(z['value'] for z in nt),'fourth_ge_4':c4>=4,
      'third_ge_Qn_plus1':a>=Q(n)+1,'t_ge4':t>=4,'t_plus_fourth':t+c4>=Q(m)+5,
      't_detailed':t>=4+max(b2-a,0)+max(Q(m)+1-c4,0),
      'n_lt_C':n<C,'n_lt_mC':n<m*C,'box_interval':c<=a<=u,'m_lt_M':m<M,
      'interlacing':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3]>=0,
      'tail_box':a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4,
      'tail_sum_box':m*d-L<=sum(mu[1:])<=box,
      'full_Brion':n<Bfull['value'],'half_Brion':n<Bhalf['value'],
      'survives_admitted_15':n<Hdagger,'enters_new_branch':n>=sigma,
    }
    for j in (2,3,4):tests['jet_'+str(j)]=n<jets[str(j)]['minimum']
    assert all(tests.values()),{k:v for k,v in tests.items() if not v}
    return {'m':m,'n':n,'d':d,'lambda':lam,'mu':mu,'tail_K':K,'t':t,'Qm':Q(m),'Qn':Q(n),
      'n_squared':n*n,'dimension_obstruction':2*m*m-m+1,
      'Npar':min(z['value'] for z in nt),'Npar_options':nt,'jets':jets,
      'b2':b2,'Cstar':C,'box':box,'c':c,'ustar':u,'Sstar':S,'Mstar':M,
      'tau':tau,'tau_positive_certificate':lower,'tau_vanishing_certificate':upper,
      'rho_o':rho_o,'rho_star':rho,'Hstar_options':hopts,'Hstar':Hstar,'Hdagger':Hdagger,
      'sigma_options':sopts,'sigma_entire_branch':gamma(d),'sigma':sigma,'recurrence':recurrence,
      'Brion_full':Bfull,'Brion_half':Bhalf,'checks':tests}
results=[control(58,83,11,58),control(30,91,11,80)]
# Exact nonzero HW evaluation for the first witness, using actual block cap58 proved in79.
points=[(i,i*i,i*i*i) for i in range(11)]
means=[Fraction(sum(p[j] for p in points),11) for j in range(3)]
C=[[sum((Fraction(p[a])-means[a])*(Fraction(p[b])-means[b]) for p in points) for b in range(3)] for a in range(3)]
Csp=sp.Matrix([[sp.Rational(v.numerator,v.denominator) for v in row] for row in C])
detC=Csp.det();deltas=[]
for I in itertools.combinations(range(11),4):
    v=prod(j-i for i,j in itertools.combinations(I,2))
    assert v>0
    deltas.append({'I':I,'vandermonde':v,'square':v*v})
assert detC>0 and sum(v['square'] for v in deltas)==11*detC
hw58={'moment_points':points,'centered_Gram':[[str(x) for x in row] for row in C],'Gram_determinant':str(detC),
      'all_330_minor_evaluations':deltas,'sum_squares':sum(v['square'] for v in deltas),'Cauchy_Binet_identity':True,
      'power':29,'nonzero_power':str(detC**29),'per_block_cap':58,'transverse_weight':[58,58,58]}
# Cyclic certificate77: inspect incidence bounds, not an artificial enumeration of 11! positive summands.
J={1,2,4,5,7,8,10};edges=[tuple((i+j)%11 for j in range(4)) for i in range(11)]
occ=[edges[i] for _ in range(3) for i in range(11)]+[edges[i] for i in sorted(J)]
inc=[sum(i in e for e in occ) for i in range(11)]
values=[prod(abs(j-i) for i,j in itertools.combinations(e,2))**2 for e in occ]
assert len(occ)==40 and max(inc)==15 and all(v>0 for v in values)
hw80={'edge_occurrences':occ,'block_incidences':inc,'block_degrees':[2*i for i in inc],
      'base_term_positive_value':str(prod(values)),'all_orbit_terms_positive_reason':'Every permutation gives four distinct moment-curve parameters on each edge; every squared Vandermonde is positive.',
      'orbit_enumerated':False,'per_block_cap':30,'transverse_weight':[80,80,80]}
# Small exact boundary check, not a substitute for uniform proof79.
z1,z2,u1,u2=sp.symbols('z1 z2 u1 u2');variables=(z1,z2,u1,u2)
domain=[(a,3-a,b,3-b) for a in range(4) for b in range(4)]
target=[(a,1-a,b,5-b) for a in range(2) for b in range(6)]
def mon(e):return prod(v**a for v,a in zip(variables,e))
def D(f):return sp.expand(u1*sp.diff(f,z1)+u2*sp.diff(f,z2))
def lowering(f):return sp.expand(z2*sp.diff(f,z1)+u2*sp.diff(f,u1))
def vec(f,basis):
    po=sp.Poly(sp.expand(f),*variables)
    return sp.Matrix([po.coeff_monomial(mon(e)) for e in basis])
A=sp.Matrix.hstack(*[vec(D(D(mon(e))),target) for e in domain])
assert A.shape==(12,16) and A.rank()==12
Delta=z1*u2-z2*u1
modules=[];kernel_vectors=[]
for j in range(4):
    highest=sp.expand(Delta**j*z1**(3-j)*u1**(3-j))
    expected=(3-j)*(2-j) if j<=1 else 0
    predicted=sp.expand(expected*Delta**j*z1**(1-j)*u1**(5-j)) if j<=1 else sp.Integer(0)
    assert sp.expand(D(D(highest))-predicted)==0
    descendants=[];f=highest
    for h in range(7-2*j):descendants.append(vec(f,domain));f=lowering(f)
    assert f==0
    M=sp.Matrix.hstack(*descendants);IM=A*M
    assert M.rank()==7-2*j and IM.rank()==(7-2*j if j<=1 else 0)
    if j>=2:kernel_vectors+=descendants
    modules.append({'j':j,'highest_vector':str(highest),'coefficient':expected,'basis_columns':[list(map(int,v)) for v in descendants],
                    'dimension':M.rank(),'image_rank':IM.rank()})
Kmat=sp.Matrix.hstack(*kernel_vectors)
assert Kmat.rank()==4 and A*Kmat==sp.zeros(12,4)
polar={'p':3,'q':3,'L':2,'domain_monomials':domain,'target_monomials':target,'matrix':A.tolist(),'rank':12,'kernel_dimension':4,
       'modules':modules,'boundary_j1_survives':True,'j2_j3_span_full_kernel':True}
bindings=[]
for p in [Path(__file__),R/'drafts/GCT_SPECTATOR_POLARIZATION_ROOT_PRECOMPARISON_77.md',R/'drafts/GCT_SECOND_ROW_ROOT_PRECOMPARISON_79.md',
          R/'derived/GCT_SECOND_ROW_ROOT_STATEMENT_CAPTURE_79/GCT_SECOND_ROW_STATEMENTS_ONLY_75.md']:
    b=p.read_bytes();bindings.append({'path':str(p.relative_to(B)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
record={'started_at_utc':started,'completed_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
        'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed','proof75_78_read_before_control':False,
        'bindings':bindings,'witnesses':results,'hw58':hw58,'hw80':hw80,'polarization':polar,
        'limitations':'No permanent multiplicity computed; no claim that positive majorant is actual kernel; no historic scientific program rerun; finite matrix is only a boundary control.'}
p=O/'ROOT_EXACT_CONTROLS_80.json'
p.write_text(json.dumps(record,ensure_ascii=False,indent=2,default=lambda v:int(v))+'\n');p.chmod(0o444)
seal={'frozen_at_utc':datetime.now(timezone.utc).isoformat(),'file':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bindings':bindings}
s=O/'ROOT_EXACT_CONTROLS_80.seal.json';s.write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n');s.chmod(0o444)
O.chmod(0o555)
print(json.dumps({'status':'PASS','output':str(p),'sha256':seal['sha256'],'frozen_at_utc':seal['frozen_at_utc'],
 'witnesses':[{k:w[k] for k in ('m','n','d','Npar','Cstar','Mstar','tau','Hdagger','sigma')}|{'jets':{j:t['minimum'] for j,t in w['jets'].items()}} for w in results],
 'matrix_rank':12,'matrix_kernel':4,'HW58_determinant':str(detC)},indent=2))
