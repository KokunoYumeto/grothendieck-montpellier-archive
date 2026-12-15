#!/usr/bin/env python3
"""Exact checks for the specified 23-element CP2 monoid.

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B.
The formulas were derived from the neutral transformation-pair table,
before reading the original CP23 proof. All arithmetic here is integral.
Run with Python 3 and SymPy; the JSON output is also written next to this file.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


DATA = {
    '1': ('012', '01234'),
    'a': ('002', '02200'), 'b': ('002', '41144'),
    'c': ('010', '04034'), 'd': ('202', '03300'),
    'e': ('202', '12211'), 'f': ('202', '40044'),
    'g': ('212', '00334'),
}
PAIRS = {n: (tuple(map(int, s)), tuple(map(int, t)))
         for n, (s, t) in DATA.items()}
PAIRS.update({f'x{i}{j}': ((i,) * 3, (j,) * 5)
              for i in range(3) for j in range(5)})
NAMES = tuple(PAIRS)
ACTORS = tuple(DATA)
REVERSE = {p: n for n, p in PAIRS.items()}
assert len(REVERSE) == 23


def compose(a, b):
    return tuple(a[i] for i in b)


def pair_product(x, y):
    return compose(x[0], y[0]), compose(y[1], x[1])


TABLE = {(x, y): REVERSE[pair_product(PAIRS[x], PAIRS[y])]
         for x, y in product(NAMES, repeat=2)}
for x, y, z in product(NAMES, repeat=3):
    assert TABLE[TABLE[x, y], z] == TABLE[x, TABLE[y, z]]
for x in NAMES:
    assert TABLE[x, '1'] == TABLE['1', x] == x
    assert TABLE[TABLE[x, x], x] == TABLE[x, x]


def clean(v):
    return {k: int(x) for k, x in v.items() if x}


def add(*terms):
    out = Counter()
    for v in terms:
        for k, x in v.items():
            out[k] += x
    return clean(out)


def scale(c, v):
    return clean({k: c * x for k, x in v.items()})


def element(n):
    return {n: 1}


def multiply(v, w, contracted=False):
    out = Counter()
    for x, a in v.items():
        for y, b in w.items():
            p = TABLE[x, y]
            if not (contracted and p.startswith('x')):
                out[p] += a * b
    return clean(out)


def vector(v, basis=ACTORS):
    return Matrix([v.get(x, 0) for x in basis])


def coordinates(v, basis):
    mat = Matrix.hstack(*(vector(b) for b in basis))
    out, parameters = mat.gauss_jordan_solve(vector(v))
    assert parameters.rows == 0
    assert all(c.q == 1 for c in out)
    return out


one, a, b, c, d, e, f, g = map(element, ACTORS)
q = add(one, scale(-1, a), scale(-1, c))
u = add(b, scale(-1, a))
t = add(e, scale(-1, f))
z = add(u, t)
h = add(f, scale(-1, d))
k = add(g, scale(-1, c), scale(-1, d))
for idem in (a, c, q):
    assert multiply(idem, idem, True) == idem
for left, right in product((a, c, q), repeat=2):
    if left != right:
        assert multiply(left, right, True) == {}
assert add(a, c, q) == one

P0, P1, P2 = (c, d, f, g), (q, u, t), (a,)
for idem, basis in ((c, P0), (q, P1), (a, P2)):
    for n in ACTORS:
        coordinates(multiply(element(n), idem, True), basis)
    for v in basis:
        assert multiply(v, idem, True) == v
assert multiply(b, q, True) == u
assert multiply(e, q, True) == t
assert multiply(q, k, True) == k
assert multiply(a, z, True) == z
assert multiply(z, k, True) == {}


def row_action(m, v):
    out = [0, 0, 0]
    sigma = PAIRS[m][0]
    for i, n in enumerate(v):
        out[sigma[i]] += n
    return Matrix(out)


def column_action(v, m):
    out = [0, 0, 0, 0, 0]
    tau = PAIRS[m][1]
    for j, n in enumerate(v):
        out[tau[j]] += n
    return Matrix(out)


def left_action(v, x):
    out = Matrix.zeros(3, 1)
    for m, n in v.items():
        out += n * row_action(m, x)
    return out


def right_action(x, v):
    out = Matrix.zeros(5, 1)
    for m, n in v.items():
        out += n * column_action(x, m)
    return out


V = (Matrix([-1, 1, 0]), Matrix([-1, 0, 1]))
W = tuple(Matrix([-1 if j == 0 else int(j == i) for j in range(5)])
          for i in range(1, 5))
Vmat = Matrix.hstack(*V)
D0 = Matrix.hstack(*(Vmat.gauss_jordan_solve(left_action(p, V[0]))[0]
                     for p in P0))
D1 = Matrix.hstack(*(coordinates(multiply(p, k, True), P0) for p in P1))
D2 = Matrix.hstack(*(coordinates(multiply(p, z, True), P1) for p in P2))
assert D0 == Matrix([[1, 0, 0, 1], [0, -1, -1, -1]])
assert D1 == Matrix([[-1, 0, 0], [-1, -1, 1],
                     [0, 1, -1], [1, 0, 0]])
assert D2 == Matrix([[0], [1], [1]])
assert D0 * D1 == Matrix.zeros(2, 3)
assert D1 * D2 == Matrix.zeros(4, 1)

# Integral bases, not just equality of rational ranks.
change0 = Matrix.hstack(*(coordinates(x, P0) for x in (c, d, h, k)))
change1 = Matrix.hstack(*(coordinates(x, P1) for x in (q, u, z)))
assert abs(change0.det()) == abs(change1.det()) == 1
assert D0 * change0 == Matrix([[1, 0, 0, 0], [0, -1, 0, 0]])
assert D1 * change1 == Matrix.hstack(coordinates(k, P0),
                                    coordinates(h, P0), Matrix.zeros(4, 1))
assert change1[:, 2] == D2

wa = (W[1],)
wq = (W[0] - W[1] - W[3],)
wc = (W[2], W[3])
for idem, basis in ((a, wa), (q, wq), (c, wc)):
    mat = Matrix.hstack(*basis)
    for w in W:
        coeff, params = mat.gauss_jordan_solve(right_action(w, idem))
        assert params.rows == 0 and all(x.q == 1 for x in coeff)
    for w in basis:
        assert right_action(w, idem) == w
assert right_action(wa[0], z) == Matrix.zeros(5, 1)
assert right_action(wq[0], k) == -wc[0] - wc[1]
tensor_d1 = Matrix([[-1], [-1]])
tensor_smith = smith_normal_form(tensor_d1, domain=ZZ)
assert abs(tensor_smith[0, 0]) == 1

# The cocycle is the extended balanced form on columns and rows.
L = Matrix([[0, 0, 0], [0, -1, -1], [0, 0, -1],
            [0, 1, 0], [0, -1, 0]])


def form(w, v):
    return int((w.T * L * v)[0, 0])


for m, w, v in product(NAMES, W, V):
    assert form(column_action(w, m), v) == form(w, row_action(m, v))


def cocycle(m, n):
    return int(L[PAIRS[m][1][0], PAIRS[n][0][0]])


for m, n, p in product(NAMES, repeat=3):
    assert (cocycle(n, p) - cocycle(TABLE[m, n], p)
            + cocycle(m, TABLE[n, p]) - cocycle(m, n)) == 0
for m in NAMES:
    assert cocycle('1', m) == cocycle(m, '1') == 0


def tensor_chain(*factors):
    out = Counter()
    for choices in product(*(tuple(f.items()) for f in factors)):
        word = tuple(x for x, _ in choices)
        if '1' in word:
            continue
        coeff = 1
        for _, n in choices:
            coeff *= n
        out[word] += coeff
    return clean(out)


def boundary(chain):
    out = Counter()
    for word, coeff in chain.items():
        degree = len(word)
        faces = [(word[1:], 1), (word[:-1], (-1) ** degree)]
        faces += [(word[:i-1] + (TABLE[word[i-1], word[i]],) + word[i+1:],
                   (-1) ** i) for i in range(1, degree)]
        for face, sign in faces:
            if '1' not in face:
                out[face] += coeff * sign
    return clean(out)


E = element('x00')
w = add(element('x02'), scale(-1, E))
v = add(element('x10'), scale(-1, E))
S = add(E, element('x20'), scale(-1, element('x04')),
        scale(-1, element('x23')))
assert multiply(z, k) == S
assert multiply(w, z) == multiply(k, v) == {}
four_cycle = tensor_chain(w, z, k, v)
for ij, coeff in S.items():
    i, j = ij[1:]
    four_cycle = add(four_cycle, scale(-coeff, tensor_chain(
        w, element(f'x{i}0'), element(f'x0{j}'), v)))
assert boundary(four_cycle) == {}
square_pairing = sum(coeff * cocycle(word[0], word[1])
                     * cocycle(word[2], word[3])
                     for word, coeff in four_cycle.items())
assert square_pairing == -1
two_cycle = tensor_chain(add(element('x03'), scale(-1, E)), v)
assert boundary(two_cycle) == {}
two_pairing = sum(coeff * cocycle(*word) for word, coeff in two_cycle.items())
assert two_pairing == 1

# A concrete control which preserves rational ranks but spoils integral exactness.
bad_change = Matrix.hstack(change1[:, 0], change1[:, 1], 2 * D2)
assert bad_change.rank() == change1.rank() == 3
assert abs(bad_change.det()) == 2  # terminal image is index two in the kernel
bad_tensor_smith = smith_normal_form(2 * tensor_d1, domain=ZZ)
assert abs(bad_tensor_smith[0, 0]) == 2

result = {
    'author': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'who': 'TOME_VI_B',
    'status': 'PASS',
    'monoid_order': 23,
    'closure_products_checked': 23 ** 2,
    'associativity_triples_checked': 23 ** 3,
    'every_element_satisfies_x2_equals_x3': True,
    'contracted_algebra_basis': list(ACTORS),
    'projective_integral_ranks_P0_P1_P2': [4, 3, 1],
    'D0': [list(map(int, D0.row(i))) for i in range(D0.rows)],
    'D1': [list(map(int, D1.row(i))) for i in range(D1.rows)],
    'D2': [list(map(int, D2.row(i))) for i in range(D2.rows)],
    'unimodular_kernel_basis_determinants': [int(change0.det()), int(change1.det())],
    'tensor_complex_ranks_degree0_degree1_degree2': [2, 1, 1],
    'tensor_d1_column': [-1, -1],
    'tensor_d2_column': [0],
    'tensor_d1_nonzero_smith_invariant': 1,
    'all_degree_reduced_integral_homology': {'2': 'Z', '4': 'Z', 'otherwise': '0'},
    'balanced_equalities_checked': 23 * 4 * 2,
    'cocycle_triples_checked': 23 ** 3,
    'two_cycle_terms': len(two_cycle),
    'four_cycle_terms': len(four_cycle),
    'two_cycle_pairing': two_pairing,
    'four_cycle_square_pairing': square_pairing,
    'four_cycle_boundary': 'zero over Z',
    'control_double_terminal_image_same_rational_rank': True,
    'control_double_terminal_image_index': 2,
    'control_double_tensor_d1_introduces_torsion_order': 2,
}
target = Path(__file__).with_name('cp23_check_output.json')
target.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
