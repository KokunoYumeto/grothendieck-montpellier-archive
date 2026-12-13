#!/usr/bin/env python3
"""Exact arithmetic checks for the independent effective quadric application.

This does not compute Lawson homology. It checks the intersection signs,
regularity bounds, connectivity degree substitution, and coefficient counts.
The geometric theorems are named inputs in the derivation record.
"""
import hashlib
import json
from math import comb
from pathlib import Path


def pairing(left, right):
    matrix = ((0, 1), (1, 0))
    return sum(left[i] * matrix[i][j] * right[j]
               for i in range(2) for j in range(2))


def normal_coefficients():
    # c(N_{P3/Q6}) = (1+h)^4/(1+2h), truncated modulo h^4.
    return [
        sum(comb(4, a) * (-2) ** (k - a)
            for a in range(min(4, k) + 1))
        for k in range(4)
    ]


def nagel(degree, c):
    n, ambient_dimension, regularity_upper = 5, 6, 1
    mu = (n + c) // 2
    coefficient = 1 + mu - c  # r_N=0, i=0.
    c_bound = regularity_upper + ambient_dimension - 1
    c0_bound = regularity_upper + ambient_dimension + c
    return {
        "degree": degree,
        "n": n,
        "r_nagel": 0,
        "c": c,
        "mu": mu,
        "m_Q_upper": regularity_upper,
        "C_left": degree,
        "C_right": c_bound,
        "C0_left": coefficient * degree,
        "C0_right": c0_bound,
        "C": degree >= c_bound,
        "C0": coefficient * degree >= c0_bound,
        "all_conditions": c <= n and degree >= c_bound
            and coefficient * degree >= c0_bound,
        "relative_vanishing_through": n + c,
    }


def main():
    primitive, sum_class, one_plane = (1, -1), (1, 1), (1, 0)
    normal = normal_coefficients()
    regularity_bounds = [1]
    for p in range(1, 7):
        regularity_bounds.append(max(p + 2, regularity_bounds[-1] + 1))
    m_upper = max(value - p - 1
                  for p, value in enumerate(regularity_bounds))

    n, r_cycles, j, m_auxiliary = 5, 2, 1, 3
    relative_class_degree = 2 * n - 2 * r_cycles + 2 * j
    alpha_degree = 2 * m_auxiliary - 2 * j
    comparison_degree = (relative_class_degree + alpha_degree
                         - 2 * m_auxiliary)
    required_relative_range = max(relative_class_degree + 1,
                                  comparison_degree + 1)

    polynomial_count = comb(21, 7)
    divisible_by_x0y0 = comb(19, 7)
    section_count = polynomial_count - divisible_by_x0y0
    # Independent inclusion-exclusion count: x0 exponent zero OR y0 exponent zero.
    alternate_count = 2 * comb(20, 6) - comb(19, 5)

    checks = {
        "normal_cubic_coefficient_is_zero": normal == [1, 2, 2, 0],
        "primitive_square_is_minus_two": pairing(primitive, primitive) == -2,
        "primitive_hyperplane_functional_is_zero": sum(primitive) == 0,
        "regularity_upper_is_one": m_upper == 1,
        "relative_and_final_degrees_are_eight_and_six":
            relative_class_degree == 8 and comparison_degree == 6,
        "relative_vanishing_through_nine_is_required":
            required_relative_range == 9,
        "degree_eleven_passes_effective_conditions": nagel(11, 4)["all_conditions"],
        "degree_fourteen_passes_effective_conditions": nagel(14, 4)["all_conditions"],
        "two_section_count_formulas_agree":
            section_count == alternate_count == 65892,
        "affine_parameter_count_is_65891": section_count - 1 == 65891,
    }
    # Every value below is an intentionally false assertion.
    controls = {
        "sum_of_planes_is_primitive": sum(sum_class) == 0,
        "primitive_square_has_positive_sign": pairing(primitive, primitive) == 2,
        "omit_normal_quadratic_correction":
            comb(4, 3) == normal[3],
        "degree_ten_passes_c4_conditions": nagel(10, 4)["all_conditions"],
        "vanishing_through_eight_suffices_for_degree_eight_lifting":
            8 >= relative_class_degree + 1,
        "single_plane_is_primitive": sum(one_plane) == 0,
        # Z/2 tensor Q is zero, but its class 1 is not integrally zero.
        "rational_vanishing_forces_integral_vanishing_in_Zmod2": 1 % 2 == 0,
    }
    assert all(checks.values()), checks
    assert not any(controls.values()), controls

    report = {
        "model_settings": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; inherited, no override",
        "scope": "Exact arithmetic checks only; geometric and Lawson inputs are cited separately.",
        "intersection_matrix": [[0, 1], [1, 0]],
        "primitive_coordinates": list(primitive),
        "primitive_square": pairing(primitive, primitive),
        "normal_chern_coefficients": normal,
        "regularity_upper_bounds": regularity_bounds,
        "m_Q_upper": m_upper,
        "friedlander_degrees": {
            "n": n, "r_cycles": r_cycles, "j": j,
            "auxiliary_fiber_dimension": m_auxiliary,
            "relative_class": relative_class_degree,
            "alpha": alpha_degree,
            "final_comparison": comparison_degree,
            "required_relative_vanishing_through": required_relative_range,
        },
        "nagel_checks": [nagel(d, 4) for d in (10, 11, 14)],
        "alternative_ranges": [nagel(d, c) for d, c in ((6, 3), (11, 4), (12, 5))],
        "degree14_counts": {
            "ambient_polynomials": polynomial_count,
            "multiples_of_quadric": divisible_by_x0y0,
            "sections_on_quadric": section_count,
            "independent_affine_parameters": section_count - 1,
            "inclusion_exclusion_count": alternate_count,
        },
        "positive_checks": checks,
        "negative_controls": controls,
        "negative_control_explanations": {
            "missing_H9": "The pair (D^9,S^8) has relative cohomology zero through degree8 but H^8(D^9)->H^8(S^8) is not surjective.",
            "degree10": "Failure of this sufficient numerical criterion does not prove the Lawson assertion false at degree10.",
            "integral_torsion": "The actual geometric integral vanishing uses the integral Gysin isomorphism; the control is a general group-theoretic warning.",
        },
        "exposure": "Classical Friedlander kernel/relative-class proof and Nagel Theorem5.11 read as permitted inputs; inherited effective proof and sixfold_comparison not read before the derivation was saved.",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

