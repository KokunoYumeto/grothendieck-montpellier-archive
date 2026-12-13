"""Exact post-freeze controls; no project proof imported.

Part A tests the Schur range condition, including the exceptional rank-one
case. Part B lifts an apolar counterexample to an explicit diagonal exterior
form. The latter is NOT an S2 counterexample: admissible factorization is absent.
"""
from itertools import combinations
from pathlib import Path
import json
import sympy as sp

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')

def pair_mul(*args):
    out = {0: sp.Integer(1)}
    for arg in args:
        new = {}
        for a, va in out.items():
            for b, vb in arg.items():
                if not a & b:
                    new[a | b] = new.get(a | b, 0) + va * vb
        out = {a: sp.expand(v) for a, v in new.items() if v != 0}
    return out

def pair_sum(*args):
    out = {}
    for arg in args:
        for a, v in arg.items():
            out[a] = out.get(a, 0) + v
    return {a: sp.expand(v) for a, v in out.items() if v != 0}

def scale(c, x):
    return {a: c*v for a, v in x.items()}

eps = sp.Symbol('eps', positive=True)
S = sp.diag(-1, 4)
D = sp.diag(2, 3, 0)
Dp = sp.diag(sp.Rational(1, 2), sp.Rational(1, 3), 0)
C = sp.Matrix([[1, 0, 0], [0, 1, 0]])
B = S + C*Dp*C.T
A1 = sp.diag(1, 1, 0, 0, 0)
A2 = B.row_join(C).col_join(C.T.row_join(D))
g = sp.eye(5)
g[2:5, 0:2] = -Dp*C.T
assert g.T*A1*g == A1
assert g.T*A2*g == sp.diag(-1, 4, 2, 3, 0)
assert C*sp.Matrix([0, 0, 1]) == sp.zeros(2, 1)
assert g.det() == 1
P1_eps = sp.factor(sp.factorial(4)*sp.diag(2, 3, eps).det()*sp.trace(S))
P2_h = sp.factorial(3)*sum(A1[i,i]*A2[j,j]+A1[j,j]*A2[i,i]
                          for i in range(5) for j in range(i+1, 5))
assert P1_eps == 432*eps and P2_h == 83
bad_P1_eps = sp.factor(24*eps*(2-1/eps))
assert sp.expand(bad_P1_eps-(48*eps-24)) == 0

# Rank-one factors kill all cross-block entries, even if the range condition
# fails. This is checked in the full exterior algebra in dimension ten.
def wedge(x, y):
    out = {}
    for a, va in x.items():
        for b, vb in y.items():
            if a & b:
                continue
            crossings = sum((b & ((1 << i)-1)).bit_count()
                            for i in range(a.bit_length()) if a >> i & 1)
            out[a | b] = out.get(a | b, 0) + (-1)**crossings*va*vb
    return {a: sp.expand(v) for a, v in out.items() if v != 0}

p0 = {(1 << 0) | (1 << 1): 1}
cross = {(1 << 0) | (1 << 8): 1,
         (1 << 1) | (1 << 9): 1}
assert wedge(p0, cross) == {}

schur = {
    'theta1_rank': 2,
    'theta2_matrix': [[str(v) for v in row] for row in A2.tolist()],
    'congruence_matrix': [[str(v) for v in row] for row in g.tolist()],
    'theta1_preserved': True,
    'theta2_after_congruence': ['-1', '4', '2', '3', '0'],
    'positive_approximant_P1': str(P1_eps),
    'P2_at_h': int(P2_h),
    'range_violation_control_P1': str(bad_P1_eps),
    'rank_one_cross_terms_killed_exactly': True,
}

# Explicit exterior form in d=8, residual degree n=4. Its coefficients are
# positive, and its diagonal scalar polynomial is a polarized stable quartic.
d = 8
ps = [{1 << i: sp.Integer(1)} for i in range(d)]
U = pair_sum(*ps[:4]); V = pair_sum(*ps[4:]); h = pair_sum(U, V)
weights = [36, 27, 22, 27, 36]
Theta = {}
for indices in combinations(range(d), 4):
    included_u = sum(i < 4 for i in indices)
    Theta[sum(1 << i for i in indices)] = sp.Integer(weights[included_u])
alpha = pair_sum(scale(5, pair_mul(U, U)),
                 scale(-8, pair_mul(U, V)),
                 scale(5, pair_mul(V, V)))
primitive_product = pair_mul(Theta, h, alpha)
primitive_square = pair_mul(Theta, alpha, alpha).get((1 << d)-1, 0)
assert primitive_product == {}
assert primitive_square == -10368
a, b = sp.symbols('a b')
x = pair_sum(scale(a, U), scale(b, V))
poly = sp.expand(pair_mul(Theta, x, x, x, x).get((1 << d)-1, 0))
G = (a+b)**2*(a*a+10*a*b+b*b)
assert sp.expand(poly-864*G) == 0
obstruction = {
    'd': 8, 'residual_degree': 4,
    'theta_coefficients_by_number_of_included_U_indices': weights,
    'scalar_polynomial_on_two_group_diagonal': str(sp.factor(poly)),
    'primitive_vector': '5 U^2 - 8 U V + 5 V^2',
    'full_exterior_primitive_product_is_zero': primitive_product == {},
    'primitive_square': int(primitive_square),
    'nonzero_in_quotient': primitive_square != 0,
    'admissible_product_factorization_supplied': False,
    'S2_counterexample': False,
    'full_matrix_hyperbolicity_status_in_this_program':
       'Not tested here; requires a separate stability-preserving argument.',
}
result = {'schur_controls': schur, 'exterior_obstruction': obstruction}
path = ROOT/'records/ch04_s2_postfreeze_schur_and_exterior_obstruction_2026-12-05.json'
path.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
