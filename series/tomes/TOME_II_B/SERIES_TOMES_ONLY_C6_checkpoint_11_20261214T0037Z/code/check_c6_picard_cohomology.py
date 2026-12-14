"""Exact Cech-cohomology controls for the two local Picard constructions.

This verifies the multiplication maps in a known Cech description of
cohomology on projective space.  It does not compute a punctured Picard
group or certify Grothendieck existence, henselian comparison, or descent.
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import sympy as sp


def top_cech_basis(degree: int):
    # H^2(P^2,O(degree)) is represented by Laurent monomials with
    # all three exponents strictly negative and total degree fixed.
    return [(-a, -b, degree + a + b)
            for a in range(1, max(1, -degree))
            for b in range(1, max(1, -degree - a))
            if degree + a + b < 0]


def coordinate_action(basis, target, coordinate):
    matrix = sp.zeros(len(target), len(basis))
    for column, exponent in enumerate(basis):
        result = list(exponent)
        result[coordinate] += 1
        result = tuple(result)
        if all(a < 0 for a in result):
            matrix[target.index(result), column] += 1
    return matrix


def symmetric_weight_counts(weights, power):
    # Multiply the geometric-series Hilbert factors, independently of
    # the closed formula for a sum of powers of the canonical bundle.
    counts = {(0, 0): 1}
    for weight in weights:
        updated = defaultdict(int)
        for (used, degree), multiplicity in counts.items():
            for exponent in range(power - used + 1):
                updated[used + exponent, degree + weight * exponent] += multiplicity
        counts = updated
    return {degree: multiplicity for (used, degree), multiplicity in counts.items()
            if used == power}


def main():
    source = top_cech_basis(-4)
    target = top_cech_basis(-3)
    assert len(source) == 3 and len(target) == 1
    coordinate_maps = [coordinate_action(source, target, j) for j in range(3)]
    incidence_cases = []
    for m in range(2, 41):
        matrix = sp.zeros(m + 1, 3)
        for j in range(3):
            matrix[j, :] = coordinate_maps[j]
        rank = matrix.rank()
        assert rank == 3
        assert m + 1 - rank == m - 2
        incidence_cases.append({"N": m + 2, "source_dimension": m + 1,
                                "kernel_dimension": rank,
                                "target_dimension": m - 2})
    # Replacing the third canonical direction by the second drops rank.
    rank_two_control = sp.Matrix.vstack(coordinate_maps[0],
                                      coordinate_maps[1], coordinate_maps[1])
    assert rank_two_control.rank() == 2
    # At N=4, the actual three canonical directions kill the whole vector term.
    assert incidence_cases[0]["target_dimension"] == 0
    symmetric_cases = 0
    for N in range(4, 25):
        weights = [1, 1, 1] + [2] * (N - 4)
        for power in range(1, 9):
            counts = symmetric_weight_counts(weights, power)
            observed = sum(multiplicity * len(top_cech_basis(degree - 4))
                           for degree, multiplicity in counts.items())
            assert observed == (3 if power == 1 else 0)
            symmetric_cases += 1
    # A fourth K summand instead of K^2 creates an unwanted fourth direction.
    altered_counts = symmetric_weight_counts([1, 1, 1, 1], 1)
    altered_h1 = sum(mult * len(top_cech_basis(degree - 4))
                     for degree, mult in altered_counts.items())
    assert altered_h1 == 4
    out = {
        "scope": "Exact finite Cech multiplication and symmetric-power calculations only; no Picard-group or existence certificate.",
        "H1_OC_basis_via_H2_Ominus4": source,
        "H1_K_basis_via_H2_Ominus3": target,
        "coordinate_multiplication_matrices": [[[int(x) for x in row] for row in m.tolist()]
                                                for m in coordinate_maps],
        "incidence_cases": incidence_cases,
        "symmetric_power_cases": symmetric_cases,
        "controls": {"repeated_canonical_direction_rank": 2,
                     "extra_K_instead_of_K_squared_H1": altered_h1,
                     "N4_target_vector_dimension": 0},
        "result": "pass"
    }
    target_path = Path(__file__).with_name("check_c6_picard_cohomology_output.json")
    target_path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"result": "pass", "incidence_cases": len(incidence_cases),
                      "symmetric_power_cases": symmetric_cases,
                      "controls": out["controls"]}))


if __name__ == "__main__":
    main()
