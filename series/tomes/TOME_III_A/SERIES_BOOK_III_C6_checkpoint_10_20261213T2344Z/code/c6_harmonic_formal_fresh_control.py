#!/usr/bin/env python3
"""Definition-based controls for the fresh tame-Teichmueller construction.

This program was written without reading any target proof, inherited record,
or pre-existing target control.  It does not construct an arithmetic element
or purport to check an infinite completed group ring by finite enumeration.
It checks the independently derived C4 residue shadow, its integral CRT
realization, and the Schreier-coordinate formula used in the written proof.
The E_n convention is the corrected canonical convention

    prod_{j=0}^{n-1} B(X,X**j) / prod_{zeta**n=1} B(zeta,X).
"""

from __future__ import annotations

import json


PRIME = 5
PRECISION = 8
MODULUS = PRIME**PRECISION
ORDER = 4


def inverse(a: int, modulus: int) -> int:
    return pow(a % modulus, -1, modulus)


def product(values, modulus: int) -> int:
    result = 1
    for value in values:
        result = result * value % modulus
    return result


def teich(a: int) -> int:
    assert 0 < a < PRIME
    return pow(a, PRIME**PRECISION, MODULUS)


# An independently derived normalized cyclic cocycle.  The carry term is
# essential: this table is not asserted to be a coboundary over F_5.
gamma = [1, 1, 2, 4]
carry = 4
residue = [
    [
        gamma[a]
        * gamma[b]
        * inverse(gamma[(a + b) % ORDER], PRIME)
        * pow(carry, (a + b) // ORDER, PRIME)
        % PRIME
        for b in range(ORDER)
    ]
    for a in range(ORDER)
]
lifted = [[teich(value) for value in row] for row in residue]


def check_cocycle(table: list[list[int]], modulus: int) -> dict[str, int]:
    for a in range(ORDER):
        assert table[a][0] == table[0][a] == 1
        for b in range(ORDER):
            assert table[a][b] == table[b][a]
            assert table[a][b] * table[-a % ORDER][-b % ORDER] % modulus == 1
            for c in range(ORDER):
                assert (
                    table[a][b] * table[(a + b) % ORDER][c]
                    - table[a][(b + c) % ORDER] * table[b][c]
                ) % modulus == 0
    return {"axes": 8, "symmetry": 16, "unitarity": 16, "associativity": 64}


def E_n_on_C4(table: list[list[int]], n: int, modulus: int) -> list[int]:
    """Use n=5**e*m with m | 4; all tame denominator roots lie in C4."""
    tame_order, multiplicity = n, 1
    while tame_order % PRIME == 0:
        tame_order //= PRIME
        multiplicity *= PRIME
    assert ORDER % tame_order == 0
    roots = [r * (ORDER // tame_order) for r in range(tame_order)]
    result = []
    for a in range(ORDER):
        numerator = product((table[a][j * a % ORDER] for j in range(n)), modulus)
        denominator = product(
            (pow(table[r][a], multiplicity, modulus) for r in roots), modulus
        )
        result.append(numerator * inverse(denominator, modulus) % modulus)
    return result


def cyclic_multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    result = [[0] * ORDER for _ in range(ORDER)]
    for j in range(ORDER):
        for k in range(ORDER):
            for r in range(ORDER):
                for s in range(ORDER):
                    result[(j + r) % ORDER][(k + s) % ORDER] += a[j][k] * b[r][s]
    return [[value % MODULUS for value in row] for row in result]


def reconstruct(table: list[list[int]], projectors: list[list[int]]) -> list[list[int]]:
    return [
        [
            sum(
                table[a][b] * projectors[a][j] * projectors[b][k]
                for a in range(ORDER)
                for b in range(ORDER)
            )
            % MODULUS
            for k in range(ORDER)
        ]
        for j in range(ORDER)
    ]


def evaluate(poly: list[list[int]], x: int, y: int) -> int:
    return sum(
        poly[j][k] * pow(x, j, MODULUS) * pow(y, k, MODULUS)
        for j in range(ORDER)
        for k in range(ORDER)
    ) % MODULUS


for a in range(1, PRIME):
    assert teich(a) % PRIME == a
    assert pow(teich(a), PRIME, MODULUS) == teich(a)
    for b in range(1, PRIME):
        assert teich(a) * teich(b) % MODULUS == teich(a * b % PRIME)

residue_checks = check_cocycle(residue, PRIME)
lifted_checks = check_cocycle(lifted, MODULUS)
dyadic = {}
for n in (1, 2, 4):
    assert E_n_on_C4(residue, n, PRIME) == [1] * ORDER
    assert E_n_on_C4(lifted, n, MODULUS) == [1] * ORDER
    dyadic[str(n)] = "identity on all four available tame branches"

quintic_residue = E_n_on_C4(residue, 5, PRIME)
quintic_lift = E_n_on_C4(lifted, 5, MODULUS)
assert quintic_residue == [1, PRIME - 1, 1, PRIME - 1]
assert quintic_lift == [1, MODULUS - 1, 1, MODULUS - 1]

# Exact finite-level character decomposition and divisibility.  These CRT
# calculations verify the origin specialization of the integral construction;
# they make no claim to replace the full local-series argument in the proof.
i_lift = teich(2)
assert i_lift * i_lift % MODULUS == MODULUS - 1
roots = [pow(i_lift, a, MODULUS) for a in range(ORDER)]
inv_order = inverse(ORDER, MODULUS)
projectors = [
    [inv_order * pow(inverse(roots[a], MODULUS), j, MODULUS) % MODULUS for j in range(ORDER)]
    for a in range(ORDER)
]
for a in range(ORDER):
    for c in range(ORDER):
        value = sum(projectors[a][j] * pow(roots[c], j, MODULUS) for j in range(ORDER)) % MODULUS
        assert value == int(a == c)

B = reconstruct(lifted, projectors)
R_values = [[0] * ORDER for _ in range(ORDER)]
for a in range(1, ORDER):
    for b in range(1, ORDER):
        R_values[a][b] = (
            (lifted[a][b] - 1)
            * inverse(roots[a] - 1, MODULUS)
            * inverse(roots[b] - 1, MODULUS)
        ) % MODULUS
R = reconstruct(R_values, projectors)
denominator = [[0] * ORDER for _ in range(ORDER)]
denominator[0][0] = denominator[1][1] = 1
denominator[0][1] = denominator[1][0] = MODULUS - 1
target = [row[:] for row in B]
target[0][0] = (target[0][0] - 1) % MODULUS
assert cyclic_multiply(denominator, R) == target
assert [sum(row) % MODULUS for row in R] == [0] * ORDER  # R(X,1)=0
for a in range(ORDER):
    for b in range(ORDER):
        assert evaluate(B, roots[a], roots[b]) == lifted[a][b]
        assert evaluate(R, roots[a], roots[b]) == R_values[a][b]

W = evaluate(B, i_lift, MODULUS - 1)
assert W == teich(3)
assert W * W % MODULUS == MODULUS - 1
assert pow(W % PRIME, (PRIME - 1) // 2, PRIME) == PRIME - 1


def generator_power(generator: str, exponent: int) -> list[tuple[str, int]]:
    return [(generator, 1 if exponent >= 0 else -1)] * abs(exponent)


def schreier_y0_of_conjugated_commutator(n: int, a: int, b: int) -> int:
    word = (
        generator_power("x", a)
        + generator_power("y", b)
        + [("x", 1), ("y", 1), ("x", -1), ("y", -1)]
        + generator_power("y", -b)
        + generator_power("x", -a)
    )
    coset, y0 = 0, 0
    for generator, exponent in word:
        if generator == "x":
            coset = (coset + exponent) % n
        elif coset == 0:
            y0 += exponent
    assert coset == 0
    return y0


schreier_count = 0
for n in range(1, 16):
    for a in range(-10, 11):
        for b in range(-3, 4):
            expected = int((a + 1) % n == 0) - int(a % n == 0)
            assert schreier_y0_of_conjugated_commutator(n, a, b) == expected
            schreier_count += 1

print(json.dumps({
    "status": "PASS",
    "scope": "Definition-based finite controls; full integral existence is proved in the accompanying fresh derivation.",
    "coefficient_prime": PRIME,
    "integral_modulus": MODULUS,
    "residue_cocycle": residue,
    "residue_identity_checks": residue_checks,
    "teichmueller_identity_checks": lifted_checks,
    "dyadic_Anderson_checks": dyadic,
    "E_5_residue_values": quintic_residue,
    "E_5_integral_values": quintic_lift,
    "CRT_projector_values_checked": ORDER**2,
    "CRT_branch_evaluations_checked": 2 * ORDER**2,
    "integral_divisibility": "(X-1)(Y-1)R=B-1 modulo X^4-1, Y^4-1, 5^8",
    "Schreier_axis": "R(X,1)=0 coefficientwise in the finite cyclic quotient",
    "Schreier_word_checks": schreier_count,
    "harmonic_W_mod_5": W % PRIME,
    "harmonic_W_squared_mod_5": W * W % PRIME,
    "harmonic_W_squared_mod_5_to_8": W * W % MODULUS,
    "not_checked_by_finite_enumeration": [
        "existence of the arithmetic seed from the accepted joint Kummer image statement",
        "the full infinite completed group ring",
        "dyadic roots of order greater than four",
        "a geometric or GT lift of the constructed formal data"
    ]
}, indent=2, sort_keys=True))
