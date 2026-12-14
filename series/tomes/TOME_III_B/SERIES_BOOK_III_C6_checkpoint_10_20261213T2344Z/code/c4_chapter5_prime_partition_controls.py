#!/usr/bin/env python3
"""Bounded exact controls of the elementary prime-order construction."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sympy as sp
B=Path(__file__).resolve().parents[1]
D=B/'records/C4_root/chapter5_outer_converse/prime_controls'
assert not D.exists()
def valuation(a,p):
    n=0
    while a%p==0:a//=p;n+=1
    return n
cases=[]
for q in [2,3,4,5,7,9]:
    for ell in [2,3,5]:
        for n in range(2,7):
            if (ell-1)*ell**(n-1)*float(sp.log(q,2))>36:continue
            x=q**(ell**(n-1));a=sum(x**j for j in range(ell))
            factors={int(p):int(e) for p,e in sp.factorint(a).items()}
            assert sp.prod(p**e for p,e in factors.items())==a
            assert a>ell and valuation(a,ell)<=1
            eligible=sorted(p for p in factors if p!=ell)
            assert eligible
            orders={str(p):int(sp.n_order(q,p)) for p in eligible}
            assert all(o==ell**n for o in orders.values())
            r=eligible[0]
            determinants=[]
            for g in [1,2,3,4,6,9,16,25]:
                actual=int(sp.n_order(pow(q,g,r),r))
                expected=ell**max(n-valuation(g,ell),0)
                assert actual==expected
                determinants.append({'dimension':g,'actual_determinant_order':actual,'predicted_order':expected})
            cases.append({'q':q,'ell':ell,'n':n,'cyclotomic_value':a,'factorization':factors,
                'selected_prime':r,'selected_order':orders[str(r)],'all_eligible_orders':orders,
                'side':'included' if n%2==0 else 'complementary','determinant_controls':determinants})
for q in {x['q'] for x in cases}:
    current=[x for x in cases if x['q']==q]
    assert len({x['selected_prime'] for x in current})==len(current)
negative=[]
for q in [3,7,31]:
    ell,n=2,1;a=q+1;factors={int(p):int(e) for p,e in sp.factorint(a).items()}
    assert set(factors)=={2}
    negative.append({'q':q,'ell':ell,'n':n,'cyclotomic_value':a,'factorization':factors,
        'failed_claim':'There is a prime divisor different from ell without the n>=2 hypothesis.',
        'failure_observed':True})
D.mkdir(parents=True)
data={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','library':'SymPy '+sp.__version__,
    'arithmetic':'Exact factorization and multiplicative orders, independent of any curve or section model.',
    'cases':cases,'invalid_exponent_controls':negative,'claims_infinite_faithfulness_from_finite_cases':False,
    'computes_exceptional_points':False,'decides_open_converse':False}
p=D/'EXACT_RESULTS.json';p.write_text(json.dumps(data,indent=2)+'\n')
rec={'at_utc':datetime.now(timezone.utc).isoformat(),'identity':data['identity'],
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'output_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'positive_cases':len(cases),
    'determinant_checks':8*len(cases),'invalid_n1_controls':len(negative),
    'scope':'Exact finite positive and falsifying boundary controls only; the infinite construction requires the written proof.',
    'new_independent_proof_credit':0,'movement_credit':0}
(D/'RECEIPT.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec,indent=2))
