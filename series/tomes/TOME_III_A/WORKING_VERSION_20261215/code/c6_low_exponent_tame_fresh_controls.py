"""Independent exact finite controls for the fresh C6 low-exponent proof.

These are ring calculations, not a search for GT elements and not a proof of
any universal residue identity.  Only Python's standard library is used.
"""

from __future__ import annotations

import json


def mul(x, y, modulus, order):
    a, b = x
    c, d = y
    if order == 3:  # omega^2 = -omega-1
        return ((a*c-b*d) % modulus, (a*d+b*c-b*d) % modulus)
    return ((a*c-b*d) % modulus, (a*d+b*c) % modulus)


def power(x, exponent, modulus, order):
    answer = (1, 0)
    while exponent:
        if exponent & 1:
            answer = mul(answer, x, modulus, order)
        x = mul(x, x, modulus, order)
        exponent >>= 1
    return answer


def norm(x, modulus, order):
    a, b = x
    return (a*a-a*b+b*b if order == 3 else a*a+b*b) % modulus


def norm_group(modulus, order):
    return {(a, b) for a in range(modulus) for b in range(modulus)
            if norm((a, b), modulus, order) == 1}


def main():
    results = []
    for level in (2, 3, 4):
        modulus = 3**level
        group = norm_group(modulus, 3)
        cubes = {power(z, 3, modulus, 3) for z in group}
        expected = {z for z in group if z[1] % 9 == 0
                    and z[0] % 9 in (1, 8)}
        assert cubes == expected
        assert len(group) == 2*3**level
        assert len(cubes) == 2*3**(level-2)
        results.append({"check": "ramified_cubes", "modulus": modulus,
                        "norm_units": len(group), "cubes": len(cubes)})

    # A norm-one unit congruent to 1 modulo 3 need not be a cube.
    modulus = 27
    inverse_seven = pow(7, -1, modulus)
    weak_congruence_counterexample = (-5*inverse_seven % modulus,
                                     3*inverse_seven % modulus)
    assert norm(weak_congruence_counterexample, modulus, 3) == 1
    assert tuple(c % 3 for c in weak_congruence_counterexample) == (1, 0)
    assert weak_congruence_counterexample not in {
        power(z, 3, modulus, 3) for z in norm_group(modulus, 3)}
    results.append({"check": "reject_modulo_three_only",
                    "exact_unit": "(-5+3*omega)/7",
                    "residue_mod_27": weak_congruence_counterexample})

    # The rational Cayley parametrization supplies actual liftable dyadic
    # norm-one points, avoiding spurious solutions of just one norm congruence.
    for level in (3, 4, 5, 6, 7):
        modulus = 2**level
        group = set()
        for t in range(2**(level-2)):
            denominator = pow(1+4*t*t, -1, modulus)
            group.add(((1-4*t*t)*denominator % modulus,
                       4*t*denominator % modulus))
        assert len(group) == 2**(level-2)
        squares = {power(z, 2, modulus, 4) for z in group}
        expected = {z for z in group if tuple(c % 8 for c in z) == (1, 0)}
        assert squares == expected
        results.append({"check": "gaussian_principal_squares", "modulus": modulus,
                        "liftable_norm_units": len(group), "squares": len(squares)})

    for ell in (5, 7, 11, 13, 17, 19):
        for order, exponent in ((3, 3), (4, 2)):
            chi = (1 if ell % (3 if order == 3 else 4) == 1 else -1)
            modulus = ell*ell
            group = norm_group(modulus, order)
            powers = {power(z, exponent, modulus, order) for z in group}
            residue_test = {z for z in group
                            if power(tuple(c % ell for c in z),
                                     (ell-chi)//exponent, ell, order) == (1, 0)}
            assert powers == residue_test
            assert len(group) == ell*(ell-chi)
            results.append({"check": "tame_power_test", "order": order,
                            "ell": ell, "level": 2,
                            "norm_units": len(group), "powers": len(powers)})

    # In an inert Gaussian residue field every norm-one element is an ambient
    # square; the norm-one square condition is strictly stronger.
    ell = 7
    group = norm_group(ell, 4)
    squares = {power(z, 2, ell, 4) for z in group}
    witness = min(group-squares)
    assert power(witness, (ell*ell-1)//2, ell, 4) == (1, 0)
    assert power(witness, (ell+1)//2, ell, 4) != (1, 0)
    results.append({"check": "reject_ambient_field_square_test", "ell": ell,
                    "witness": witness})

    # Coordinate-level test of the precise remaining order-four dependence.
    # Cubic vanishing and the elementary-two character do not by themselves
    # detect an even nonzero element in an exceptional Z/12 coordinate.
    exceptional_witness = 6
    assert exceptional_witness % 3 == exceptional_witness % 2 == 0
    assert exceptional_witness % 4 != 0
    results.append({"check": "reject_omitted_exceptional_coordinate",
                    "witness_in_Z12": exceptional_witness})
    print(json.dumps({"status": "passed", "number_of_checks": len(results),
                      "results": results}, indent=2))


if __name__ == "__main__":
    main()
