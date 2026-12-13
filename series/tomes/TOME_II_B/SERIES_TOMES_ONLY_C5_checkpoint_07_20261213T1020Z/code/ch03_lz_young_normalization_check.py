#!/usr/bin/env python3
"""Exact S4 group-algebra control of the Young normalization on LZ p58.

No symbolic algebra dependency, no input source extraction. The output is a
finite source-correction control, not a proof of the general hook theorem.
"""
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import hashlib
import json


def compose(p, q):
    return tuple(p[q[i]] for i in range(4))


def sign(p):
    return -1 if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 else 1


def multiply(a, b):
    out = defaultdict(Fraction)
    for p, x in a.items():
        for q, y in b.items():
            out[compose(p, q)] += x * y
    return {p: x for p, x in out.items() if x}


def scale(a, c):
    return {p: x * c for p, x in a.items() if x * c}


perms = list(permutations(range(4)))
rows = [{0, 1}, {2, 3}]
cols = [{0, 2}, {1, 3}]
R = [p for p in perms if all({p[i] for i in b} == b for b in rows)]
C = [p for p in perms if all({p[i] for i in b} == b for b in cols)]
Y = multiply({p: Fraction(1) for p in R}, {p: Fraction(sign(p)) for p in C})
Y2 = multiply(Y, Y)
hook_product = 3 * 2 * 2 * 1
printed_denominator = 24 * 24  # |R|! |C|!, since |R|=|C|=4.
corrected = scale(Y, Fraction(1, hook_product))
printed = scale(Y, Fraction(1, printed_denominator))
possible_misreading = scale(Y, Fraction(1, len(R) * len(C)))
checks = [
    {"name": "row_column_orders", "kind": "positive", "passed": len(R) == len(C) == 4},
    {"name": "nonzero_Young_element", "kind": "positive", "passed": bool(Y) and len(Y) == 16},
    {"name": "hook_scalar", "kind": "positive", "passed": Y2 == scale(Y, Fraction(hook_product))},
    {"name": "corrected_idempotent", "kind": "positive", "passed": multiply(corrected, corrected) == corrected},
    {"name": "printed_factorial_normalization_must_fail", "kind": "negative", "passed": multiply(printed, printed) != printed},
    {"name": "row_column_order_product_must_fail", "kind": "negative", "passed": multiply(possible_misreading, possible_misreading) != possible_misreading},
]
assert all(c["passed"] for c in checks)
record = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "agent": "/root/bivariant_reproof",
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override",
    "status": "Post-comparison primary-source normalization control; no new priority claim",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "primary": {
        "authors": "G. I. Lehrer and R. B. Zhang",
        "year": 2021,
        "printed_locator": "p58, equation(2.7) and the next paragraph before Corollary2.4",
        "pdf_sha256": "ba2a8ff09c90a0a797b96517f0dd8e17d6035d5951f313d5f92193d7d054c861",
        "printed_denominator": "|R|! |C|!",
    },
    "shape": [2, 2],
    "row_group_order": len(R),
    "column_group_order": len(C),
    "hook_product": hook_product,
    "printed_denominator_value": printed_denominator,
    "quasi_idempotence": "Y^2=12Y",
    "nonzero_coefficients": [{"permutation_one_based": [i + 1 for i in p], "coefficient": int(x)} for p, x in sorted(Y.items())],
    "positive_count": sum(c["kind"] == "positive" for c in checks),
    "negative_control_count": sum(c["kind"] == "negative" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "checks": checks,
    "limits": [
        "The exact calculation is in Q[S4], not merely in a possibly nonfaithful tensor representation.",
        "This checks the 2-by-2 instance; the general corrected scalar is the classical hook product.",
        "A uses the unnormalized Young vanishing and is unchanged by the corrected scalar.",
    ],
}
out = Path(__file__).resolve().parents[1] / "records" / "CH03_LZ_YOUNG_NORMALIZATION_CHECK.json"
out.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"output": str(out), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(), "positive": record["positive_count"], "negative": record["negative_control_count"], "all_passed": record["all_passed"]}, indent=2))
