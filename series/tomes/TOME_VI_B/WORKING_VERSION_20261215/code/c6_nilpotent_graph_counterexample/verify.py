"""One independent exact check of the finite clauses in B948.

This program imports no archived producer, output, or symbolic package.
The all-degree conclusion uses a repeated exact projective-resolution
pattern, not a finite truncation presented as an infinite computation.
"""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path


NAMES = ("1", "a", "p", "q")
STATES = ("u", "t")
ONE, A, P, Q = range(4)


def mul(x, y):
    if x == ONE:
        return y
    if y == ONE:
        return x
    if y in (P, Q):
        return y
    assert y == A
    return P


def act(n, s):
    return s if n == ONE else 0


def add(v, w):
    return tuple(x + y for x, y in zip(v, w))


def scale(c, v):
    return tuple(c * x for x in v)


def basis(i, dimension=4):
    return tuple(int(j == i) for j in range(dimension))


def algebra_product(v, w):
    out = [0] * 4
    for x, y in product(range(4), repeat=2):
        out[mul(x, y)] += v[x] * w[y]
    return tuple(out)


def matrix_from_columns(columns, rows):
    return [[column[i] for column in columns] for i in range(rows)]


def mv(matrix, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in matrix)


def matrix_product(left, right):
    columns = list(zip(*right))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns]
            for row in left]


def rank(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    if not rows:
        return 0
    pivot_row = 0
    for col in range(len(rows[0])):
        pivot = next((j for j in range(pivot_row, len(rows))
                      if rows[j][col]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        coefficient = rows[pivot_row][col]
        rows[pivot_row] = [x / coefficient for x in rows[pivot_row]]
        for j in range(len(rows)):
            if j != pivot_row and rows[j][col]:
                coefficient = rows[j][col]
                rows[j] = [x - coefficient * y
                           for x, y in zip(rows[j], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


table = [[mul(x, y) for y in range(4)] for x in range(4)]
associativity_count = 0
for x, y, z in product(range(4), repeat=3):
    assert mul(mul(x, y), z) == mul(x, mul(y, z))
    associativity_count += 1
assert associativity_count == 64
assert all(mul(ONE, x) == x == mul(x, ONE) for x in range(4))

action_equation_count = 0
for x, y, s in product(range(4), range(4), range(2)):
    assert act(mul(x, y), s) == act(x, act(y, s))
    action_equation_count += 1
assert action_equation_count == 32
assert all(act(ONE, s) == s for s in range(2))

# Literal action category. An arrow is (source state, actor).
arrows = list(product(range(2), range(4)))
assert len(arrows) == 8
arrow_index = {arrow: i for i, arrow in enumerate(arrows)}


def source(f):
    return f[0]


def target(f):
    return act(f[1], f[0])


def compose(g, f):
    assert target(f) == source(g)
    return (source(f), mul(g[1], f[1]))


composable_pairs = [(f, g) for f, g in product(arrows, repeat=2)
                    if target(f) == source(g)]
composable_triples = [(f, g, h) for f, g, h in product(arrows, repeat=3)
                      if target(f) == source(g) and target(g) == source(h)]
for f in arrows:
    assert compose((target(f), ONE), f) == f
    assert compose(f, (source(f), ONE)) == f
for f, g, h in composable_triples:
    assert compose(h, compose(g, f)) == compose(compose(h, g), f)

# An actual functor to the one-object groupoid with automorphism group Z.
def functor_value(f):
    return int(f == (1, Q))


for f, g in composable_pairs:
    assert functor_value(compose(g, f)) == functor_value(f) + functor_value(g)
assert all(functor_value((s, ONE)) == 0 for s in range(2))

# The same integer-valued function is a normalized one-cocycle.
nonidentity = [f for f in arrows if f[1] != ONE]
edge_index = {f: i for i, f in enumerate(nonidentity)}
normalized_pairs = [(f, g) for f, g in composable_pairs
                    if f[1] != ONE and g[1] != ONE]
boundary_one = [[int(target(f) == s) - int(source(f) == s)
                 for f in nonidentity] for s in range(2)]
boundary_two_columns = []
for f, g in normalized_pairs:
    column = [0] * len(nonidentity)
    for coefficient, arrow in ((1, g), (-1, compose(g, f)), (1, f)):
        if arrow[1] != ONE:
            column[edge_index[arrow]] += coefficient
    boundary_two_columns.append(column)
boundary_two = matrix_from_columns(boundary_two_columns, len(nonidentity))
assert matrix_product(boundary_one, boundary_two) == [[0] * len(normalized_pairs)
                                                     for _ in range(2)]
cycle = [0] * len(nonidentity)
cycle[edge_index[(1, Q)]] = 1
cycle[edge_index[(1, P)]] = -1
cocycle = [functor_value(f) for f in nonidentity]
assert mv(boundary_one, cycle) == (0, 0)
assert matrix_product([cocycle], boundary_two) == [[0] * len(normalized_pairs)]
pairing = sum(x * y for x, y in zip(cocycle, cycle))
assert pairing == 1
first_betti = len(nonidentity) - rank(boundary_one) - rank(boundary_two)
assert first_betti == 1

# Exact projective right ideals in the original four-dimensional algebra.
unit, letter, p, q = (basis(i) for i in range(4))
f = add(unit, scale(-1, p))
b = add(letter, scale(-1, p))
w = add(q, scale(-1, p))
zero = (0, 0, 0, 0)
assert algebra_product(p, p) == p
assert algebra_product(f, f) == f


def p_coordinates(v):
    assert v[0] == v[1] == 0
    return (v[2], v[3])


def f_coordinates(v):
    assert v[3] == 0 and v[2] == -v[0] - v[1]
    return (v[0], v[1])


p_generated = [algebra_product(p, basis(n)) for n in range(4)]
f_generated = [algebra_product(f, basis(n)) for n in range(4)]
assert rank(matrix_from_columns(p_generated, 4)) == 2
assert rank(matrix_from_columns(f_generated, 4)) == 2
assert rank(matrix_from_columns([p, q], 4)) == 2
assert rank(matrix_from_columns([f, b], 4)) == 2
p_action = {}
f_action = {}
for n in range(4):
    p_action[NAMES[n]] = matrix_from_columns(
        [p_coordinates(algebra_product(v, basis(n))) for v in (p, q)], 2)
    f_action[NAMES[n]] = matrix_from_columns(
        [f_coordinates(algebra_product(v, basis(n))) for v in (f, b)], 2)
for v in p_generated:
    p_coordinates(v)
for v in f_generated:
    f_coordinates(v)

epsilon = [[1, 1]]
delta = [[-1, 0], [1, 0]]
differential = [[0, 0], [1, 0]]
for n in NAMES:
    assert matrix_product(epsilon, p_action[n]) == epsilon
    assert matrix_product(delta, f_action[n]) == matrix_product(p_action[n], delta)
    assert matrix_product(differential, f_action[n]) == matrix_product(f_action[n], differential)
assert matrix_product(epsilon, delta) == [[0, 0]]
assert matrix_product(delta, differential) == [[0, 0], [0, 0]]
assert matrix_product(differential, differential) == [[0, 0], [0, 0]]
assert rank(epsilon) == rank(delta) == rank(differential) == 1
assert mv(epsilon, (-1, 1)) == (0,)
assert mv(delta, (0, 1)) == mv(differential, (0, 1)) == (0, 0)
# The displayed nonzero vectors span the one-dimensional kernels and images.
assert mv(delta, (1, 0)) == (-1, 1)
assert mv(differential, (1, 0)) == (0, 1)


def left_action_matrix(v):
    return [[sum(v[n] * int(act(n, s) == t) for n in range(4))
             for s in range(2)] for t in range(2)]


p_left = left_action_matrix(p)
f_left = left_action_matrix(f)
b_left = left_action_matrix(b)
w_left = left_action_matrix(w)
assert rank(p_left) == rank(f_left) == 1
assert b_left == w_left == [[0, 0], [0, 0]]
assert mv(p_left, (1, 0)) == (1, 0)
assert mv(f_left, (0, 1)) == (-1, 1)

record = {
    "verification_kind": "one fresh independent exact run",
    "imports_archived_producer_or_output": False,
    "monoid": {
        "elements": NAMES,
        "multiplication_table_indices": table,
        "associativity_triples_checked": associativity_count,
        "identity_laws_checked": True,
    },
    "left_action": {
        "states": STATES,
        "actor_value_indices": [[act(n, s) for s in range(2)] for n in range(4)],
        "action_equations_checked": action_equation_count,
    },
    "action_category": {
        "objects": STATES,
        "arrows": [{"index": i, "source": STATES[source(arrow)],
                    "target": STATES[target(arrow)], "actor": NAMES[arrow[1]]}
                   for i, arrow in enumerate(arrows)],
        "arrow_count": len(arrows),
        "composable_pairs_checked": len(composable_pairs),
        "composable_triples_checked": len(composable_triples),
        "functor_target": "one-object groupoid with automorphism group Z",
        "functor_arrow_exponents": [functor_value(arrow) for arrow in arrows],
        "functor_composition_equations_checked": len(composable_pairs),
    },
    "normalized_chain_check": {
        "nonidentity_arrows": [[STATES[s], NAMES[n]] for s, n in nonidentity],
        "degree_two_basis_count": len(normalized_pairs),
        "boundary_one": boundary_one,
        "boundary_two": boundary_two,
        "cycle_q_t_minus_p_t": cycle,
        "cocycle_from_functor": cocycle,
        "cycle_cocycle_pairing": pairing,
        "first_betti_number_Q": first_betti,
    },
    "projective_resolution": {
        "algebra_basis": NAMES,
        "pR_basis": [p, q],
        "fR_basis": [f, b],
        "projective_idempotents": [p, f],
        "pR_right_action_matrices": p_action,
        "fR_right_action_matrices": f_action,
        "epsilon_matrix": epsilon,
        "delta_matrix": delta,
        "repeated_differential_matrix": differential,
        "all_maps_right_linear": True,
        "kernel_epsilon_equals_image_delta_basis": [-1, 1],
        "kernel_delta_equals_image_d_basis": [0, 1],
        "kernel_d_equals_image_d_basis": [0, 1],
        "tensor_p_space_dimension": rank(p_left),
        "tensor_f_space_dimension": rank(f_left),
        "tensor_delta_zero_matrix": w_left,
        "tensor_d_zero_matrix": b_left,
        "all_degree_conclusion": (
            "The repeated exact projective-resolution pattern has one-dimensional "
            "tensor terms in every degree and every tensor differential zero. "
            "Therefore H_n of the action category over Q is Q for every n>=0. "
            "This is a proof from the symbolic periodic pattern, not an inference "
            "from a finite homology truncation."
        ),
    },
    "all_assertions_passed": True,
}
output_path = Path(__file__).with_name("verification.json")
output_path.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({
    "all_assertions_passed": True,
    "multiplication_triples": associativity_count,
    "action_equations": action_equation_count,
    "category_arrows": len(arrows),
    "functor_compositions": len(composable_pairs),
    "cycle_cocycle_pairing": pairing,
    "periodic_resolution_exact": True,
    "output": str(output_path),
}, indent=2))
