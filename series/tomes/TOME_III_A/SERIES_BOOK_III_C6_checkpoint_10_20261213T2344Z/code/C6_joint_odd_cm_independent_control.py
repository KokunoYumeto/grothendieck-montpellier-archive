#!/usr/bin/env python3
"""New finite algebra controls for the exact joint odd CM image proof.

The target proof beginning at standalone line 9811 and other target proofs
were not read before writing this program. The accepted arithmetic, inertia,
primary-action, and integral-marking interfaces are not tested by finite
models. The models check the commutator/filter algebra and the local norm-one
image construction used in the statement-led proof.
"""

from itertools import product
from math import gcd
import json


def crt(residues, moduli):
    modulus = 1
    for divisor in moduli:
        modulus *= divisor
    answer = sum(
        residue * (modulus // divisor) * pow(modulus // divisor, -1, divisor)
        for residue, divisor in zip(residues, moduli)
    ) % modulus
    return answer, modulus


def chi3(unit):
    return 1 if unit % 3 == 1 else -1


def chi4(unit):
    return 1 if unit % 4 == 1 else -1


def model_operations(modulus, frame_modulus):
    # Element: (rational coordinate, cubic frame, harmonic frame, multiplier).
    def multiply(left, right):
        x, t, w, lam = left
        y, u, v, mu = right
        return (
            (x + lam * y) % modulus,
            (t + chi3(lam) * u) % frame_modulus,
            (w + chi4(lam) * v) % frame_modulus,
            lam * mu % modulus,
        )

    def inverse(element):
        x, t, w, lam = element
        lam_inverse = pow(lam, -1, modulus)
        return (
            -lam_inverse * x % modulus,
            -chi3(lam) * t % frame_modulus,
            -chi4(lam) * w % frame_modulus,
            lam_inverse,
        )

    def power(element, exponent):
        if exponent < 0:
            return power(inverse(element), -exponent)
        result = (0, 0, 0, 1)
        while exponent:
            if exponent & 1:
                result = multiply(result, element)
            element = multiply(element, element)
            exponent >>= 1
        return result

    def commutator(left, right):
        return multiply(multiply(multiply(left, right), inverse(left)), inverse(right))

    def correction(arithmetic_element, element):
        return multiply(
            multiply(multiply(arithmetic_element, element), inverse(arithmetic_element)),
            power(element, -4),
        )

    return multiply, inverse, power, commutator, correction


harmonic_cases = 0
cubic_non_three_cases = 0
exceptional_three_cases = 0
model_records = []
exceptional_adverse = None
for primary in (3, 5, 7):
    exponents = (1, 2, 3) if primary == 3 else (1, 2)
    for exponent in exponents:
        frame_modulus = primary**exponent
        factors = {2: 8, 3: 27}
        factors[primary] = max(factors.get(primary, 1), frame_modulus)
        primes = tuple(sorted(factors))
        moduli = tuple(factors[p] for p in primes)
        e_primary, modulus = crt([int(p == primary) for p in primes], moduli)
        eta2, _ = crt([-1 if p == 2 else 1 for p in primes], moduli)
        eta3, _ = crt([-1 if p == 3 else 1 for p in primes], moduli)
        kappa, _ = crt([4 if p == 3 else 1 for p in primes], moduli)
        assert all(gcd(unit, modulus) == 1 for unit in (eta2, eta3, kappa))
        assert eta2 * eta2 % modulus == eta3 * eta3 % modulus == 1
        assert (chi3(eta2), chi4(eta2)) == (1, -1)
        assert (chi3(eta3), chi4(eta3)) == (-1, 1)
        assert (chi3(kappa), chi4(kappa)) == (1, 1)
        _, _, _, commutator, correction = model_operations(modulus, frame_modulus)
        selector2, selector3, correcting = (0, 0, 0, eta2), (0, 0, 0, eta3), (0, 0, 0, kappa)
        samples = (0, 1, frame_modulus - 1)
        for rho, cubic, harmonic in product(samples, repeat=3):
            element = (e_primary * rho % modulus, cubic, harmonic, 1)
            separated_harmonic = commutator(selector2, element)
            assert separated_harmonic == (0, 0, -2 * harmonic % frame_modulus, 1)
            harmonic_cases += 1
            separated_cubic = commutator(selector3, element)
            if primary != 3:
                assert separated_cubic == (0, -2 * cubic % frame_modulus, 0, 1)
                cubic_non_three_cases += 1
            else:
                assert separated_cubic == (
                    -2 * e_primary * rho % modulus,
                    -2 * cubic % frame_modulus,
                    0,
                    1,
                )
                final = correction(correcting, separated_cubic)
                assert final == (0, 6 * cubic % frame_modulus, 0, 1)
                exceptional_three_cases += 1
        if primary == 3:
            sixth_powers = {6 * a % frame_modulus for a in range(frame_modulus)}
            cubes = {3 * a % frame_modulus for a in range(frame_modulus)}
            assert sixth_powers == cubes
            if exponent == 2:
                adverse = commutator(selector3, (e_primary, 1, 1, 1))
                assert adverse[0] != 0
                repaired = correction(correcting, adverse)
                assert repaired == (0, 6, 0, 1)
                exceptional_adverse = {
                    "uncorrected_rational_coordinate": adverse[0],
                    "rational_modulus": modulus,
                    "corrected_coordinates": repaired,
                    "frame_modulus": frame_modulus,
                }
        model_records.append({
            "primary": primary,
            "frame_modulus": frame_modulus,
            "rational_modulus": modulus,
        })

# Exact finite primary norm models for the local inertia construction.
# Split: units at one prime are (a,0); conjugation swaps coordinates.
# Inert: on the three-primary norm-one group, conjugation is inversion.
local_records = []
local_norm_cases = 0
for ell in (5, 7, 17, 19, 53, 109):
    split = ell % 3 == 1
    m = ell - (1 if split else -1)
    three_power = 1
    while m % (3 * three_power) == 0:
        three_power *= 3
    reached = set()
    for desired in range(three_power):
        if split:
            supported_unit = (-desired % three_power, 0)
            conjugate = (0, supported_unit[0])
            norm_one = (
                (conjugate[0] - supported_unit[0]) % three_power,
                (conjugate[1] - supported_unit[1]) % three_power,
            )
            assert norm_one == (desired, -desired % three_power)
            reached.add(norm_one[0])
        else:
            supported_unit = -desired * pow(2, -1, three_power) % three_power
            assert ell % three_power == three_power - 1
            norm_one = (ell - 1) * supported_unit % three_power
            assert norm_one == desired
            reached.add(norm_one)
        local_norm_cases += 1
    assert reached == set(range(three_power))
    sixth_image = {6 * value % three_power for value in reached}
    cube_image = {3 * value % three_power for value in range(three_power)}
    assert sixth_image == cube_image
    local_records.append({
        "coefficient_prime": ell,
        "splitting": "split" if split else "inert",
        "three_primary_norm_one_order": three_power,
        "constructed_cube_image_order": len(sixth_image),
    })

# Adverse distinction 1: individual surjectivity does not imply joint image.
diagonal = {(a, a) for a in range(3)}
assert {a for a, _ in diagonal} == {0, 1, 2}
assert {b for _, b in diagonal} == {0, 1, 2}
assert (1, 0) not in diagonal and len(diagonal) == 3

# Adverse distinction 2: maximal pro-odd means primary-order projection.
# A coefficient-five norm-one residue group can have order six.
odd_projector_mod_six = 4  # zero mod 2, one mod 3
assert odd_projector_mod_six % 2 == 0 and odd_projector_mod_six % 3 == 1
assert 3 * odd_projector_mod_six % 6 == 0
assert odd_projector_mod_six % 6 != 0
assert 3 * 1 % 6 != 0  # merely retaining that coefficient retains its 2-part.

print(json.dumps({
    "status": "PASS",
    "scope": "New finite semidirect-module and local norm/primary controls; no actual arithmetic existence or infinite primary-action assertion is inferred from sampling.",
    "harmonic_separation_cases": harmonic_cases,
    "cubic_non_three_separation_cases": cubic_non_three_cases,
    "exceptional_three_correction_cases": exceptional_three_cases,
    "semidirect_models": model_records,
    "local_norm_preimage_cases": local_norm_cases,
    "local_norm_records": local_records,
    "adverse_cases": {
        "individual_images_need_not_give_the_joint_product": "The diagonal subgroup of C3 x C3 projects onto both factors but misses (1,0).",
        "the_three_primary_cubic_case_needs_the_extra_correction": exceptional_adverse,
        "primary_order_is_not_coefficient_prime_projection": {
            "coefficient_prime": 5,
            "residue_group_order": 6,
            "odd_primary_projector": odd_projector_mod_six,
            "retained_odd_element_order": 3,
            "whole_coefficient_generator_order": 6,
        },
    },
    "not_proved_by_controls": [
        "the supplied full corrected frame and actual CM theorem",
        "based unramified primary inertia and the pro-p image interface",
        "raw CM reciprocity on actual inertia",
        "full coefficient-three versus pro-three beta compatibility",
        "existence of actual arithmetic preimages",
        "all infinitely many primary actions and rational coordinates by finite sampling",
        "any relative coinvariant isomorphism",
    ],
}, indent=2, sort_keys=True))
