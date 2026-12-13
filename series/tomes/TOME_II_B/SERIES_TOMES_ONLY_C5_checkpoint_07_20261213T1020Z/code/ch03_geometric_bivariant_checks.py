#!/usr/bin/env python3
"""Finite controls written after the geometric first-save, before source comparison.

These are rational algebra/parity controls, not decisions of rational equivalence.
"""
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import hashlib
import json
import math
import sympy as sp

checks = []


def check(name, passed, kind="positive", explanation=""):
    checks.append({"name": name, "kind": kind, "passed": bool(passed), "explanation": explanation})
    assert passed, name


def add(*terms):
    out = defaultdict(Fraction)
    for a in terms:
        for mask, coeff in a.items():
            out[mask] += coeff
    return {m: c for m, c in out.items() if c}


def scale(a, coeff):
    return {m: c * coeff for m, c in a.items() if c * coeff}


def mul(a, b, koszul=True):
    out = defaultdict(Fraction)
    for ma, ca in a.items():
        for mb, cb in b.items():
            if ma & mb:
                continue
            crossings = sum((mb & ((1 << i) - 1)).bit_count() for i in range(8) if ma & (1 << i))
            out[ma | mb] += ca * cb * (-1 if koszul and crossings % 2 else 1)
    return {m: c for m, c in out.items() if c}


def generator(i):
    return {1 << i: Fraction(1)}


def point(i):
    return mul(generator(2 * i), generator(2 * i + 1))


def q(i, j):
    return add(scale(mul(generator(2 * i), generator(2 * j + 1)), -1),
               mul(generator(2 * i + 1), generator(2 * j)))


def matchings(slots):
    if not slots:
        yield ()
        return
    first = slots[0]
    for j in slots[1:]:
        rest = tuple(i for i in slots[1:] if i != j)
        for tail in matchings(rest):
            yield ((first, j),) + tail


def parity(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1


x = sp.Symbol("x")
trunc = lambda f: sp.series(f, x, 0, 3).removeO().expand()
average = 1 + x / 2 + x**2 / 4
log_average = trunc(sp.log(average))
check("formal_logarithm", log_average == x / 2 + x**2 / 8)
difference = trunc(average.subs(x, 2 * x) - average**2)
check("doubling_rejects_nonprimitive_log", difference == x**2 / 4)
check("discarding_higher_log_terms_must_fail", difference != 0, "negative",
      "Formal Q[x]/(x^3) control only; no named abelian variety is asserted to realize x^2 nontrivially.")
point_exponential = 1 + x / 2 + x**2 / 8
check("point_exponential_doubling", trunc(point_exponential.subs(x, 2 * x) - point_exponential**2) == 0)
check("characteristic_independent_integer_factor", all(2**r - 2 != 0 for r in range(2, 20)),
      explanation="The scalar lies in rational cycle coefficients, regardless of the geometric characteristic.")

check("curve_square_sign", mul(q(0, 1), q(0, 1)) == scale(mul(point(0), point(1)), -2))
check("curve_shared_vertex_relation", mul(q(0, 1), q(0, 2)) == mul(point(0), q(1, 2)))
check("curve_mark_pair_annihilation", not mul(point(0), q(0, 1)))
matching_terms = [mul(q(0, 1), q(2, 3)), mul(q(0, 2), q(1, 3)), mul(q(0, 3), q(1, 2))]
check("unsigned_curve_matching_sum", not add(*matching_terms))
check("extra_pfaffian_sign_must_fail", bool(add(matching_terms[0], scale(matching_terms[1], -1), matching_terms[2])),
      "negative", "The ordinary Pfaffian sign must not be added a second time to the Koszul cycle convention.")
commuting_sum = add(mul(q(0, 1), q(2, 3), False), mul(q(0, 2), q(1, 3), False), mul(q(0, 3), q(1, 2), False))
check("omitted_koszul_sign_must_fail", bool(commuting_sum), "negative")

gram_records = []
for m in range(1, 4):
    match_list = list(matchings(tuple(range(2 * m))))
    rows = []
    for chosen in match_list:
        labels = [None] * (2 * m)
        for label, (i, j) in enumerate(chosen):
            labels[i] = labels[j] = label
        rows.append([int(all(labels[i] == labels[j] for i, j in other)) for other in match_list])
    check(f"stable_pairing_separating_matrix_m{m}", sp.Matrix(rows) == sp.eye(len(match_list)))
    gram_records.append({"middle_dimension": m, "pairs": m, "matching_count": len(match_list), "separating_matrix_rank": len(match_list)})

for b in [1, 2]:
    m = b + 1
    match_list = list(matchings(tuple(range(2 * m))))
    rows = [[int(all(labels[i] == labels[j] for i, j in matching)) for matching in match_list]
            for labels in product(range(b), repeat=2 * m)]
    evaluation = sp.Matrix(rows)
    rank = evaluation.rank()
    coeff = [0] * len(match_list)
    for sigma in permutations(range(m)):
        matching = tuple((i, m + sigma[i]) for i in range(m))
        coeff[match_list.index(matching)] += parity(sigma)
    v = sp.Matrix(coeff)
    check(f"orthogonal_determinant_b{b}", v != sp.zeros(len(coeff), 1) and evaluation * v == sp.zeros(len(rows), 1))
    check(f"independence_beyond_stable_rank_b{b}_must_fail", rank < len(match_list), "negative",
          "This is a formal pairing-space control, not a geometric counterexample to K3 finite-dimensionality.")
    gram_records.append({"middle_dimension": b, "pairs": m, "matching_count": len(match_list), "rank": rank,
                         "determinant_nonzero_formally": True, "determinant_zero_after_evaluation": True})

for k in range(51):
    for d in range(k + 1):
        allowed = [m for m in range(d + 1) if d - m + 2 * m <= k]
        assert max(allowed) == min(d, k - d)
check("stable_slot_inequality_exhaustion", True,
      explanation="Every 0<=d<=k<=50; a=d-m and occupied slots a+2m.")
check("k3_45_46_boundary", max(min(d, 45 - d) for d in range(46)) == 22 and min(23, 46 - 23) == 23)
check("k3_transcendental_factor_counts", 2 * (23 - 1) == 44 and 2 * 23 == 46)
check("exterior_threshold_dimension", all(math.comb(22 - rho, 22 - rho) == 1 and math.comb(22 - rho, 23 - rho) == 0
                                         for rho in range(1, 21)))

record = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "agent": "/root/bivariant_reproof",
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override",
    "status": "Independent finite controls after own geometric first-save and before inherited geometric proof comparison",
    "first_save_derivation_sha256": "a5da961a3897504df1d1895e768760b40f618a264949a6a2a742e6c9e86f6e5f",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "sympy_version": sp.__version__,
    "positive_count": sum(c["kind"] == "positive" for c in checks),
    "negative_control_count": sum(c["kind"] == "negative" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "formal_logarithm": str(log_average),
    "formal_doubling_difference": str(difference),
    "gram_controls": gram_records,
    "checks": checks,
    "limits": [
        "No test decides Chow rational equivalence or universal K3 finite-dimensionality.",
        "The Fourier counter-control is formal; no actual nonzero geometric x^2 is asserted.",
        "Small pairing ranks check parity and thresholds, not the entire classical invariant-theory theorem.",
        "All originals remain outside the deliverable; this code reads no inherited source or proof."
    ],
}
out = Path(__file__).resolve().parents[1] / "records" / "CH03_GEOMETRIC_BIVARIANT_CHECKS.json"
out.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"output": str(out), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
                  "positive": record["positive_count"], "negative": record["negative_control_count"],
                  "all_passed": record["all_passed"]}, indent=2))
