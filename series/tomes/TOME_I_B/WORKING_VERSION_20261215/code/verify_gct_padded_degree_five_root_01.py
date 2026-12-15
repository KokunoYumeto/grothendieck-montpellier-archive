#!/usr/bin/env python3
"""Root exact checks of the degree-five padded multi-secant supplement.

Written before reading the supplement's INITIAL, FINAL or mathematical code.
The theorem and the d=11 witness were supplied by root, and the d=15 witness
and earlier author's proof/code were already known. This is targeted verification,
not an independent discovery. The cycle-index routines are root's earlier code.
"""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
from math import comb
import importlib.util
import json

B = Path(__file__).resolve().parents[1]
helper = B / 'code/verify_gct_degree_ten_root_candidate_01.py'
spec = importlib.util.spec_from_file_location('gct_root_old_exact', helper)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)

def chow(q):
    nc = h.ceildiv(comb(q+3, 3), 4)
    rr = 3 * (q-1)
    return rr * (1 + (q-1)*nc) - nc + 1

def beta(q):
    assert q >= 5
    return 6 if q == 5 else chow(q)

def verify(m, n, d, lam, mu, expected):
    first, s, a, b = lam
    npar, npar_table = h.Npar(m)
    ts = {str(j): h.T(m, j, lam[j-1]) for j in (2,3,4)}
    t = first - d*(n-m)
    b2 = 2 + (m-1)//h.ceildiv(d,2)
    centered = 1 + (s-1)*h.ceildiv(min(d,(s+a+b)//2),2)
    branch_size = m*d-s
    c = max(b,h.Q(m)+1)
    u = min(s,branch_size-c-4)
    tail = min(branch_size,u+a+b)
    branch_centered = 1+(u-1)*h.ceildiv(min(d,tail//2),2)
    table = {j: 1+h.ceildiv(d,j)*(max(s,beta(j))-1) for j in range(5,d+1)}
    bound = min(table.values())
    old_table = {j: table[j] for j in range(6,d+1)}
    q=5
    r=h.ceildiv(d,q)
    inner=max(s,beta(q))
    predicates = {
        'm_at_least_17':m>=17,
        'n_at_least_m':n>=m,
        'strict_dimension':n*n>2*m*m-m+1,
        'degree_at_least_11':d>=11,
        'partition_size':sum(lam)==n*d,
        'partition_four_rows':len(lam)==4 and all(lam[i]>=lam[i+1] for i in range(3)),
        'below_parameter_bound':n<npar,
        'fourth_row_at_least_4':b>=4,
        'third_row_above_Qn':a>=h.Q(n)+1,
        'below_all_T':all(n<v[0] for v in ts.values()),
        'padding_t_at_least_4':t>=4,
        'padding_sum':t+b>=h.Q(m)+5,
        'padding_combined':t>=4+max(b2-a,0)+max(h.Q(m)+1-b,0),
        'below_centered_bound':n<centered,
        'below_full_degree_Chow_bound':n<chow(d),
        'branch_c_at_most_a':c<=a,
        'branch_u_at_least_a':u>=a,
        'below_branch_centered_bound':m<branch_centered,
        'branch_size':sum(mu)==m*d,
        'branch_partition':all(mu[i]>=mu[i+1] for i in range(3)),
        'horizontal_strip':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3]>=0,
        'branch_lower_rows':mu[3]>=4 and mu[2]>=h.Q(m)+1,
        'exact_branch_box':a<=mu[1]<=s and c<=mu[2]<=a and 4<=mu[3]<=b and m*d-first<=sum(mu[1:])<=branch_size,
        'below_half_degree_Chow_bound':n<chow(h.ceildiv(d,2)),
        'seed_five_numeric_scope':inner>=6,
        'secant_degree_scope':d<=r*q,
        'highest_weight_support_scope':s<=inner,
        'padded_determinant_size_scope':n>=1+r*(inner-1),
        'new_gate_excludes':n>=bound,
        'degree_five_is_minimizer':bound==table[5],
    }
    assert all(predicates.values()),predicates
    multiplicity, terms=h.multiplicity(d,n,lam)
    assert multiplicity==expected
    return {
        'witness':dict(m=m,n=n,d=d,lambda_partition=lam,mu=mu),
        'predicates':predicates,
        'values':dict(Npar=npar,Npar_table=npar_table,Qm=h.Q(m),Qn=h.Q(n),T_minimizers=ts,
                      t=t,b2=b2,C_star=centered,B=branch_size,c=c,u_star=u,S_star=tail,
                      M_star=branch_centered,full_degree_bound=chow(d),half_degree_bound=chow(h.ceildiv(d,2)),
                      q=q,r=r,s=inner,H5=bound,H5_table=table,H6=min(old_table.values()),H6_table=old_table),
        'ambient_multiplicity':multiplicity,'alternant_terms':terms,
        'cycle_classes':len(list(h.partitions(d))),
        'permanent_multiplicity':'unknown; no value or positivity asserted',
    }

w11=verify(150,1569,11,(16933,263,53,10),(1324,263,53,10),17948594672198410475317)
w15=verify(300,4708,15,(69921,590,94,15),(3801,590,94,15),1795011635247529428948699893050743889)
assert w11['values']['H5']==787 and w11['values']['H6']==3139
assert w11['witness']['n']<w11['values']['H6']
assert w15['values']['H5']==1768 and w15['values']['H6']==4708
record={
    'verified_at_utc':datetime.now(timezone.utc).isoformat(),
    'status':'PASS','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
    'reasoning_effort':'not exposed; not inferred',
    'scope':'Targeted finite strictness controls for the single candidate GCT10; no central admission.',
    'exposure':'Root supplied q=5 improvement and d=11 witness. Prior q>=6 INITIAL/FINAL and code were already read. No author q=5 supplement or mathematical code read before this program was written.',
    'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
    'helper_sha256':sha256(helper.read_bytes()).hexdigest(),
    'witnesses':[w11,w15],
    'total_signed_cycle_contributions':24*(56+176),
    'derivation':'Exact cycle index for h_d[h_n] and the 24-term Weyl alternant. Stable-tail coefficients are products of three restricted partition counts for each cycle class. The imported seed theorem is not certified by this finite program.',
    'central_admission':False,'strict_movement_added':0,
}
target=B/'records/GCT_PADDED_DEGREE_FIVE_ROOT_WITNESS_01.json'
with target.open('x') as f:
    json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),
                  'checks':sum(len(w['predicates']) for w in record['witnesses']),
                  'signed_cycle_contributions':record['total_signed_cycle_contributions']}))
