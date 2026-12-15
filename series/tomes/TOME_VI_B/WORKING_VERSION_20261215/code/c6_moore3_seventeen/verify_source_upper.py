"""Exact targeted check of the source-exposed 17-element Moore model.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; Tome VI.B.
The transformation pairs and proposed resolution were read in the original
B_Moore3_17.tex. This is a new implementation, not a source-blind derivation.
No original checker, resolution matrix file, or other worker's data is used.
"""

from itertools import product
from pathlib import Path
import json


def compose(f, g):
    return tuple(f[g[i]] for i in range(len(f)))


actors = [((0, 1, 2), (0, 1, 2, 3))]
actors += [((i,) * 3, (j,) * 4) for i in range(3) for j in range(4)]
actors += [((0, 0, 1), (0, 0, 1, 1)),
           ((0, 0, 1), (3, 3, 2, 2)),
           ((0, 1, 0), (0, 0, 2, 2)),
           ((0, 1, 1), (1, 1, 3, 3))]
names = ["1"] + [f"x{i}{j}" for i in range(3) for j in range(4)]
names += ["a", "b", "c", "d"]
assert len(set(actors)) == 17
index = {p: i for i, p in enumerate(actors)}
table = [[index[(compose(p[0], q[0]), compose(q[1], p[1]))]
          for q in actors] for p in actors]
assert all(table[0][i] == table[i][0] == i for i in range(17))
for i, j, k in product(range(17), repeat=3):
    assert table[table[i][j]][k] == table[i][table[j][k]]
assert all(table[i][i] == table[table[i][i]][i] for i in range(17))


def vec(**terms):
    a = [0] * 17
    for label, coefficient in terms.items():
        a[names.index(label)] += coefficient
    return tuple(a)


def add(*terms):
    return tuple(sum(t[i] for t in terms) for i in range(17))


def scale(c, a):
    return tuple(c * x for x in a)


def mul(a, b):
    z = [0] * 17
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    z[table[i][j]] += x * y
    return tuple(z)


def determinant(a):
    """Fraction-free Bareiss elimination, including exact divisions."""
    a = [list(r) for r in a]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            j = next(j for j in range(k + 1, n) if a[j][k])
            a[k], a[j] = a[j], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


one = vec(**{"1": 1})
eP = vec(x00=1)
eE = vec(c=1, x00=-1)
eQ = vec(**{"1": 1, "c": -1})
zero = (0,) * 17
for f in [eP, eE, eQ]:
    assert mul(f, f) == f
assert add(eP, eE, eQ) == one
for f, g in product([eP, eE, eQ], repeat=2):
    if f != g:
        assert mul(f, g) == zero

P = [vec(**{f"x{i}0": 1}) for i in range(3)]
Z = [vec(**{f"x{i}2": 1, f"x{i}0": -1}) for i in range(3)]
E = Z + [eE]
h = [vec(**{f"x{i}1": 1, f"x{i}0": -1}) for i in range(3)]
k = [vec(**{f"x{i}3": 1, f"x{i}2": -1}) for i in range(3)]
A, B, D = vec(a=1, x00=-1), vec(b=1, x02=-1), vec(d=1, c=-1)
Q = [eQ] + h + k + [A, B, D]
for basis, f in [(P, eP), (E, eE), (Q, eQ)]:
    for b in basis:
        assert mul(b, f) == b
combined = P + E + Q
basis_det = determinant(list(zip(*combined)))
assert abs(basis_det) == 1

w = vec(x20=1, x00=-1)
s = vec(x01=1, x00=-1)
u = vec(x01=1, a=1, d=-1, c=1, x00=-2)
v = vec(x03=1, a=1, b=-1, x00=-1)
z = vec(x00=1, x02=-1)

d1 = [mul(b, w) for b in Q]
expected_d1 = [add(P[2], scale(-1, P[0]))] + [zero] * 6
expected_d1 += [add(P[1], scale(-1, P[0]))] * 3
assert d1 == expected_d1

d2 = [mul(b, s) for b in P]
d2 += [mul(b, u) for b in E]
d2 += [mul(b, v) for b in E]
expected_d2 = h[:]
expected_d2 += [add(scale(2, h[i]), scale(-1, k[i])) for i in range(3)]
expected_d2 += [add(h[0], A, scale(-1, D))]
expected_d2 += [add(h[i], k[i]) for i in range(3)]
expected_d2 += [add(k[0], A, scale(-1, B))]
assert d2 == expected_d2
for i in range(3):
    assert mul(P[i], z) == scale(-1, Z[i])
    assert add(scale(3, mul(P[i], s)),
               mul(mul(P[i], z), u), mul(mul(P[i], z), v)) == zero
assert all(mul(b, w) == zero for b in d2)

assert sum(eP) == 1 and sum(eE) == sum(eQ) == 0
assert [sum(scale(3, b)) for b in P] == [3, 3, 3]

result = {
    "scope": "source-exposed symbolic upper-model check; no lower-bound census",
    "order": 17,
    "actor_names": names,
    "actors": [[list(a), list(b)] for a, b in actors],
    "multiplication_table": table,
    "associativity_triples": 17 ** 3,
    "all_elements_satisfy_m2_equals_m3": True,
    "minimal_band_indices": list(range(1, 13)),
    "projective_lattice_ranks_P_E_Q": [len(P), len(E), len(Q)],
    "combined_integral_basis_determinant": basis_det,
    "verified_differential_columns_d1_d2_d3": [len(Q), len(d2), len(P)],
    "resolution_projective_ranks_degrees_0_to_3": [3, 10, 11, 3],
    "integral_exactness": "printed kernel descriptions follow from the verified literal columns",
    "tensor_complex_nonzero_degrees": {"0": "Z", "2": "Z", "3": "Z"},
    "tensor_differential_degree_3_to_2": 3,
}
out = Path(__file__).with_name("source_upper_check.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items()
                  if k not in ["actors", "multiplication_table", "actor_names"]}, indent=2))
