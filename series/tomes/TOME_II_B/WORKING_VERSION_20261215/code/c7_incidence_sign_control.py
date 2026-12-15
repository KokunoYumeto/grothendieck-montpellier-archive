#!/usr/bin/env python3
"""Exact integral cohomology control, not a proof of rational equivalence.

The geometric proof in the reader establishes the Chow identity. This
independently checks its graded sign in the exterior algebra H*(E^3,Z),
with ordered generators a,b,x,y,c,d and fiber orientation x wedge y.
"""
import json
from fractions import Fraction


def wedge(left, right):
    out = {}
    for u, cu in left.items():
        for v, cv in right.items():
            if set(u) & set(v):
                continue
            sign = (-1) ** sum(i > j for i in u for j in v)
            w = tuple(sorted(u + v))
            out[w] = out.get(w, 0) + sign * cu * cv
    return {u: c for u, c in out.items() if c}


def integrate_middle(poly):
    out = {}
    for u, c in poly.items():
        if 2 not in u or 3 not in u:
            continue
        # Move the oriented middle pair to the right, with Koszul sign.
        rest = tuple(i for i in u if i not in (2, 3))
        ordered = rest + (2, 3)
        sign = (-1) ** sum(ordered[i] > ordered[j]
                           for i in range(len(ordered))
                           for j in range(i + 1, len(ordered)))
        out[rest] = out.get(rest, 0) + sign * c
    return {u: c for u, c in out.items() if c}


def encode(poly):
    return {"".join("abxycd"[i] for i in u): c
            for u, c in sorted(poly.items())}


theta_ax = {(1, 2): 1, (0, 3): -1}
theta_xb = {(3, 4): 1, (2, 5): -1}
theta_ab = {(1, 4): 1, (0, 5): -1}
product = wedge(theta_ax, theta_xb)
push = integrate_middle(product)
assert push == theta_ab

# Independent nine-term Chow bookkeeping: labels are geometric
# intersections checked in the reader, coefficients are integral.
terms = [
    ("D_ax D_xb", 1, "diagonal"),
    ("D_ax W", -1, "horizontal_axis"),
    ("D_ax U", -1, "vertical_axis"),
    ("U D_xb", -1, "horizontal_axis"),
    ("U W", 1, "horizontal_axis"),
    ("U U", 1, "zero_self_intersection"),
    ("V D_xb", -1, "vertical_axis"),
    ("V W", 1, "zero_dimension_drop"),
    ("V U", 1, "vertical_axis"),
]
chow_coefficients = {k: sum(c for _, c, image in terms if image == k)
                     for k in ("diagonal", "horizontal_axis", "vertical_axis")}
assert chow_coefficients == {
    "diagonal": 1, "horizontal_axis": -1, "vertical_axis": -1}

# Deliberate adverse controls, not hypotheses of the theorem.
negative_normal = integrate_middle({u: -c for u, c in product.items()})
assert negative_normal != theta_ab
assert negative_normal == {u: -c for u, c in theta_ab.items()}
raw_diagonal = {"diagonal": 1, "horizontal_axis": 0, "vertical_axis": 0}
assert raw_diagonal != chow_coefficients
descended_scalar = Fraction(2, 4)
assert descended_scalar == Fraction(1, 2) and descended_scalar.denominator != 1

result = {
    "scope": "exact integer exterior-algebra sign and nine-term bookkeeping; no proof of Chow rational equivalence or characteristic-specific point-count evidence",
    "theta_product": encode(product),
    "pushforward": encode(push),
    "expected": encode(theta_ab),
    "chow_terms": terms,
    "chow_coefficients": chow_coefficients,
    "normal_degree_minus_one_reverses_sign": True,
    "omitting_axis_normalizations_detected": True,
    "full_kernel_two_factor_descent_scalar": str(descended_scalar),
    "result": "PASS",
}
print(json.dumps(result, indent=2))
