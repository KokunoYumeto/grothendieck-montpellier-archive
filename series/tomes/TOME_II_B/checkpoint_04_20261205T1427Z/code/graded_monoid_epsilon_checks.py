#!/usr/bin/env python3
"""Tagged homogeneous epsilon-monoid model and exact falsifiable controls.

The model retains only homogeneous multiplication, epsilon action, and
push/pull set maps from exterior-algebra tensor powers. It exposes no
addition operation on model elements. Rational arithmetic computes the model.
"""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path
import hashlib
import json


@dataclass(frozen=True)
class Element:
    arity: int
    degree: int
    terms: dict

    def __post_init__(self):
        clean = {tuple(k): Fraction(v) for k, v in self.terms.items() if v}
        for term in clean:
            assert len(term) == self.arity
            assert sum(mask.bit_count() for mask in term) == self.degree
        object.__setattr__(self, "terms", clean)


def zero(n, q):
    return Element(n, q, {})


def unit(n):
    return Element(n, 0, {(0,) * n: 1})


def scale(c, a):
    return Element(a.arity, a.degree, {k: c * v for k, v in a.terms.items()})


def epsilon_action(a, exponent=1):
    return scale(-1 if exponent % 2 else 1, a)


def epsilon(n):
    return epsilon_action(unit(n))


def sigma(a):
    return epsilon_action(a, a.degree)


def exterior_mul(a, b):
    if a & b:
        return None, 0
    crossings = sum(
        1 for i in range(2) for j in range(2)
        if ((a >> i) & 1) and ((b >> j) & 1) and i > j
    )
    return a | b, (-1 if crossings % 2 else 1)


def multiply(a, b):
    assert a.arity == b.arity
    out = {}
    for left, ca in a.terms.items():
        for right, cb in b.terms.items():
            crossings = sum(
                left[i].bit_count() * right[j].bit_count()
                for i in range(a.arity) for j in range(i)
            )
            sign = -1 if crossings % 2 else 1
            term = []
            for x, y in zip(left, right):
                z, s = exterior_mul(x, y)
                if s == 0:
                    break
                term.append(z)
                sign *= s
            else:
                key = tuple(term)
                out[key] = out.get(key, Fraction(0)) + sign * ca * cb
    return Element(a.arity, a.degree + b.degree, out)


def scalar(c):
    return Element(0, 0, {(): Fraction(c)})


def pull_scalar(a, n):
    assert a.arity == 0
    return Element(n, a.degree, {(0,) * n: v for _, v in a.terms.items()})


def embed(a, positions, total):
    positions = tuple(positions)
    assert len(positions) == a.arity
    assert positions == tuple(sorted(positions))
    out = {}
    for term, c in a.terms.items():
        expanded = [0] * total
        for position, mask in zip(positions, term):
            expanded[position] = mask
        out[tuple(expanded)] = c
    return Element(total, a.degree, out)


def integrate(a, positions, *, absolute_value_fault=False):
    positions = frozenset(positions)
    out = {}
    for term, c in a.terms.items():
        if any(term[i] != 3 for i in positions):
            continue
        retained = tuple(x for i, x in enumerate(term) if i not in positions)
        if absolute_value_fault:
            c = abs(c)
        out[retained] = out.get(retained, Fraction(0)) + c
    return Element(a.arity - len(positions), a.degree - 2 * len(positions), out)


def trace(a, *, bad=False):
    return integrate(a, range(a.arity), absolute_value_fault=bad)


def box(a, b):
    assert a.arity == b.arity == 2
    return multiply(embed(a, (0, 2), 4), embed(b, (1, 3), 4))


def compose(later, earlier, source=1, middle=1, target=1, *, bad=False):
    total = source + middle + target
    product = multiply(
        embed(later, range(source, total), total),
        embed(earlier, range(source + middle), total),
    )
    return integrate(
        product, range(source, source + middle),
        absolute_value_fault=bad,
    )


def transpose(a, source=1, target=1):
    assert a.arity == source + target
    out = {}
    for term, c in a.terms.items():
        left, right = term[:source], term[source:]
        exponent = (
            sum(x.bit_count() for x in left)
            * sum(x.bit_count() for x in right)
        )
        out[right + left] = c * (-1 if exponent % 2 else 1)
    return Element(a.arity, a.degree, out)


def serial(a):
    return {
        "arity": a.arity,
        "degree": a.degree,
        "is_tagged_zero": not a.terms,
        "terms": [
            {"basis_masks": list(k), "coefficient": str(v)}
            for k, v in sorted(a.terms.items())
        ],
    }


def run_checks():
    x = Element(1, 1, {(1,): 1})
    y = Element(1, 1, {(2,): 1})
    xy = Element(1, 2, {(3,): 1})
    samples = [
        unit(1), x, y, xy, scale(-1, x), scale(Fraction(2, 3), y),
        zero(1, -1), zero(1, 2), zero(1, 3),
    ]
    for n in (0, 1, 2):
        assert multiply(epsilon(n), epsilon(n)) == unit(n)
    for a in samples:
        assert sigma(sigma(a)) == a
        if a.degree % 2 == 0:
            assert sigma(a) == a
        assert trace(epsilon_action(a)) == epsilon_action(trace(a))
        assert trace(sigma(a)) == sigma(trace(a))
        for b in samples:
            assert sigma(multiply(a, b)) == multiply(sigma(a), sigma(b))
            assert multiply(a, b) == epsilon_action(
                multiply(b, a), a.degree * b.degree
            )
        for c in (Fraction(-2), Fraction(-1), Fraction(2, 3)):
            b = scalar(c)
            assert trace(multiply(a, pull_scalar(b, 1))) == multiply(trace(a), b)

    assert multiply(x, x) == zero(1, 2)
    assert zero(1, 2) != zero(1, 0)
    assert trace(zero(1, 2)) == zero(0, 0)
    assert trace(zero(1, 3)) == zero(0, 1)
    assert pull_scalar(epsilon(0), 1) == epsilon(1)

    delta = Element(2, 2, {(0, 3): 1, (1, 2): -1, (2, 1): 1, (3, 0): 1})
    f = Element(2, 1, {(0, 1): Fraction(2, 3)})
    g = Element(2, 1, {(2, 0): Fraction(5, 7)})
    interchange_left = compose(box(delta, g), box(f, delta), 2, 2, 2)
    interchange_right = box(compose(delta, f), compose(g, delta))
    assert interchange_left == epsilon_action(interchange_right)
    assert interchange_left != interchange_right
    transpose_left = transpose(compose(g, f))
    transpose_right = compose(transpose(f), transpose(g))
    assert transpose_left == epsilon_action(transpose_right)

    # Every deliberate fault below must produce a nonzero discrepancy.
    assert multiply(x, y) != multiply(y, x)
    incoherent_object_sign = unit(1)
    assert pull_scalar(epsilon(0), 1) != incoherent_object_sign
    bad_equiv_left = trace(epsilon_action(xy), bad=True)
    bad_equiv_right = epsilon_action(trace(xy, bad=True))
    assert bad_equiv_left != bad_equiv_right
    bad_pf_left = trace(multiply(xy, pull_scalar(epsilon(0), 1)), bad=True)
    bad_pf_right = multiply(trace(xy, bad=True), epsilon(0))
    assert bad_pf_left != bad_pf_right
    bad_transpose_left = transpose(compose(g, f, bad=True))
    bad_transpose_right = epsilon_action(
        compose(transpose(f), transpose(g), bad=True)
    )
    assert bad_transpose_left != bad_transpose_right
    assert transpose_right.degree == 0
    assert sigma(transpose_right) == transpose_right
    assert transpose_left != sigma(transpose_right)

    return {
        "model": "Tagged homogeneous multiplicative parts of tensor powers of Exterior_Q(x,y)",
        "epsilon": "-1 in degree zero, pulled from the terminal scalar monoid",
        "sample_elements": len(samples),
        "sample_product_pairs": len(samples) ** 2,
        "positive_checks": {
            "epsilon_square_one_in_arities_0_1_2": True,
            "sigma_involutive_and_even_fixed": True,
            "sigma_multiplicative_on_all_sample_pairs": True,
            "epsilon_commutativity_on_all_sample_pairs": True,
            "even_trace_epsilon_and_sigma_equivariance": True,
            "trace_projection_formula_on_sample_scalars": True,
            "pullback_preserves_global_epsilon": True,
            "tagged_zero_products_and_pushforward_degrees": True,
            "signed_kernel_interchange": {
                "left": serial(interchange_left),
                "epsilon_right": serial(epsilon_action(interchange_right)),
                "passed": True,
            },
            "signed_kernel_transpose": {
                "left": serial(transpose_left),
                "epsilon_right": serial(epsilon_action(transpose_right)),
                "passed": True,
            },
        },
        "negative_controls": {
            "omit_epsilon_commutation": {
                "left": serial(multiply(x, y)),
                "incorrect_right": serial(multiply(y, x)),
                "required_failure_observed": True,
            },
            "choose_incoherent_object_epsilon": {
                "pulled_terminal_epsilon": serial(pull_scalar(epsilon(0), 1)),
                "incorrect_object_epsilon": serial(incoherent_object_sign),
                "required_failure_observed": True,
            },
            "non_equivariant_absolute_value_trace": {
                "equivariance_left": serial(bad_equiv_left),
                "equivariance_right": serial(bad_equiv_right),
                "projection_formula_left": serial(bad_pf_left),
                "projection_formula_right": serial(bad_pf_right),
                "also_violates_full_projection_formula": True,
                "required_failure_observed": True,
            },
            "non_equivariant_push_breaks_signed_transpose": {
                "left": serial(bad_transpose_left),
                "epsilon_right": serial(bad_transpose_right),
                "required_failure_observed": True,
            },
            "mistake_sigma_for_epsilon_on_even_output": {
                "correct_left": serial(transpose_left),
                "incorrect_sigma_right": serial(sigma(transpose_right)),
                "required_failure_observed": True,
            },
        },
        "all_positive_checks_passed": True,
        "all_required_control_failures_observed": True,
        "equivariance_independence_claim": False,
        "control_warning": "Full PF forces epsilon-equivariance; the bad trace is fault injection, not a model of all remaining axioms.",
    }


def main():
    path = Path(__file__).resolve()
    records = path.parent.parent / "records"
    out = records / "GRADED_MONOID_EPSILON_CHECKS.json"
    result = {
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "derivation_sha256": "66f358b6d0be643b421e7e59728641eff580e656986f09fcfe2ab446d6f71009",
        "script_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "arithmetic": "Exact fractions.Fraction; explicit degree tags on zeros",
        "stage": "After derivation saved; before new epsilon source comparison",
        **run_checks(),
    }
    out.write_text(json.dumps(result, indent=2) + "\n")
    summary = json.dumps({
        "output": str(out),
        "positive_checks": len(result["positive_checks"]),
        "negative_controls": len(result["negative_controls"]),
        "all_positive_checks_passed": True,
        "all_required_control_failures_observed": True,
    }, indent=2) + "\n"
    out.with_suffix(".stdout.txt").write_text(summary)
    print(summary, end="")


if __name__ == "__main__":
    main()

