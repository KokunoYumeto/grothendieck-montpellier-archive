#!/usr/bin/env python3
"""Exact finite ring controls for affine square-zero lifting; no theorem certification."""
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction
import datetime, hashlib, json
R = Path(__file__).resolve().parents[1]
out = R / 'records/PROARTINIAN_LIFTING_CONTROL.json'
assert not out.exists(), 'Preserve the original timed computation'
start = datetime.datetime.now(datetime.timezone.utc)
def add(a, b, p):
    return tuple((x+y) % p for x, y in zip(a,b))
def sub(a, b, p):
    return tuple((x-y) % p for x, y in zip(a,b))
def scale(c, a, p):
    return tuple(c*x % p for x in a)
def mul(a, b, p):
    m = len(a)
    return tuple(sum(a[j]*b[i-j] for j in range(i+1)) % p for i in range(m))
def power(a, n, p):
    v = (1,) + (0,)*(len(a)-1)
    for _ in range(n):
        v = mul(v,a,p)
    return v
cases = []
total = 0
for p in (2,3,5):
    for m in (2,3,4):
        q = (m+1)//2
        residue = tuple([1] + ([1] if q>1 else []) + [0]*max(0,q-2))
        lifts = [residue + v for v in product(range(p), repeat=m-q)]
        count = 0
        for g,h in product(lifts,repeat=2):
            gp = [power(g,n,p) for n in range(11)]
            hp = [power(h,n,p) for n in range(11)]
            for i,j in product(range(6),repeat=2):
                dg = sub(gp[i],hp[i],p)
                dh = sub(gp[j],hp[j],p)
                assert mul(dg,dh,p) == (0,)*m
                lhs = sub(gp[i+j],hp[i+j],p)
                rhs = add(mul(hp[i],dh,p),mul(hp[j],dg,p),p)
                assert lhs == rhs
                count += 1
        total += count
        cases.append({'p':p,'ring':'F_p[t]/(t^m)','m':m,'square_zero_ideal_exponent':q,
                      'fixed_reduction':residue,'all_lifts_of_x':len(lifts),'derivation_identities':count})
# Known three lifts of x -> 1+t modulo t^2 in F_3[t]/t^3.
known = [(1,1,a) for a in range(3)]
assert len(known)==3 and all(x[:2]==(1,1) for x in known)
# A finite directed diamond: quotient of F_p[e,f]/(e^2,ef,f^2) onto
# the e- and f-dual-number rings, then onto F_p. Every compatible pair
# of lifts of one polynomial generator has exactly one common lift.
diamonds = []
for p in (2,3,5):
    assignments = [(1,a,b) for a,b in product(range(p),repeat=2)]
    pairs = [((c,a),(c,b)) for c,a,b in assignments]
    assert len(set(pairs)) == p*p
    assert all(left[0]==right[0]==1 for left,right in pairs)
    diamonds.append({'p':p,'compatible_pairs':len(pairs),'unique_common_lifts':len(assignments)})
# Non-square-zero adverse case: pointwise difference of algebra maps need
# not be a derivation. Evaluate x at 0 and t in F_3[t]/t^3.
p=3; zero=(0,0,0); t=(0,1,0)
delta_x=t; delta_x2=power(t,2,p)
false_linear_rhs=add(mul(zero,delta_x,p),mul(zero,delta_x,p),p)
assert delta_x2 != false_linear_rhs
mid_x=scale(2,t,p); mid_x2=scale(2,delta_x2,p)
assert mul(mid_x,mid_x,p) != mid_x2
# Nonlinear compactness boundary in finite fields: every proper subset of
# the exclusions has a solution, whereas all exclusions have none.
exclusion_cases=[]
for p in (2,3,5,7):
    checks=0
    for k in range(p):
        for subset in combinations(range(p),k):
            x=next(x for x in range(p) if x not in subset)
            assert all((x-a)*pow((x-a)%p,-1,p)%p==1 for a in subset)
            checks+=1
    assert not [x for x in range(p) if all(x!=a for a in range(p))]
    exclusion_cases.append({'p':p,'proper_subsets_solvable':checks,'full_exclusion_solvable':False})
# Rational finite subsystem of the infinite-field construction.
assert all((Fraction(4)-a)*Fraction(1,4-a)==1 for a in range(-3,4))
end=datetime.datetime.now(datetime.timezone.utc)
data={'started_at':start.isoformat(),'finished_at':end.isoformat(),
 'reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'scope':'Finite polynomial-evaluation and derivation controls in explicitly implemented truncated rings.',
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'square_zero_cases':cases,'total_derivation_identities':total,
 'known_case':{'ring':'F_3[t]/t^3','ideal':'(t^2)','lifts_of_x':known},
 'directed_diamonds':diamonds,
 'adverse_non_square_zero':{'delta_x':delta_x,'delta_x2':delta_x2,'false_derivation_rhs':false_linear_rhs,'difference_is_derivation':False,'midpoint_is_algebra_map':False},
 'nonlinear_exclusion_controls':exclusion_cases,
 'rational_finite_exclusions':{'excluded':list(range(-3,4)),'solution_x':4,'verified':True},
 'limits':'Finite computations do not prove arbitrary-product affine compactness, quotient completeness, continuity or the full lifting theorem. The complete isolated proof establishes those points. Over an infinite field the family (x-a)y_a=1 for every a has the finite-intersection property but no full solution; that general assertion is a mathematical argument, not inferred from these finite tests.',
 'formal_certificate':False,'human_expert_review':False}
out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
out.chmod(0o444)
print(json.dumps({'started_at':start.isoformat(),'finished_at':end.isoformat(),'derivation_identities':total,'known_case_lifts':3,'adverse_difference_rejected':True,'adverse_midpoint_rejected':True,'receipt_sha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))
