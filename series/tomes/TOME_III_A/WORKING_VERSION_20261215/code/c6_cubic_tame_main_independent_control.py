#!/usr/bin/env python3
"""Finite quotient/lift/product controls for the cubic tame MAIN assembly.

New statement-led assembly control: no target/main/kernel proof, existing
cubic-tame control, or source-aware cubic-tame assembly was read. The complete
cubic cocycle theorem is an accepted input and is deliberately not retested.

Ring elements are pairs a+b*w, w^2+w+1=0. All checks use the definitions of
norm, multiplication, cubing, reduction, and literal products of cube cosets.
Finite product examples do not assert any actual Galois or GT realization.
"""

from __future__ import annotations

from itertools import product
import json


PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
LIFT_PRIMES = (5, 7, 11, 13)
PAIR_ONE = (1, 0)


def multiply(left: tuple[int, int], right: tuple[int, int], modulus: int) -> tuple[int, int]:
    a, b = left
    c, d = right
    return ((a * c - b * d) % modulus, (a * d + b * c - b * d) % modulus)


def conjugate(value: tuple[int, int], modulus: int) -> tuple[int, int]:
    a, b = value
    return ((a - b) % modulus, -b % modulus)


def norm(value: tuple[int, int], modulus: int) -> int:
    a, b = value
    return (a * a - a * b + b * b) % modulus


def power(value: tuple[int, int], exponent: int, modulus: int) -> tuple[int, int]:
    assert exponent >= 0
    result = PAIR_ONE
    while exponent:
        if exponent & 1:
            result = multiply(result, value, modulus)
        value = multiply(value, value, modulus)
        exponent >>= 1
    return result


residue_groups: dict[int, tuple[tuple[int, int], ...]] = {}
residue_cubes: dict[int, set[tuple[int, int]]] = {}
local_records = []
orientation_cases = 0
for p in PRIMES:
    chi = 1 if p % 3 == 1 else -1
    m, n = p - chi, (p - chi) // 3
    group = tuple((a, b) for a in range(p) for b in range(p) if norm((a, b), p) == 1)
    assert len(group) == m
    assert all(multiply(value, conjugate(value, p), p) == PAIR_ONE for value in group)
    omega = (0, 1)
    omega_squared = power(omega, 2, p)
    assert power(omega, 3, p) == PAIR_ONE and omega != PAIR_ONE
    roots_to_exponents = {PAIR_ONE: 0, omega: 1, omega_squared: 2}
    cube_set = {power(value, 3, p) for value in group}
    assert len(cube_set) == m // 3
    actual_cosets = {frozenset(multiply(value, cube, p) for cube in cube_set) for value in group}
    assert len(actual_cosets) == 3
    for value in group:
        residue_character = power(value, n, p)
        assert residue_character in roots_to_exponents
        assert (value in cube_set) == (residue_character == PAIR_ONE)
        for fixed_epsilon in (-1, 1):
            marked_value = conjugate(value, p) if fixed_epsilon == -1 else value
            marked_character = roots_to_exponents[power(marked_value, n, p)]
            assert marked_character == fixed_epsilon * roots_to_exponents[residue_character] % 3
            assert (marked_value in cube_set) == (value in cube_set)
            orientation_cases += 1
    residue_groups[p], residue_cubes[p] = group, cube_set
    local_records.append({
        "prime": p,
        "splitting": "split" if chi == 1 else "inert",
        "norm_one_order": m,
        "cube_test_exponent": n,
        "literal_cube_cosets": len(actual_cosets),
        "cube_subgroup_order": len(cube_set),
    })

# Enumerate all norm-one lifts modulo p^2, not just Teichmueller representatives.
# This tests principal-kernel cube invertibility and the exact reduction
# criterion in both split and inert coefficient algebras.
lift_records = []
lift_criterion_cases = 0
for p in LIFT_PRIMES:
    modulus = p * p
    lifted = {
        (a + p * u, b + p * v)
        for a, b in residue_groups[p]
        for u in range(p)
        for v in range(p)
        if norm((a + p * u, b + p * v), modulus) == 1
    }
    reduction = lambda value: (value[0] % p, value[1] % p)
    assert len(lifted) == p * len(residue_groups[p])
    assert {reduction(value) for value in lifted} == set(residue_groups[p])
    principal = {value for value in lifted if reduction(value) == PAIR_ONE}
    assert len(principal) == p
    assert {power(value, 3, modulus) for value in principal} == principal
    lifted_cubes = {power(value, 3, modulus) for value in lifted}
    assert len(lifted_cubes) * 3 == len(lifted)
    assert {reduction(value) for value in lifted_cubes} == residue_cubes[p]
    for value in lifted:
        assert (value in lifted_cubes) == (reduction(value) in residue_cubes[p])
        lift_criterion_cases += 1
    lift_records.append({
        "prime": p,
        "modulus": modulus,
        "norm_one_elements": len(lifted),
        "principal_norm_one_elements": len(principal),
        "norm_one_cubes": len(lifted_cubes),
    })

# An exact finite product: an additive C8 models a finite abelian pro-two
# factor, C9 keeps a potentially nontrivial wild-three cube obstruction,
# and three literal norm-one groups provide the tame factors.
product_primes = (5, 7, 11)
tame_tuples = tuple(product(*(residue_groups[p] for p in product_primes)))
global_cube_image = {
    (3 * dyadic % 8, 3 * wild % 9)
    + tuple(power(value, 3, p) for value, p in zip(tame, product_primes))
    for dyadic in range(8)
    for wild in range(9)
    for tame in tame_tuples
}
coordinatewise_cube_product = set(product(range(8), (0, 3, 6), *(residue_cubes[p] for p in product_primes)))
assert global_cube_image == coordinatewise_cube_product
restricted_product_cases = 0
for dyadic in range(8):
    for wild in (0, 3, 6):
        for tame in tame_tuples:
            native_tame_kernel = all(value in residue_cubes[p] for value, p in zip(tame, product_primes))
            global_cube_condition = (dyadic, wild) + tame in global_cube_image
            assert native_tame_kernel == global_cube_condition
            restricted_product_cases += 1

# Adverse cases show why the wild-three hypothesis and the precise dyadic
# level cannot be silently discarded in passing to the full product.
wild_adverse = (0, 1) + (PAIR_ONE,) * len(product_primes)
assert wild_adverse not in global_cube_image
assert all(value in residue_cubes[p] for value, p in zip(wild_adverse[2:], product_primes))

full_dyadic_residue_group = {(a, b) for a in range(2) for b in range(2) if norm((a, b), 2) == 1}
assert len(full_dyadic_residue_group) == 3
assert {power(value, 3, 2) for value in full_dyadic_residue_group} == {PAIR_ONE}
assert (0, 1) in full_dyadic_residue_group and (0, 1) != PAIR_ONE

# Membership in mu_3 is not the cube test. At p=7, omega has cube one
# but is not itself a cube in the order-six norm-one group.
assert power((0, 1), 3, 7) == PAIR_ONE
assert (0, 1) not in residue_cubes[7]
assert power((0, 1), 2, 7) != PAIR_ONE

print(json.dumps({
    "status": "PASS",
    "scope": "New finite norm-one cube-quotient, integral-lift, and product controls. Accepted cubic cocycle/arithmetic/Galois theorems are not retested or inferred.",
    "residue_local_records": local_records,
    "fixed_global_orientation_cases": orientation_cases,
    "integral_lift_records": lift_records,
    "integral_lift_criterion_cases": lift_criterion_cases,
    "finite_product": {
        "dyadic_factor": "C8, additive",
        "wild_factor": "C9, additive",
        "tame_primes": product_primes,
        "ambient_elements": 8 * 9 * len(tame_tuples),
        "cube_image_elements": len(global_cube_image),
        "wild_already_cubic_cases": restricted_product_cases,
    },
    "adverse_cases": {
        "omitting_the_wild_three_hypothesis": "Tame cube classes can all vanish while the C9 coordinate is 1 and the full tuple is not a cube.",
        "replacing_the_level_four_dyadic_factor_by_the_full_norm_one_group": "The norm-one residue group at 2 has order three; its primitive omega is not a cube. The accepted level-four pro-two factor excludes this obstruction.",
        "confusing_order_three_with_being_a_cube": "At p=7, omega^3=1, but omega is not a cube in the order-six norm-one group; the required exponent is two."
    },
    "not_established_by_finite_controls": [
        "the accepted tame cubic cocycle theorem or its arithmetic restriction",
        "the single integral marking for actual elements of D",
        "the wild-three theorem on the actual D-image",
        "the actual low-exponent CM gate",
        "any claimed surjectivity of actual D onto the finite or infinite products",
        "infinite product compatibility or continuity by sampling"
    ],
}, indent=2, sort_keys=True))
