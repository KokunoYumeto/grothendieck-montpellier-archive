#!/usr/bin/env python3
"""Exact necessary-condition controls for the GGP genus-two application.

These are not a computational certification of Chow nonvanishing.
Only Python's standard library is used.
"""
import argparse
import json
from datetime import datetime, timezone
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def trim(p):
    p = list(map(Fraction, p))
    while p and p[-1] == 0:
        p.pop()
    return p


def remainder(a, b):
    a, b = trim(a), trim(b)
    if not b:
        raise ZeroDivisionError
    while len(a) >= len(b):
        c, shift = a[-1] / b[-1], len(a) - len(b)
        for i, x in enumerate(b):
            a[i + shift] -= c * x
        a = trim(a)
    return a


def gcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, remainder(a, b)
    return [x / a[-1] for x in a] if a else []


def derivative(a):
    return [i * a[i] for i in range(1, len(a))]


def rank(a):
    if not a:
        return 0
    a = [list(map(Fraction, row)) for row in a]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        v = a[r][c]
        a[r] = [x / v for x in a[r]]
        for i in range(len(a)):
            if i != r:
                v = a[i][c]
                a[i] = [x - v * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def contraction_matrix(g):
    """x -> sum_i e_i^dual tensor (x wedge e_i), up to a global sign."""
    pairs = list(combinations(range(g), 2))
    row_keys = [(i, pair) for i in range(g) for pair in pairs]
    a = [[0] * g for _ in row_keys]
    lookup = {key: i for i, key in enumerate(row_keys)}
    for source in range(g):
        for i in range(g):
            if source == i:
                continue
            pair = tuple(sorted((source, i)))
            a[lookup[(i, pair)]][source] = 1 if source < i else -1
    return a


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).resolve().parents[1] /
                        'records/CH02_RECTANGLE_CHAR0_CONTROLS.json')
    args = parser.parse_args()
    f = [0, -1, 0, 0, 0, 1]  # x^5-x
    f_gcd = gcd(f, derivative(f))
    assert f_gcd == [1]
    finite_branch_points = len(f) - 1
    total_branch_points = finite_branch_points + 1
    twice_genus_minus_two = -4 + total_branch_points
    genus = (twice_genus_minus_two + 2) // 2
    assert genus == 2 and twice_genus_minus_two == 2

    # (x-1)^2(x+1) = x^3-x^2-x+1 is singular in the affine model.
    repeated = [1, -1, -1, 1]
    repeated_gcd = gcd(repeated, derivative(repeated))
    assert len(repeated_gcd) > 1

    matrix_checks = []
    for g in range(1, 7):
        a = contraction_matrix(g)
        actual = rank(a)
        expected = 0 if g == 1 else g
        assert actual == expected
        matrix_checks.append({'genus': g, 'target_dimension': len(a),
                              'rank': actual, 'expected_rank': expected,
                              'matrix': a if g <= 2 else None,
                              'role': 'negative control' if g == 1 else 'positive control'})

    result = {
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Exact polynomial and Hodge-linear-algebra controls; no automated Chow nonvanishing claim',
        'curve': {'equation': 'y^2=x^5-x', 'gcd_f_fprime': [str(x) for x in f_gcd],
                  'finite_branch_points': finite_branch_points,
                  'total_branch_points_including_infinity': total_branch_points,
                  'genus': genus, 'canonical_degree': twice_genus_minus_two},
        'singular_negative_control': {'polynomial': '(x-1)^2(x+1)',
                                      'gcd_f_fprime': [str(x) for x in repeated_gcd],
                                      'squarefree_test_rejected': True},
        'hodge_contraction': matrix_checks,
        'all_checks_passed': True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_passed': True,
                      'genus_two_matrix': contraction_matrix(2)}))


if __name__ == '__main__':
    main()
