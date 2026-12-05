#!/usr/bin/env python3
"""Exact counterexample to unsigned primitive positivity, from divisor pairings.

TOME_II_B. Written independently by /root/proof_structure, 2026-12-05.
The input table comes from the geometry explained in the companion derivation.
No external numerical or symbolic package is required for the primary method.
"""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

F = Fraction
# Basis: E x {0}, {0} x E, diagonal(E).
# Each pair of distinct curves meets transversely once; self-intersections vanish.
B = tuple(tuple(F(0 if i == j else 1) for j in range(3)) for i in range(3))
H = (F(1), F(1), F(0))
D = (F(1), F(-1), F(0))
P = (F(-1), F(-1), F(1))
def pair(a, b):
    return sum(a[i] * B[i][j] * b[j] for i in range(3) for j in range(3))
def vector(x, y):
    return tuple(F(x) * D[i] + F(y) * P[i] for i in range(3))

assert pair(H,H) == 2
assert pair(H,D) == pair(H,P) == 0
primitive = [[pair(a,b) for b in (D,P)] for a in (D,P)]
assert primitive == [[-2,0],[0,-2]]
for x,y in product(range(-7,8),repeat=2):
    v = vector(x,y)
    assert pair(v,v) == -2*(x*x+y*y)
    if x or y: assert -pair(v,v)>0

# Independent method: expand in Q[x,y]/(x^2,y^2), with integral xy = 1.
# Monomial dictionaries are used instead of the matrix pair routine.
def mul_mod(u,v):
    out = {}
    for (i,j),a in u.items():
        for (k,l),b in v.items():
            if i+k < 2 and j+l < 2:
                key=(i+k,j+l)
                out[key]=out.get(key,F(0))+a*b
    return {key:val for key,val in out.items() if val}
x={(1,0):F(1)}
y={(0,1):F(1)}
d={(1,0):F(1),(0,1):F(-1)}
h={(1,0):F(1),(0,1):F(1)}
assert mul_mod(d,d)=={(1,1):F(-2)}
assert mul_mod(h,d)=={}
assert mul_mod(h,h)=={(1,1):F(2)}

# Negative controls: the false assertions are explicitly rejected.
unsigned_positivity = pair(D,D)>0
signed_positivity_without_primitivity = -pair(H,H)>0
assert not unsigned_positivity
assert not signed_positivity_without_primitivity
result={
    'method_1':'Exact Fraction bilinear form from geometric intersection table',
    'method_2':'Monomial expansion in Q[x,y]/(x^2,y^2)',
    'intersection_matrix':[[int(v) for v in row] for row in B],
    'H_squared':int(pair(H,H)),
    'H_dot_D':int(pair(H,D)),
    'H_dot_P':int(pair(H,P)),
    'primitive_matrix':[[int(v) for v in row] for row in primitive],
    'signed_primitive_matrix':[[int(-v) for v in row] for row in primitive],
    'grid_tests':225,
    'negative_control_unsigned_positivity':unsigned_positivity,
    'negative_control_omit_primitivity':signed_positivity_without_primitivity,
    'verdict':'Literal unsigned assertion refuted; signed form positive on the specified primitive subspace',
    'limits':'No general standard conjecture is proved by this calculation.'
}
path=Path(__file__).with_name('primitive_sign_independent_output.json')
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
