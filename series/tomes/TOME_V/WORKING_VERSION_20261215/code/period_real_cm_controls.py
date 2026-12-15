"""Exact bounded controls of the printed CM place-test argument.

These computations test the common-multiplier obstruction and its
quadratic exception, plus the single integral label's rational inverses.
The chapter supplies the proofs for arbitrary totally real fields.
"""
from __future__ import annotations

import datetime
import hashlib
import json
from pathlib import Path

import sympy as sp


def eta(n, a):
    return tuple(1 if j == a else -1 for j in range(n))


def sign_control():
    checked = 0
    passing = 0
    for n in range(3, 13):
        for a in range(n):
            for b in range(n):
                for eps in (-1, 1):
                    for eps_prime in (-1, 1):
                        for multiplier in (-1, 1):
                            left = tuple(eps_prime * s for s in eta(n, b))
                            right = tuple(multiplier * eps * s for s in eta(n, a))
                            comparison = left == right
                            assert comparison == (a == b and eps_prime == multiplier * eps)
                            checked += 1
                            passing += comparison
    unanchored = eta(2, 1) == tuple(-s for s in eta(2, 0))
    anchored = eta(2, 1) + (1,) == tuple(-s for s in eta(2, 0) + (1,))
    assert unanchored and not anchored
    a, b = eta(3, 0), eta(3, 1)
    independent_multipliers = tuple(y * x for x, y in zip(a, b))
    assert tuple(m * x for m, x in zip(independent_multipliers, a)) == b
    assert len(set(independent_multipliers)) == 2
    return {
        "dimensions": list(range(3, 13)),
        "common_sign_equations_checked": checked,
        "passing_same_embedding_equations": passing,
        "unanchored_quadratic_negative_multiplier_passes": unanchored,
        "anchored_quadratic_negative_multiplier_passes": anchored,
        "three_plane_independent_multipliers": list(independent_multipliers),
        "three_plane_common_multiplier_exists": False,
    }


def polynomial_control():
    x = sp.Symbol("X")
    p = x**4 - 2*x**2 + 9
    q = x**2 + 1
    rem = lambda f, modulus=p: sp.rem(sp.expand(f), modulus, domain=sp.QQ)
    # The first draft run rejected this mistaken hand-computed candidate.
    # Retain its exact nonzero residual as a negative control.
    rejected_i = (x**3 + 3*x)/8
    rejected_residual = rem(rejected_i**2 + 1)
    assert rejected_residual == (2*x**2-1)/8
    # alpha^3 = -sqrt(2)+5i, so alpha^3+alpha=6i.
    p_i = (x**3 + x)/6
    p_a = (5*x - x**3)/6
    assert rem(p_i**2 + 1) == 0
    assert rem(p_a**2 - 2) == 0
    assert rem(p_i + p_a - x) == 0
    u, v = (3-x**2)/12, sp.Rational(1, 12)
    assert sp.expand(u*q + v*p) == 1
    e_a, e_d = sp.expand(u*q), sp.expand(v*p)
    modulus = sp.expand(p*q)
    for expression in (e_a**2-e_a, e_d**2-e_d, e_a*e_d, e_a+e_d-1):
        assert rem(expression, modulus) == 0
    assert rem(e_a, p) == 1 and rem(e_a, q) == 0
    assert rem(e_d, p) == 0 and rem(e_d, q) == 1
    # Integral multiplication by sqrt(2)+i in basis (1,sqrt(2),i,i*sqrt(2)).
    alpha = sp.Matrix([[0, 2, -1, 0], [1, 0, 0, -1],
                       [1, 0, 0, 2], [0, 1, 1, 0]])
    eye = sp.eye(4)
    assert alpha**4 - 2*alpha**2 + 9*eye == sp.zeros(4)
    derived_i = (alpha**3+alpha)/6
    derived_a = (5*alpha-alpha**3)/6
    assert derived_i**2 == -eye and derived_a**2 == 2*eye
    assert derived_i + derived_a == alpha
    beta = sp.diag(alpha, sp.Matrix([[0, -1], [1, 0]]))
    e6 = sp.eye(6)
    projector_a = (3*e6-beta**2)*(beta**2+e6)/12
    projector_d = (beta**4-2*beta**2+9*e6)/12
    assert projector_a == sp.diag(1, 1, 1, 1, 0, 0)
    assert projector_d == sp.diag(0, 0, 0, 0, 1, 1)
    return {
        "field": "Q(sqrt(2),i)",
        "initial_draft_run": "failed at the squared-i identity; corrected by alpha^3=-sqrt(2)+5i",
        "rejected_i_candidate": str(rejected_i),
        "rejected_squared_i_plus_one_residual": str(rejected_residual),
        "minimal_polynomial_of_sqrt2_plus_i": str(p),
        "i_polynomial": str(p_i),
        "sqrt2_polynomial": str(p_a),
        "elliptic_minimal_polynomial": str(q),
        "bezout_u": str(u), "bezout_v": str(v),
        "integral_six_by_six_label": [list(map(int, row)) for row in beta.tolist()],
        "surface_projector_diagonal": [1, 1, 1, 1, 0, 0],
        "elliptic_projector_diagonal": [0, 0, 0, 0, 1, 1],
        "all_exact_identities_passed": True,
    }


def pairing_control():
    j = sp.Matrix([[0, -1], [1, 0]])
    omega = sp.Matrix([[0, 1], [-1, 0]])
    qp, qm = sp.diag(omega, -omega), sp.diag(-omega, omega)
    jp, jm = sp.diag(j, -j), sp.diag(-j, j)
    assert qp*jp == sp.eye(4) and qm*jm == sp.eye(4)
    assert qm == -qp
    assert sp.diag(qm, omega) != -sp.diag(qp, omega)
    plus, minus = sp.eye(2)+j, sp.eye(2)-j
    assert plus*minus == minus*plus == 2*sp.eye(2)
    assert plus.det() == minus.det() == 2
    assert plus.T*omega*plus == 2*omega
    assert minus.T*(2*omega)*minus == 4*omega
    return {
        "unanchored_riemann_metrics": "both identity matrices of rank4",
        "unanchored_identity_multiplier": -1,
        "anchored_identity_multiplier_minus1_fails": True,
        "elliptic_isogeny_degrees": [2, 2],
        "elliptic_composites": "[2] in both orders",
        "elliptic_pullback_factors": [2, 4],
    }


def main():
    here = Path(__file__).resolve()
    output = here.parent.parent / "records/work_in_progress/period_real_cm_controls.json"
    result = {
        "actual_run_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "program_sha256": hashlib.sha256(here.read_bytes()).hexdigest(),
        "scope": "Exact bounded controls, not a substitute for the full field-uniform proof",
        "signs": sign_control(),
        "single_label": polynomial_control(),
        "pairings": pairing_control(),
        "all_assertions_passed": True,
    }
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
