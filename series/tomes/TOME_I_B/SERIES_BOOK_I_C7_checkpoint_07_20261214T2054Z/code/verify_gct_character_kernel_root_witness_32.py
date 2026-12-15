#!/usr/bin/env python3
"""Exact character-kernel majorant and a strict third-border witness.

The earlier root character definitions are reused, never their main scenario.
The majorant is computed by Weyl coefficient extraction from the two actual
invariant modules. Positivity of the majorant is NOT a kernel certificate.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
from fractions import Fraction
from collections import Counter
from itertools import permutations
from functools import lru_cache
from math import comb, factorial, prod
import json, sys
sys.dont_write_bytecode = True
B = Path(__file__).resolve().parents[1]
R = B / 'records'
previous = B / 'code/verify_gct_four_block_root_witness_26.py'
previous_text = previous.read_text()
prefix = previous_text.split('\nm,n,d=56,80,11;', 1)[0]
assert len(prefix) < len(previous_text)
ns = {'__file__': str(previous), '__name__': 'root_character_definitions_only'}
exec(compile(prefix, str(previous), 'exec'), ns)
h = ns['h']
character = ns['standard_character']
brion = ns['brion']
beta = ns['beta_square']

def binding(path):
    return {'path': str(path), 'bytes': path.stat().st_size,
            'sha256': sha256(path.read_bytes()).hexdigest()}

class_data = {}
weight_data = {}

@lru_cache(None)
def class_series(size, standard, cap):
    rows = []
    for cycles in h.partitions(size):
        counts = Counter(cycles)
        z = prod(c**v * factorial(v) for c, v in counts.items())
        coeff = [1] + [0] * cap
        for cycle in cycles:
            for k in range(cycle, cap + 1):
                coeff[k] += coeff[k-cycle]
        if standard:
            coeff = [coeff[k] - (coeff[k-1] if k else 0)
                     for k in range(cap + 1)]
        rows.append({'cycles': cycles, 'z': z, 'series': coeff})
    assert sum(Fraction(1, row['z']) for row in rows) == 1
    key = f'{size}:{int(standard)}:{cap}'
    class_data[key] = rows
    return rows

@lru_cache(None)
def invariant_weight(size, standard, weight, cap):
    if min(weight) < 0:
        return 0
    terms = []
    for row in class_series(size, standard, cap):
        numerator = prod(row['series'][k] for k in weight)
        terms.append({'cycles': row['cycles'], 'numerator': numerator,
                      'denominator': row['z']})
    value = sum(Fraction(t['numerator'], t['denominator']) for t in terms)
    assert value.denominator == 1 and value >= 0
    key = f'{size}:{int(standard)}:{weight}:{cap}'
    weight_data[key] = {'size': size, 'standard': standard, 'weight': weight,
                        'cap': cap, 'all_class_terms': terms, 'value': int(value)}
    return int(value)

def compositions3(total):
    for x in range(total + 1):
        for y in range(total - x + 1):
            yield (x, y, total - x - y)

def four_block_majorant(d, nu, s):
    """All Weyl terms for c=4; other cardinals excluded with explicit proofs."""
    K = sum(nu)
    assert d >= 4 and nu[0] <= 2*s + 1 and nu[0] + nu[1] <= 3*s
    assert 5*s + 1 > K
    cap = max(nu) + 2
    max_outer = K - (4*s + 1)
    rho = (2, 1, 0)
    result = 0
    all_terms = []
    for p in permutations(range(3)):
        sign = (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        weight = tuple(nu[i] + rho[i] - rho[p[i]] for i in range(3))
        contributions = []
        coefficient = 0
        for j in range(max_outer + 1):
            for outside in compositions3(j):
                inside = tuple(weight[i] - outside[i] for i in range(3))
                left = invariant_weight(4, True, inside, cap)
                right = invariant_weight(d-4, False, outside, max(0, max_outer))
                contribution = left * right
                coefficient += contribution
                contributions.append({'outside_degree': j, 'inside_weight': inside,
                    'outside_weight': outside, 'inside_invariant_weight': left,
                    'outside_invariant_weight': right, 'product': contribution})
        result += sign * coefficient
        all_terms.append({'permutation': p, 'sign': sign, 'weyl_weight': weight,
            'all_convolution_terms': contributions, 'weight_coefficient': coefficient,
            'signed_coefficient': sign * coefficient})
    assert result >= 0
    branches = [
        {'c': 2, 'zero_reason': 'S2 forces even internal degree >=2s+2, but a one-axis factor in S_nu has degree at most nu1',
         'minimum_even_degree': 2*s+2, 'axis_degree_bound': nu[0], 'value': 0},
        {'c': 3, 'zero_reason': 'Two-axis factor degree is at most nu1+nu2',
         'minimum_degree': 3*s+1, 'axis_degree_bound': nu[0]+nu[1], 'value': 0},
        {'c': 4, 'minimum_degree': 4*s+1, 'maximum_outside_degree': max_outer,
         'all_six_weyl_terms': all_terms, 'value': result}]
    branches += [{'c': c, 'minimum_degree': c*s+1, 'total_degree': K,
                  'zero_reason': 'minimum_degree_exceeds_total', 'value': 0}
                 for c in range(5, d+1)]
    return {'d': d, 'nu': nu, 's': s, 'all_cardinality_branches': branches,
            'majorant': result, 'positive_majorant_is_not_actual_kernel': True}

m, n, d = 54, 78, 11
lam = (699, 53, 53, 53)
mu = (435, 53, 53, 53)
L, b, a, c4 = lam
K = b+a+c4
t = L-d*(n-m)
ambient, ambient_classes, identity_dimension = character(d, lam[1:])
b4, b4_classes, b4_dimension = character(4, lam[1:])
majorants = [four_block_majorant(d, lam[1:], s) for s in (38, 39, 40)]
assert majorants[0]['majorant'] > 0
assert majorants[1]['majorant'] == majorants[2]['majorant'] == 0
tau = 39
npar, nptable = h.Npar(m)
T = {}
for j in (2, 3, 4):
    options = []
    for p in range(j-1):
        q = j-2-p
        for u0 in range(lam[j-1]):
            v0 = lam[j-1]-1-u0
            value = comb(m+p,p)*comb(5-j+u0,u0) + comb(m+q,q)*comb(5-j+v0,v0)-1
            options.append({'p':p, 'q':q, 'u':u0, 'v':v0, 'value':value})
    T[str(j)] = {'minimum': min(x['value'] for x in options), 'all_options': options}
b2 = 2+(m-1)//h.ceildiv(d,2)
C = 1+(b-1)*h.ceildiv(min(d,K//2),2)
box = m*d-b
c = max(c4,h.Q(m)+1)
u = min(b,box-c-4)
S = min(box,u+a+c4)
M = 1+(u-1)*h.ceildiv(min(d,S//2),2)
sigma3 = max(2,h.ceildiv(K-1,3),h.ceildiv(b-1,2))
sigma4 = max(2,h.ceildiv(b-1,2),h.ceildiv(b+a,3),h.ceildiv(K,4))
epsilon = int(K%4==1 and b4==0)
sigma4plus = max(2,h.ceildiv(b-1,2),h.ceildiv(b+a,3),h.ceildiv(K,4)-epsilon)
odd_shift = int((K%2==0 and a>0) or (K%2==1 and c4>0))
even_shift = 2 if K%2==0 and c4>0 else odd_shift
rhos = {'support':b, 'tail':min(b,K//2),
        'border':min(b,K//2-int(K%2==0 and a>0)),
        'odd':min(b,K//2-odd_shift), 'next_even':min(b,K//2-even_shift)}
rhos['three_row'] = min(rhos['next_even'],sigma3)
rhos['four_block'] = min(rhos['three_row'],sigma4)
rhos['first_border'] = min(rhos['four_block'],sigma4plus)
rhos['character_kernel'] = min(rhos['first_border'],tau)
tables = {name:[{'q':q, 'r':h.ceildiv(d,q), 'rho':rho, 'seed':beta(q),
    's':max(rho,beta(q)), 'threshold':1+h.ceildiv(d,q)*(max(rho,beta(q))-1)}
    for q in range(5,d+1)] for name,rho in rhos.items()}
minima = {name:min(x['threshold'] for x in table) for name,table in tables.items()}
checks = {
 'm_at_least17':m>=17, 'n_at_least_m':n>=m, 'dimension':n*n>2*m*m-m+1, 'd_at_least11':d>=11,
 'lambda_partition':sum(lam)==n*d and all(lam[i]>=lam[i+1] for i in range(3)),
 'mu_partition':sum(mu)==m*d and all(mu[i]>=mu[i+1] for i in range(3)),
 'Npar':n<npar, 'T_all':all(n<row['minimum'] for row in T.values()),
 'T_helper_agrees':all(h.T(m,j,lam[j-1])[0]==T[str(j)]['minimum'] for j in (2,3,4)),
 'fourth_row':c4>=4, 'third_row':a>=h.Q(n)+1, 't':t>=4,
 'padding_t_fourth':t+c4>=h.Q(m)+5,
 'padding_combined':t>=4+max(b2-a,0)+max(h.Q(m)+1-c4,0),
 'center':n<C, 'branch_c':c<=a, 'branch_u':u>=a, 'branch_center':m<M,
 'horizontal_strip':all(lam[i]>=mu[i]>=lam[i+1] for i in range(3)) and lam[3]>=mu[3],
 'branch_box':a<=mu[1]<=b and c<=mu[2]<=a and 4<=mu[3]<=c4 and m*d-L<=sum(mu[1:])<=box,
 'branch_lower_rows':mu[3]>=4 and mu[2]>=h.Q(m)+1,
 'full_degree_B':n<brion(d), 'half_degree_B':n<brion(h.ceildiv(d,2)),
 'cap_lemma_both_parameters':min(m,n)>=b, 'old_sufficient_cap_not_used':n<K,
 **{'survives_square_'+name:n<value for name,value in minima.items() if name!='character_kernel'},
 'odd_rectangle':b==a==c4 and a%2==1,
 'first_part':a<=2*tau+1, 'two_parts':2*a<=3*tau, 'third_border':K==4*tau+3,
 'u38_positive':majorants[0]['majorant']>0, 'u39_zero':majorants[1]['majorant']==0,
 'u40_zero':majorants[2]['majorant']==0, 'b4_zero':b4==0,
 'old_four_and_first_border':sigma4==sigma4plus==40,
 'old_four_threshold':minima['four_block']==minima['first_border']==79,
 'new_threshold':minima['character_kernel']==77, 'new_exclusion':n>=77,
 'ambient_positive':ambient>0,
}
assert all(checks.values()), {k:v for k,v in checks.items() if not v}

# Complete finite sign-multiplicity control for complementary partitions of size <=2.
sign_controls = []
for delta in [(0,0,0),(1,0,0),(2,0,0),(1,1,0)]:
    _, rows, _ = character(4,delta)
    terms = []
    for row in rows:
        sign = (-1)**(4-len(row['cycles']))
        terms.append({'cycles':row['cycles'], 'z':row['z'], 'trace':row['trace'],
                      'sign':sign, 'contribution':str(Fraction(sign*row['trace'],row['z']))})
    value = sum(Fraction(t['contribution']) for t in terms)
    assert value == 0
    sign_controls.append({'delta':delta, 'all_five_class_terms':terms, 'sign_multiplicity':0})

record = {
 'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS exact candidate and kernel majorant; no admission',
 'exposure':'Root32 proof was sealed before its statement packet and before all new numeric outputs. Reader32 has only that packet and inherited older context. This program is written after reading FINAL28 proofs and its earlier two witnesses; it reuses root26 character definitions. No reader32 proof, implementation, or result has been received.',
 'witness':{'m':m,'n':n,'d':d,'lambda':lam,'mu':mu}, 'checks':checks,
 'values':{'n_squared':n*n,'dimension_threshold':2*m*m-m+1,'K':K,'Npar':npar,
   'all_Npar_options':nptable,'T':T,'Qm':h.Q(m),'Qn':h.Q(n),'t':t,'b2':b2,
   'C_star':C,'box':box,'c':c,'u_star':u,'S_star':S,'M_star':M,
   'B_d':brion(d),'B_half':brion(h.ceildiv(d,2)),'sigma3':sigma3,'sigma4':sigma4,
   'sigma4plus':sigma4plus,'tau_d':tau,'rhos':rhos,'all_threshold_options':tables,'threshold_minima':minima},
 'ambient_multiplicity':ambient,'all_56_S11_class_contributions':ambient_classes,
 'S11_identity_dimension':identity_dimension,'b4':b4,'all_five_S4_class_contributions':b4_classes,
 'S4_identity_dimension':b4_dimension,'kernel_majorants':majorants,
 'all_character_series':class_data,'all_invariant_weight_calculations':weight_data,
 'sign_controls':sign_controls,'tau_minimality':'u38>0 and u39=0 plus monotonicity of actual source modules; no assertion about an actual kernel at s=38',
 'program':binding(Path(__file__)), 'proof':binding(R/'GCT_CHARACTER_KERNEL_ROOT_PRECOMPARISON_32.md'),
 'reused_character_program':{**binding(previous),'prefix_sha256':sha256(prefix.encode()).hexdigest(),'only_definitions_prefix_executed':True},
 'helper':binding(ns['helper']),'central_admission':False,'strict_movement_added':0,
 'permanent_multiplicity':'unknown','same_four_block_investigation_to_be_bundled_before_any_admission':True,
}
out = R/'GCT_CHARACTER_KERNEL_ROOT_WITNESS_32.json'
assert not out.exists()
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
out.chmod(0o444)
print(json.dumps({'path':str(out),'bytes':out.stat().st_size,'sha256':sha256(out.read_bytes()).hexdigest(),
 'ambient':ambient,'checks':len(checks),'u':{x['s']:x['majorant'] for x in majorants},
 'thresholds':minima,'Npar':npar,'T':{k:v['minimum'] for k,v in T.items()}},indent=2))
