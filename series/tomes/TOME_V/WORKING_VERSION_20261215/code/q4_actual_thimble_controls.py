#!/usr/bin/env python3
"""Finite exact controls for the actual thimble coefficient calculation.

This program tests the printed algebraic maps. It does not construct a
smooth family or certify the geometric existence and support assertions.
The nonzero C2 control must fail the unqualified interchange assertion.
"""
from itertools import permutations, product
from pathlib import Path
import datetime
import hashlib
import json


class GroupRing:
    def __init__(self, group):
        self.group = list(group)
        self.n = len(group)
        identity = tuple(range(len(group[0])))
        assert self.group[0] == identity
        self.table = [[self.group.index(tuple(a[b[i]] for i in range(len(a))))
                       for b in self.group] for a in self.group]
        self.inverse = [next(j for j in range(self.n) if self.table[i][j] == 0)
                        for i in range(self.n)]
        self.classes = []
        unseen = set(range(self.n))
        while unseen:
            g = min(unseen)
            orbit = {self.table[self.table[h][g]][self.inverse[h]]
                     for h in range(self.n)}
            self.classes.append(orbit)
            unseen -= orbit
        self.products = [[self._multiply(a, b) for b in range(1 << self.n)]
                         for a in range(1 << self.n)]

    def _multiply(self, a, b):
        out = 0
        for i in range(self.n):
            if a >> i & 1:
                for j in range(self.n):
                    if b >> j & 1:
                        out ^= (b >> j & 1) << self.table[i][j]
        return out

    def mul(self, a, b):
        return self.products[a][b]

    def reduced_trace(self, a):
        out = 0
        for i, orbit in enumerate(self.classes[1:]):
            out |= (sum(a >> g & 1 for g in orbit) % 2) << i
        return out

    def mm(self, a, b):
        def entry(i, j):
            value = 0
            for k in range(len(b)):
                value ^= self.mul(a[i][k], b[k][j])
            return value
        return tuple(tuple(entry(i, j) for j in range(len(b[0])))
                     for i in range(len(a)))

    def trace(self, a):
        value = 0
        for i in range(len(a)):
            value ^= a[i][i]
        return self.reduced_trace(value)


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def elementary(n, j, k, x):
    a = [list(row) for row in identity(n)]
    a[j][k] = x
    return tuple(map(tuple, a))


def add(a, b):
    return tuple(tuple(x ^ y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def inverse_binary(a):
    n = len(a)
    rows = [list(a[i]) + list(identity(n)[i]) for i in range(n)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        for i in range(n):
            if i != j and rows[i][j]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[j])]
    return tuple(tuple(row[n:]) for row in rows)


def grassmann(ring, R, S, j, k, u, v):
    value = 0
    for p in range(len(R)):
        pairing = ring.mul(u, S[k][p]) & ring.mul(v, S[k][p])
        value ^= ring.mul(R[p][j], pairing)
    return ring.reduced_trace(value)


ring = GroupRing(sorted(permutations(range(3))))
assert ring.n == 6 and [len(c) for c in ring.classes] == [1, 3, 2]
cyclic_checks = 0
for a, b in product(range(64), repeat=2):
    assert ring.reduced_trace(ring.mul(a, b)) == ring.reduced_trace(ring.mul(b, a))
    cyclic_checks += 1

prefixes = []
for entries in product((0, 1), repeat=9):
    R = tuple(tuple(entries[3*i:3*i+3]) for i in range(3))
    S = inverse_binary(R)
    if S is not None:
        assert ring.mm(R, S) == identity(3) == ring.mm(S, R)
        prefixes.append((R, S))
assert len(prefixes) == 168
batch_checks = prefix_checks = 0
sample_x = sorted({0, 63, *(1 << i for i in range(6))})
for R0, S0 in prefixes:
    for j, k in permutations(range(3), 2):
        for x in sample_x:
            R = ring.mm(R0, elementary(3, j, k, x))
            S = ring.mm(elementary(3, j, k, x), S0)
            assert tuple(R[p][j] for p in range(3)) == tuple(R0[p][j] for p in range(3))
            assert S[k] == S0[k]
            assert ring.mm(R, S) == identity(3) == ring.mm(S, R)
            prefix_checks += 1
        for u, v in product((1 << i for i in range(6)), repeat=2):
            assert grassmann(ring, R0, S0, j, k, u, v) == 0
            batch_checks += 1

c2 = GroupRing([(0, 1), (1, 0)])
bad_R = elementary(2, 1, 0, 3)
assert c2.mm(bad_R, bad_R) == identity(2)
bad_value = grassmann(c2, bad_R, bad_R, 0, 1, 1, 2)
assert bad_value == 1  # [g], nonzero in F2[C2]/F2[1]
assert grassmann(c2, identity(2), identity(2), 0, 1, 1, 2) == 0

# The two upper windows have different standard columns, separated by P.
U = ((1, 0), (1, 1))
P = ((1, 1), (0, 1))  # reduction modulo2 of the signed integer lower slide
V = P
assert ring.mm(ring.mm(P, U), V) == ((0, 1), (1, 0))
window_checks = 0
for x in range(64):
    birth = elementary(2, 1, 0, x)
    birth_inverse = birth
    assert (birth[0][1], birth[1][1]) == (0, 1)
    assert (birth_inverse[0][1], birth_inverse[1][1]) == (0, 1)
    death = ring.mm(ring.mm(P, U), elementary(2, 0, 1, x))
    death_inverse = ring.mm(elementary(2, 0, 1, x), ring.mm(U, P))
    assert ring.mm(death, death_inverse) == identity(2)
    assert (death[0][0], death[1][0]) == (0, 1)
    assert (death_inverse[0][1], death_inverse[1][1]) == (1, 0)
    window_checks += 1

def int_mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))

signed_U = ((1, 0), (1, 1))
signed_P = signed_V = ((1, -1), (0, 1))
assert int_mm(signed_P, signed_U) == ((0, -1), (1, 1))
assert int_mm(int_mm(signed_P, signed_U), signed_V) == ((0, -1), (1, 0))

# Elementary and diagonal changes of bases, with exact inverse maps.
changes = [(identity(2), identity(2)), (((0, 1), (1, 0)), ((0, 1), (1, 0)))]
for j, k in ((0, 1), (1, 0)):
    for g in range(6):
        Q = elementary(2, j, k, 1 << g)
        changes.append((Q, Q))
for j in range(2):
    for g in range(6):
        Q = [list(row) for row in identity(2)]
        Qi = [list(row) for row in identity(2)]
        Q[j][j], Qi[j][j] = 1 << g, 1 << ring.inverse[g]
        changes.append((tuple(map(tuple, Q)), tuple(map(tuple, Qi))))
basis = []
for i, j, g in product(range(2), range(2), range(6)):
    X = [[0, 0], [0, 0]]
    X[i][j] = 1 << g
    basis.append(tuple(map(tuple, X)))
conjugation_checks = frame_checks = lower_checks = 0
for Q, Qi in changes:
    assert ring.mm(Q, Qi) == identity(2) == ring.mm(Qi, Q)
    for A in basis:
        assert ring.trace(ring.mm(ring.mm(Qi, A), Q)) == ring.trace(A)
        conjugation_checks += 1
        for e0, e1 in product((0, 1), repeat=2):
            delta = ((e0, 0), (0, e1))
            adjusted = add(A, ring.mm(Q, delta))
            assert ring.trace(ring.mm(Qi, adjusted)) == ring.trace(ring.mm(Qi, A))
            frame_checks += 1
        for L, Li in changes:
            lhs = ring.mm(ring.mm(Qi, Li), ring.mm(L, A))
            assert lhs == ring.mm(Qi, A)
            lower_checks += 1

schur_checks = 0
for x, y in product((1 << i for i in range(6)), repeat=2):
    M = ((1, x), (y, 1 ^ ring.mul(y, x)))
    L = ((1, 0), (y, 1))
    Q = ((1, x), (0, 1))
    Mi = ring.mm(Q, L)
    assert ring.mm(ring.mm(L, M), Q) == identity(2)
    assert ring.mm(M, Mi) == identity(2)
    for A in basis:
        if A[0][0]:
            continue
        changed = ring.mm(ring.mm(L, A), Q)
        expected = A[1][1] ^ ring.mul(y, A[0][1]) ^ ring.mul(A[1][0], x)
        assert changed[0][0] == 0 and changed[1][1] == expected
        assert ring.trace(ring.mm(Mi, A)) == ring.reduced_trace(expected)
        schur_checks += 1

result = {
    'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'scope': 'Finite exact coefficient controls only; no computational claim of geometric realization.',
    'status': 'all positive equations passed and the required nonzero interchange control failed the zero gate',
    'S3': {'group_order': 6, 'conjugacy_class_sizes': [1, 3, 2],
           'reduced_trace_cyclicity_checks': cyclic_checks},
    'ordered_batches': {'binary_invertible_prefixes': len(prefixes),
                        'prefix_inverse_and_fixed_row_column_checks': prefix_checks,
                        'same_position_Grassmann_zero_checks': batch_checks},
    'failing_C2_control': {'R': 'I+(1+g)E21', 'pair': ['e12(1)', 'e12(g)'],
                          'reduced_value': '[g]', 'nonzero': bool(bad_value),
                          'identity_prefix_positive_value': 0},
    'separate_windows': {'S3_group_ring_values_checked': window_checks,
                         'signed_PU': [[0, -1], [1, 1]],
                         'signed_PUV': [[0, -1], [1, 0]]},
    'trace_changes': {'change_of_basis_maps': len(changes),
                      'conjugation_checks': conjugation_checks,
                      'frame_rotation_checks': frame_checks,
                      'lower_row_map_checks': lower_checks,
                      'zero_framed_pivot_Schur_checks': schur_checks},
}
program = Path(__file__).resolve()
result['program_sha256'] = hashlib.sha256(program.read_bytes()).hexdigest()
output = program.parent.parent / 'records/work_in_progress/q4_actual_thimble_controls.json'
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
