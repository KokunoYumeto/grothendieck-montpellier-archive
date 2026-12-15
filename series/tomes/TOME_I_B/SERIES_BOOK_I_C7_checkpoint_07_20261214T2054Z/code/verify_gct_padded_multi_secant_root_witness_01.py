#!/usr/bin/env python3
"""Root witness for the proposed padded multi-secant bound.

Reuses root's already independent cycle-index and filter routines. Written after
reading author INITIAL statements/proof and claimed answer, before author code.
Root supplied the geometric candidate, hence no independent discovery is claimed.
This is a targeted finite computation, not an independent discovery or a proof
of the uniform theorem.
"""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
from math import comb
import importlib.util
import json

B = Path(__file__).resolve().parents[1]
source = B/'code/verify_gct_degree_ten_root_candidate_01.py'
spec = importlib.util.spec_from_file_location('root_gct_exact', source)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
m, n, d = 300, 4708, 15
lam = (69921, 590, 94, 15)
mu = (3801, 590, 94, 15)
first, s, a, b = lam
half_q = h.ceildiv(d,2)
q = 6
r = h.ceildiv(d,q)

def chow(k):
    N = h.ceildiv(comb(k+3,3),4)
    R = 3*(k-1)
    return R*(1+(k-1)*N)-N+1

padded_table = {j: 1+h.ceildiv(d,j)*(max(s,chow(j))-1) for j in range(6,d+1)}
new_bound = min(padded_table.values())
inner_degree = max(s,chow(q))
npar, npar_table = h.Npar(m)
Ts = {str(j): h.T(m,j,lam[j-1]) for j in (2,3,4)}
t = first-d*(n-m)
b2 = 2+(m-1)//h.ceildiv(d,2)
C = 1+(s-1)*h.ceildiv(min(d,(s+a+b)//2),2)
Bnum = m*d-s
c = max(b,h.Q(m)+1)
u = min(s,Bnum-c-4)
St = min(Bnum,u+a+b)
M = 1+(u-1)*h.ceildiv(min(d,St//2),2)
checks = {
    'm_at_least_17': m>=17,
    'n_at_least_m': n>=m,
    'dimension_strict': n*n>2*m*m-m+1,
    'degree_at_least_11': d>=11,
    'partition_size': sum(lam)==n*d,
    'partition_four_rows': len(lam)==4 and all(lam[i]>=lam[i+1] for i in range(3)),
    'below_Npar': n<npar,
    'fourth_row_at_least_4': b>=4,
    'third_row_above_Qn': a>=h.Q(n)+1,
    'below_each_T': all(n<x[0] for x in Ts.values()),
    'padding_t_at_least_4': t>=4,
    'padding_t_plus_b': t+b>=h.Q(m)+5,
    'padding_combined': t>=4+max(b2-a,0)+max(h.Q(m)+1-b,0),
    'below_centered': n<C,
    'below_previous_Chow_bound': n<chow(d),
    'branch_c_at_most_a': c<=a,
    'branch_u_at_least_a': u>=a,
    'below_branch_centered': m<M,
    'branch_size': sum(mu)==m*d,
    'branch_partition': all(mu[i]>=mu[i+1] for i in range(3)),
    'horizontal_strip': all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3]>=0,
    'branch_lower_rows': mu[3]>=4 and mu[2]>=h.Q(m)+1,
    'branch_exact_box': a<=mu[1]<=s and c<=mu[2]<=a and 4<=mu[3]<=b and m*d-first<=sum(mu[1:])<=Bnum,
    'below_half_degree_Chow_bound': n<chow(half_q),
    'new_chow_scope': q>=6 and inner_degree>=chow(q),
    'new_secant_scope': d<=r*q,
    'highest_weight_support': s<=inner_degree,
    'new_bound_excludes': n>=new_bound,
    'new_bound_exact_boundary': n==1+r*(inner_degree-1),
    'displayed_parameters_minimize': new_bound==padded_table[q],
}
assert all(checks.values()), checks
mult, terms = h.multiplicity(d,n,lam)
assert mult == 1795011635247529428948699893050743889
assert len(list(h.partitions(d)))==176 and len(terms)==24
initial = B/'records/independent/GCT_PADDED_MULTI_SECANT_REVIEW_14/INITIAL.md'
result = {
    'verified_at_utc': datetime.now(timezone.utc).isoformat(),
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
    'reasoning_effort': 'not exposed; not inferred',
    'status': 'PASS',
    'scope': 'Finite strictness witness for a proposed tenth GCT reduction, after the still-candidate ninth; no central admission.',
    'exposure': 'Root had read the author INITIAL and knew the claimed multiplicity. Author mathematical code had not been opened. Routines reused from root own previous coefficient proof and code.',
    'initial_sha256': sha256(initial.read_bytes()).hexdigest(),
    'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    'helper_code_sha256': sha256(source.read_bytes()).hexdigest(),
    'witness': {'m':m,'n':n,'d':d,'lambda':lam,'mu':mu},
    'checks': checks,
    'values': {'n_squared':n*n,'dimension_threshold':2*m*m-m+1,
               'Npar':npar,'Npar_table':npar_table,'Qm':h.Q(m),'Qn':h.Q(n),
               'T_minimizers':Ts,'t':t,'b2':b2,'C_star':C,
               'old_N_Chow':chow(d),'half_degree_bound':chow(half_q),
               'q':q,'r':r,'s':inner_degree,'new_bound':new_bound,
               'padded_bound_table':padded_table,
               'B':Bnum,'c':c,'u_star':u,'S_star':St,'M_star':M},
    'ambient_multiplicity':mult,
    'permanent_multiplicity': 'unknown; no positivity or zero value asserted',
    'alternant_terms':terms,
    'classes':176,
    'derivation': 'Cycle-index formula for h_15[h_4708], followed by the signed 24-term Weyl alternant. Every shifted tail has total at most 4708, so each cycle contributes the product of three unrestricted univariate partition coefficients. All arithmetic exact.',
    'central_admission':False,'strict_movement_added':0,
}
target = B/'records/GCT_PADDED_MULTI_SECANT_ROOT_WITNESS_01.json'
with target.open('x') as f:
    json.dump(result,f,ensure_ascii=False,indent=2); f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),
                  'ambient_multiplicity':mult,'checks':len(checks)}))
