#!/usr/bin/env python3
"""Definition-based controls for the gentle parity reconstruction.

Exposure classification: separate source-exposed reconstruction / targeted
check, not a clean statement-alone independent proof. Before this task, an
earlier rg lookup had exposed the decisive parity-proof fragment
rho_d = c_0 + c_d in 2 Zhat. The program itself is newly written and reads
no earlier parity proof or control.

The word calculations verify cyclic Schreier rewriting and its covariance.
Their integer multipliers are units only in the tested finite cyclic
quotient; they are not asserted to define actual gentle-group elements.
The reflection checks are finite abelian data satisfying the supplied
symmetry interface, not a construction or test of gentle membership.
"""

from __future__ import annotations

from itertools import product
from math import gcd
import json


Letter = tuple[str, int]
Word = list[Letter]


def power(generator: str, exponent: int) -> Word:
    return [(generator, 1 if exponent >= 0 else -1)] * abs(exponent)


def invert(word: Word) -> Word:
    return [(generator, -exponent) for generator, exponent in reversed(word)]


def commutator(left: Word, right: Word) -> Word:
    return left + right + invert(left) + invert(right)


def conjugate(word: Word, by: Word) -> Word:
    return by + word + invert(by)


def exponent_sums(word: Word) -> tuple[int, int]:
    return tuple(sum(e for generator, e in word if generator == selected) for selected in ("x", "y"))


def schreier(word: Word, n: int) -> tuple[int, tuple[int, ...]]:
    """Abelian cyclic Schreier coordinates in X=x**n, Y_j=x**j*y*x**(-j)."""
    x_total = 0
    y_coordinates = [0] * n
    for generator, exponent in word:
        if generator == "x":
            x_total += exponent
        else:
            y_coordinates[x_total % n] += exponent
    assert x_total % n == 0, "The word must belong to W_n."
    return x_total // n, tuple(y_coordinates)


def substitute_gentle_form(word: Word, multiplier: int, conjugator: Word) -> Word:
    """Substitute x -> x**multiplier, y -> f**(-1)*y**multiplier*f."""
    result: Word = []
    for generator, exponent in word:
        if generator == "x":
            result += power("x", multiplier * exponent)
        else:
            result += invert(conjugator) + power("y", multiplier * exponent) + conjugator
    return result


x, y = power("x", 1), power("y", 1)
c = commutator(x, y)
commutator_words: list[Word] = [
    [],
    c,
    invert(c),
    c + c,
    commutator(power("x", 2), y),
    commutator(x, power("y", 2)),
    conjugate(c, power("x", -2)),
    conjugate(c, power("x", 3) + power("y", -1)),
    c + conjugate(invert(c), power("x", 2)),
]
assert all(exponent_sums(word) == (0, 0) for word in commutator_words)

# Directly compare the inclusion W_{2d} -> W_d on actual finite words.
cover_cases = 0
for d in range(1, 13):
    words = commutator_words + [
        power("x", 2 * d),
        power("x", -4 * d) + conjugate(power("y", 3), power("x", d + 1)),
    ]
    for word in words:
        a_large, c_large = schreier(word, 2 * d)
        a_small, c_small = schreier(word, d)
        assert a_small == 2 * a_large
        assert c_small == tuple(c_large[j] + c_large[j + d] for j in range(d))
        cover_cases += 1

# Test the complete abelian action, including the X coordinate, by literal
# word substitution. These checks do not assume the parity conclusion.
action_cases = 0
crossed_cases = 0
for n in range(1, 10):
    multipliers = [u for u in (-7, -5, -3, -1, 1, 3, 5, 7) if gcd(u, n) == 1]
    basis_words = [power("x", n)] + [conjugate(y, power("x", j)) for j in range(n)]
    mixed_words = basis_words + [
        power("x", -2 * n) + conjugate(power("y", 2), power("x", n - 1)) + power("y", -3)
    ]
    for multiplier in multipliers:
        for conjugator in commutator_words:
            for word in mixed_words:
                a, coefficients = schreier(word, n)
                actual_a, actual_coefficients = schreier(substitute_gentle_form(word, multiplier, conjugator), n)
                expected = [0] * n
                for j, value in enumerate(coefficients):
                    expected[multiplier * j % n] += multiplier * value
                assert actual_a == multiplier * a
                assert actual_coefficients == tuple(expected)
                action_cases += 1
            for word_h in commutator_words:
                word_gh = conjugator + substitute_gentle_form(word_h, multiplier, conjugator)
                rho_g = -schreier(conjugator, n)[1][0]
                rho_h = -schreier(word_h, n)[1][0]
                rho_gh = -schreier(word_gh, n)[1][0]
                assert rho_gh == rho_g + multiplier * rho_h
                crossed_cases += 1

# Exhaust every reflection-invariant vector in (Z/8)^(2d) for d <= 4,
# and select the zero-sum vectors independently of the desired conclusion.
modulus = 8
reflection_candidates = 0
reflection_zero_sum_cases = 0
for d in range(1, 5):
    for independent in product(range(modulus), repeat=d + 1):
        coefficients = [0] * (2 * d)
        coefficients[0], coefficients[d] = independent[0], independent[d]
        for j in range(1, d):
            coefficients[j] = coefficients[2 * d - j] = independent[j]
        reflection_candidates += 1
        assert all(coefficients[j] == coefficients[-j % (2 * d)] for j in range(2 * d))
        if sum(coefficients) % modulus:
            continue
        rho_d = -(coefficients[0] + coefficients[d]) % modulus
        assert rho_d % 2 == 0
        assert rho_d == 2 * sum(coefficients[1:d]) % modulus
        reflection_zero_sum_cases += 1

# Adverse cases isolate actual logical requirements. They are partial
# abelian data / formal substitutions, never counterexamples in G0.
same_cover_only = [1, -1]  # W_2: zero sum and reflection symmetry.
assert sum(same_cover_only) == 0
assert all(same_cover_only[j] == same_cover_only[-j % 2] for j in range(2))
assert (-same_cover_only[0]) % 2 == 1

without_reflection = [1, -1, 0, 0]  # W_4: zero sum, not reflection-invariant.
assert sum(without_reflection) == 0
assert without_reflection[1] != without_reflection[3]
assert (-(without_reflection[0] + without_reflection[2])) % 2 == 1

bad_n, bad_multiplier = 2, 2
bad_actual = -schreier(substitute_gentle_form(c, bad_multiplier, []), bad_n)[1][0]
bad_expected = bad_multiplier * (-schreier(c, bad_n)[1][0])
assert bad_actual != bad_expected

print(json.dumps({
    "status": "PASS",
    "exposure_classification": "Separate source-exposed reconstruction / targeted check; no clean statement-alone independent credit claimed.",
    "cover_transition_word_cases": cover_cases,
    "full_abelian_action_word_cases": action_cases,
    "historical_coordinate_crossed_law_word_cases": crossed_cases,
    "reflection_modulus": modulus,
    "reflection_vectors_exhausted": reflection_candidates,
    "reflection_zero_sum_vectors_checked": reflection_zero_sum_cases,
    "adverse_cases": {
        "symmetry_only_in_W_d_is_insufficient_for_even_d": {
            "d": 2,
            "coefficients": same_cover_only,
            "historical_rho_d_mod_2": (-same_cover_only[0]) % 2,
            "scope": "Partial abelian data; excluded once compatibility with the symmetric W_4 datum is required."
        },
        "zero_sum_without_reflection_in_W_2d_is_insufficient": {
            "d": 2,
            "coefficients_in_W_4": without_reflection,
            "folded_historical_rho_d_mod_2": (-(without_reflection[0] + without_reflection[2])) % 2
        },
        "nonunit_multiplier_loses_the_single_zero_coordinate": {
            "n": bad_n,
            "multiplier": bad_multiplier,
            "actual_historical_coordinate": bad_actual,
            "incorrect_unit_formula_value": bad_expected
        }
    },
    "not_checked_by_finite_controls": [
        "the accepted all-cover symmetry interface",
        "peripheral preservation for every actual gentle element",
        "the actual Galois quadratic calibration and surjectivity of its multiplier",
        "the universal profinite assertion by finite sampling",
        "membership of any sampled word in the gentle group"
    ]
}, indent=2, sort_keys=True))
