#!/usr/bin/env python3
"""Exact finite controls for the Picard--Albanese correspondence proof.

Authored independently from exterior-algebra and integer-lattice definitions.
No symbolic-algebra library, source-proof fetching, or geometric-point model of
an infinitesimal kernel is used.  These finite controls do not prove the theorem.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import platform

FROBENIUS_ANALYTIC_CONTROL = (
    "In characteristic p, the graph of relative Frobenius on an elliptic curve "
    "gives an isogeny with a connected kernel of order p and exponent p. Its "
    "kernel has no nonidentity geometric points, but the denominator is still p. "
    "Every permitted ell sees an integral Tate-module isomorphism in that "
    "example. Thus neither the group of geometric kernel points nor the "
    "prime-to-p Tate modules determine the full denominator."
)


def monomial(indices, coefficient=1):
    """Sparse exterior monomial; the inversion parity is computed, not supplied."""
    indices = tuple(indices)
    if len(set(indices)) != len(indices) or coefficient == 0:
        return {}
    inversions = sum(indices[i] > indices[j]
                     for i in range(len(indices))
                     for j in range(i + 1, len(indices)))
    return {tuple(sorted(indices)): Q(coefficient) * (-1 if inversions % 2 else 1)}


def clean(a):
    return {m: Q(c) for m, c in a.items() if c}


def plus(*forms):
    out = {}
    for a in forms:
        for m, c in a.items():
            out[m] = out.get(m, Q(0)) + c
    return clean(out)


def scale(c, a):
    return clean({m: Q(c) * v for m, v in a.items()})


def wedge(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            term = monomial(ma + mb, ca * cb)
            for m, c in term.items():
                out[m] = out.get(m, Q(0)) + c
    return clean(out)


def wedges(*forms):
    out = {(): Q(1)}
    for a in forms:
        out = wedge(out, a)
    return out


def relabel(a, mapping):
    """Actual pullback under a permutation/embedding of degree-one generators."""
    out = {}
    for m, c in a.items():
        out = plus(out, monomial(tuple(mapping[i] for i in m), c))
    return out


def signless_relabel_WRONG(a, mapping):
    """Deliberately wrong: relabel and sort while dropping Koszul parity."""
    return clean({tuple(sorted(mapping[i] for i in m)): c for m, c in a.items()})


def point_restriction(a, kept):
    """Pullback to a base point in all discarded factors."""
    pos = {old: i for i, old in enumerate(kept)}
    out = {}
    for m, c in a.items():
        if all(i in pos for i in m):
            out = plus(out, monomial(tuple(pos[i] for i in m), c))
    return out


def fiber_integrate(a, fiber, base):
    """Move base before fiber with actual exterior signs, then take fiber top."""
    assert not set(fiber).intersection(base)
    assert sorted(tuple(base) + tuple(fiber)) == list(range(len(base) + len(fiber)))
    order = tuple(base) + tuple(fiber)
    permutation = {old: new for new, old in enumerate(order)}
    reordered = relabel(a, permutation)
    top_fiber = tuple(range(len(base), len(order)))
    out = {}
    for m, c in reordered.items():
        mb = tuple(i for i in m if i < len(base))
        mf = tuple(i for i in m if i >= len(base))
        if mf == top_fiber:
            out[mb] = out.get(mb, Q(0)) + c
    return clean(out)


def trace(a, number_of_generators):
    return a.get(tuple(range(number_of_generators)), Q(0))


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def inverse(a):
    n = len(a)
    assert all(len(row) == n for row in a)
    aug = [[Q(v) for v in row] + identity
           for row, identity in zip(a, eye(n))]
    for j in range(n):
        pivot = next((i for i in range(j, n) if aug[i][j]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        aug[j], aug[pivot] = aug[pivot], aug[j]
        c = aug[j][j]
        aug[j] = [v / c for v in aug[j]]
        for i in range(n):
            if i != j:
                c = aug[i][j]
                aug[i] = [x - c * y for x, y in zip(aug[i], aug[j])]
    assert [row[:n] for row in aug] == eye(n)
    return [row[n:] for row in aug]


def determinant(a):
    n = len(a)
    if n == 0:
        return Q(1)
    b = [[Q(v) for v in row] for row in a]
    result = Q(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if b[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            b[j], b[pivot] = b[pivot], b[j]
            result = -result
        c = b[j][j]
        result *= c
        for i in range(j + 1, n):
            factor = b[i][j] / c
            for k in range(j + 1, n):
                b[i][k] -= factor * b[j][k]
            b[i][j] = 0
    return result


def scalar_json(x):
    x = Q(x)
    return x.numerator if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def matrix_json(a):
    return [[scalar_json(v) for v in row] for row in a]


def form_json(a, names):
    return [{"monomial": "1" if not m else " ^ ".join(names[i] for i in m),
             "coefficient": scalar_json(c)}
            for m, c in sorted(a.items())]


def matrix_of(operator, domain, codomain):
    # All selected cohomology basis vectors here are distinct monomials of
    # coefficient +1; this is checked instead of silently assuming coordinates.
    basis = []
    for a in codomain:
        assert len(a) == 1
        m, c = next(iter(a.items()))
        assert c == 1
        basis.append(m)
    columns = []
    for a in domain:
        result = operator(a)
        assert set(result).issubset(basis), (result, basis)
        columns.append([result.get(m, Q(0)) for m in basis])
    return transpose(columns)


def correspondence_action(kernel, source_form, target_rank, source_rank):
    source = relabel(source_form, {i: target_rank + i for i in range(source_rank)})
    return fiber_integrate(
        wedge(kernel, source),
        tuple(range(target_rank, target_rank + source_rank)),
        tuple(range(target_rank)),
    )


def actual_factor_transpose(kernel, left_rank, right_rank):
    mapping = {i: right_rank + i for i in range(left_rank)}
    mapping.update({left_rank + j: j for j in range(right_rank)})
    return relabel(kernel, mapping)


def wrong_factor_transpose(kernel, left_rank, right_rank):
    mapping = {i: right_rank + i for i in range(left_rank)}
    mapping.update({left_rank + j: j for j in range(right_rank)})
    return signless_relabel_WRONG(kernel, mapping)


def derive_curve_diagonal():
    """Solve the diagonal pullback/trace equations, not an asserted sign formula.

    The curve is an elliptic curve in cohomology: Lambda(a,b), with int a^b=1.
    For every basis alpha,beta, Delta must satisfy
        int_(C x C) Delta ^ alpha_X ^ beta_Y = int_C alpha ^ beta.
    """
    one = {(): Q(1)}
    a, b, omega = monomial((0,)), monomial((1,)), monomial((0, 1))
    by_degree = {0: [one], 1: [a, b], 2: [omega]}
    unknowns = [monomial(m) for m in combinations(range(4), 2)]
    equations, values = [], []
    for p in (0, 1, 2):
        for alpha in by_degree[p]:
            for beta in by_degree[2 - p]:
                ax = relabel(alpha, {0: 0, 1: 1})
                by = relabel(beta, {0: 2, 1: 3})
                equations.append([trace(wedges(d, ax, by), 4) for d in unknowns])
                values.append([trace(wedge(alpha, beta), 2)])
    coefficients = matmul(inverse(equations), values)
    delta = plus(*(scale(c[0], d) for c, d in zip(coefficients, unknowns)))
    all_basis = [one, a, b, omega]
    for alpha in all_basis:
        for beta in all_basis:
            lhs = trace(wedges(delta, relabel(alpha, {0: 0, 1: 1}),
                               relabel(beta, {0: 2, 1: 3})), 4)
            assert lhs == trace(wedge(alpha, beta), 2)
    normalized = plus(delta, scale(-1, monomial((0, 1))),
                      scale(-1, monomial((2, 3))))
    assert point_restriction(normalized, (0, 1)) == {}
    assert point_restriction(normalized, (2, 3)) == {}
    return delta, normalized, {
        "construction": "Unique solution of six diagonal pullback/trace equations",
        "equation_matrix": matrix_json(equations),
        "right_hand_side": matrix_json(values),
        "all_16_basis_pairings_verified": True,
    }


def high_first_mixed_action(divisor, gamma, rank, wrong_order=False):
    """Independently contract the mixed Kunneth coefficients with a trace."""
    out = {}
    for mon, c in divisor.items():
        assert len(mon) == 2 and mon[0] < rank <= mon[1]
        rho = monomial((mon[0],))
        eta = monomial((mon[1] - rank,))
        integrand = wedge(rho, gamma) if wrong_order else wedge(gamma, rho)
        out = plus(out, scale(c * trace(integrand, rank), eta))
    return out


def sign_case(name, kernel, inverse_divisor, low_basis, high_basis, rank, expected_a):
    a = matrix_of(lambda x: correspondence_action(kernel, x, rank, rank),
                  low_basis, high_basis)
    dt = actual_factor_transpose(inverse_divisor, rank, rank)
    b = matrix_of(lambda x: correspondence_action(dt, x, rank, rank),
                  high_basis, low_basis)
    direct_trace_b = matrix_of(
        lambda x: high_first_mixed_action(inverse_divisor, x, rank),
        high_basis, low_basis)
    assert a == expected_a
    assert b == direct_trace_b
    assert matmul(a, b) == eye(len(low_basis))
    assert matmul(b, a) == eye(len(low_basis))
    assert point_restriction(inverse_divisor, tuple(range(rank))) == {}
    assert point_restriction(inverse_divisor, tuple(range(rank, 2 * rank))) == {}

    wrong_t = wrong_factor_transpose(inverse_divisor, rank, rank)
    wrong_b = matrix_of(lambda x: correspondence_action(wrong_t, x, rank, rank),
                        high_basis, low_basis)
    minus_b = [[-v for v in row] for row in b]
    wrong_order_b = matrix_of(
        lambda x: high_first_mixed_action(inverse_divisor, x, rank, True),
        high_basis, low_basis)
    negatives = {}
    for label, bad in [
        ("signless_factor_transpose", wrong_b),
        ("extra_overall_minus", minus_b),
        ("rho_before_high_odd_degree_in_trace", wrong_order_b),
    ]:
        bad_composite = matmul(bad, a)
        assert bad_composite != eye(len(low_basis))
        assert bad_composite == [[-v for v in row] for row in eye(len(low_basis))]
        negatives[label] = {
            "outcome": "REJECTED_AS_REQUIRED",
            "wrong_inverse_matrix": matrix_json(bad),
            "wrong_inverse_times_forward": matrix_json(bad_composite),
        }
    n = rank // 2
    assert rank == 2 * n
    assert 2 * (2 * n - 1) + 1 - 2 * n == 2 * n - 1
    assert 2 + (2 * n - 1) - 2 * n == 1
    assert 1 + (n - 1) - n == 0
    return {
        "name": name,
        "complex_dimensions_X_Y": [n, n],
        "coordinate_order": "all X degree-one generators, then all Y generators",
        "fiber_integration": "actual permutation to base-first/fiber-last, then fiber top coefficient",
        "forward_matrix": matrix_json(a),
        "inverse_from_actual_transposed_divisor": matrix_json(b),
        "high_first_trace_formula_matches_direct_integration": True,
        "both_inverse_compositions_are_identity": True,
        "normalization_at_both_base_points": True,
        "degree_and_twist_bookkeeping": {
            "cycle_codimension": 2 * n - 1,
            "forward": f"H^1 -> H^{2*n-1}({n-1})",
            "inverse": f"H^{2*n-1}({n-1}) -> H^1(0)",
            "scope": "Formal grading only; no Galois action is simulated",
        },
        "negative_controls": negatives,
    }


def exterior_controls():
    delta, norm, derivation = derive_curve_diagonal()
    # Minimal independent algebra checks for the routines used below.
    e0, e1 = monomial((0,)), monomial((1,))
    assert wedge(e0, e0) == {}
    assert wedge(e0, e1) == scale(-1, wedge(e1, e0))
    assert relabel(monomial((0, 3)), {0: 2, 1: 3, 2: 0, 3: 1}) == monomial((2, 1))
    top = monomial((0, 1, 2, 3))
    assert fiber_integrate(top, (2, 3), (0, 1)) == monomial((0, 1))
    assert fiber_integrate(top, (0, 1), (2, 3)) == monomial((0, 1))

    cases = []
    low = [e0, e1]
    for multiple in (1, 6):
        cases.append(sign_case(
            f"curve_{multiple}_times_diagonal",
            scale(multiple, delta), scale(Q(1, multiple), norm),
            low, low, 2,
            [[Q(multiple), Q(0)], [Q(0), Q(multiple)]],
        ))

    # X=Y=C1 x C2 with elliptic curves.  The 1-cycle is built from its two
    # embedded curve components, independently of the Lefschetz formula.
    deltas, norms = [], []
    for j in range(2):
        mapping = {0: 2*j, 1: 2*j+1, 2: 4+2*j, 3: 5+2*j}
        deltas.append(relabel(delta, mapping))
        norms.append(relabel(norm, mapping))
    wx1, wx2 = monomial((0, 1)), monomial((2, 3))
    wy1, wy2 = monomial((4, 5)), monomial((6, 7))
    low4 = [monomial((i,)) for i in range(4)]
    high4 = [monomial((0, 2, 3)), monomial((1, 2, 3)),
             monomial((0, 1, 2)), monomial((0, 1, 3))]
    product_records = []
    for h1, h2 in ((1, 1), (2, 6)):
        z_components = plus(scale(h2, wedges(deltas[0], wx2, wy2)),
                            scale(h1, wedges(wx1, wy1, deltas[1])))
        h_x = plus(scale(h1, wx1), scale(h2, wx2))
        z_diagonal_cut = wedges(deltas[0], deltas[1], h_x)
        assert z_components == z_diagonal_cut
        d_inverse = plus(scale(Q(1, h2), norms[0]), scale(Q(1, h1), norms[1]))
        local_h = plus(scale(h1, monomial((0, 1))),
                       scale(h2, monomial((2, 3))))
        expected = matrix_of(lambda x: wedge(x, local_h), low4, high4)
        case = sign_case(
            f"product_curves_H1_to_H3_h_{h1}_{h2}",
            z_components, d_inverse, low4, high4, 4, expected,
        )
        case["cycle_component_construction_equals_diagonal_times_h"] = True
        case["chosen_ample_class"] = {"h1": h1, "h2": h2}
        case["high_degree_basis"] = ["a1^a2^b2", "b1^a2^b2", "a1^b1^a2", "a1^b1^b2"]
        case["inverse_divisor_coefficients"] = [scalar_json(Q(1, h2)), scalar_json(Q(1, h1))]
        product_records.append(case)
    cases.extend(product_records)
    return {
        "model": "Exterior cohomology algebra of elliptic curves and their products, over Q",
        "orientation": "Each curve has int(a_i ^ b_i)=1; product orientation follows factor order",
        "curve_diagonal": form_json(delta, ["x_a", "x_b", "y_a", "y_b"]),
        "normalized_curve_diagonal": form_json(norm, ["x_a", "x_b", "y_a", "y_b"]),
        "diagonal_derivation": derivation,
        "cases": cases,
        "limitations": [
            "Finite exact controls of the sign and grading conventions, not a proof for arbitrary varieties",
            "The geometric Picard/Albanese and Poincare identifications remain analytic theorem inputs",
            "No Galois representation, Tate twist object, or cohomological torsion is simulated here",
        ],
    }


def smith_by_determinantal_divisors(a):
    """Exact Smith invariant factors from gcds of all minors, for small full-rank matrices."""
    n = len(a)
    assert all(len(row) == n for row in a)
    assert determinant(a) != 0
    deltas = [1]
    for k in range(1, n + 1):
        common = 0
        for rr in combinations(range(n), k):
            for cc in combinations(range(n), k):
                d = determinant([[a[i][j] for j in cc] for i in rr])
                assert d.denominator == 1
                common = gcd(common, abs(d.numerator))
        assert common > 0 and common % deltas[-1] == 0
        deltas.append(common)
    factors = [deltas[i] // deltas[i - 1] for i in range(1, n + 1)]
    assert all(factors[i+1] % factors[i] == 0 for i in range(n-1))
    assert deltas[-1] == abs(int(determinant(a)))
    return factors, deltas


def kronecker_identity_two(m):
    n = len(m)
    return [[int(m[i // 2][j // 2]) * int(i % 2 == j % 2)
             for j in range(2*n)] for i in range(2*n)]


def denominator(a):
    result = 1
    for row in a:
        for c in row:
            result = lcm(result, Q(c).denominator)
    return result


def integral_matrix(a):
    return all(Q(c).denominator == 1 for row in a for c in row)


def scalar_matrix(c, a):
    return [[Q(c) * v for v in row] for row in a]


def valuation(n, ell):
    assert n > 0
    result = 0
    while n % ell == 0:
        n //= ell
        result += 1
    return result


def lattice_case(name, m, explicit_factorization=None):
    """M acts on E^g; its Tate lattice matrix in factor order is M tensor I_2."""
    t = kronecker_identity_two(m)
    sm, delta_m = smith_by_determinantal_divisors(m)
    st, delta_t = smith_by_determinantal_divisors(t)
    inv = inverse(t)
    least = denominator(inv)
    exponent = st[-1]
    degree = abs(int(determinant(m))) ** 2
    index = abs(int(determinant(t)))
    assert index == degree
    assert least == exponent == sm[-1]
    assert integral_matrix(scalar_matrix(least, inv))
    assert all(not integral_matrix(scalar_matrix(d, inv)) for d in range(1, least))
    dual_factors, _ = smith_by_determinantal_divisors(transpose(t))
    assert dual_factors == st
    assert denominator(inverse(transpose(t))) == least
    factorization_report = None
    if explicit_factorization:
        u, d, v = explicit_factorization
        assert matmul(matmul(u, d), v) == [[Q(x) for x in row] for row in m]
        assert abs(determinant(u)) == abs(determinant(v)) == 1
        factorization_report = {"U": u, "D": d, "V": v,
                                "verified_M_equals_U_D_V": True,
                                "unimodular_changes_are_integral": True}
    local = []
    for ell in (2, 3, 5):
        cokernel = [ell ** valuation(d, ell) for d in st if valuation(d, ell)]
        local_index = 1
        for d in cokernel:
            local_index *= d
        predicted = ell ** valuation(degree, ell)
        assert local_index == predicted
        assert (local_index == 1) == (degree % ell != 0)
        local.append({
            "ell": ell,
            "nontrivial_Zell_cokernel_invariant_factors": cokernel,
            "index": local_index,
            "ell_power_vell_degree": predicted,
            "integral_isomorphism": local_index == 1,
        })
    negatives = {}
    if degree > 1:
        assert least < degree
        negatives["degree_as_least_denominator"] = {
            "outcome": "REJECTED_AS_REQUIRED",
            "degree": degree, "actual_least_denominator": least,
            "degree_is_an_integrality_bound_but_not_minimal": True,
        }
        ell = next(ell for ell in (2, 3, 5) if exponent % ell == 0)
        wrong_index = ell ** valuation(exponent, ell)
        actual_index = ell ** valuation(degree, ell)
        assert wrong_index != actual_index
        negatives["kernel_exponent_as_lattice_index"] = {
            "outcome": "REJECTED_AS_REQUIRED", "ell": ell,
            "wrong_exponent_based_index": wrong_index, "actual_index": actual_index,
        }
    return {
        "name": name,
        "integer_matrix_on_E_power": m,
        "Tate_lattice_matrix_M_tensor_I2": t,
        "Smith_factors_M": sm,
        "determinantal_divisors_M": delta_m,
        "Smith_factors_Tate_lattice": st,
        "determinantal_divisors_Tate_lattice": delta_t,
        "rational_inverse_Tate_matrix": matrix_json(inv),
        "least_inverse_denominator": least,
        "full_lattice_cokernel_exponent": exponent,
        "degree_of_isogeny_M_on_E_power": degree,
        "global_lattice_index": index,
        "dual_transpose_has_same_Smith_factors_and_denominator": True,
        "all_smaller_positive_denominators_rejected": True,
        "explicit_integer_factorization": factorization_report,
        "local_indices": local,
        "negative_controls": negatives,
    }


def torsion_target_control(name, a, torsion_orders, torsion_component):
    """Presentation of (Z^r + finite torsion)/image(a, torsion_component)."""
    r, s = len(a), len(torsion_orders)
    assert len(torsion_component) == s
    presentation = [
        [int(v) for v in row] + [0] * s for row in a
    ] + [
        [int(v) for v in torsion_component[i]]
        + [torsion_orders[i] if i == j else 0 for j in range(s)]
        for i in range(s)
    ]
    factors, deltas = smith_by_determinantal_divisors(presentation)
    free_index = abs(int(determinant(a)))
    torsion_size = 1
    for d in torsion_orders:
        torsion_size *= d
    full_size = deltas[-1]
    assert full_size == free_index * torsion_size
    return {
        "name": name,
        "free_part_map": a,
        "target_torsion_orders": torsion_orders,
        "source_map_to_target_torsion": torsion_component,
        "full_cokernel_presentation_matrix": presentation,
        "full_cokernel_Smith_factors": factors,
        "free_part_cokernel_order": free_index,
        "full_cokernel_order": full_size,
        "torsion_factor": torsion_size,
        "ell2_free_part_index": 2 ** valuation(free_index, 2),
        "ell2_full_cokernel_order": 2 ** valuation(full_size, 2),
        "scope": "Abstract integral presentation; no claim that this torsion pattern is realized by a specified variety",
    }


def lattice_controls():
    inputs = [
        ("multiplication_2_on_E", [[2]], None),
        ("multiplication_6_on_E", [[6]], None),
        ("product_multiplications_2_6", [[2, 0], [0, 6]], None),
        ("nondiagonal_integer_isogeny_2_6", [[2, 2], [4, 10]],
         ([[1, 0], [2, 1]], [[2, 0], [0, 6]], [[1, 1], [0, 1]])),
        ("product_multiplications_2_3", [[2, 0], [0, 3]], None),
        ("unimodular_shear", [[1, 1], [0, 1]], None),
    ]
    cases = [lattice_case(*args) for args in inputs]
    torsion = [
        torsion_target_control("free_isomorphism_with_nonzero_target_torsion",
                               [[1, 0], [0, 1]], [2], [[1, 0]]),
        torsion_target_control("nontrivial_index_with_torsion_extension",
                               [[6, 0], [0, 6]], [2, 4], [[1, 0], [0, 1]]),
    ]
    assert torsion[0]["free_part_cokernel_order"] == 1
    assert torsion[0]["full_cokernel_order"] == 2
    return {
        "definitions": {
            "Smith_algorithm": "gcd of all k by k minors; invariant factors are successive ratios",
            "least_denominator_algorithm": "lcm of exact rational inverse-entry denominators",
            "degree_input_for_E_power": "(det M)^2",
            "Tate_lattice": "M tensor I2, with actual integer entries",
            "ell_scope": "The local Tate interpretation applies only when ell differs from the field characteristic",
        },
        "cases": cases,
        "torsion_target_controls": torsion,
        "extra_negative_control": {
            "claim": "prime-to-ell degree alone makes the map to the full target an isomorphism, without a torsion-free condition",
            "outcome": "REJECTED_AS_REQUIRED",
            "witness": "free_isomorphism_with_nonzero_target_torsion",
            "free_index": 1, "full_cokernel_order": 2, "ell": 2,
        },
        "scheme_scope": [
            "No infinitesimal kernel is enumerated as a group of geometric points",
            "For an integer M on E^g, Smith changes are actual integral automorphisms; the analytic full-kernel interpretation is a product of group schemes E[d_i]",
            "The program verifies integer and rational matrix facts, not the representability or group-scheme assertions",
            "The separate relative-Frobenius control remains analytic and is not labeled an executed finite-point test",
        ],
    }


def run():
    exterior = exterior_controls()
    lattice = lattice_controls()
    negative_count = (
        sum(len(c["negative_controls"]) for c in exterior["cases"])
        + sum(len(c["negative_controls"]) for c in lattice["cases"]) + 1
    )
    return {
        "title": "C.4b exact exterior-algebra and integer-lattice controls",
        "model_identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
        "human_check": False,
        "source_independence": {
            "implementation": "Independently authored from sparse exterior products, diagonal trace identities, rational Gaussian elimination, and integer determinantal divisors",
            "root_program_or_other_worker_implementation_read": False,
            "new_external_primary_or_other_worker_project_proof_read_for_this_control_program": False,
            "own_frozen_normalization_record_reread": True,
            "normalization_record": "worker frozen complete C.4b derivation v2, sections 5-8",
            "normalization_record_sha256": "c6837d0b69b726031248f555b09e8271be310e8250d9d3048509fa842a614a02",
        },
        "exterior_algebra": exterior,
        "integer_lattices": lattice,
        "analytic_relative_Frobenius_control": {
            "status": "RETAINED_ANALYTIC_ARGUMENT; NOT_A_COMPUTATIONAL_TEST",
            "source": "Existing frozen C.4b complete derivation v2, section 7",
            "statement": FROBENIUS_ANALYTIC_CONTROL,
            "reason_no_point_enumeration_is_valid": "A connected nontrivial kernel group scheme can have only the identity geometric point",
        },
        "summary": {
            "exterior_cases": len(exterior["cases"]),
            "integer_lattice_cases": len(lattice["cases"]),
            "torsion_target_cases": len(lattice["torsion_target_controls"]),
            "deliberately_wrong_variants_rejected": negative_count,
            "all_executed_assertions_passed": True,
            "general_theorem_proved_by_finite_controls": False,
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    result = run()
    finished = datetime.now(timezone.utc).isoformat()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    result_path = output_dir / "ch04_surface_primaryonly_picalb_exact_controls_v1_results.json"
    result_bytes = (json.dumps(result, indent=2, ensure_ascii=False) + "\n").encode()
    result_path.write_bytes(result_bytes)
    assert result_path.read_bytes() == result_bytes
    program_path = Path(__file__).resolve()
    program_bytes = program_path.read_bytes()
    receipt = {
        "started_utc": started,
        "finished_utc": finished,
        "verified_readback_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "program_path": str(program_path),
        "program_bytes": len(program_bytes),
        "program_sha256": sha256(program_bytes).hexdigest(),
        "result_path": str(result_path.resolve()),
        "result_bytes": len(result_bytes),
        "result_sha256": sha256(result_bytes).hexdigest(),
        "summary": result["summary"],
        "TOME_II_B_write_hold_observed": True,
        "artifact_scope": "External staging only; no production, census, bibliography, wrapper or master file was edited",
    }
    receipt_path = output_dir / "ch04_surface_primaryonly_picalb_exact_controls_v1_receipt.json"
    receipt_bytes = (json.dumps(receipt, indent=2, ensure_ascii=False) + "\n").encode()
    receipt_path.write_bytes(receipt_bytes)
    assert receipt_path.read_bytes() == receipt_bytes
    print(json.dumps({**receipt, "receipt_path": str(receipt_path.resolve()),
                      "receipt_sha256": sha256(receipt_bytes).hexdigest()},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
