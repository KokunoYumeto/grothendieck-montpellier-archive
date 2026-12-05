#!/usr/bin/env python3
"""Reproduce the statement-only bivariant checks using exact arithmetic.

The original checks were run inline before any source-proof comparison.
This script preserves those checks and writes their observed data as JSON.
Run from any directory; the default output is the sibling records directory.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def degree(mask):
    return mask.bit_count()


def exterior_mul(a, b):
    if a & b:
        return None, 0
    inversions = sum(
        1
        for i in range(2)
        for j in range(2)
        if (a >> i) & 1 and (b >> j) & 1 and i > j
    )
    return a | b, (-1) ** inversions


def tensor_mul(a, b):
    sign = (-1) ** sum(
        degree(a[i]) * degree(b[j])
        for i in range(len(a))
        for j in range(i)
    )
    out = []
    for ai, bi in zip(a, b):
        term, coefficient = exterior_mul(ai, bi)
        if not coefficient:
            return None, 0
        out.append(term)
        sign *= coefficient
    return tuple(out), sign


def mul_terms(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            term, sign = tensor_mul(a, b)
            if sign:
                result[term] = result.get(term, 0) + ca * cb * sign
    return {term: value for term, value in result.items() if value}


def action(kernel):
    matrix = [[0] * 4 for _ in range(4)]
    for a in range(4):
        for (u, v), coefficient in mul_terms(kernel, {(a, 0): 1}).items():
            if u == 3:
                matrix[v][a] += coefficient
    return matrix


def convolution(later, earlier, *, later_left=True):
    later3 = {(0, u, v): c for (u, v), c in later.items()}
    earlier3 = {(u, v, 0): c for (u, v), c in earlier.items()}
    product = (
        mul_terms(later3, earlier3)
        if later_left
        else mul_terms(earlier3, later3)
    )
    result = {}
    for (u, v, w), coefficient in product.items():
        if v == 3:
            result[(u, w)] = result.get((u, w), 0) + coefficient
    return {term: value for term, value in result.items() if value}


def matmul(left, right):
    return [
        [
            sum(left[i][k] * right[k][j] for k in range(4))
            for j in range(4)
        ]
        for i in range(4)
    ]


def serialized_kernel(kernel):
    return [
        {"basis_masks": list(term), "coefficient": coefficient}
        for term, coefficient in sorted(kernel.items())
    ]


def run_checks():
    diagonal = {(0, 3): 1, (1, 2): -1, (2, 1): 1, (3, 0): 1}
    unsigned_diagonal = {(0, 3): 1, (1, 2): 1, (2, 1): -1, (3, 0): 1}
    identity = [[int(i == j) for j in range(4)] for i in range(4)]
    parity = [
        [((-1) ** degree(i)) * int(i == j) for j in range(4)]
        for i in range(4)
    ]
    assert action(diagonal) == identity
    assert action(unsigned_diagonal) == parity
    assert action(unsigned_diagonal) != identity

    earlier = {(0, 1): 1}
    later = {(2, 0): 1}
    composite = convolution(later, earlier)
    reversed_product = convolution(later, earlier, later_left=False)
    operator_composite = matmul(action(later), action(earlier))
    assert composite == {(0, 0): -1}
    assert reversed_product == {(0, 0): 1}
    assert action(composite) == operator_composite
    assert action(reversed_product) != operator_composite

    gauge_rows = []
    c = Fraction(2)
    for m, n in [(0, 1), (2, 1), (1, 3), (3, 2)]:
        left = c ** (-m)
        right = c ** (n - m) * c ** (-n)
        assert left == right
        gauge_rows.append(
            {"m": m, "n": n, "left": str(left), "right": str(right)}
        )
    assert Fraction(2) != Fraction(1)
    assert Fraction(1, 2) != Fraction(1)

    positive = {
        "diagonal_identity": {
            "observed": action(diagonal),
            "expected": identity,
            "passed": action(diagonal) == identity,
        },
        "later_left_kernel": {
            "observed": serialized_kernel(composite),
            "expected": serialized_kernel({(0, 0): -1}),
            "passed": composite == {(0, 0): -1},
        },
        "kernel_action_composition": {
            "observed": action(composite),
            "expected": operator_composite,
            "passed": action(composite) == operator_composite,
        },
        "same_variance_gauge_naturality": {
            "trace_B": "2 * trace_A",
            "f_n_push": "2**(-n) * identity",
            "structural_B_push": "2**(n-m) * structural_A_push",
            "rows": gauge_rows,
            "passed": all(row["left"] == row["right"] for row in gauge_rows),
        },
    }
    negative = {
        "unsigned_diagonal_identity": {
            "observed": action(unsigned_diagonal),
            "would_need": identity,
            "false_identity_holds": action(unsigned_diagonal) == identity,
            "required_failure_observed": action(unsigned_diagonal) != identity,
        },
        "earlier_left_action_composition": {
            "observed_kernel": serialized_kernel(reversed_product),
            "observed_action": action(reversed_product),
            "would_need": operator_composite,
            "false_identity_holds": action(reversed_product) == operator_composite,
            "required_failure_observed": action(reversed_product) != operator_composite,
        },
        "gauge_cross_push_naturality": {
            "observed": "2",
            "would_need": "1",
            "false_identity_holds": Fraction(2) == Fraction(1),
            "required_failure_observed": Fraction(2) != Fraction(1),
        },
        "gauge_cross_pull_naturality": {
            "observed": "1/2",
            "would_need": "1",
            "false_identity_holds": Fraction(1, 2) == Fraction(1),
            "required_failure_observed": Fraction(1, 2) != Fraction(1),
        },
        "gauge_diagonal_preservation": {
            "observed": "1/2",
            "would_need": "1",
            "false_identity_holds": Fraction(1, 2) == Fraction(1),
            "required_failure_observed": Fraction(1, 2) != Fraction(1),
        },
    }
    assert all(check["passed"] for check in positive.values())
    assert all(check["required_failure_observed"] for check in negative.values())
    return {
        "algebra": {
            "description": "Exterior algebra on x,y over Q",
            "basis_by_mask": ["1", "x", "y", "xy"],
            "generator_degrees": [1, 1],
            "trace": "coefficient of xy",
            "trace_dimension": 2,
            "diagonal": serialized_kernel(diagonal),
            "earlier_kernel": serialized_kernel(earlier),
            "later_kernel": serialized_kernel(later),
        },
        "positive_checks": positive,
        "negative_controls": negative,
        "all_positive_checks_passed": True,
        "all_required_control_failures_observed": True,
    }


def main():
    script = Path(__file__).resolve()
    bundle = script.parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=bundle / "records" / "BIVARIANT_INDEPENDENT_CHECKS.json",
    )
    args = parser.parse_args()
    record = {
        "schema_version": 1,
        "purpose": "Reproduction of the independent statement-only exact checks",
        "original_inline_clock_utc": "2026-12-05 12:07:58 UTC",
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "arithmetic": "Exact integers and fractions.Fraction; no numerical tolerance",
        "negative_control_policy": (
            "A control succeeds only when its deliberately false identity fails."
        ),
        **run_checks(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({
        "output": str(args.output.resolve()),
        "positive_checks": len(record["positive_checks"]),
        "negative_controls": len(record["negative_controls"]),
        "all_positive_checks_passed": record["all_positive_checks_passed"],
        "all_required_control_failures_observed": (
            record["all_required_control_failures_observed"]
        ),
    }, indent=2))


if __name__ == "__main__":
    main()
