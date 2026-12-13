"""Exact algebraic controls for the statement-first sixfold derivation.

These computations check intersection, Kunneth-sign, dimension and contraction
identities used in the written argument. They do not prove Friedlander's theorem,
the existence of the relevant Lawson class, or the IMHS theorems.
No inherited sixfold code or proof was read to write this file.
"""

from fractions import Fraction
from itertools import product
import json


def mul_truncated(a, b, order):
    out = [Fraction(0) for _ in range(order + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= order:
                out[i + j] += x * y
    return out


def wedge(x, y):
    """Exterior algebra on a1,b1,a2,b2, in that displayed order."""
    out = {}
    for m, c in x.items():
        for n, d in y.items():
            if m & n:
                continue
            inversions = sum(
                1
                for i in range(4)
                for j in range(4)
                if (m & (1 << i)) and (n & (1 << j)) and i > j
            )
            key = m | n
            out[key] = out.get(key, 0) + (-1) ** inversions * c * d
    return {m: c for m, c in out.items() if c}


def integrate_first_factor(x):
    return {m >> 2: c for m, c in x.items() if (m & 3) == 3}


def action(correspondence, source):
    return integrate_first_factor(wedge(source, correspondence))


def pairing(v, alpha):
    # Poincare duality identifies H_1(E) with H^1(E); this is its symplectic form.
    return v[0] * alpha[1] - v[1] * alpha[0]


def main():
    # N_{P^3/Q^6}: c(N)=(1+h)^4/(1+2h), up to h^3.
    c_normal = mul_truncated([1, 4, 6, 4], [1, -2, 4, -8], 3)
    assert c_normal == [1, 2, 2, 0]
    middle_intersection = [[0, 1], [1, 0]]
    assert middle_intersection[0][0] * middle_intersection[1][1] - 1 == -1

    # pi_1 = Delta - {0}xE - Ex{0}; its mixed class is -a1*b2+b1*a2.
    pi1 = {1 | 8: -1, 2 | 4: 1}
    assert action(pi1, {0: 1}) == {}
    assert action(pi1, {1: 1}) == {1: 1}
    assert action(pi1, {2: 1}) == {2: 1}
    assert action(pi1, {3: 1}) == {}

    # Negative sign control: omitting the Koszul minus fails to give identity.
    wrong_mixed = {1 | 8: 1, 2 | 4: 1}
    wrong_action = [action(wrong_mixed, {1: 1}), action(wrong_mixed, {2: 1})]
    assert wrong_action == [{1: 1}, {2: -1}]

    # Independent injectivity witness: each nonzero rational v has alpha with
    # <v,alpha>=1. The geometric contraction then yields the nonzero class s(gamma).
    witnesses = 0
    for a, b in product(range(-7, 8), repeat=2):
        if a == b == 0:
            continue
        v = (Fraction(a), Fraction(b))
        alpha = (Fraction(0), Fraction(1, a)) if a else (Fraction(-1, b), Fraction(0))
        assert pairing(v, alpha) == 1
        witnesses += 1

    # Detection requires s(gamma) nonzero. Setting that scalar to zero annihilates
    # every tested contraction; this is failure of the detector, not a proof of
    # vanishing of the original elliptic family.
    zero_s_contractions = [0 * pairing(v, a) for v in [(1, 0), (0, 1)] for a in [(1, 0), (0, 1)]]
    assert zero_s_contractions == [0, 0, 0, 0]

    # The cohomology class of gamma is a separate input: nonzero gamma class
    # produces a nonzero tensor with pi_1, so ordinary invisibility would fail.
    ordinary_zero = {m: 0 * c for m, c in pi1.items() if 0 * c}
    ordinary_nonzero = {m: 1 * c for m, c in pi1.items() if 1 * c}
    assert ordinary_zero == {}
    assert ordinary_nonzero == pi1

    dim_Y, dim_E, dim_gamma = 5, 1, 2
    dim_X = dim_Y + dim_E
    dim_Z = dim_gamma + dim_E
    codim_Z = dim_E + dim_X - dim_Z
    assert (dim_X, codim_Z) == (6, 4)

    report = {
        "scope": "Exact finite controls only; no computational proof of the literature inputs.",
        "normal_Chern_coefficients": [int(x) for x in c_normal],
        "middle_quadric_intersection_matrix": middle_intersection,
        "middle_quadric_intersection_determinant": -1,
        "pi1_action_by_cohomology_degree": {"0": 0, "1": [[1, 0], [0, 1]], "2": 0},
        "negative_control_missing_Koszul_sign": [[1, 0], [0, -1]],
        "nonzero_vector_contraction_witnesses": witnesses,
        "negative_control_zero_s_gamma": zero_s_contractions,
        "negative_control_nonzero_ordinary_gamma_class_detected": bool(ordinary_nonzero),
        "geometry": {"dim_Y": dim_Y, "dim_X": dim_X, "dim_gamma": dim_gamma, "dim_Z": dim_Z, "codim_Z": codim_Z},
        "tests_passed": True,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
