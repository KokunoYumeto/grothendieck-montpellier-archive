"""Exact discriminant controls from coefficient, determinant and chart definitions.

Run with Python 3 and SymPy.  The 15 by 15 degree-four Macaulay matrix
checks the three quadratic partials; its 3 by 3 extraneous minor is
divided in characteristic zero before any reduction.  The assertions
are computational controls, not proofs of the universal content theorem.
"""
from datetime import datetime, timezone
from itertools import permutations
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sympy as sp

x, y, z, lam = sp.symbols("x y z lam")
a, b, c, u, v, t = sp.symbols("a b c u v t")
variables = (x, y, z)
q = a*x*x + b*y*y + c*z*z + u*x*y + v*x*z + t*y*z
hessian = sp.Matrix([[sp.diff(q, vi, vj) for vj in variables] for vi in variables])

def permutation_sign(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))

determinant = sp.expand(sum(permutation_sign(p)*sp.prod(hessian[i,p[i]] for i in range(3))
                           for p in permutations(range(3))))
assert determinant == sp.expand(hessian.det())
coefficients = sp.Poly(determinant, a,b,c,u,v,t).coeffs()
content = reduce(gcd, (abs(int(cc)) for cc in coefficients))
assert content == 2
divided = sp.expand(determinant / content)
assert divided == 4*a*b*c - a*t*t - b*v*v - c*u*u + u*v*t
conic_special = divided.subs({a:1,b:0,c:0,u:0,v:0,t:1})
assert conic_special == -1

def projective_critical_charts(form, prime):
    equations = [form] + [sp.diff(form, variable) for variable in variables]
    outputs = []
    for chart in variables:
        others = [variable for variable in variables if variable != chart]
        equations_in_chart = [equation.subs(chart, 1) for equation in equations]
        ideal = sp.groebner(equations_in_chart, *others, modulus=prime)
        outputs.append([str(poly.as_expr()) for poly in ideal.polys])
    return outputs

conic_charts = projective_critical_charts(x*x+y*z, 2)
assert conic_charts == [["1"], ["1"], ["1"]]
singular_conic = x*x
assert singular_conic.subs({x:0,y:1,z:0}) == 0
assert all(int(sp.diff(singular_conic, var).subs({x:0,y:1,z:0})) % 2 == 0
           for var in variables)
assert divided.subs({a:1,b:0,c:0,u:0,v:0,t:0}) == 0

monomials = [(i,j,4-i-j) for i in range(4,-1,-1) for j in range(4-i,-1,-1)]
def monomial(exponents):
    return sp.prod(variable**power for variable,power in zip(variables,exponents))

def quadratic_resultant(form):
    partials = [sp.diff(form, variable) for variable in variables]
    rows = []
    for exponent in monomials:
        owner = next(i for i,power in enumerate(exponent) if power >= 2)
        multiplier = list(exponent)
        multiplier[owner] -= 2
        row_polynomial = sp.Poly(sp.expand(monomial(multiplier)*partials[owner]), *variables)
        rows.append([row_polynomial.coeff_monomial(monomial(target)) for target in monomials])
    matrix = sp.Matrix(rows)
    nonreduced = [i for i, exponent in enumerate(monomials)
                  if sum(power >= 2 for power in exponent) >= 2]
    numerator = sp.factor(matrix.det())
    denominator = sp.factor(matrix.extract(nonreduced,nonreduced).det())
    if denominator == 0:
        raise ValueError("This coordinate chart has zero Macaulay denominator")
    return numerator, denominator, sp.cancel(numerator / denominator)

fermat_numerator, fermat_denominator, fermat_resultant = quadratic_resultant(lam*(x**3+y**3+z**3))
assert fermat_numerator == 3**15*lam**15
assert fermat_denominator == 3**3*lam**3
assert fermat_resultant == 3**12*lam**12
fermat_divided = sp.cancel(fermat_resultant/3**3)
assert fermat_divided == 3**9*lam**12
assert fermat_divided.subs(lam,2) != 2**6*fermat_divided.subs(lam,1)

# The AVT coefficients (1.6) at the Fermat cubic are 0,0,9,0,-27.
a1,a2,a3,a4,a6 = 0,0,9,0,-27
b2 = a1*a1 + 4*a2
b4 = 2*a4 + a1*a3
b6 = a3*a3 + 4*a6
b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
c4 = b2*b2 - 24*b4
c6 = -b2**3 + 36*b2*b4 - 216*b6
delta = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
assert 1728*delta == c4**3 - c6*c6
assert delta == -3**9 and c4 == 0 and c6 == 8*3**6

weierstrass = y*y*z + 9*y*z*z - x**3 + 27*z**3
g = sp.Matrix([[1,1,1],[1,2,3],[2,3,5]])
assert g.det() == 1
transformed = sp.expand(weierstrass.subs(dict(zip(variables,g*sp.Matrix(variables))), simultaneous=True))
weierstrass_numerator, weierstrass_denominator, weierstrass_resultant = quadratic_resultant(transformed)
assert weierstrass_resultant == 3**12
assert sp.cancel(weierstrass_resultant/3**3) == -delta
assert sp.cancel(weierstrass_resultant/3**3) != delta

# A singular linear substitution supplies the determinant-character failure control.
singular_g = sp.Matrix([[1,2,3],[0,1,1],[1,0,1]])
assert singular_g.det() == 0
singular_transformed = sp.expand(weierstrass.subs(dict(zip(variables,singular_g*sp.Matrix(variables))), simultaneous=True))
_, singular_denominator, singular_resultant = quadratic_resultant(singular_transformed)
assert singular_denominator != 0 and singular_resultant == 0

out = {
    "utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Exact controls only; Demazure universal theorem remains the cited human input.",
    "conic_derivative_determinant": str(determinant),
    "conic_content": content,
    "conic_divided_discriminant": str(divided),
    "x_squared_plus_yz_integral_discriminant": int(conic_special),
    "x_squared_plus_yz_F2_projective_critical_chart_Groebner_bases": conic_charts,
    "negative_control_singular_x_squared_F2": "critical point [0:1:0], divided discriminant 0",
    "fermat_macaulay_numerator": str(fermat_numerator),
    "fermat_macaulay_denominator": str(fermat_denominator),
    "fermat_gradient_resultant": str(fermat_resultant),
    "fermat_divided_discriminant": str(fermat_divided),
    "degree_six_negative_control_at_lambda_2": {
        "actual": int(fermat_divided.subs(lam,2)),
        "degree_six_prediction": int(2**6*fermat_divided.subs(lam,1))},
    "fermat_Weierstrass": {"a1":a1,"a2":a2,"a3":a3,"a4":a4,"a6":a6,
                           "b2":b2,"b4":b4,"b6":b6,"b8":b8,"c4":c4,"c6":c6,"Delta":delta},
    "weierstrass_transformation": [list(map(int,g.row(i))) for i in range(3)],
    "weierstrass_macaulay_numerator": int(weierstrass_numerator),
    "weierstrass_macaulay_denominator": int(weierstrass_denominator),
    "weierstrass_gradient_resultant": int(weierstrass_resultant),
    "singular_matrix_negative_control_resultant": int(singular_resultant),
    "assertions": "passed"
}
destination = Path(__file__).with_name("C6_discriminants_results.json")
destination.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
