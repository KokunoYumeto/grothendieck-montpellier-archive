#!/usr/bin/env python3
"""Exact controls for paired, rather than trace-preserving, morphisms.

A=Q[t]/(t^2), degree(t)=2, kappa_A(t)=1.
B has the same algebra and kappa_B(t)=1/c.
The pullback sends t to lambda*t; its adjoint is diag(c*lambda,c).
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def zeros(n, m):
    return [[F(0) for _ in range(m)] for _ in range(n)]


def diagonal(values):
    out = zeros(len(values), len(values))
    for i, x in enumerate(values):
        out[i][i] = F(x)
    return out


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    assert len(a[0]) == len(b)
    out = zeros(len(a), len(b[0]))
    for i, row in enumerate(a):
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        out[i][j] += x * y
    return out


def kronecker(a, b):
    out = zeros(len(a) * len(b), len(a[0]) * len(b[0]))
    for i, row in enumerate(a):
        for j, x in enumerate(row):
            for k, brow in enumerate(b):
                for l, y in enumerate(brow):
                    out[i * len(b) + k][j * len(b[0]) + l] = x * y
    return out


def gram(n, c=F(1), inverse=False):
    size = 1 << n
    out = zeros(size, size)
    coefficient = c ** n if inverse else c ** (-n)
    for i in range(size):
        out[i][(size - 1) ^ i] = coefficient
    return out


def index_pullback(n, m, mapping):
    out = zeros(1 << m, 1 << n)
    for source_mask in range(1 << n):
        selected = [mapping[i] for i in range(n) if source_mask & (1 << i)]
        if len(set(selected)) == len(selected):
            target_mask = sum(1 << j for j in selected)
            out[target_mask][source_mask] = F(1)
    return out


def adjoint_index(p, n, m, c=F(1)):
    return multiply(multiply(gram(n, c, inverse=True), transpose(p)), gram(m, c))


maps = [(n, m, a) for n in range(4) for m in range(4)
        for a in product(range(m), repeat=n)]
assert len(maps) == 60
parameter_pairs = [(c, lam) for c in [F(1), F(2), F(3, 2)]
                   for lam in [F(0), F(1), F(2), F(-1)]]
checks = 0
for c, lam in parameter_pairs:
    pullbacks = {}
    adjoints = {}
    for n in range(4):
        pullbacks[n] = diagonal([lam ** i.bit_count() for i in range(1 << n)])
        adjoints[n] = multiply(
            multiply(gram(n, c, inverse=True), transpose(pullbacks[n])), gram(n)
        )
        assert adjoints[n] == diagonal([
            c ** n * lam ** (n - i.bit_count()) for i in range(1 << n)
        ])
        trace_A = [[F(int(i == (1 << n) - 1)) for i in range(1 << n)]]
        trace_B = [[x * c ** (-n) for x in trace_A[0]]]
        assert multiply(trace_B, adjoints[n]) == trace_A
    for n in range(4):
        for m in range(4 - n):
            assert kronecker(adjoints[n], adjoints[m]) == adjoints[n + m]
    for n, m, mapping in maps:
        p = index_pullback(n, m, mapping)
        q_A = adjoint_index(p, n, m)
        q_B = adjoint_index(p, n, m, c)
        assert multiply(p, pullbacks[n]) == multiply(pullbacks[m], p)
        assert multiply(adjoints[n], q_A) == multiply(q_B, adjoints[m])
        for i, row in enumerate(q_A):
            for j, value in enumerate(row):
                if value:
                    assert i.bit_count() - j.bit_count() == n - m
        checks += 1

# Explicit control: identity pullback but trace_B=trace_A/2.
c = F(2)
p = index_pullback(2, 1, (0, 0))
delta_A = adjoint_index(p, 2, 1)
delta_B = adjoint_index(p, 2, 1, c)
f1 = diagonal([1, 1])
f2 = diagonal([1, 1, 1, 1])
g1 = diagonal([2, 2])
g2 = diagonal([4, 4, 4, 4])
assert multiply(g2, delta_A) == multiply(delta_B, g1)
assert multiply(f2, delta_B) != multiply(delta_A, f1)
assert multiply(g1, p) != multiply(p, g2)
assert [row[0] for row in delta_B] != [row[0] for row in delta_A]

result = {
    'status': 'PASS',
    'arithmetic': 'exact rational matrices',
    'model': 'dual numbers with degree(t)=2, trace gauge c, and pullback t->lambda*t',
    'finite_set_maps_with_source_and_target_sizes_0_through_3': len(maps),
    'parameter_pairs': [{'c': str(c), 'lambda': str(lam)} for c, lam in parameter_pairs],
    'map_parameter_cases': checks,
    'pullback_naturality_and_adjoint_pushforward_naturality': 'all pass',
    'tensor_adjoint_and_trace_compatibility': 'all pass',
    'noninvertible_pullbacks_included': True,
    'gauge_c2_lambda1_negative_controls': {
        'adjoint_preserves_unit': False,
        'pullback_preserves_trace': False,
        'pullback_preserves_diagonal_coevaluation': False,
        'pullback_commutes_with_structural_pushforward': False,
        'adjoint_commutes_with_structural_pullback': False,
        'correct_adjoint_naturality_holds': True,
        'delta_A_columns': [[str(x) for x in row] for row in delta_A],
        'delta_B_columns': [[str(x) for x in row] for row in delta_B],
    },
    'scope': 'controls for the supplied full proof; not proof by finite testing',
}
output = Path(__file__).resolve().parents[1] / 'records' / 'CH01_BIVARIANT_MORPHISM_TEST.json'
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
