"""Recompute the effective quadric-sixfold bound from primary definitions.

Nagel, Lectures on Nori's connectivity theorem, author version pp.34-35.
The program was written after the statement-first proof was frozen and after
the authorized inherited proof comparison. No inherited code was reused.
"""

from fractions import Fraction
from math import comb
import json


def product_truncated(a, b, order):
    out = [Fraction(0) for _ in range(order + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= order:
                out[i + j] += x * y
    return out


def nagel_conditions(n, degrees, c, regularity_bound):
    if not 0 <= c <= n:
        raise ValueError("Nagel's corrected theorem requires 0 <= c <= n")
    if not degrees or any(d <= 0 for d in degrees):
        raise ValueError("The complete-intersection degrees must be positive")
    if list(degrees) != sorted(degrees, reverse=True):
        raise ValueError("The theorem requires d0 >= ... >= dr")
    r = len(degrees) - 1
    ambient_dimension = n + r + 1
    mu = (n + c) // 2
    rows = [{
        "name": "C",
        "lhs": sum(degrees[min(c, r):]),
        "rhs": regularity_bound + ambient_dimension - 1,
    }]
    for i in range(min(c - 1, r) + 1):
        rows.append({
            "name": f"C_{i}",
            "lhs": sum(degrees[i:]) + (mu - c + i) * degrees[r],
            "rhs": regularity_bound + ambient_dimension + c - i,
        })
    for row in rows:
        row["margin"] = row["lhs"] - row["rhs"]
        row["passes"] = row["margin"] >= 0
    return {
        "n": n, "r": r, "c": c, "mu": mu,
        "ambient_dimension": ambient_dimension,
        "regularity_upper_bound": regularity_bound,
        "degrees": list(degrees),
        "conditions": rows,
        "passes": all(row["passes"] for row in rows),
        "relative_vanishing_through": n + c,
        "restriction_isomorphism_through": n + c - 1,
        "restriction_injective_through": n + c,
    }


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, length - 1):
                yield (first,) + tail


def main():
    # Upper bounds obtained from exact-sequence regularity inequalities.
    # reg O_Q <= 1; reg(Omega_P^a|Q) <= a+2 for a >= 1;
    # reg Omega_Q^a <= max(a+2, reg Omega_Q^(a-1)+1).
    form_bounds = [1]
    for a in range(1, 7):
        form_bounds.append(max(a + 2, form_bounds[a - 1] + 1))
    m_Q_upper = max(m - a - 1 for a, m in enumerate(form_bounds))
    assert m_Q_upper == 1

    degree14 = nagel_conditions(5, [14], 5, m_Q_upper)
    degree12 = nagel_conditions(5, [12], 5, m_Q_upper)
    degree11_full = nagel_conditions(5, [11], 5, m_Q_upper)
    degree11_needed = nagel_conditions(5, [11], 4, m_Q_upper)
    degree10_needed = nagel_conditions(5, [10], 4, m_Q_upper)
    assert degree14["passes"] and degree12["passes"]
    assert not degree11_full["passes"]
    assert degree11_needed["passes"] and not degree10_needed["passes"]
    assert degree11_needed["restriction_isomorphism_through"] == 8
    assert degree11_needed["restriction_injective_through"] >= 6

    # Vanishing only through 8 would not establish surjectivity in degree 8.
    degree6_short = nagel_conditions(5, [6], 3, m_Q_upper)
    assert degree6_short["passes"]
    assert degree6_short["restriction_isomorphism_through"] == 7
    assert degree6_short["restriction_isomorphism_through"] < 8

    try:
        nagel_conditions(5, [14], 6, m_Q_upper)
    except ValueError:
        bad_c_rejected = True
    else:
        bad_c_rejected = False
    assert bad_c_rejected

    # Coordinate order starts with x0,y0. Count normal monomials directly,
    # independently of the Hilbert-function subtraction.
    degree = 14
    direct_count = sum(1 for exponents in compositions(degree, 8)
                       if not (exponents[0] and exponents[1]))
    hilbert_count = comb(degree + 7, 7) - comb(degree + 5, 7)
    assert direct_count == hilbert_count == 65892
    assert direct_count - 1 == 65891

    # Actual inherited planes meet in P^2, so the intersection needs excess
    # intersection, not a claim that the displayed pair meets transversely.
    inverse_quadric_normal = [1, -2, 4, -8]
    self_chern = product_truncated([1, 4, 6, 4], inverse_quadric_normal, 3)
    excess_chern = product_truncated([1, 3, 3], inverse_quadric_normal, 2)
    assert self_chern[3] == 0
    assert excess_chern[2] == 1
    zeta_square = 0 + 0 - 2 * excess_chern[2]
    assert zeta_square == -2
    # An independent calculation uses Pi_+ + Pi_- = h^3.
    assert 4 * self_chern[3] - 4 * 1 + 2 == zeta_square

    # Relative correspondence has degree eight; the one-cycle lift has
    # codimension two; a threefold projection lowers degree by six.
    correspondence_degree, lifted_cycle_degree, fiber_dimension = 8, 4, 3
    ambient_trace_degree = correspondence_degree + lifted_cycle_degree - 2 * fiber_dimension
    assert ambient_trace_degree == 6

    report = {
        "scope": "Exact arithmetic and regularity-bound propagation, not a computational proof of connectivity.",
        "quadric_form_regularity_upper_bounds": form_bounds,
        "m_Q_upper_bound": m_Q_upper,
        "degree14_full_range": degree14,
        "degree12_full_range": degree12,
        "negative_degree11_full_range": degree11_full,
        "degree11_sufficient_range": degree11_needed,
        "negative_degree10_sufficient_range": degree10_needed,
        "negative_short_range_for_unique_degree8_lift": degree6_short,
        "negative_c_greater_than_n_rejected": bad_c_rejected,
        "degree14_monomials_direct": direct_count,
        "degree14_monomials_Hilbert": hilbert_count,
        "normalized_independent_coefficients": direct_count - 1,
        "normal_Chern_coefficients": [int(v) for v in self_chern],
        "excess_Chern_coefficients": [int(v) for v in excess_chern],
        "zeta_square": int(zeta_square),
        "cohomology_degrees": {
            "correspondence": correspondence_degree,
            "lifted_one_cycle": lifted_cycle_degree,
            "trace": ambient_trace_degree,
        },
        "tests_passed": True,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
