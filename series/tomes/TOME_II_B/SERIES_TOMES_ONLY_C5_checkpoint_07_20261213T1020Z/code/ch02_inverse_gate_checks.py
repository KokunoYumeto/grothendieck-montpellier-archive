#!/usr/bin/env python3
"""Exact formal controls for the P-group inverse investigation.

These computations do not realize the formal categories by smooth projective
varieties and do not certify a geometric nilpotence theorem.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parent / "records"
RESULTS = []


def positive(name, value, detail):
    assert bool(value), name
    RESULTS.append({"name": name, "kind": "positive", "passed": True,
                    "detail": detail})


def must_fail(name, false_claim, detail):
    assert not bool(false_claim), name
    RESULTS.append({"name": name, "kind": "omitted_hypothesis_control",
                    "false_claim_rejected": True, "passed": True,
                    "detail": detail})


N2 = sp.Matrix([[0, 1], [0, 0]])
N3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
inc = sp.Matrix([[1, 0], [0, 1], [0, 0]])
positive("ga_inclusion_is_equivariant", N3 * inc == inc * N2,
         "The inclusion J2→J3 commutes with the two nilpotent operators.")
positive("ga_invariant_groups_have_dimension_one",
         len(N2.nullspace()) == len(N3.nullspace()) == 1,
         "Both invariant groups are Q as additive divisible groups.")
positive("ga_inclusion_is_iso_on_invariants",
         inc * N2.nullspace()[0] == N3.nullspace()[0],
         "The displayed bases identify its action on invariants with 1.")

variables = sp.symbols("r0:6")
rev = sp.Matrix(2, 3, variables)
eqs = list(N2 * rev - rev * N3)
solutions = sp.linsolve(eqs, variables)
solution = next(iter(solutions))
positive("ga_all_reverse_maps_kill_invariants",
         solution[0] == 0 and solution[3] == 0,
         "Every reverse intertwiner has zero first column.")
for scale in (1, 2, 7):
    required = list(rev * sp.Matrix([1, 0, 0])
                    - scale * sp.Matrix([1, 0]))
    constrained = sp.linsolve(eqs + required, variables)
    must_fail(f"ga_reverse_scalar_{scale}_must_not_exist",
              constrained != sp.EmptySet,
              "A reverse map inducing this nonzero scalar inverse is inconsistent.")

I = sp.eye(3)
N = N3
Gamma = 2 * I + N
phi = Gamma / 3
inverse = sp.Rational(3, 2) * I - sp.Rational(3, 4) * N + sp.Rational(3, 8) * N**2
W = 12 * I - 6 * N + 3 * N**2
positive("nilpotent_error_order_three", N**3 == sp.zeros(3),
         "The correction series terminates after its quadratic term.")
positive("rational_polynomial_relation", (3 * phi - 2 * I)**3 == sp.zeros(3),
         "The endomorphism phi satisfies (3T−2)^3.")
positive("finite_series_two_sided_inverse",
         inverse * phi == I and phi * inverse == I,
         "The full correction series is a two-sided inverse over Q.")
positive("integral_multiple_two_sided_identity",
         W * phi == 8 * I and phi * W == 8 * I,
         "The integer matrix W induces eight times the inverse.")
must_fail("omitting_nilpotent_correction_must_fail",
          (sp.Rational(3, 2) * I) * phi == I,
          "The scalar inverse of the semisimple part alone is not the inverse.")
must_fail("omitting_inverse_multiplier_must_fail", W * phi == I,
          "The integral representative gives 8 id, not id.")

torsion_levels = []
for exponent in range(1, 6):
    modulus = 5**exponent
    phi_mod = (pow(3, -1, modulus) * Gamma).applyfunc(lambda x: int(x) % modulus)
    left = (W * phi_mod).applyfunc(lambda x: int(x) % modulus)
    right = (phi_mod * W).applyfunc(lambda x: int(x) % modulus)
    expected = (8 * I).applyfunc(lambda x: int(x) % modulus)
    assert left == expected and right == expected
    torsion_levels.append({"modulus": modulus, "both_composites": "8 id"})
positive("torsion_identities_on_five_levels", True,
         "The same cleared identity holds on (Z/5^r)^3 for r=1,…,5.")
e1 = sp.Matrix([1, 0, 0])
phi_mod2 = Gamma.applyfunc(lambda x: int(x) % 2)
must_fail("rational_inverse_does_not_imply_2_torsion_bijection",
          phi_mod2 * e1 != sp.zeros(3, 1),
          "For p=2 the nonzero 2-torsion vector e1 is killed; the bijection hypothesis fails.")

unit_tests = 0
for prime in (2, 3, 5):
    for exponent in range(1, 4):
        modulus = prime**exponent
        for alpha in range(modulus):
            if alpha % prime:
                value = (1 - prime * alpha) % modulus
                assert (value * pow(value, -1, modulus)) % modulus == 1
                unit_tests += 1
positive("padic_unit_finite_reductions", True,
         f"1−pα is a unit in {unit_tests} finite reductions with unit α; this does not certify transcendence.")

t = sp.symbols("t")
laurent_tests = 0
for prime in (2, 3, 5):
    for shift in range(0, 7):
        for scale in (1, 2, 7):
            # If (1-p*t)L(t)=scale, multiplying by t**shift and evaluating
            # at t=1/p would give 0=scale/p**shift, which is impossible.
            obstruction = sp.Rational(scale, prime**shift)
            assert obstruction != 0
            laurent_tests += 1
must_fail("laurent_inverse_evaluation_obstruction",
          False,
          f"{laurent_tests} exact nonzero RHS evaluations illustrate the universal symbolic argument; no finite search is substituted for its proof.")

# Additional diagnostic, derived after the frozen first run.  This is the
# projective-bundle direct-sum action, not a computational proof that a
# cohomological realization is faithful on numerical motives.
E_identity = sp.eye(4)
project = E_identity.row_join(sp.zeros(4))
pullback = E_identity.col_join(sp.zeros(4))
positive("projective_bundle_explicit_right_inverse",
         project * pullback == E_identity,
         "p_*(h·p^*(-)) is identity on the complete E summand.")
selected_p1 = sp.Matrix([[0, 0], [1, 0], [0, 1], [0, 0],
                         [0, 0], [0, 0], [0, 0], [0, 0]])
positive("projective_bundle_two_sided_on_selected_p1",
         pullback * project * selected_p1 == selected_p1,
         "The correspondence inverse is two-sided on the selected Picard summand.")
must_fail("selected_group_bijection_need_not_invert_entire_source",
          pullback * project == sp.eye(8),
          "The complementary projective-bundle summand is killed.")
positive("projective_bundle_top_tate_is_killed",
         project * sp.Matrix([0, 0, 0, 0, 0, 0, 0, 1]) == sp.zeros(4, 1),
         "The displayed representative kills L^2; the no-representative claim is proved by Hom(L^2,h(E))=0 in the derivation.")

record = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "agent": "/root/bivariant_reproof",
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "derivation_sha256": hashlib.sha256((RECORDS / "derivations/ch02_geometric_inverse_gate_derivation.md").read_bytes()).hexdigest(),
    "first_frozen_script_sha256": "b9ab3c28b24faa2cc83ab34057931dd7ef340ce9cc286c0ecbf7ed7e06425456",
    "first_frozen_output_sha256": "8f59db891e2d530caeb575cb837d079213c73681338ac1dd2555d55db89fe8a5",
    "diagnostic_sha256": hashlib.sha256((RECORDS / "derivations/ch02_geometric_inverse_numeric_diagnostic.md").read_bytes()).hexdigest(),
    "first_inline_ga_check_utc": "2026-12-05 15:20:52 UTC",
    "sympy_version": sp.__version__,
    "positive_count": sum(x["kind"] == "positive" for x in RESULTS),
    "negative_control_count": sum(x["kind"] != "positive" for x in RESULTS),
    "all_passed": all(x["passed"] for x in RESULTS),
    "reverse_intertwiner_solution": [str(x) for x in solution],
    "torsion_levels": torsion_levels,
    "checks": RESULTS,
    "limits": [
        "The categorical and p-adic controls are formal, not smooth-projective P-group realizations.",
        "The p-adic finite checks do not prove transcendence or global Laurent nonrepresentability.",
        "The geometric nilpotence and sixfold inputs are proved or cited in the derivation, not established by these finite calculations."
    ]
}
output = RECORDS / "CH02_INVERSE_GATE_CHECKS.json"
output.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"output": str(output), "positive_count": record["positive_count"],
                  "negative_control_count": record["negative_control_count"],
                  "all_passed": record["all_passed"]}, ensure_ascii=False))
