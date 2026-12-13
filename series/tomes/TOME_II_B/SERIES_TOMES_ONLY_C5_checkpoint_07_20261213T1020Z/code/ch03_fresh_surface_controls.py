#!/usr/bin/env python3
"""Exact arithmetic controls for the fresh surface audit.

This program verifies coefficient extraction and finite numerical consequences.
It does not verify derived moduli, obstruction theories, or a Chow theorem.
The geometric models and their derivations are in the accompanying authored
negative-control note. All arithmetic is exact.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import sympy as sp


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    project = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path,
        default=project / "records/CH03_FRESH_SURFACE_CONTROLS.json",
    )
    args = parser.parse_args()
    positive = []
    negative = []

    def pos(name, actual, expected, scope):
        ok = bool(sp.simplify(actual - expected) == 0)
        positive.append({"name": name, "actual": str(actual),
                         "expected": str(expected), "passed": ok,
                         "scope": scope})

    def neg(name, mutation, correct, scope):
        detected = bool(sp.simplify(mutation - correct) != 0)
        negative.append({"name": name, "mutant": str(mutation),
                         "correct": str(correct),
                         "mutation_detected": detected, "scope": scope})

    x, y, h1, h2 = sp.symbols("x y H1 H2")
    j1 = y * (h1 + x) - (h1 + x) ** 2 / 2
    j2 = y * (h2 + x) - (h2 + x) ** 2 / 2
    p2_strict = sp.expand(j1 * j2).coeff(y, 1).coeff(x, 2)
    p2_boundary = sp.expand(x * j1 * j2).coeff(y, 1).coeff(x, 2)
    pos("P2_strict_case_total_pushforward", p2_strict,
        -sp.Rational(3, 2) * (h1 + h2),
        "D=H,n=0,p=0,v=3; the output has codimension one.")
    strict_codim2 = sum(c * h1 ** a * h2 ** b
                       for (a, b), c in sp.Poly(p2_strict, h1, h2).terms()
                       if a + b == 2)
    pos("P2_strict_case_codimension_two_vanishes", strict_codim2, 0,
        "The relevant component vanishes when v>p+2.")
    expected_boundary = -(h1 ** 2 + 4 * h1 * h2 + h2 ** 2) / 2
    pos("P2_equality_boundary_expansion", p2_boundary, expected_boundary,
        "D=H,n=0,p=1,v=3=p+2; actual nonzero Chow polynomial.")
    neg("incorrectly_allow_v_equal_p_plus_2", p2_boundary, 0,
        "The mutation would declare this nonzero boundary class zero.")

    delta, c1, c2, z = sp.symbols("delta c1 c2 z")
    ratio = -(x ** 2 - x * c1 * z + c2 * z ** 2) / (1 - x - delta * z)
    coefficient = sp.expand(
        sp.series(sp.series(ratio, z, 0, 3).removeO(), x, 0, 3).removeO()
    ).coeff(z, 2).coeff(x, 2)
    pos("Hilb2_homogeneous_Chern_coefficient", coefficient,
        -delta ** 2 + 2 * delta * c1 - c2,
        "z records Chern degrees 1,1,2 and x records the hyperplane.")

    diagonal, u = sp.symbols("Diagonal u")
    # c_1(I_Delta)=0 and c_2(I_Delta)=Diagonal from I=O-O_Delta.
    segre2 = sp.series(1 / (1 + diagonal * u ** 2), u, 0, 3).removeO().coeff(u, 2)
    pos("nested_projectivization_exceptional_sign", segre2, -diagonal,
        "Quotient convention: zeta=-E and blowup pushforward E^2=-Delta.")
    wrong_segre2 = sp.series(1 / (1 - diagonal * u ** 2), u, 0, 3).removeO().coeff(u, 2)
    neg("reverse_universal_ideal_exact_sequence_sign", wrong_segre2, -diagonal,
        "Changing I=O-O_Delta to a plus reverses c_2 and fails the blowup control.")

    one_order = sp.Rational(3 * 4, 2)
    pos("one_middle_order_including_double_cover", one_order, 6,
        "Coefficient 3, diagonal restriction (2alpha)^2, cover degree 2.")
    pos("two_middle_orders", 2 * one_order, 12,
        "The exchange exponent p+2-v=-4 is even.")
    neg("omit_ordered_cover_degree_two", sp.Integer(3 * 4), 6,
        "Omitting the degree-two pushforward changes one ordered coefficient.")
    neg("reverse_exceptional_square_pushforward_sign", -one_order, 6,
        "Replacing pushforward E^2=-Delta by +Delta reverses the coefficient.")

    survivors_output = []
    for k in range(1, 6):
        d = 4 if k == 1 else 3
        p = 0 if k == 1 else k - 2
        survivors = []
        for r in range(k + 1, (d - 1) * k):
            for s in range(r, (r * r + k - 1) // k):
                twice_mt = d * (d - 1) * k - (2 * d - 1) * r + s
                length = d * (k + 1) - (d + 1) * r + s
                if ((s - r) % 2 == 0 and twice_mt % 2 == 0 and
                        twice_mt >= 0 and length >= 0 and k * s < r * r):
                    survivors.append([r, s, length, twice_mt // 2, (s - r) // 2])
        expected = [[k + 1, k + 1, 0, p, 0]]
        positive.append({"name": f"nonrank_survivors_k_{k}",
                         "actual": survivors, "expected": expected,
                         "passed": survivors == expected,
                         "scope": "Exact integer Hodge, parity, length, and divisor-dimension bounds."})
        moving_sign = (-1) ** ((d - 1) * (k + 1))
        pos(f"nonrank_moving_sign_k_{k}", sp.Integer(moving_sign), 1,
            "The surviving ordered moving constant is positive.")
        survivors_output.append({"k": k, "d": d, "p": p,
                                 "survivors": survivors, "moving_sign": moving_sign})

    a = sp.symbols("a", integer=True)
    # Directly expand P^2-KP for one exceptional coefficient.
    p0sq, r0 = sp.symbols("P0_squared r0")
    exceptional_expression = sp.expand((p0sq - a ** 2) - (r0 - a))
    pos("corrected_exceptional_blowup_term", exceptional_expression,
        p0sq - r0 - a * (a - 1),
        "The immutable preliminary note used a(a+1); this is its explicit correction.")
    neg("preliminary_exceptional_plus_sign", p0sq - r0 - a * (a + 1),
        exceptional_expression,
        "Detect the author's own frozen preliminary error without rewriting its history.")

    n, q, pg = 1, 0, 1
    unrestricted_rank = 2 * n
    based_picard_rank = q - pg
    determinant_fiber_rank = unrestricted_rank - based_picard_rank
    pos("K3_based_Picard_virtual_dimension", sp.Integer(determinant_fiber_rank), 3,
        "Length-one Quot O_X^2 on a K3 is X times P1; H2(O)=1 is retained in derived Picard.")
    neg("K3_ignore_derived_Picard_obstruction", sp.Integer(unrestricted_rank), 3,
        "Using the discrete classical Picard scheme loses one in the virtual dimension.")
    actual_fixed_obstruction_rank = 1 - 1  # trace is an isomorphism: nonvanishing K3 form at p.
    pos("K3_fixed_obstruction_removed_by_trace", sp.Integer(actual_fixed_obstruction_rank), 0,
        "Geometric rank-one trace input is proved in the accompanying note; this checks its rank consequence.")
    actual_fixed_euler_multiplier = 1  # rank-zero obstruction bundle.
    forbidden_pg0_euler_multiplier = 0  # top Chern of the trivial rank-one K3 point bundle.
    neg("K3_extend_pg_q_zero_fixed_formula", sp.Integer(forbidden_pg0_euler_multiplier),
        sp.Integer(actual_fixed_euler_multiplier),
        "The unrestricted extension would replace [X] by 0 on a fixed component.")

    result = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "worker": "/root/fresh_surface_reproof",
        "model_identity_as_provided": "GPT-6 Astra",
        "numeric_reasoning_effort": "not separately exposed; no claim made",
        "human_review": False,
        "claim_scope": "Exact symbolic controls, not proof of obstruction-theory or Chow identities.",
        "exposure_chronology": {
            "ab_statement_only_freeze_utc": "2026-12-05 18:50:13 UTC",
            "c_statement_only_freeze_utc": "2026-12-05 18:55:34 UTC",
            "local_candidate_statements_reconstruction_freeze_utc": "2026-12-05 19:01:06 UTC",
            "first_symbolic_control_execution_utc": "2026-12-05 19:05:53 UTC",
            "original_first_freezes": "No candidate, external source, or other worker derivation exposed.",
            "later_candidate_exposure": "Definitions/exposition and then proof bodies of derived, fixed, relation, nonrank, rankone, reductions, and conclusion.",
            "external_readings_by_this_worker": [],
            "parent_notices_received": [
                "EGL v1 ideal-recursion sign discrepancy, before own recursion comparison.",
                "Parent independently confirmed P2 boundary polynomial, after own derivation and first execution.",
                "Huybrechts lattice locator and Chang-Kiem virtual-dimension omission, after local reconstruction.",
            ],
        },
        "program_sha256": sha256(Path(__file__)),
        "supporting_artifact_sha256": {
            name: sha256(project / "records/derivations" / name)
            for name in (
                "ch03_fresh_surface_ab_first_attempt.md",
                "ch03_fresh_surface_c_first_attempt.md",
                "ch03_fresh_surface_local_statement_reconstruction.md",
                "ch03_fresh_surface_negative_controls_and_correction.md",
            )
        },
        "positive_controls": positive,
        "negative_controls": negative,
        "positive_count": len(positive),
        "positive_pass_count": sum(item["passed"] for item in positive),
        "negative_count": len(negative),
        "negative_detected_count": sum(item["mutation_detected"] for item in negative),
        "nonrank_survivors": survivors_output,
        "all_passed": all(item["passed"] for item in positive)
                      and all(item["mutation_detected"] for item in negative),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "positive_count", "positive_pass_count", "negative_count",
        "negative_detected_count", "all_passed")}, indent=2))
    if not result["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
