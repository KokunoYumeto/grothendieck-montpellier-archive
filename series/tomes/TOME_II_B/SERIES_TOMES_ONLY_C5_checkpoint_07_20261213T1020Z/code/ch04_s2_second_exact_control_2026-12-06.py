"""Exact control for the second statement-only S2 attempt; no project imports."""
from itertools import combinations
import json
import sympy as sp

z, t = sp.symbols('z t')
d = 6
pairs = list(combinations(range(d), 2))
diagonal = [z] + [sp.Integer(1)] * 5
B = sp.Matrix([
    [sum(diagonal[i] for i in range(d) if i not in set(a) | set(b))
     if not set(a) & set(b) else 0 for b in pairs]
    for a in pairs
])
expected_det = -sp.Integer(1492992) * (z + 1)**5
expected_char = (-t+z+1)**5 * (-t**2+3*t*z+3*t+72) * (t**2+2*t*z+2*t-12)**4
actual_det = sp.factor(B.det())
actual_char = sp.factor(B.charpoly(t).as_expr())
assert sp.expand(actual_det-expected_det) == 0
assert sp.expand(actual_char-expected_char) == 0
positive = B.subs(z, 1)
failed = B.subs(z, -1)
assert positive.rank() == 15
assert failed.rank() == 10
assert sp.expand(positive.charpoly(t).as_expr() - (t-12)*(t+6)**5*(t-2)**9) == 0
assert sp.expand(failed.charpoly(t).as_expr() - t**5*(t**2-72)*(t**2-12)**4) == 0
print(json.dumps({
    'determinant':str(actual_det),
    'characteristic_polynomial':str(actual_char),
    'positive_control':{'z':1,'rank':15,'nullity':0,'inertia':[10,5,0]},
    'failed_control':{'z':-1,'sigma_5':-4,'rank':10,'nullity':5,'inertia':[5,5,5]},
    'all_exact_assertions_passed':True,
    'scope':'one paired exterior-degree-four block; inadmissible failure control only'
},indent=2))
