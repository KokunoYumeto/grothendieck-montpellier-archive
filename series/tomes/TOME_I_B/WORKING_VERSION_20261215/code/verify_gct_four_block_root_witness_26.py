#!/usr/bin/env python3
"""Own exact four-block witness; symmetric-standard character calculation.

The n>=nu1 cap lemma is proved in the accompanying root note. A separate
explicit highest-weight polynomial proves positivity without the character
identity. No foreign candidate implementation or result is imported here.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from fractions import Fraction
from collections import Counter
from itertools import permutations,combinations
from math import comb,factorial,prod
import importlib.util,json,sys
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1];R=B/'records'
helper=B/'code/verify_gct_degree_ten_root_candidate_01.py'
spec=importlib.util.spec_from_file_location('old_root_arithmetic_four26',helper)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)

def standard_character(d,nu):
    rho=(2,1,0);cap=max(nu)+2;records=[];total=Fraction(0)
    for tau in h.partitions(d):
        counts=Counter(tau);z=prod(c**v*factorial(v) for c,v in counts.items())
        series=[1]+[0]*cap
        for c in tau:
            for j in range(c,cap+1):series[j]+=series[j-c]
        standard=[series[j]-(series[j-1] if j else 0) for j in range(cap+1)]
        terms=[];trace=0
        for p in permutations(range(3)):
            epsilon=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            degrees=[nu[i]+rho[i]-rho[p[i]] for i in range(3)]
            value=epsilon*prod(standard[k] if k>=0 else 0 for k in degrees)
            terms.append({'permutation':p,'degrees':degrees,'sign':epsilon,'integer_term':value})
            trace+=value
        contribution=Fraction(trace,z);total+=contribution
        records.append({'cycles':tau,'z':z,'permutation_series':series,'standard_series':standard,
                        'alternant_terms':terms,'trace':trace,'contribution':str(contribution)})
    assert sum(Fraction(1,x['z']) for x in records)==1
    assert total.denominator==1
    weight=tuple(nu)+(0,)*max(0,d-1-len(nu))
    dim=prod(Fraction(weight[i]-weight[j]+j-i,j-i) for i in range(d-1) for j in range(i+1,d-1))
    identity=next(x for x in records if tuple(x['cycles'])==(1,)*d)
    assert dim.denominator==1 and identity['trace']==dim
    return int(total),records,int(dim)

def beta_old(q):
    if q==5:return 6
    g=h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1

def beta_square(q):return min(beta_old(q),(q-1)**2)

def brion(q):
    g=h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1

def threshold_options(rho,beta):
    return [{'q':q,'r':h.ceildiv(d,q),'rho':rho,'beta':beta(q),'s':max(rho,beta(q)),
             'H':1+h.ceildiv(d,q)*(max(rho,beta(q))-1)} for q in range(5,d+1)]

m,n,d=56,80,11;lam=(730,50,50,50);mu=(466,50,50,50)
L,b,a,c4=lam;K=b+a+c4;t=L-d*(n-m)
npar,nptable=h.Npar(m);allT={}
for j in (2,3,4):
    opts=[]
    for p in range(j-1):
        q=j-2-p
        for u in range(lam[j-1]):
            v=lam[j-1]-1-u
            value=comb(m+p,p)*comb(5-j+u,u)+comb(m+q,q)*comb(5-j+v,v)-1
            opts.append({'p':p,'q':q,'u':u,'v':v,'value':value})
    allT[str(j)]={'minimum':min(x['value'] for x in opts),'all_options':opts}
b2=2+(m-1)//h.ceildiv(d,2)
C=1+(b-1)*h.ceildiv(min(d,K//2),2)
box=m*d-b;c=max(c4,h.Q(m)+1);u=min(b,box-c-4);tailcap=min(box,u+a+c4)
M=1+(u-1)*h.ceildiv(min(d,tailcap//2),2)
sigma3=max(2,h.ceildiv(K-1,3),h.ceildiv(b-1,2))
sigma4=max(2,h.ceildiv(b-1,2),h.ceildiv(b+a,3),h.ceildiv(K,4))
rhos={'support':b,'tail':min(b,K//2),'border':min(b,K//2-1),'odd':min(b,K//2-1),
      'next_even':min(b,K//2-2),'three_row':min(b,K//2-2,sigma3),
      'four_block':min(b,K//2-2,sigma3,sigma4)}
tables={seed:{name:threshold_options(rho,beta) for name,rho in rhos.items()}
        for seed,beta in [('old',beta_old),('square',beta_square)]}
minima={seed:{name:min(x['H'] for x in tab) for name,tab in rows.items()} for seed,rows in tables.items()}
s=sigma4
checks={
 'm_at_least17':m>=17,'n_at_least_m':n>=m,'dimension':n*n>2*m*m-m+1,'d_at_least11':d>=11,
 'lambda_partition':sum(lam)==n*d and all(lam[i]>=lam[i+1] for i in range(3)),
 'mu_partition':sum(mu)==m*d and all(mu[i]>=mu[i+1] for i in range(3)),
 'Npar':n<npar,'T_all':all(n<row['minimum'] for row in allT.values()),
 'T_helper_agrees':all(h.T(m,j,lam[j-1])[0]==allT[str(j)]['minimum'] for j in (2,3,4)),
 'fourth_row':c4>=4,'third_row':a>=h.Q(n)+1,'t':t>=4,
 'padding_t_fourth':t+c4>=h.Q(m)+5,
 'padding_combined':t>=4+max(b2-a,0)+max(h.Q(m)+1-c4,0),
 'center':n<C,'branch_c':c<=a,'branch_u':u>=a,'branch_center':m<M,
 'horizontal_strip':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3],
 'branch_box':a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4 and m*d-L<=sum(mu[1:])<=box,
 'branch_lower_rows':mu[3]>=4 and mu[2]>=h.Q(m)+1,
 'full_degree_B':n<brion(d),'half_degree_B':n<brion(h.ceildiv(d,2)),
 'cap_lemma_applies':n>=b,'old_sufficient_cap_does_not_apply':n<K,
 **{'survives_square_'+name:n<value for name,value in minima['square'].items() if name!='four_block'},
 'new_s_at_least2':s>=2,'new_inner':n>=s,'new_first_part':b<=2*s+1,
 'new_two_part_sum':b+a<=3*s,'new_total':K<=4*s,'new_fourth':c4>0,
 'old_threshold':minima['square']['three_row']==99,'new_threshold':minima['square']['four_block']==75,
 'new_exclusion':n>=minima['square']['four_block'],
 'new_range_strict_total':K>3*s+1,
}
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
ambient,classes,identity_dimension=standard_character(d,lam[1:])
assert ambient==2408714712418215
small=[]
for dd,nu in [(4,(4,4,4)),(4,(9,6,6)),(5,(6,2,1))]:
    value,terms,dim=standard_character(dd,nu)
    small.append({'d':dd,'nu':nu,'multiplicity':value,'classes':terms,'identity_dimension':dim})
assert [x['multiplicity'] for x in small]==[1,1,3]

def determinant3(columns):
    return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
               *prod(columns[j][p[j]] for j in range(3)) for p in permutations(range(3)))
points=[(1,0,0),(0,1,0),(0,0,1)]+[(0,0,0)]*8
evaluations=[]
for ix in combinations(range(11),4):
    i,j,k,l=ix
    cols=[tuple(points[u][v]-points[l][v] for v in range(3)) for u in [i,j,k]]
    det=determinant3(cols)
    evaluations.append({'indices_one_based':[i+1 for i in ix],'determinant':det,'term':det**50})
assert len(evaluations)==330 and sum(x['term'] for x in evaluations)==8
assert sum(x['term']!=0 for x in evaluations)==8
negative_value=sum((Fraction(points[i][0])-Fraction(1,4))**3 for i in range(4))
assert negative_value==Fraction(3,8)
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS exact candidate witness',
 'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, /root','central_admission':False,'strict_movement_added':0,
 'exposure':'Root derived the axis cap lemma and selected the point before reading FINAL23; it had already received the FINAL23 summary. This character program is written after reading FINAL23 and the primary Etingof pages; no claim of unexposed algorithm discovery. No separate26 result or code has been received.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},'checks':checks,
 'values':{'n_squared':n*n,'dimension_threshold':2*m*m-m+1,'K':K,'Npar':npar,'all_Npar_options':nptable,'T':allT,
           'Qm':h.Q(m),'Qn':h.Q(n),'t':t,'b2':b2,'C_star':C,'box':box,'c':c,'u_star':u,'S_star':tailcap,'M_star':M,
           'B_d':brion(d),'B_half':brion(h.ceildiv(d,2)),'sigma3':sigma3,'sigma4':sigma4,'rhos':rhos,
           'all_threshold_options':tables,'threshold_minima':minima},
 'ambient_multiplicity':ambient,'symmetric_standard_character_classes':classes,'character_terms':336,
 'identity_Schur_dimension':identity_dimension,'small_character_controls':small,
 'explicit_positive_vector':{'formula':r'\(\sum_{i<j<k<l}\det(z_i-z_l,z_j-z_l,z_k-z_l)^{50}\)',
     'all_330_summand_evaluations':evaluations,'evaluation':8,'per_block_degree_bound':50,
     'nonzero_highest_weight_proof':'GCT_FOUR_BLOCK_ROOT_AXIS_AND_WITNESS_26.md'},
 'boundary_negative_vector':{'s':5,'n':9,'d':4,'lambda':[15,9,6,6],
     'formula':r'\(\det(z_1-z_4,z_2-z_4,z_3-z_4)^6\sum_{i=1}^4(z_{i1}-\frac14\sum_jz_{j1})^3\)',
     'evaluation':str(negative_value),'tail_degree':21,'total_allowed_block_degree':20,
     'proof_status':'Factored explicit vector: symmetric, translation invariant, GL3-highest weight(9,6,6), each block degree<=9, nonzero. Every monomial has an individual degree>5 by total21>20. Full matrix control is separate.'},
 'permanent_multiplicity':'unknown','finite_checks_do_not_prove_uniform_theorem':True,
 'helper':{'path':str(helper),'bytes':helper.stat().st_size,'sha256':sha256(helper.read_bytes()).hexdigest()},
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
out=R/'GCT_FOUR_BLOCK_ROOT_WITNESS_26.json';assert not out.exists()
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),
                  'checks':len(checks),'ambient_multiplicity':ambient,'threshold_minima':minima},indent=2))
