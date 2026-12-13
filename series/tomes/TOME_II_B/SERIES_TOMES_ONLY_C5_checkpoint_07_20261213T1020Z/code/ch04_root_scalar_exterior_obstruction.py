#!/usr/bin/env python3
"""Independent exact exterior computation from the stated paired basis.

The commuting square-zero pair generators embed in the full exterior
algebra on sixteen vectors. This tests the proposed explicit obstruction,
not admissible product factorization or the full S2 statement.
"""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations
from collections import defaultdict
from math import comb
import json,hashlib

def add(*terms):
    result=defaultdict(int)
    for scalar,form in terms:
        for mask,c in form.items():result[mask]+=scalar*c
    return {mask:c for mask,c in result.items() if c}

def wedge(a,b):
    result=defaultdict(int)
    for x,c in a.items():
        for y,d in b.items():
            if not x&y:result[x|y]+=c*d
    return {mask:c for mask,c in result.items() if c}

def power(a,n):
    result={0:1}
    for _ in range(n):result=wedge(result,a)
    return result

root=Path(__file__).resolve().parents[1]
U={1<<i:1 for i in range(4)};V={1<<i:1 for i in range(4,8)}
h=add((1,U),(1,V))
weights=[36,27,22,27,36]
Xi={sum(1<<i for i in I):weights[sum(i<4 for i in I)] for I in combinations(range(8),4)}
alpha=add((5,power(U,2)),(-8,wedge(U,V)),(5,power(V,2)))
primitive=wedge(wedge(Xi,h),alpha)
square=wedge(Xi,power(alpha,2))
assert primitive=={}
assert square=={255:-10368}
positive=wedge(Xi,power(h,4));assert positive=={255:41472}
binary=[1,12,22,12,1]
assert all(36*binary[a]==weights[a]*comb(4,a)*comb(4,4-a)for a in range(5))
# A coefficient perturbation must detect failure of the primitive equation.
wrong=add((6,power(U,2)),(-8,wedge(U,V)),(5,power(V,2)))
assert wedge(wedge(Xi,h),wrong)
record={'utc':datetime.now(timezone.utc).isoformat(),'root_derivation_sha256':hashlib.sha256((root/'records/derivations/ch04_root_higher_quaternionic_gate_before_source_comparison.md').read_bytes()).hexdigest(),'dimensions':{'quaternionic':8,'complex':16,'residual':4,'exterior_degree':4},'Xi_coefficients_by_first_group_count':weights,'Xi_monomials':len(Xi),'alpha_coefficients':[5,-8,5],'Xi_h_alpha_zero':True,'primitive_square':-10368,'P_Xi_h':41472,'polarization_coefficients_exact':True,'negative_control_perturbed_alpha_detected':True,'admissible_product_factorization_asserted':False,'scope':'Exact exterior identities only; full scalar hyperbolicity requires the stated classical stability inputs; this is not an S2 counterexample.'}
out=root/'records/CH04_ROOT_SCALAR_EXTERIOR_OBSTRUCTION.json'
with out.open('x')as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps(record,indent=2))
