#!/usr/bin/env python3
"""Root strictness probe for the known square canonical bound, fully recorded.

Uses root's earlier cycle-index implementation. The scope includes stronger
pending three-row/four-block filters, so later admission cannot double count
an overlapping witness. This file does not admit any central gate.
"""
from pathlib import Path
from datetime import datetime, timezone
from math import comb
from hashlib import sha256
import importlib.util, json, sys
sys.dont_write_bytecode = True
B = Path(__file__).resolve().parents[1]
R = B / 'records'
helper = B / 'code/verify_gct_degree_ten_root_candidate_01.py'
spec = importlib.util.spec_from_file_location('root_old_cycles_square24', helper)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)

def brion(q):
    g = h.ceildiv(comb(q+3,3),4)
    return 3*(q-1)*(1+(q-1)*g)-g+1

def old_beta(q):
    return 6 if q == 5 else brion(q)

def new_beta(q):
    return min(old_beta(q),(q-1)**2)

def table(rho, beta):
    return [{'q':q,'r':h.ceildiv(d,q),'rho':rho,'seed':beta(q),
             's':max(rho,beta(q)),
             'threshold':1+h.ceildiv(d,q)*(max(rho,beta(q))-1)}
            for q in range(5,d+1)]

m,n,d = 170,250,11
lam = (2510,200,20,20)
mu = (1630,200,20,20)
first,b,a,c4 = lam
K = sum(lam[1:])
npar,nptable = h.Npar(m)
all_t = {}
for j in (2,3,4):
    terms=[]
    for p in range(j-1):
        q=j-2-p
        for u in range(lam[j-1]):
            v=lam[j-1]-1-u
            value=comb(m+p,p)*comb(5-j+u,u)+comb(m+q,q)*comb(5-j+v,v)-1
            terms.append({'p':p,'q':q,'u':u,'v':v,'value':value})
    all_t[str(j)]={'minimum':min(z['value'] for z in terms),'terms':terms}
t = first-d*(n-m)
b2 = 2+(m-1)//h.ceildiv(d,2)
center = 1+(b-1)*h.ceildiv(min(d,K//2),2)
box = m*d-b
c = max(c4,h.Q(m)+1)
u = min(b,box-c-4)
tailcap = min(box,u+a+c4)
branchcenter = 1+(u-1)*h.ceildiv(min(d,tailcap//2),2)
rhos = {'support':b,'tail':min(b,K//2),
        'border':min(b,K//2-int(K%2==0 and a>0)),
        'odd':min(b,K//2-int((K%2==0 and a>0) or (K%2==1 and c4>0)))}
rhos['next_even'] = min(b,K//2-(2 if K%2==0 and c4>0 else 1))
sigma3 = max(2,h.ceildiv(K-1,3),h.ceildiv(b-1,2))
sigma4 = max(2,h.ceildiv(b-1,2),h.ceildiv(b+a,3),h.ceildiv(K,4))
rhos['three_row'] = min(rhos['next_even'],sigma3)
rhos['four_block'] = min(rhos['three_row'],sigma4)
old_tables={name:table(rho,old_beta) for name,rho in rhos.items()}
new_tables={name:table(rho,new_beta) for name,rho in rhos.items()}
old_min={name:min(z['threshold'] for z in tab) for name,tab in old_tables.items()}
new_min={name:min(z['threshold'] for z in tab) for name,tab in new_tables.items()}
checks={
 'm_at_least_17':m>=17,'n_at_least_m':n>=m,'dimension':n*n>2*m*m-m+1,'d_at_least_11':d>=11,
 'lambda_partition':sum(lam)==n*d and all(lam[i]>=lam[i+1] for i in range(3)),
 'mu_partition':sum(mu)==m*d and all(mu[i]>=mu[i+1] for i in range(3)),
 'below_Npar':n<npar,'fourth_row':c4>=4,'third_row':a>=h.Q(n)+1,
 'below_all_T':all(n<z['minimum'] for z in all_t.values()),
 'all_T_minima_match_old_helper':all(all_t[str(j)]['minimum']==h.T(m,j,lam[j-1])[0] for j in (2,3,4)),
 'padding_t':t>=4,'padding_t_plus_fourth':t+c4>=h.Q(m)+5,
 'padding_combined':t>=4+max(b2-a,0)+max(h.Q(m)+1-c4,0),
 'below_centered':n<center,'below_full_degree_chow':n<brion(d),
 'branch_c_at_most_a':c<=a,'branch_u_at_least_a':u>=a,'branch_centered':m<branchcenter,
 'horizontal_strip':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3],
 'branch_lower_rows':mu[3]>=4 and mu[2]>=h.Q(m)+1,
 'branch_exact_box':a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4 and m*d-first<=sum(mu[1:])<=box,
 'ninth_filter':n<brion(h.ceildiv(d,2)),
 'multiplicity_inner_cap_safe':K+3<=n,
 **{'survives_old_'+name:n<value for name,value in old_min.items()},
 'square_excludes_even_with_original_support':new_min['support']<=n,
 'square_improves_support':new_min['support']<old_min['support'],
 'square_excludes_with_strongest_pending_detector':new_min['four_block']<=n,
 'strongest_old_minimum':old_min['four_block']==298,
 'new_minimum_with_original_support':new_min['support']==200,
 'new_minimum_with_strongest_pending_detector':new_min['four_block']==100,
 'three_row_and_four_block_agree_here':rhos['three_row']==rhos['four_block']==100,
}
assert all(checks.values()), {k:v for k,v in checks.items() if not v}
ambient,terms = h.multiplicity(d,n,lam)
assert ambient == 4838381482620535147
assert len(terms)==24 and sum(len(x['cycle_terms']) for x in terms)==1344
assert npar==2427
record={
 'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS exact witness against all old and stronger pending detector filters',
 'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, /root',
 'exposure':'Witness selected by root after reading the canonical square statement and deriving the pending four-block range. Uses the old root cycle-index helper. No independent discovery or separate new theorem attributed to this calculation.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},
 'checks':checks,
 'values':{'n_squared':n*n,'dimension_threshold':2*m*m-m+1,'K':K,'Npar':npar,'all_Npar_options':nptable,
           'all_T_options':all_t,'Qm':h.Q(m),'Qn':h.Q(n),'t':t,'b2':b2,'C_star':center,
           'box':box,'c':c,'u_star':u,'S_star':tailcap,'M_star':branchcenter,
           'B_d':brion(d),'B_half':brion(h.ceildiv(d,2)),
           'rhos':rhos,'sigma3':sigma3,'sigma4':sigma4,
           'all_old_threshold_options':old_tables,'all_new_threshold_options':new_tables,
           'old_threshold_minima':old_min,'new_threshold_minima':new_min},
 'ambient_multiplicity':ambient,'alternant_terms':terms,'signed_cycle_terms':1344,
 'permanent_multiplicity':'unknown',
 'canonical_square_source':'Suvrit Sra, The q-Foulkes problem III, v1, Theorem1.3 and sections2.1–2.2. Mixed human/AI provenance declared in the primary source.',
 'candidate_ranges_not_admitted_by_this_calculation':True,'central_admission':False,'strict_movement_added':0,
 'helper':{'path':str(helper),'bytes':helper.stat().st_size,'sha256':sha256(helper.read_bytes()).hexdigest()},
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
}
out=R/'GCT_SQUARE_BOUND_ROOT_WITNESS_24.json'
assert not out.exists()
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'checks':len(checks),
                  'old_threshold_minima':old_min,'new_threshold_minima':new_min,'ambient_multiplicity':ambient},indent=2))
