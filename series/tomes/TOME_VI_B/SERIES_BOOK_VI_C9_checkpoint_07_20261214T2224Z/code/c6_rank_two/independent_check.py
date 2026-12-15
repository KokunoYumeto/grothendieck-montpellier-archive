"""Bounded arithmetic checks derived independently from neutral monoid data.

No associativity enumeration and no classification search are performed.
The checks cover 121 products in an explicitly proposed integral algebra basis,
the boundaries of two explicit finite bar chains, and their cup evaluations.
"""

import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'even_hopf23_definition.json'
OUT = HERE / 'independent_check_output.json'
D = json.loads(DATA.read_text())
T, ACT, L = D['multiplication_table'], D['actors'], D['L']
IDEAL = set(range(1, 13))


def clean(x):
    return {k: v for k, v in x.items() if v}


def ring_mul(x, y, quotient=False):
    out = defaultdict(int)
    for m, cm in x.items():
        for n, cn in y.items():
            z = T[m][n]
            if not quotient or z not in IDEAL:
                out[z] += cm * cn
    return clean(out)


def ring_sum(terms):
    out = defaultdict(int)
    for c, term in terms:
        for k, v in term.items():
            out[k] += c * v
    return clean(out)


BASIS = {
    'f': {15: 1}, 's': {18: 1}, 'g': {14: 1}, 't': {21: 1},
    'h': {0: 1, 15: -1, 14: -1},
    'n0': {13: 1}, 'n1': {19: 1},
    'a0': {16: 1, 15: -1, 13: -1},
    'a1': {17: 1, 18: -1, 19: -1},
    'b0': {20: 1, 14: -1, 19: -1},
    'b1': {22: 1, 21: -1, 13: -1},
}


def proposed_product(x, y):
    if x in ('f', 's'):
        bit = int(x == 's')
        if y in ('f', 's'):
            return BASIS[('f', 's')[bit ^ int(y == 's')]]
        if y[0] in ('a', 'n'):
            return BASIS[y[0] + str(bit ^ int(y[1]))]
    if x in ('g', 't') and y in ('g', 't'):
        return BASIS[('g', 't')[int(x == 't') ^ int(y == 't')]]
    if x == 'h' and (y == 'h' or y[0] == 'b'):
        return BASIS[y]
    if x[0] in ('n', 'b') and y in ('g', 't'):
        return BASIS[x[0] + str(int(x[1]) ^ int(y == 't'))]
    if x[0] == 'a' and y == 'h':
        return BASIS[x]
    if x[0] == 'a' and y[0] == 'b':
        return {13: -1, 19: -1}
    return {}


for x in BASIS:
    for y in BASIS:
        assert ring_mul(BASIS[x], BASIS[y], True) == proposed_product(x, y), (x, y)


def augmentation_action(transformation):
    d = len(transformation) - 1
    return [
        [int(transformation[j + 1] == i + 1) - int(transformation[0] == i + 1)
         for j in range(d)]
        for i in range(d)
    ]


UACT = [augmentation_action(sigma) for sigma, tau in ACT]
VACT = [augmentation_action(tau) for sigma, tau in ACT]


def vec_action(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def linear_action(action, element, vector):
    return tuple(sum(c * vec_action(action[m], vector)[i] for m, c in element.items())
                 for i in range(len(vector)))


vf, r, u2 = (0, 1, -1), (0, 0, 1), (0, 1)
assert linear_action(VACT, BASIS['h'], vf) == (0, 0, 0)
assert linear_action(VACT, BASIS['a0'], vf) == (0, 0, 0)
assert linear_action(UACT, BASIS['b0'], u2) == (0, 0)
assert vec_action(VACT[13], vf) == ( -1, 0, 1)
assert vec_action(VACT[21], r) == (1, 0, 0)
assert vec_action(UACT[21], u2) == (0, -1)


W = defaultdict(int)


def add_term(c, v, m, n, u):
    for j, vj in enumerate(v, 1):
        for i, ui in enumerate(u, 1):
            for mm, cm in m.items():
                for nn, cn in n.items():
                    W[(j, mm, nn, i)] += c * vj * ui * cm * cn


add_term(1, vf, BASIS['a0'], BASIS['b0'], u2)
add_term(1, vf, BASIS['n0'], BASIS['t'], u2)
add_term(1, r, BASIS['t'], BASIS['t'], u2)
add_term(1, r, BASIS['g'], BASIS['g'], u2)
add_term(-1, vf, {6: 1}, {6: 1}, u2)
add_term(-2, vf, {4: 1}, {4: 1}, u2)
W = clean(W)


def reduced_boundary(chain):
    out = defaultdict(int)
    for (j, m, n, i), c in chain.items():
        for k in range(3):
            out[(k + 1, n, i)] += c * VACT[m][k][j - 1]
        out[(j, T[m][n], i)] -= c
        for k in range(2):
            out[(j, m, k + 1)] += c * UACT[n][k][i - 1]
    return clean(out)


assert not reduced_boundary(W)


def phi2(chain):
    out = defaultdict(int)
    for (j, m, n, i), c in chain.items():
        ej, pi, e = 1 + j, 1 + 4 * i, 1
        out[(ej, m, n, pi)] += c
        out[(e, m, n, pi)] -= c
        out[(ej, m, n, e)] -= c
        out[(e, m, n, e)] += c
    return clean(out)


def ordinary_boundary(chain):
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
    col, row = ACT[m][1][0], ACT[n][0][0]
    return L[col - 1][row - 1] if col and row else 0


Z4 = phi2(W)
Z2 = {(4, 9): 1, (1, 9): -1, (4, 1): -1, (1, 1): 1}
assert not ordinary_boundary(Z4)
assert not ordinary_boundary(Z2)
eval2 = sum(c * alpha(m, n) for (m, n), c in Z2.items())
eval4 = sum(c * alpha(a, b) * alpha(c1, d) for (a, b, c1, d), c in Z4.items())
assert eval2 == 1
assert eval4 == 2

REPORT = {
    'input': str(DATA),
    'quotient_basis_product_checks': len(BASIS) ** 2,
    'a0_b0_in_full_monoid_ring': ring_mul(BASIS['a0'], BASIS['b0']),
    'reduced_degree_two_chain_terms': len(W),
    'reduced_boundary_nonzero_terms': len(reduced_boundary(W)),
    'ordinary_degree_four_chain_terms': len(Z4),
    'ordinary_degree_four_boundary_nonzero_terms': len(ordinary_boundary(Z4)),
    'degree_two_cycle_terms': len(Z2),
    'alpha_on_degree_two_generator': eval2,
    'alpha_square_on_degree_four_generator': eval4,
    'reduced_chain': [[list(k), v] for k, v in sorted(W.items())],
    'ordinary_degree_four_chain': [[list(k), v] for k, v in sorted(Z4.items())],
}
OUT.write_text(json.dumps(REPORT, indent=2) + '\n')
print(json.dumps({k: v for k, v in REPORT.items() if k not in ('reduced_chain', 'ordinary_degree_four_chain')}, indent=2))
