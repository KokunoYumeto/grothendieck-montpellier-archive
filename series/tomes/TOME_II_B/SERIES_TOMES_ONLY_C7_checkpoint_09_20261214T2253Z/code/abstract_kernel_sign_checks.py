#!/usr/bin/env python3
"""Exact kernel-level tests of graded interchange and transpose.

This is a new comparison-stage check. It does not replace or re-run the
earlier statement-only bivariant checks. All coefficients are rational.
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


def exterior_product(left, right):
    if left & right:
        return None, 0
    inversions = sum(
        1 for i in range(2) for j in range(2)
        if (left >> i) & 1 and (right >> j) & 1 and i > j
    )
    return left | right, (-1) ** inversions


def monomial_product(left, right):
    assert len(left) == len(right)
    sign = (-1) ** sum(
        degree(left[i]) * degree(right[j])
        for i in range(len(left)) for j in range(i)
    )
    result = []
    for a, b in zip(left, right):
        term, coefficient = exterior_product(a, b)
        if coefficient == 0:
            return None, 0
        result.append(term)
        sign *= coefficient
    return tuple(result), sign


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            term, sign = monomial_product(a, b)
            if sign:
                result[term] = result.get(term, Fraction(0)) + ca * cb * sign
    return {term: c for term, c in result.items() if c}


def embed(data, positions, total):
    positions = tuple(positions)
    assert positions == tuple(sorted(positions))
    result = {}
    for term, coefficient in data.items():
        assert len(term) == len(positions)
        larger = [0] * total
        for i, mask in zip(positions, term):
            larger[i] = mask
        result[tuple(larger)] = coefficient
    return result


def integrate(data, positions):
    positions = frozenset(positions)
    result = {}
    for term, coefficient in data.items():
        if any(term[i] != 3 for i in positions):
            continue
        retained = tuple(mask for i, mask in enumerate(term) if i not in positions)
        result[retained] = result.get(retained, Fraction(0)) + coefficient
    return {term: c for term, c in result.items() if c}


def compose(later, earlier, source=1, middle=1, target=1):
    total = source + middle + target
    later_lift = embed(later, range(source, total), total)
    earlier_lift = embed(earlier, range(source + middle), total)
    return integrate(
        multiply(later_lift, earlier_lift),
        range(source, source + middle),
    )


def box(first, second, m=1, n=1, p=1, q=1):
    total = m + p + n + q
    first_positions = tuple(range(m)) + tuple(range(m + p, m + p + n))
    second_positions = tuple(range(m, m + p)) + tuple(range(m + p + n, total))
    return multiply(
        embed(first, first_positions, total),
        embed(second, second_positions, total),
    )


def transpose(kernel, source=1, target=1):
    result = {}
    for term, coefficient in kernel.items():
        assert len(term) == source + target
        left, right = term[:source], term[source:]
        sign = (-1) ** (sum(map(degree, left)) * sum(map(degree, right)))
        result[right + left] = coefficient * sign
    return result


def action(kernel, element, source=1, target=1):
    pulled = embed(element, range(source), source + target)
    return integrate(multiply(kernel, pulled), range(source))


def scale(scalar, data):
    return {term: scalar * coefficient for term, coefficient in data.items()}


def homogeneous_degree(data):
    degrees = {sum(map(degree, term)) for term in data}
    assert len(degrees) == 1
    return degrees.pop()


def serial(data):
    names = ("1", "x", "y", "xy")
    return [
        {
            "basis_masks": list(term),
            "basis_labels": [names[i] for i in term],
            "coefficient": str(coefficient),
        }
        for term, coefficient in sorted(data.items())
    ]


def run_checks():
    one = Fraction(1)
    diagonal = {(0, 3): one, (1, 2): -one, (2, 1): one, (3, 0): one}
    first_odd = {(0, 1): Fraction(2, 3)}
    second_odd = {(2, 0): Fraction(5, 7)}
    for basis_mask in range(4):
        element = {(basis_mask,): one}
        assert action(diagonal, element) == element

    interchange_left = compose(
        box(diagonal, second_odd),
        box(first_odd, diagonal),
        source=2, middle=2, target=2,
    )
    interchange_unsigned = box(
        compose(diagonal, first_odd),
        compose(second_odd, diagonal),
    )
    interchange_sign = (-1) ** (
        homogeneous_degree(second_odd) * homogeneous_degree(first_odd)
    )
    assert interchange_sign == -1
    assert interchange_left == scale(interchange_sign, interchange_unsigned)
    assert interchange_left != interchange_unsigned

    transpose_left = transpose(compose(second_odd, first_odd))
    transpose_unsigned = compose(transpose(first_odd), transpose(second_odd))
    transpose_sign = (-1) ** (
        homogeneous_degree(first_odd) * homogeneous_degree(second_odd)
    )
    assert transpose_sign == -1
    assert transpose_left == scale(transpose_sign, transpose_unsigned)
    assert transpose_left != transpose_unsigned

    even_interchange_left = compose(
        box(first_odd, second_odd),
        box(diagonal, diagonal),
        source=2, middle=2, target=2,
    )
    even_interchange_right = box(
        compose(first_odd, diagonal),
        compose(second_odd, diagonal),
    )
    assert even_interchange_left == even_interchange_right
    even_transpose_left = transpose(compose(first_odd, diagonal))
    even_transpose_right = compose(transpose(diagonal), transpose(first_odd))
    assert even_transpose_left == even_transpose_right

    witness_input = {(3, 1): one}
    witness_output = {(1, 0): Fraction(10, 21)}
    assert action(interchange_left, witness_input, source=2, target=2) == witness_output
    assert action(interchange_unsigned, witness_input, source=2, target=2) == scale(
        -1, witness_output
    )
    return {
        "algebra": "H = Exterior_Q(x,y), |x|=|y|=1; trace(xy)=1",
        "trace_dimension": 2,
        "kernel_convention": "Kernel left in action; later kernel left in convolution",
        "external_kernel_convention": "First kernel factor is multiplied before second",
        "basis_by_mask": ["1", "x", "y", "xy"],
        "kernels": {
            "diagonal": serial(diagonal),
            "first_odd": serial(first_odd),
            "second_odd": serial(second_odd),
        },
        "positive_checks": {
            "diagonal_identity_on_four_basis_vectors": True,
            "signed_odd_interchange": {
                "sign": interchange_sign,
                "left": serial(interchange_left),
                "signed_right": serial(scale(interchange_sign, interchange_unsigned)),
                "passed": True,
            },
            "even_interchange_without_minus": {
                "left": serial(even_interchange_left),
                "right": serial(even_interchange_right),
                "passed": True,
            },
            "signed_odd_transpose": {
                "sign": transpose_sign,
                "left": serial(transpose_left),
                "signed_right": serial(scale(transpose_sign, transpose_unsigned)),
                "passed": True,
            },
            "even_transpose_without_minus": {
                "left": serial(even_transpose_left),
                "right": serial(even_transpose_right),
                "passed": True,
            },
            "nonzero_interchange_action_witness": {
                "input": serial(witness_input),
                "correct_output": serial(witness_output),
                "unsigned_control_output": serial(scale(-1, witness_output)),
                "passed": True,
            },
        },
        "omitted_sign_negative_controls": {
            "unsigned_odd_interchange": {
                "correct_left": serial(interchange_left),
                "incorrect_right": serial(interchange_unsigned),
                "false_equality_holds": False,
                "required_failure_observed": True,
            },
            "unsigned_odd_transpose": {
                "correct_left": serial(transpose_left),
                "incorrect_right": serial(transpose_unsigned),
                "false_equality_holds": False,
                "required_failure_observed": True,
            },
        },
        "all_positive_checks_passed": True,
        "all_omitted_sign_controls_failed_as_required": True,
    }


def main():
    script = Path(__file__).resolve()
    bundle = script.parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=bundle / "records" / "ABSTRACT_KERNEL_SIGN_CHECKS.json",
    )
    args = parser.parse_args()
    record = {
        "schema_version": 1,
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "stage": "After abstract derivation was saved; source-comparison stage",
        "independent_derivation_sha256": (
            "1683a757362c4f107f4d346ced6d149f8fd81a9fcc3980807b689755063c2b47"
        ),
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "arithmetic": "Exact fractions.Fraction; no numerical tolerance",
        "prior_bivariant_checks_reexecuted": False,
        "proves_general_theorem": False,
        **run_checks(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    summary = json.dumps({
        "output": str(args.output.resolve()),
        "positive_checks": len(record["positive_checks"]),
        "omitted_sign_negative_controls": len(record["omitted_sign_negative_controls"]),
        "all_positive_checks_passed": True,
        "all_omitted_sign_controls_failed_as_required": True,
    }, indent=2) + "\n"
    stdout_path = args.output.with_suffix(".stdout.txt")
    stdout_path.write_text(summary)
    print(summary, end="")


if __name__ == "__main__":
    main()
