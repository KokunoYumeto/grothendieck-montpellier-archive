"""Independent bounded checks for the neutral 3-by-5 CP2 monoid.

Reuses only the general bar formulas independently derived in this session.
It does not read any historical check, resolution, cocycle, or chapter.
No associativity enumeration is performed.
"""

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'cp23_definition.json'
OUT = ROOT / 'independent_check_output.json'
D = json.loads(DATA.read_text())
T, ACT = D['multiplication_table'], D['elements']
IDEAL = set(range(1, 16))
L = [[-1, -1], [0, -1], [1, 0], [-1, 0]]


def clean(x):
    return {k: v for k, v in x.items() if v}


def mul(x, y, quotient=False):
    z = defaultdict(int)
    for m, cm in x.items():
        for n, cn in y.items():
            p = T[m][n]
            if not quotient or p not in IDEAL:
                z[p] += cm * cn
    return clean(z)


BASIS = {
    'p': {16: 1}, 'q': {18: 1}, 'h': {0: 1, 16: -1, 18: -1},
    'n0': {19: 1}, 'n1': {21: 1},
    'a0': {17: 1, 16: -1}, 'a1': {20: 1, 21: -1},
    'b': {22: 1, 18: -1, 19: -1},
}
BLOCK = {
    'p': ('p', 'p'), 'q': ('q', 'q'), 'h': ('h', 'h'),
    'n0': ('p', 'q'), 'n1': ('p', 'q'),
    'a0': ('p', 'h'), 'a1': ('p', 'h'), 'b': ('h', 'q'),
}


def expected(x, y):
    if x in ('p', 'q', 'h') and x == BLOCK[y][0]:
        return BASIS[y]
    if y in ('p', 'q', 'h') and y == BLOCK[x][1]:
        return BASIS[x]
    if x == 'a0' and y == 'b':
        return {21: 1, 19: -1}
    if x == 'a1' and y == 'b':
        return {19: 1, 21: -1}
    return {}


for x in BASIS:
    for y in BASIS:
        assert mul(BASIS[x], BASIS[y], True) == expected(x, y), (x, y)

A = {17: 1, 16: -1, 20: 1, 21: -1}
B = BASIS['b']
assert mul(A, B) == {1: 1, 5: -1, 11: 1, 14: -1}
nonidempotents = [m for m in range(23) if T[m][m] != m]
assert nonidempotents == [19, 20, 21]
assert all(T[T[m][m]][m] == T[m][m] for m in range(23))


def aug(f):
    d = len(f) - 1
    return [[int(f[j + 1] == i + 1) - int(f[0] == i + 1)
             for j in range(d)] for i in range(d)]


UACT = [aug(a['sigma']) for a in ACT]
VACT = [aug(a['tau']) for a in ACT]
for m in range(23):
    for j in range(4):
        for i in range(2):
            lhs = sum(VACT[m][k][j] * L[k][i] for k in range(4))
            rhs = sum(L[j][k] * UACT[m][k][i] for k in range(2))
            assert lhs == rhs, (m, j, i)


def act(mat, v):
    return tuple(sum(a * b for a, b in zip(row, v)) for row in mat)


def lin_act(mats, element, v):
    return tuple(sum(c * act(mats[m], v)[i] for m, c in element.items())
                 for i in range(len(v)))


w, z, r, s = (0, 1, 0, 0), (1, -1, 0, -1), (0, 0, 1, 0), (0, 0, 0, 1)
u1 = (1, 0)
assert lin_act(VACT, A, w) == (0, 0, 0, 0)
assert lin_act(UACT, B, u1) == (0, 0)
assert lin_act(VACT, BASIS['a0'], w) == z
assert lin_act(VACT, BASIS['a1'], w) == tuple(-x for x in z)
assert lin_act(VACT, B, z) == (0, 0, -1, -1)
assert act(VACT[19], w) == r

W = defaultdict(int)


def add(c, v, left, right, u):
    for j, vj in enumerate(v, 1):
        for i, ui in enumerate(u, 1):
            for m, cm in left.items():
                for n, cn in right.items():
                    W[(j, m, n, i)] += c * vj * ui * cm * cn


add(1, w, A, B, u1)
for m, c in {1: 1, 5: -1, 11: 1, 14: -1}.items():
    add(-c, w, {m: 1}, {m: 1}, u1)
W = clean(W)


def reduced_boundary(chain):
    out = defaultdict(int)
    for (j, m, n, i), c in chain.items():
        for k in range(4):
            out[(k + 1, n, i)] += c * VACT[m][k][j - 1]
        out[(j, T[m][n], i)] -= c
        for k in range(2):
            out[(j, m, k + 1)] += c * UACT[n][k][i - 1]
    return clean(out)


def phi2(chain):
    out = defaultdict(int)
    for (j, m, n, i), c in chain.items():
        ej, pi, e = 1 + j, 1 + 5 * i, 1
        out[(ej, m, n, pi)] += c
        out[(e, m, n, pi)] -= c
        out[(ej, m, n, e)] -= c
        out[(e, m, n, e)] += c
    return clean(out)


def boundary(chain):
    out = defaultdict(int)
    for word, c in chain.items():
        n = len(word)
        faces = [word[1:]]
        faces += [word[:k] + (T[word[k]][word[k + 1]],) + word[k + 2:]
                  for k in range(n - 1)]
        faces += [word[:-1]]
        for k, face in enumerate(faces):
            if 0 not in face:
                out[face] += (-1) ** k * c
    return clean(out)


def alpha(m, n):
    j, i = ACT[m]['tau'][0], ACT[n]['sigma'][0]
    return L[j - 1][i - 1] if j and i else 0


Z2 = {(4, 6): 1, (1, 6): -1, (4, 1): -1, (1, 1): 1}
Z4 = {word: -c for word, c in phi2(W).items()}
assert not reduced_boundary(W)
assert not boundary(Z2)
assert not boundary(Z4)
ev2 = sum(c * alpha(m, n) for (m, n), c in Z2.items())
ev4 = sum(c * alpha(a, b) * alpha(c1, d) for (a, b, c1, d), c in Z4.items())
assert ev2 == ev4 == 1

REPORT = {
    'input': str(DATA),
    'quotient_basis_product_checks': len(BASIS) ** 2,
    'balanced_pairing_scalar_checks': 23 * 4 * 2,
    'balanced_pairing_matrix': L,
    'nonidempotent_names': [ACT[m]['name'] for m in nonidempotents],
    'nonidempotent_squares': {ACT[m]['name']: ACT[T[m][m]]['name'] for m in nonidempotents},
    'power_identity_x2_equals_x3': True,
    'A_times_B_in_full_ring': mul(A, B),
    'tensor_resolution_d1': [[-1, 1], [-1, 0], [0, 1]],
    'tensor_resolution_d2': [[0], [0]],
    'reduced_degree_two_chain_terms': len(W),
    'reduced_boundary_nonzero_terms': len(reduced_boundary(W)),
    'ordinary_degree_four_chain_terms': len(Z4),
    'ordinary_degree_four_boundary_nonzero_terms': len(boundary(Z4)),
    'alpha_on_degree_two_generator': ev2,
    'alpha_square_on_oriented_degree_four_generator': ev4,
    'reduced_chain': [[list(k), v] for k, v in sorted(W.items())],
    'ordinary_degree_four_chain': [[list(k), v] for k, v in sorted(Z4.items())],
}
OUT.write_text(json.dumps(REPORT, indent=2) + '\n')
print(json.dumps({k: v for k, v in REPORT.items() if k not in ('reduced_chain', 'ordinary_degree_four_chain')}, indent=2))
