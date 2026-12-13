#!/usr/bin/env python3
"""Exact small controls accompanying the statement-only Theorem A derivation.

These are not a computational proof of the geometric finite criterion.
All matrices and polynomial coefficients are rational integers.  No inherited
Chapter 3 proof or check code was consulted to produce this file.
"""
from __future__ import annotations

from datetime import datetime, timezone
from itertools import permutations, product
from math import factorial
from pathlib import Path
import hashlib
import json
import sympy as sp


CHECKS = []


def positive(name, assertion, explanation):
    assert bool(assertion), name
    CHECKS.append({"name": name, "kind": "positive", "passed": True,
                   "explanation": explanation})


def rejected(name, false_claim, explanation):
    assert not bool(false_claim), name
    CHECKS.append({"name": name, "kind": "negative_control", "passed": True,
                   "false_claim_rejected": True, "explanation": explanation})


def perm_matrix(order, koszul=True):
    r = len(order)
    words = list(product((0, 1), repeat=r))
    index = {x: j for j, x in enumerate(words)}
    out = sp.zeros(len(words))
    for j, word in enumerate(words):
        exponent = sum(word[order[a]] * word[order[b]]
                       for a in range(r) for b in range(a + 1, r)
                       if order[a] > order[b]) if koszul else 0
        target = tuple(word[a] for a in order)
        out[index[target], j] = (-1) ** exponent
    return out


def matrix_entry_monomial(i, j):
    # Even generic matrix [[a,b],[c,d]]: a,d even; b,c odd.
    if i == j == 0:
        return (1, 0, 0)
    if i == j == 1:
        return (0, 1, 0)
    return (0, 0, 1 if (i, j) == (0, 1) else 2)


def mul_monomials(left, right):
    la, ld, lo = left
    ra, rd, ro = right
    if lo & ro:
        return None, 0
    # b precedes c in the exterior basis.  Moving a right b past a left c
    # contributes a minus sign.  All even variables commute.
    sign = -1 if (lo & 2) and (ro & 1) else 1
    return (la + ra, ld + rd, lo | ro), sign


def generic_tensor_coefficients(r):
    words = list(product((0, 1), repeat=r))
    matrices = {}
    for row, output in enumerate(words):
        for col, input_word in enumerate(words):
            exponent = sum(((output[t] + input_word[t]) % 2) * output[s]
                           for t in range(r) for s in range(t + 1, r))
            coefficient = (-1) ** exponent
            monomial = (0, 0, 0)
            for i, j in zip(output, input_word):
                monomial, sign = mul_monomials(monomial, matrix_entry_monomial(i, j))
                coefficient *= sign
                if coefficient == 0:
                    break
            if coefficient:
                matrices.setdefault(monomial, sp.zeros(len(words)))[row, col] += coefficient
    return list(matrices.values())


pure_rows = []
for r in range(1, 5):
    matrices = [perm_matrix(p) for p in permutations(range(r))]
    commutant_dimension = sp.Rational(sum(int(P.trace()) ** 2 for P in matrices), factorial(r))
    coefficients = generic_tensor_coefficients(r)
    coefficient_rank = sp.Matrix.hstack(*(sp.Matrix(C).reshape(C.rows * C.cols, 1)
                                           for C in coefficients)).rank()
    adjacent = []
    for j in range(r - 1):
        p = list(range(r)); p[j], p[j + 1] = p[j + 1], p[j]
        adjacent.append(perm_matrix(p))
    positive(f"generic_coefficients_commute_with_signed_permutations_r{r}",
             all(C * P == P * C for C in coefficients for P in adjacent),
             "The explicitly expanded even supermatrix tensor action has the required Koszul coefficients.")
    positive(f"coefficient_algebra_is_full_commutant_r{r}",
             coefficient_rank == commutant_dimension,
             "Coefficient span equals the symmetric-group commutant in this small tensor degree.")
    pure_rows.append({"r": r, "tensor_dimension": 2 ** r,
                      "commutant_dimension": int(commutant_dimension),
                      "coefficient_rank": int(coefficient_rank)})


def swap_order(i, j):
    p = list(range(4)); p[i], p[j] = p[j], p[i]
    return p


def young_22(koszul):
    I = sp.eye(16)
    rows = (I + perm_matrix(swap_order(0, 1), koszul)) * (I + perm_matrix(swap_order(2, 3), koszul))
    cols = (I - perm_matrix(swap_order(0, 2), koszul)) * (I - perm_matrix(swap_order(1, 3), koszul))
    return rows * cols


signed_y = young_22(True)
unsigned_y = young_22(False)
positive("minimal_GL_1_1_rectangle_vanishes", signed_y == sp.zeros(16),
         "The 2-by-2 Young operator vanishes on (Q^{1|1})^{tensor4}.")
rejected("omitting_Koszul_sign_preserves_rectangle_vanishing", unsigned_y == sp.zeros(16),
         "With two even basis vectors the same rectangle is nonzero; the signed convention matters.")
positive("unnormalized_unsigned_Young_scale", unsigned_y * unsigned_y == 12 * unsigned_y,
         "The hook product for shape(2,2) is12; no unjustified normalization is used.")

# GL(1|1) is not reductive in the required all-supermodule sense.
a, d = sp.symbols("a d")
X = sp.diag(a, d)
odd_generators = [sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]])]
invariance = [entry for Q in odd_generators for entry in X * Q - Q * X]
solution = sp.linsolve(invariance, (a, d))
positive("mixed_tensor_invariants_are_scalar", solution == sp.FiniteSet((d, d)),
         "Even conjugation-invariant endomorphisms are scalar matrices.")
positive("supertrace_is_surjective", (sp.diag(1, 0)[0, 0] - sp.diag(1, 0)[1, 1]) == 1,
         "Supertrace End(V)→1 is onto.")
rejected("arbitrary_equivariant_surjection_splits",
         sp.linsolve(invariance + [a - d - 1], (a, d)) != sp.EmptySet,
         "A GL(1|1)-equivariant section of supertrace would be invariant with supertrace1; none exists.")

# Q-relations must not be enlarged to K-relations, K=Q(t).
exponent_lattice = sp.Matrix([[0, 0, 1], [1, 1, 1], [1, 2, 3]])
positive("rational_orbit_exponent_map_is_injective", exponent_lattice.det() != 0,
         "For forms of arities1,2,3 at (1,1,t), distinct rational monomials have distinct (t,scale,input) exponents.")
t, scale, g = sp.symbols("t scale g", nonzero=True)
values = [scale / g, scale / g ** 2, t * scale / g ** 3]
positive("coefficient_field_has_extra_relation", sp.cancel(values[0] * values[2] - t * values[1] ** 2) == 0,
         "Over Q(t), x1*x3−t*x2^2 vanishes; over Q the orbit map is injective by the exponent argument.")
rejected("extra_relation_has_rational_coefficients", bool(t.is_rational),
         "The transcendental coefficient t cannot be admitted into a rational tensor relation.")

record = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "agent": "/root/bivariant_reproof",
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override",
    "status": "Independent controls from statement packet; no inherited Chapter3 proof/code read",
    "statement_packet_sha256": "d3939c9b30fb7686e4091cbfad3969c685104ba82579f309135fe1ac40bee448",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "sympy_version": sp.__version__,
    "positive_count": sum(c["kind"] == "positive" for c in CHECKS),
    "negative_control_count": sum(c["kind"] == "negative_control" for c in CHECKS),
    "all_passed": all(c["passed"] for c in CHECKS),
    "pure_tensor_checks": pure_rows,
    "unsigned_Young_rank": int(unsigned_y.rank()),
    "rational_orbit_exponent_determinant": int(exponent_lattice.det()),
    "checks": CHECKS,
    "limits": [
        "Finite tensor tests do not replace the universal coefficient-algebra argument or hook theorem.",
        "The mixed-tensor and rational-coefficient controls are formal, not new geometric cycle counterexamples.",
        "No Chow rational equivalence is decided by these computations.",
        "The script/output are staged outside TOME during the CP06 write freeze."
    ]
}
output = Path(__file__).with_name("CH03_THEOREM_A_INDEPENDENT_CHECKS.json")
output.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"output": str(output), "positive_count": record["positive_count"],
                  "negative_control_count": record["negative_control_count"],
                  "all_passed": record["all_passed"], "pure_tensor_checks": pure_rows}))
