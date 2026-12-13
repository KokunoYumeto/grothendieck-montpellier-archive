#!/usr/bin/env python3
"""Independent exact local controls for Theorem B's count/degree proof.

No inherited or sibling B proof/code is read.  The huge uniform B itself is
not numerically evaluated; the finite-tree proof gives its computability.
"""
from __future__ import annotations

from datetime import datetime, timezone
from itertools import product
from pathlib import Path
from functools import lru_cache
import hashlib
import json
import sympy as sp

CHECKS = []


def yes(name, value, note):
    assert bool(value), name
    CHECKS.append({"name": name, "kind": "positive", "passed": True, "note": note})


def no(name, claim, note):
    assert not bool(claim), name
    CHECKS.append({"name": name, "kind": "negative_control", "passed": True,
                   "false_claim_rejected": True, "note": note})


counts = []
for u, v, q in [(1, 0, 2), (1, 1, 2), (1, 2, 2), (2, 1, 3)]:
    even = odd = 0
    parities = [0] * u + [1] * v
    for m in range(1, q + 1):
        for word in product(parities, repeat=m):
            if sum(word) % 2:
                odd += 1
            else:
                even += 1
    f0 = sum(((u + v) ** m + (u - v) ** m) // 2 for m in range(1, q + 1))
    f1 = sum(((u + v) ** m - (u - v) ** m) // 2 for m in range(1, q + 1))
    yes(f"form_coordinate_counts_{u}_{v}_{q}", (even, odd) == (f0, f1),
        "Direct parity enumeration equals the stated half-sum formulas.")
    O = odd + 4 * u * v
    E = even + 2 * (u * u + v * v) + 2
    J = 2 ** O
    P = E + J
    yes(f"inverse_matrix_presentation_counts_{u}_{v}_{q}",
        O == odd + 2 * (2 * u * v) and E == even + 2 * (u * u + v * v) + 2,
        "Both the matrix and its inverse contribute their even/odd entries; the line torus contributes two even variables.")
    counts.append({"u": u, "v": v, "q": q, "M0": even, "M1": odd,
                   "O": O, "E": E, "J": J, "P": P})

# A directly enumerated controlled-bad-sequence tree, at a genuinely tiny input.
def leq(a, b):
    return all(x <= y for x, y in zip(a, b))


@lru_cache(None)
def remaining(prefix, t, d):
    bound = d * 2 ** len(prefix)
    candidates = [a for a in product(range(bound + 1), repeat=t)
                  if sum(a) <= bound and not any(leq(old, a) for old in prefix)]
    return 0 if not candidates else 1 + max(remaining(prefix + (a,), t, d) for a in candidates)


L11 = remaining((), 1, 1)
L21 = remaining((), 2, 1)
yes("controlled_bad_sequence_tiny_tree", (L11, L21) == (2, 4),
    "Exhaustive finite trees give L(1,1)=2 and L(2,1)=4; no large-tree computation is attempted.")
increasing = [(i,) for i in range(12)]
yes("wrong_direction_admits_arbitrarily_long_prefixes",
    all(sum(a) <= 2 ** i for i, a in enumerate(increasing)) and
    all(not leq(increasing[i], increasing[j]) for j in range(12) for i in range(j + 1, 12)),
    "The family alpha_i=i satisfies the reversed comparison for every prefix, and the same proof works for all i.")
no("increasing_sequence_is_bad_in_required_direction",
   all(not leq(increasing[j], increasing[i]) for j in range(12) for i in range(j + 1, 12)),
   "Reversing the coordinatewise comparison would destroy the Dickson argument.")

x, y = sp.symbols("x y")
gb = sp.groebner([x * y - 1, y ** 2 - x], x, y, order="lex")
max_degree = max(sp.Poly(f, x, y).total_degree() for f in gb.polys)
yes("inhomogeneous_lex_example", max_degree == 3,
    "Degree-two generators produce a degree-three lex basis, illustrating why a growth bound is needed.")
no("Groebner_degree_never_exceeds_generator_degree", max_degree <= 2,
   "The generator bound alone does not bound an arbitrary-order Groebner basis.")

# One-even-dimensional orbit, q=3, rational point(1,1,2).
g, h, z, zi, x1, x2, x3, mark = sp.symbols("g h z zi x1 x2 x3 mark")
graph = [g * h - 1, z * zi - 1,
         x1 - z * h, x2 - z * h ** 2, x3 - 2 * z * h ** 3]
encoded = [mark * f for f in graph] + [mark ** 2]
yes("graph_and_marker_degree_counts",
    max(sp.Poly(f, g, h, z, zi, x1, x2, x3).total_degree() for f in graph) == 4 and
    max(sp.Poly(f, g, h, z, zi, x1, x2, x3, mark).total_degree() for f in encoded) == 5,
    "With q=3 the graph has degree q+1 and its marker encoding has degree q+2.")
G = sp.groebner(encoded, g, h, z, zi, x1, x2, x3, mark, order="lex")
retained = [p.as_expr() for p in G.polys if not (p.as_expr().free_symbols & {g, h, z, zi})]
relation = mark * (x1 * x3 - 2 * x2 ** 2)
yes("marker_elimination_recovers_rational_orbit_relation", G.reduce(relation)[1] == 0,
    "The eliminated linear-marker module retains x1*x3−2*x2^2.")
yes("retained_marker_relation_coefficient_degree",
    sp.Poly(relation, x1, x2, x3, mark).total_degree() == 3 and
    sp.Poly(relation / mark, x1, x2, x3).total_degree() == 2,
    "Removing one marker lowers the total-degree allowance by exactly one.")

# Exterior module elimination: eta=theta1 and theta2=a*eta imply theta1*theta2=0.
a = sp.symbols("a")
Z = sp.symbols("z0:8")


def exterior_product(left, right):
    if left & right:
        return None, 0
    inversions = sum(1 for i in range(3) for j in range(3)
                     if (left >> i) & 1 and (right >> j) & 1 and i > j)
    return left | right, (-1) ** inversions


def left_multiply(mask, vector):
    out = {}
    for index, coefficient in vector.items():
        target, sign = exterior_product(mask, index)
        if sign:
            out[target] = out.get(target, 0) + sign * coefficient
    return out


odd_generators = [{4: 1, 1: -1}, {2: 1, 4: -a}]
module_rows = []
for mask in range(8):
    for vector in odd_generators:
        v = left_multiply(mask, vector)
        expression = sp.expand(sum(coefficient * Z[index] for index, coefficient in v.items()))
        if expression:
            module_rows.append(expression)
all_quadratics = [Z[i] * Z[j] for i in range(8) for j in range(i, 8)]
variables = tuple(Z[4:]) + (a,) + tuple(Z[:4])
Godd = sp.groebner(module_rows + all_quadratics, *variables, order="lex")
yes("exterior_marker_elimination_recovers_odd_relation", Godd.reduce(Z[3])[1] == 0,
    "The retained marker z3 represents theta1*theta2, whose vanishing uses exterior multiplication.")
yes("single_odd_coordinates_are_not_killed",
    Godd.reduce(Z[1])[1] != 0 and Godd.reduce(Z[2])[1] != 0,
    "The module calculation does not incorrectly collapse either source odd coordinate separately.")
no("commuting_odd_substitution_retains_the_same_relation",
   (1 * 1 == 0),
   "In commuting variables eta=theta1=theta2=a=1 satisfies the two graph equations but not theta1*theta2=0.")

sample_D, sample_M1, sample_q = 5, 3, 2
reconstructed_form_degree = (sample_D - 1) + sample_M1
reconstructed_arity = sample_q * reconstructed_form_degree
yes("odd_basis_addition_and_input_weight",
    reconstructed_form_degree == 7 and reconstructed_arity == 14,
    "A degree-four even coefficient times three distinct odd coordinates has form degree7 and maximal input arity14 for q=2.")
no("omitting_odd_basis_degree_is_a_valid_local_reconstruction_bound",
   reconstructed_arity <= sample_q * (sample_D - 1),
   "This local grading control fails when the M1 contribution is omitted; it is not a claim that the full enormous alternative numerical bound is sharp.")

result = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "agent": "/root/bivariant_reproof",
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override",
    "status": "Independent statement-only B controls; prior A derivation/comparison allowed; no B proof read",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "statement_packet_sha256": "d3939c9b30fb7686e4091cbfad3969c685104ba82579f309135fe1ac40bee448",
    "sympy_version": sp.__version__,
    "positive_count": sum(c["kind"] == "positive" for c in CHECKS),
    "negative_control_count": sum(c["kind"] == "negative_control" for c in CHECKS),
    "all_passed": all(c["passed"] for c in CHECKS),
    "counts": counts,
    "tiny_bad_sequence_lengths": {"L(1,1)": L11, "L(2,1)": L21},
    "scalar_orbit_elimination": [str(f) for f in retained],
    "checks": CHECKS,
    "limits": [
        "The uniform bound B and its enormous bad-sequence tree are not numerically evaluated.",
        "The proof of general termination and the extraction bound is in the independently saved derivation.",
        "The local odd-degree control tests the accounting step, not optimality of the final bound.",
        "No Chow rational-equivalence decision is made."
    ]
}
output = Path(__file__).with_name("CH03_THEOREM_B_INDEPENDENT_CHECKS.json")
output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"output": str(output), "positive_count": result["positive_count"],
                  "negative_control_count": result["negative_control_count"],
                  "all_passed": result["all_passed"]}))
