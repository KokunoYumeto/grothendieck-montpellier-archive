#!/usr/bin/env python3
"""Finite controls for C6_odd_anderson_characters.tex.

Source-aware: supplied odd-Anderson proofs were read before this code.
No test constructs an element of GT or asserts a nonzero GT character.
The proof of integral existence and the arithmetic input remain analytic.
"""

from fractions import Fraction
from pathlib import Path
import json


S = {pow(2, j, 33) for j in range(10)}
expected_S = {1, 2, 4, 8, 16, 32, 31, 29, 25, 17}
assert S == expected_S and pow(2, 10, 33) == 1
assert pow(2, 5, 33) == 32 and pow(2, 9, 33) == 17
assert {17 * a % 33 for a in S} == S
assert {-a % 33 for a in S} == S


def gamma_bit(s):
    s = s % 1
    a, n = s.numerator, s.denominator
    primary = 1
    while n % 17 == 0:
        n //= 17
        primary *= 17
    if n == 1:
        return 0
    tame = Fraction(a * pow(primary, -1, n) % n, n)
    return int(tame.denominator == 33 and tame.numerator in S)


duplication_counts = {}
for modulus in (264, 4488):
    for a in range(modulus):
        s = Fraction(a, modulus)
        assert (gamma_bit(s) + gamma_bit(s + Fraction(1, 2))
                - gamma_bit(2 * s) - gamma_bit(Fraction(1, 2))) % 2 == 0
    duplication_counts[str(modulus)] = modulus

dyadic_counts = {}
for n in (1, 2, 4, 8, 16):
    for a in range(264):
        s = Fraction(a, 264)
        parity = sum(gamma_bit(s + Fraction(j, n)) for j in range(n))
        parity -= gamma_bit(n * s)
        parity -= sum(gamma_bit(Fraction(j, n)) for j in range(n))
        assert parity % 2 == 0
    dyadic_counts[str(n)] = 264

eleven_args = [(11 + 3 * j) % 33 for j in range(11)]
negative_args = sorted(set(eleven_args) & S)
assert negative_args == [2, 8, 17, 29, 32]
assert gamma_bit(Fraction(11, 3)) == 0
assert all(gamma_bit(Fraction(j, 11)) == 0 for j in range(11))
assert sum(gamma_bit(Fraction(1, 3) + Fraction(j, 11))
           for j in range(11)) == 5


def mul(x, y):
    a, b = x
    c, d = y
    return ((a * c - b * d) % 17, (a * d + b * c - b * d) % 17)


def power(x, n):
    result = (1, 0)
    while n:
        if n & 1:
            result = mul(result, x)
        x = mul(x, x)
        n //= 2
    return result


one, minus_one, omega = (1, 0), (16, 0), (0, 1)
assert power(omega, 3) == one and omega != one
norm_one = [(a, b) for a in range(17) for b in range(17)
            if power((a, b), 18) == one]
assert len(norm_one) == 18
for x in norm_one:
    assert mul(power(x, 17), x) == one
    assert power(x, 9) in (one, minus_one)
for x in norm_one:
    for y in norm_one:
        assert power(mul(x, y), 9) == mul(power(x, 9), power(y, 9))
assert power(omega, 9) == one
assert power(minus_one, 9) == minus_one


characters = {(a, b) for a in range(1, 11) for b in (1, 2)}


def orbits(points, action):
    unseen = set(points)
    result = []
    while unseen:
        start = min(unseen)
        orbit = []
        x = start
        while x not in orbit:
            orbit.append(x)
            x = action(x)
        assert x == start
        unseen.difference_update(orbit)
        result.append(orbit)
    return result


frob = lambda v: (17 * v[0] % 11, 17 * v[1] % 3)
frob_orbits = orbits(characters, frob)
assert sorted(map(len, frob_orbits)) == [10, 10]
omega_orbits = orbits({(a, 1) for a in range(1, 11)},
                      lambda v: (17 * 17 * v[0] % 11, 1))
assert sorted(map(len, omega_orbits)) == [5, 5]
assert [sum(k % 3 == r for k in range(11)) for r in range(3)] == [4, 4, 3]

result = {
    "scope": "source-aware finite controls only; no GT realization asserted",
    "all_passed": True,
    "S_sorted": sorted(S),
    "duplication_cases_by_modulus": duplication_counts,
    "dyadic_cases_by_n": dyadic_counts,
    "eleventh_negative_numerators": negative_args,
    "eleventh_expression": -1,
    "norm_one_order_in_F289": len(norm_one),
    "quadratic_sign_homomorphism_pairs": len(norm_one) ** 2,
    "Frobenius_character_orbits": frob_orbits,
    "Frobenius_squared_omega_orbits": omega_orbits,
    "numerator_residue_multiplicities": [4, 4, 3],
}
output = Path(__file__).with_suffix('.json')
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({"all_passed": True, "output": str(output),
                  "duplication_cases": sum(duplication_counts.values()),
                  "dyadic_cases": sum(dyadic_counts.values()),
                  "sign_pairs": 324}))
