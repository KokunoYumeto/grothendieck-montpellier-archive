"""Exact certificates for the worked examples in unit 020.

This verifies the finite examples, not the general reflection, spectral-sequence,
or surface theorems. All arithmetic is integral or rational.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import json


def comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def permutation_cycles(states, action):
    unseen = set(states)
    cycles = []
    while unseen:
        x = min(unseen)
        start = x
        cycle = []
        while x not in cycle:
            cycle.append(x)
            unseen.remove(x)
            x = action(x)
        assert x == start
        cycles.append(cycle)
    return cycles


def coxeter_flags(rank):
    W = tuple(permutations(range(rank + 1)))
    identity = tuple(range(rank + 1))
    simple = []
    for i in range(rank):
        s = list(identity)
        s[i], s[i + 1] = s[i + 1], s[i]
        simple.append(tuple(s))
    orders = tuple(permutations(range(rank)))
    flags = tuple(product(W, orders))

    def flip(k, f):
        w, u = f
        if k == rank - 1:
            return comp(w, simple[u[-1]]), u
        u2 = list(u)
        u2[k], u2[k + 1] = u2[k + 1], u2[k]
        return w, tuple(u2)

    for k in range(rank):
        assert all(flip(k, f) != f and flip(k, flip(k, f)) == f for f in flags)
    for i in range(rank):
        for j in range(i + 2, rank):
            assert all(flip(i, flip(j, f)) == flip(j, flip(i, f)) for f in flags)
    last = lambda f: flip(rank - 1, flip(rank - 2, f))
    cycles = permutation_cycles(flags, last)
    center = [w for w in W if all(comp(w, s) == comp(s, w) for s in simple)]
    tuples = {tuple(comp(comp(w, s), inv(w)) for s in simple) for w in W}
    result = dict(group_order=len(W), flags=len(flags), center_order=len(center),
                  reflection_tuples=len(tuples),
                  last_cycles=dict(sorted(Counter(map(len, cycles)).items())))
    if rank == 2:
        f = (identity, (0, 1))
        orbit = []
        for _ in range(6):
            orbit.append(f)
            f = last(f)
        expected = [((0, 1, 2), (0, 1)), ((1, 0, 2), (1, 0)),
                    ((1, 2, 0), (0, 1)), ((2, 1, 0), (1, 0)),
                    ((2, 0, 1), (0, 1)), ((0, 2, 1), (1, 0))]
        assert orbit == expected and f == expected[0]
        result['displayed_six_states'] = orbit
    return result


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def mi(a):
    return tuple(zip(*a))


def b2_tuples():
    W = []
    for p in permutations(range(2)):
        for signs in product([-1, 1], repeat=2):
            W.append(tuple(tuple(signs[j] if i == p[j] else 0 for j in range(2))
                           for i in range(2)))
    s = ((-1, 0), (0, 1))
    t = ((0, 1), (1, 0))
    center = [a for a in W if all(mm(a, b) == mm(b, a) for b in W)]
    fibers = Counter(tuple(mm(mm(a, r), mi(a)) for r in [s, t]) for a in W)
    assert len(W) == 8 and len(center) == 2 and len(fibers) == 4
    assert set(fibers.values()) == {2}
    return dict(order=8, center=center, labelled_tuples=4, fiber_sizes=sorted(fibers.values()),
                squared_root_lengths=[1, 2])


def apply_binary(columns, v):
    value = 0
    for i in range(3):
        if v & (1 << i):
            value ^= columns[i]
    return value


def binary_flags():
    vectors = range(1, 8)
    planes = {tuple(sorted([0, a, b, a ^ b])) for a in vectors for b in vectors if a != b}
    flags = {(v, p) for p in planes for v in p if v}
    GL = [(a, b, c) for a in vectors for b in vectors if b != a
          for c in vectors if c not in {a, b, a ^ b}]
    B = [(1, 2 ^ a, 4 ^ b ^ (2 * c)) for a, b, c in product(range(2), repeat=3)]

    def act(g, f):
        return apply_binary(g, f[0]), tuple(sorted(apply_binary(g, x) for x in f[1]))

    base = (1, (0, 1, 2, 3))
    assert len(planes) == 7 and len(flags) == 21 and len(GL) == 168 and len(B) == 8
    assert {act(g, base) for g in GL} == flags
    assert {g for g in GL if act(g, base) == base} == set(B)
    cells = []
    covered = set()
    for w in permutations(range(3)):
        f = act(tuple(1 << i for i in w), base)
        cell = {act(g, f) for g in B}
        length = sum(w[i] > w[j] for i in range(3) for j in range(i + 1, 3))
        assert len(cell) == 2 ** length and not (cell & covered)
        covered |= cell
        cells.append(dict(permutation=w, length=length, cardinality=len(cell)))
    assert covered == flags
    return dict(planes=7, flags=21, GL3_order=168, Borel_order=8, cells=cells)


def groups_and_curvature():
    orders = {q: [q - 1, q * (q - 1), q * (q * q - 1),
                  q * (q - 1) ** 2 * (q + 1), q ** 3 * (q - 1) ** 2 * (q + 1)]
              for q in [2, 3, 4, 5]}
    assert orders[2] == [1, 2, 6, 6, 24]
    assert orders[3] == [2, 6, 24, 48, 432]
    assert orders[4] == [3, 12, 60, 180, 2880]
    assert orders[5] == [4, 20, 120, 480, 12000]
    curvature = {(p, q): Fraction(1, p) + Fraction(1, q) - Fraction(1, 2)
                 for p, q in [(3, 3), (3, 4), (4, 4), (3, 7)]}
    assert list(curvature.values()) == [Fraction(1, 6), Fraction(1, 12), 0, Fraction(-1, 42)]
    for p, q, V, E, F in [(3, 3, 4, 6, 4), (3, 4, 8, 12, 6), (4, 4, 15, 30, 15)]:
        assert p * V == 2 * E == q * F
        assert V - E + F == 2 * E * curvature[p, q]
    return dict(group_order_rows=orders,
                curvature={str(k): str(v) for k, v in curvature.items()},
                hyperbolic_genus_g_counts=['28(g-1)', '42(g-1)', '12(g-1)'])


report = dict(status='PASS', A2=coxeter_flags(2), A3=coxeter_flags(3),
              B2=b2_tuples(), finite_field_A2=binary_flags(),
              arithmetic=groups_and_curvature())
assert report['A2']['last_cycles'] == {6: 2}
assert report['A3']['last_cycles'] == {4: 12, 6: 16}
path = Path(__file__).with_suffix('.json')
path.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
