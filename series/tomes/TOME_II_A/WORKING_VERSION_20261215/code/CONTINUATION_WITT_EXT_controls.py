#!/usr/bin/env python3
"""Pre-source controls reconstructed from Hopf and Witt definitions.

No source-proof implementation is imported. These finite computations do
not replace the general proofs in CONTINUATION_WITT_EXT_BLIND.md.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from math import factorial
from pathlib import Path

import sympy as sp


def reduce_poly(expr, variables, p, truncate=True):
    poly = sp.Poly(sp.expand(expr), *variables)
    result = {}
    for exponents, coefficient in poly.terms():
        if truncate and any(e >= p for e in exponents):
            continue
        coefficient = int(coefficient) % p
        if coefficient:
            result[exponents] = coefficient
    return result


def rank_mod(rows, p):
    if not rows:
        return 0
    a = [[x % p for x in row] for row in rows]
    row_index = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(row_index, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row_index], a[pivot] = a[pivot], a[row_index]
        inverse = pow(a[row_index][column], -1, p)
        a[row_index] = [inverse * x % p for x in a[row_index]]
        for i in range(len(a)):
            if i != row_index and a[i][column]:
                scalar = a[i][column]
                a[i] = [(x - scalar * y) % p for x, y in zip(a[i], a[row_index])]
        row_index += 1
        if row_index == len(a):
            break
    return row_index


def carry(p, x, y):
    c = sp.Poly(((x + y) ** p - x**p - y**p).expand(), x, y)
    assert all(int(v) % p == 0 for v in c.coeffs())
    return sp.expand(c.as_expr() / p)


def squarezero_add(a, b):
    out = defaultdict(lambda: sp.Integer(0), a)
    for mask, coefficient in b.items():
        out[mask] += coefficient
    return {m: sp.expand(c) for m, c in out.items() if sp.expand(c) != 0}


def squarezero_scale(a, coefficient):
    return {m: sp.expand(coefficient * c) for m, c in a.items() if sp.expand(coefficient * c) != 0}


def squarezero_mul(a, b):
    out = defaultdict(lambda: sp.Integer(0))
    for m, c in a.items():
        for n, d in b.items():
            if not m & n:
                out[m | n] += c * d
    return {m: sp.expand(c) for m, c in out.items() if sp.expand(c) != 0}


def squarezero_pow(a, n, tangent_variables):
    if n > tangent_variables and 0 not in a:
        return {}
    out = {0: sp.Integer(1)}
    for _ in range(n):
        out = squarezero_mul(out, a)
    return out


def witt_tangent_sum(p, length):
    # Sum p copies (epsilon_r*a_0,...,epsilon_r*a_(n-1)).
    # Reconstruct the coordinates from integral ghost polynomials.
    coefficients = sp.symbols(f'a0:{length}')
    e1 = {1 << i: sp.Integer(1) for i in range(p)}
    coordinates = []
    for j in range(length):
        numerator = squarezero_scale(e1, p**j * coefficients[j])
        for r in range(j):
            old = squarezero_pow(coordinates[r], p ** (j - r), p)
            numerator = squarezero_add(numerator, squarezero_scale(old, -(p**r)))
        coordinate = squarezero_scale(numerator, sp.Rational(1, p**j))
        for coefficient in coordinate.values():
            assert all(c.q == 1 for c in sp.Poly(coefficient, *coefficients).coeffs())
        coordinates.append(coordinate)
    full_mask = (1 << p) - 1
    restricted_power = []
    for j, coordinate in enumerate(coordinates):
        value = sp.Poly(coordinate.get(full_mask, 0), *coefficients, modulus=p).as_expr()
        expected = 0 if j == 0 else coefficients[j - 1] ** p
        assert sp.Poly(value - expected, *coefficients, modulus=p).is_zero
        restricted_power.append(str(value))
    return restricted_power


def run_prime(p):
    x, y, z, a = sp.symbols('x y z a')
    c = carry(p, x, y)
    associator = c + c.subs({x: x + y, y: z}, simultaneous=True) - c.subs({x: y, y: z}, simultaneous=True) - c.subs(y, y + z)
    assert not reduce_poly(associator, (x, y, z), p)
    assert not reduce_poly(c - c.xreplace({x: y, y: x}), (x, y), p)

    basis = []
    for i in range(1, p):
        for j in range(i, p):
            basis.append(x**i * y**j if i == j else x**i * y**j + x**j * y**i)
    columns = []
    for f in basis:
        assoc = f + f.subs({x: x + y, y: z}, simultaneous=True) - f.subs({x: y, y: z}, simultaneous=True) - f.subs(y, y + z)
        columns.append(reduce_poly(assoc, (x, y, z), p))
    monomials = sorted(set().union(*(set(column) for column in columns)))
    matrix = [[column.get(m, 0) for column in columns] for m in monomials]
    cocycle_dimension = len(basis) - rank_mod(matrix, p)
    assert cocycle_dimension == p - 1

    coboundaries = [reduce_poly((x + y) ** d - x**d - y**d, (x, y), p) for d in range(2, p)]
    carry_column = reduce_poly(c, (x, y), p)
    all_columns = coboundaries + [carry_column]
    monomials = sorted(set().union(*(set(column) for column in all_columns)))
    rank_with_carry = rank_mod([[column.get(m, 0) for column in all_columns] for m in monomials], p)
    assert rank_with_carry == p - 1
    assert len(coboundaries) == p - 2

    # The homomorphism equation has independent degrees: delta g (2,...,p-1)
    # and a^p*C_p (degree p). Thus a^p and b_2,...,b_(p-1) all vanish.
    assert all(sum(m) == p for m in carry_column)
    assert carry_column[(1, p - 1)] == 1

    # Explicit local splitting after c=a^p, with h(x)=-(a*x,0).
    split_error = -c.subs({x: -a * x, y: -a * y}, simultaneous=True) - a**p * c
    assert sp.Poly(sp.expand(split_error), a, x, y, modulus=p).is_zero

    powers = {str(n): witt_tangent_sum(p, n) for n in (1, 2, 3)}
    assert powers['2'][1] != '0'  # Must-fail: every Witt tangent has zero p-power.
    assert -factorial(p - 1) % p == 1

    # Must-fail: nilpotent-valued Hom points can be discarded. The point
    # a=e in k[e]/e^p is nonzero and has no lift through k[e]/e^(p+1).
    # For any lift e+b*e^p, the pth power is e^p modulo e^(p+1).
    e, b = sp.symbols('e b')
    lifted_power = sp.Poly(sp.expand((e + b * e**p) ** p), e, b, modulus=p)
    surviving = {exponents: coefficient for exponents, coefficient in lifted_power.terms() if exponents[0] < p + 1 and coefficient}
    assert surviving == {(p, 0): 1}

    return {'p': p, 'symmetric_cocycle_dimension': cocycle_dimension,
            'coboundary_dimension': p - 2, 'extension_class_dimension': 1,
            'hom_representing_ideal': 'a^p=0; b_2=...=b_(p-1)=0',
            'witt_restricted_power_from_integral_ghosts': powers,
            'global_obstruction_coefficient': 'c + w_(-2)^p',
            'root_cover_splitting': 'verified after c=a^p',
            'must_fail_discard_nilpotent_hom_coordinates': 'detected by nonliftable a=e',
            'must_fail_zero_restricted_power_on_W2': 'detected from integral ghosts'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = {'status': 'pass', 'phase': 'pre-source blind controls',
              'model': 'GPT-6 Astra Pro', 'effort': 'not independently exposed',
              'scope': 'finite computations, not a proof of the general theorem',
              'primes': [run_prime(p) for p in (2, 3, 5, 7)]}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': 'pass', 'primes': [2, 3, 5, 7], 'output': str(args.output)}))


if __name__ == '__main__':
    main()
