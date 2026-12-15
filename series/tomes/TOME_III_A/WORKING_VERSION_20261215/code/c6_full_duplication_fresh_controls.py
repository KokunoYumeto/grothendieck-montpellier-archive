#!/usr/bin/env python3
"""Exact finite algebra controls for the separate full-duplication proof.

These are not GT membership tests.  Inputs are arbitrary finite free words
or Laurent polynomials; the infinite-domain proof is the accompanying note.
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


def clean(p):
    return {k: v for k, v in p.items() if v}


def add(*terms):
    result = {}
    for scalar, term in terms:
        for key, value in term.items():
            result[key] = result.get(key, 0) + scalar * value
    return clean(result)


def mul(a, b):
    result = {}
    for (ax, ay), av in a.items():
        for (bx, by), bv in b.items():
            key = (ax + bx, ay + by)
            result[key] = result.get(key, 0) + av * bv
    return clean(result)


def mono(x, y, coefficient=1):
    return {(x, y): coefficient} if coefficient else {}


ONE = mono(0, 0)
X_MINUS_ONE = add((1, mono(1, 0)), (-1, ONE))
Y_MINUS_ONE = add((1, mono(0, 1)), (-1, ONE))
U = mul(X_MINUS_ONE, Y_MINUS_ONE)


def power_substitute(p, a):
    return {(a * x, a * y): v for (x, y), v in p.items()}


def geometric_sum(a, coordinate):
    result = {}
    if a > 0:
        indices, coefficient = range(a), 1
    elif a < 0:
        indices, coefficient = range(a, 0), -1
    else:
        return result
    for i in indices:
        result[(i, 0) if coordinate == 0 else (0, i)] = coefficient
    return result


def beta_of_R(r):
    return add((1, ONE), (1, mul(U, r)))


def check_geometric_normalization():
    polynomials = [
        {},
        mono(0, 0, 2),
        {(1, 0): 3, (0, -1): -2, (-2, 1): 1},
        {(2, -3): -4, (-1, 2): 5, (0, 0): 1},
    ]
    cases = 0
    for a in [-5, -1, 1, 3, 7]:
        px = geometric_sum(a, 0)
        py = geometric_sum(a, 1)
        assert mul(X_MINUS_ONE, px) == add((1, mono(a, 0)), (-1, ONE))
        assert mul(Y_MINUS_ONE, py) == add((1, mono(0, a)), (-1, ONE))
        for rg in polynomials:
            for rh in polynomials:
                bg = beta_of_R(rg)
                rh_sub = power_substitute(rh, a)
                rgh = add((1, rg), (1, mul(mul(mul(px, py), bg), rh_sub)))
                left = beta_of_R(rgh)
                right = mul(bg, power_substitute(beta_of_R(rh), a))
                assert left == right, ("geometric normalization", a, rg, rh)
                cases += 1
    return cases


def inverse_word(word):
    return [-letter for letter in reversed(word)]


def commutator(a, b):
    return a + b + inverse_word(a) + inverse_word(b)


def fox(word):
    """Left abelianized Fox derivatives, with letters +/-1=x, +/-2=y."""
    dx, dy = {}, {}
    ex = ey = 0
    for letter in word:
        if letter == 1:
            dx = add((1, dx), (1, mono(ex, ey)))
            ex += 1
        elif letter == -1:
            ex -= 1
            dx = add((1, dx), (-1, mono(ex, ey)))
        elif letter == 2:
            dy = add((1, dy), (1, mono(ex, ey)))
            ey += 1
        elif letter == -2:
            ey -= 1
            dy = add((1, dy), (-1, mono(ex, ey)))
        else:
            raise AssertionError("invalid letter")
    return dx, dy, (ex, ey)


def ell_zero(word, n):
    ex = result = 0
    for letter in word:
        if abs(letter) == 1:
            ex += 1 if letter > 0 else -1
        elif ex % n == 0:
            result += 1 if letter > 0 else -1
    assert ex % n == 0
    return result


def check_inversion():
    rng = random.Random(10169)
    words = [[1, 2, -1, -2]]
    for _ in range(63):
        a = [rng.choice([1, -1, 2, -2]) for _ in range(rng.randint(1, 12))]
        b = [rng.choice([1, -1, 2, -2]) for _ in range(rng.randint(1, 12))]
        t = [rng.choice([1, -1, 2, -2]) for _ in range(rng.randint(0, 8))]
        w = commutator(a, b)
        words.append(t + w + inverse_word(t) + commutator(b, a))

    coordinate_cases = 0
    for w in words:
        iw = [-letter for letter in w]
        dx, dy, ab = fox(w)
        idx, idy, iab = fox(iw)
        assert ab == (0, 0) == iab
        assert idx == mul(mono(-1, 0, -1), power_substitute(dx, -1))
        assert idy == mul(mono(0, -1, -1), power_substitute(dy, -1))
        for n in range(1, 18):
            assert ell_zero(iw, n) == -ell_zero(w, n)
            coordinate_cases += 1

    _, comm_iota_dy, _ = fox([-1, -2, 1, 2])
    assert comm_iota_dy == mul(X_MINUS_ONE, mono(-1, -1))

    r_samples = [
        mono(0, 0),
        {(2, 0): 1, (0, -3): -4, (1, 1): 2},
        {(-3, 2): 7, (2, -3): 7, (0, 0): -1},
    ]
    for r in r_samples:
        r_iota = mul(mono(-1, -1), power_substitute(r, -1))
        assert beta_of_R(r_iota) == power_substitute(beta_of_R(r), -1)
    return {
        "free_commutator_words": len(words),
        "Schreier_Y0_sign_cases": coordinate_cases,
        "beta_inversion_polynomials": len(r_samples),
    }


def t_mul(a, b, order):
    return ((a[0] + b[0]) % order, a[1] + b[1])


def t_power(a, n, order):
    return ((a[0] * n) % order, a[1] * n)


def gamma(a):
    return {} if a == (0, 0) else {a: 1}


def b_coboundary(a, b, order):
    """Exponent vector of Gamma(a) Gamma(b) / Gamma(ab), Gamma(1)=1."""
    return add((1, gamma(a)), (1, gamma(b)), (-1, gamma(t_mul(a, b, order))))


def E(r, x, order):
    assert order % r == 0
    numerator = {}
    denominator = {}
    for k in range(r):
        numerator = add(
            (1, numerator), (1, b_coboundary(x, t_power(x, k, order), order))
        )
        root = (k * (order // r), 0)
        denominator = add((1, denominator), (1, b_coboundary(root, x, order)))
    return add((1, numerator), (-1, denominator))


def check_coset_composition():
    cases = 0
    shifted_cases = 0
    for m in range(1, 9):
        for n in range(1, 9):
            order = m * n
            for shifted in [False, True]:
                reps = [
                    (a + n * ((a * a + 3 * a + 1) % m) if shifted else a, 0)
                    for a in range(n)
                ]
                reps = [(a % order, b) for a, b in reps]
                assert len({a % n for a, _ in reps}) == n
                assert {t_power(a, m, order) for a in reps} == {
                    (m * j, 0) for j in range(n)
                }
                for x0 in [(0, 1), (3, 2), (5, 0)]:
                    x = (x0[0] % order, x0[1])
                    left = E(m * n, x, order)
                    right = E(n, t_power(x, m, order), order)
                    for a in reps:
                        right = add(
                            (1, right),
                            (1, E(m, t_mul(a, x, order), order)),
                            (-1, E(m, a, order)),
                        )
                    assert left == right, ("coset composition", m, n, reps, x)
                    cases += 1
                    shifted_cases += int(shifted)
    return {
        "exact_symbolic_cases": cases,
        "noncanonical_representative_cases": shifted_cases,
        "range_m_n": [1, 8],
        "boundary_cases_m_or_n_one_included": True,
        "coefficient_model": "free abelian Gamma exponent vectors on mu_(mn) x Z",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "status": "PASS",
        "model_record": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "scope": (
            "Exact finite algebra controls only. Arbitrary free-group words and "
            "Laurent polynomials are not certified GT elements. These controls "
            "do not replace the complete proofs or the declared classical inputs."
        ),
        "geometric_sum_crossed_beta_cases": check_geometric_normalization(),
        "simultaneous_generator_inversion": check_inversion(),
        "root_coset_composition": check_coset_composition(),
    }
    output = args.output or Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
