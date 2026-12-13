#!/usr/bin/env python3
"""Exact manipulation checks; not a computation of geometric Chow groups."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import argparse


def add(a, b, moduli):
    return tuple((x + y) % n for x, y, n in zip(a, b, moduli))


def neg(a, moduli):
    return tuple(-x % n for x, n in zip(a, moduli))


def check_group(moduli):
    zero = tuple(0 for _ in moduli)
    elements = list(product(*(range(n) for n in moduli)))
    basis = [g for g in elements if g != zero]
    index = {g: j for j, g in enumerate(basis)}

    def delta(g):
        v = [0] * len(basis)
        if g != zero:
            v[index[g]] = 1
        return v

    def relation(a, b):
        va, vb, vc = delta(a), delta(b), delta(add(a, b, moduli))
        return [x + y - z for x, y, z in zip(va, vb, vc)]

    tested = zero_sum = negative_controls = 0
    for coefficients in product((-1, 0, 1), repeat=len(basis)):
        accumulator = zero
        certificate = [0] * len(basis)
        for g, n in zip(basis, coefficients):
            for _ in range(abs(n)):
                term = g if n > 0 else neg(g, moduli)
                r = relation(accumulator, term)
                certificate = [x + y for x, y in zip(certificate, r)]
                accumulator = add(accumulator, term, moduli)
                if n < 0:
                    correction = relation(g, neg(g, moduli))
                    certificate = [x - y for x, y in zip(certificate, correction)]
        expected = [n - d for n, d in zip(coefficients, delta(accumulator))]
        assert certificate == expected
        tested += 1
        if accumulator == zero:
            assert certificate == list(coefficients)
            zero_sum += 1
        elif sum(abs(n) for n in coefficients) == 1:
            # A nonzero Albanese sum cannot be certified as a relation.
            assert certificate != list(coefficients)
            negative_controls += 1
    return {"group": list(moduli), "order": len(elements),
            "relation_certificates_checked": tested,
            "zero_sum_certificates": zero_sum,
            "nonzero_sum_negative_controls": negative_controls}


def ring_mul(a, b):
    # Basis 1,x,y,xy of Q[x,y]/(x^2,y^2).
    return (a[0]*b[0],
            a[0]*b[1]+a[1]*b[0],
            a[0]*b[2]+a[2]*b[0],
            a[0]*b[3]+a[1]*b[2]+a[2]*b[1]+a[3]*b[0])


def ring_negative_control():
    one, x, y, xy = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    zero = (0, 0, 0, 0)
    A = (x, xy)
    H = (x, y, xy)
    for a in A:
        for b in A:
            assert ring_mul(a, b) == zero
    assert ring_mul(x, y) == xy != zero
    h_products = {ring_mul(a, b) for a in H for b in H}
    ah_products = {ring_mul(a, b) for a in A for b in H}
    assert h_products == ah_products == {zero, xy}
    return {"ring": "Q[x,y]/(x^2,y^2)", "A_squared_zero": True,
            "A_times_H_equals_H_squared_nonzero": True,
            "nonzero_witness": "x*y=xy"}


def torsion_negative_control():
    def projection(pair):
        return pair[1]
    tested = 0
    for denominator in range(1, 25):
        for numerator in range(denominator):
            torsion = (Fraction(numerator, denominator), Fraction(0))
            assert projection(torsion) == 0
            tested += 1
    assert projection((Fraction(0), Fraction(1))) == 1
    return {"group": "(Q/Z) directsum Q", "map": "projection to Q",
            "torsion_inputs_checked": tested, "nonzero_image": "1"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('CH02_RECTANGLE_EXACT_CHECKS.json'))
    args = parser.parse_args()
    result = {
        "scope": "Exact algebraic controls; no geometric converse certification",
        "augmentation": [check_group(m) for m in ((2,), (3,), (2, 2), (2, 3), (2, 2, 2))],
        "mixed_product_negative_control": ring_negative_control(),
        "torsion_negative_control": torsion_negative_control(),
        "all_checks_passed": True,
    }
    target = args.output
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
