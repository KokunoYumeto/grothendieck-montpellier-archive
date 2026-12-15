"""Bounded canonical 3-by-3 calculation, derived from the skew pairing.

Exactly 27**2 transformation pairs are examined. Associativity is inherited
from transformation composition; no associativity-triple scan is used.
The remaining checks concern a proposed projective resolution and one cup
evaluation, over exact rational arithmetic.
"""

import itertools
import json
from collections import defaultdict
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import sympy as S

OUT = Path(__file__).resolve().with_name('three_by_three_skew_output.json')
TF = list(itertools.product(range(3), repeat=3))
J = S.Matrix([[0, 1], [-1, 0]])


def aug(f):
    return S.Matrix([[int(f[j + 1] == i + 1) - int(f[0] == i + 1)
                      for j in range(2)] for i in range(2)])


AF = {f: aug(f) for f in TF}
actors = [(f, g) for f in TF for g in TF if AF[g].T * J == J * AF[f]]
identity = ((0, 1, 2), (0, 1, 2))
constants = [((i, i, i), (j, j, j)) for i in range(3) for j in range(3)]
actors = [identity] + constants + sorted(set(actors) - {identity} - set(constants))
assert len(actors) == 30
LOOK = {a: i for i, a in enumerate(actors)}


def compose(f, g):
    return tuple(f[g[i]] for i in range(3))


T = [[LOOK[(compose(f, f2), compose(g2, g))]
      for f2, g2 in actors] for f, g in actors]
KEEP = [0] + list(range(10, 30))
POS = {m: i for i, m in enumerate(KEEP)}
N = len(KEEP)


def unit(m):
    x = S.zeros(N, 1)
    x[POS[m]] = 1
    return x


def mul(x, y):
    z = S.zeros(N, 1)
    for i, cx in enumerate(x):
        if not cx:
            continue
        for j, cy in enumerate(y):
            if cy:
                p = T[KEEP[i]][KEEP[j]]
                if p in POS:
                    z[POS[p]] += cx * cy
    return z


ONE = unit(0)
STD = [unit(m) for m in KEEP]
f = LOOK[((0, 1, 0), (0, 0, 2))]
s = LOOK[((1, 0, 1), (2, 2, 0))]
rho = LOOK[((1, 2, 0), (2, 0, 1))]
rho2 = T[rho][rho]
e = (unit(f) - unit(s)) / 2
assert mul(e, e) == e

roots = [S.Matrix([1, 0]), S.Matrix([0, 1]), S.Matrix([-1, 1])]
X = {}
labels = {}
for i in range(3):
    for j in range(3):
        found = []
        for m in KEEP:
            A = AF[actors[m][0]]
            if A.rank() == 1 and A * roots[j] == S.zeros(2, 1):
                col = next(A[:, k] for k in range(2) if A[:, k] != S.zeros(2, 1))
                if S.Matrix.hstack(col, roots[i]).det() == 0:
                    found.append(m)
        assert len(found) == 2
        X[i, j] = (unit(found[0]) + unit(found[1])) / 2
        labels[i, j] = found

Eplus = S.zeros(N, 1)
for i in range(3):
    for j in range(3):
        Eplus += S.Rational(-1 if i == j else 1, 2) * X[i, j]
assert mul(Eplus, Eplus) == Eplus
assert all(mul(Eplus, x) == mul(x, Eplus) for x in STD)
eps = (ONE + unit(rho) + unit(rho2)) / 3
q = mul(ONE - Eplus, eps)
assert mul(q, q) == q


def act(x, which):
    out = S.zeros(2, 2)
    for i, c in enumerate(x):
        if c:
            out += c * AF[actors[KEEP[i]][which]]
    return out


assert act(q, 0) == S.zeros(2, 2)
assert act(q, 1) == S.zeros(2, 2)
u = S.Matrix([1, 0])
v = S.Matrix([0, 1])
assert act(e, 0) * u == u
assert act(e, 1) * v == v
assert act(e, 0).rank() == act(e, 1).rank() == 1


def ideal_basis(idempotent):
    return S.Matrix.hstack(*S.Matrix.hstack(*(mul(x, idempotent) for x in STD)).columnspace())


P0 = ideal_basis(e)
P1 = ideal_basis(q)
assert P0.cols == 3 and P1.cols == 4
D0 = S.Matrix.hstack(*(act(P0[:, i], 0) * u for i in range(P0.cols)))
assert D0.rank() == 2
k = P0 * D0.nullspace()[0]


def primitive(x):
    den = lcm(*(int(c.q) for c in x))
    vals = [int(c * den) for c in x]
    div = reduce(gcd, (abs(c) for c in vals if c))
    return S.Matrix([S.Rational(c, div) for c in vals])


k = primitive(k)
assert mul(q, k) == k and mul(k, e) == k
assert act(k, 0) == S.zeros(2, 2)
ABASIS = S.Matrix.hstack(*(mul(mul(e, x), q) for x in STD)).columnspace()
assert len(ABASIS) == 1
a = primitive(ABASIS[0])
assert mul(e, a) == a and mul(a, q) == a
assert mul(a, k) == S.zeros(N, 1)
assert act(a, 1) * v == S.zeros(2, 1)
D1 = S.Matrix.hstack(*(mul(P1[:, i], k) for i in range(P1.cols)))
D2 = S.Matrix.hstack(*(mul(P0[:, i], a) for i in range(P0.cols)))
assert D1.rank() == 1 and D2.rank() == 3
assert S.Matrix.hstack(k, P0 * D0.nullspace()[0]).rank() == 1
assert all(mul(D2[:, i], k) == S.zeros(N, 1) for i in range(D2.cols))


def sparse(x):
    return {KEEP[i]: Fraction(int(c.p), int(c.q)) for i, c in enumerate(x) if c}


def full_mul(x, y):
    z = defaultdict(Fraction)
    for m, cm in x.items():
        for n, cn in y.items():
            z[T[m][n]] += cm * cn
    return {m: c for m, c in z.items() if c}


aa, kk = sparse(a), sparse(k)
D = full_mul(aa, kk)
assert set(D) <= set(range(1, 10))
W = defaultdict(Fraction)
for m, cm in aa.items():
    for n, cn in kk.items():
        W[(2, m, n, 1)] += cm * cn
for m, c in D.items():
    W[(2, m, m, 1)] -= c
W = {key: c for key, c in W.items() if c}


def reduced_boundary(chain):
    z = defaultdict(Fraction)
    for (j, m, n, i), c in chain.items():
        for k1 in range(2):
            z[(k1 + 1, n, i)] += c * int(AF[actors[m][1]][k1, j - 1])
        z[(j, T[m][n], i)] -= c
        for k1 in range(2):
            z[(j, m, k1 + 1)] += c * int(AF[actors[n][0]][k1, i - 1])
    return {key: c for key, c in z.items() if c}


assert not reduced_boundary(W)


def alpha(m, n):
    col, row = actors[m][1][0], actors[n][0][0]
    return int(J[col - 1, row - 1]) if col and row else 0


def phi2(chain):
    z = defaultdict(Fraction)
    for (j, m, n, i), c in chain.items():
        ej, pi, e0 = 1 + j, 1 + 3 * i, 1
        z[(ej, m, n, pi)] += c
        z[(e0, m, n, pi)] -= c
        z[(ej, m, n, e0)] -= c
        z[(e0, m, n, e0)] += c
    return {key: c for key, c in z.items() if c}


Z4 = phi2(W)
evaluation = sum(c * alpha(m, n) * alpha(p, q1) for (m, n, p, q1), c in Z4.items())
assert evaluation == -2


def ordinary_boundary(chain):
    out = defaultdict(Fraction)
    for word, c in chain.items():
        faces = [word[1:]]
        faces += [word[:j] + (T[word[j]][word[j + 1]],) + word[j + 2:]
                  for j in range(len(word) - 1)]
        faces += [word[:-1]]
        for j, face in enumerate(faces):
            if 0 not in face:
                out[face] += (-1) ** j * c
    return {word: c for word, c in out.items() if c}


assert not ordinary_boundary(Z4)


def desc(x):
    return [{'index': m, 'sigma': actors[m][0], 'tau': actors[m][1], 'coefficient': str(c)}
            for m, c in sorted(x.items())]


REPORT = {
    'pairs_examined': len(TF) ** 2,
    'monoid_order': len(actors),
    'quotient_dimension': N,
    'f_index': f, 's_index': s, 'rho_index': rho, 'rho2_index': rho2,
    'projective_dimensions_P0_P1_P2': [P0.cols, P1.cols, P0.cols],
    'ranks_D0_D1_D2': [D0.rank(), D1.rank(), D2.rank()],
    'e': desc(sparse(e)), 'q': desc(sparse(q)), 'a': desc(aa), 'k': desc(kk),
    'a_times_k_full_ring': desc(D),
    'reduced_cycle_terms': len(W),
    'ordinary_four_cycle_terms': len(Z4),
    'ordinary_four_cycle_boundary_nonzero_terms': len(ordinary_boundary(Z4)),
    'cup_square_evaluation': str(evaluation),
    'actors': [{'sigma': f1, 'tau': g1} for f1, g1 in actors],
    'multiplication_table': T,
    'reduced_cycle': [[list(key), str(c)] for key, c in sorted(W.items())],
    'ordinary_four_cycle': [[list(key), str(c)] for key, c in sorted(Z4.items())],
}
OUT.write_text(json.dumps(REPORT, indent=2) + '\n')
print(json.dumps({key: value for key, value in REPORT.items()
                  if key not in ('actors', 'multiplication_table', 'reduced_cycle', 'ordinary_four_cycle')}, indent=2))
