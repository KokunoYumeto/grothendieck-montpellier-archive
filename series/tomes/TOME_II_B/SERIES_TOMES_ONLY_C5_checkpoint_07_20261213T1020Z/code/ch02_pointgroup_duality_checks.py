#!/usr/bin/env python3
"""Exact finite controls for the Chapter 2 point-group duality discussion.

Point counts and Hasse coefficients are computed directly over F_5.
The conclusion about geometric p-rank uses the stated standard Hasse
criterion; geometric p-torsion points are not claimed to be enumerated.
"""
from pathlib import Path
import hashlib
import json


def polynomial_multiply(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def curve(a, b, p=5):
    discriminant = (-16 * (4 * a**3 + 27 * b**2)) % p
    assert discriminant != 0
    points = [(x, y) for x in range(p) for y in range(p)
              if (y*y - x*x*x - a*x - b) % p == 0]
    count = len(points) + 1
    trace = p + 1 - count
    f = [b % p, a % p, 0, 1]
    h = [1]
    for _ in range((p - 1) // 2):
        h = polynomial_multiply(h, f, p)
    hasse = h[p - 1] if len(h) > p - 1 else 0
    return {"a": a, "b": b, "p": p, "discriminant_mod_p": discriminant,
            "affine_points": points, "point_count_with_infinity": count,
            "frobenius_trace": trace, "hasse_coefficient": hasse}


ordinary = curve(-1, 0)
supersingular = curve(0, 1)
assert ordinary["point_count_with_infinity"] == 8
assert ordinary["frobenius_trace"] == -2
assert ordinary["hasse_coefficient"] == 3
assert supersingular["point_count_with_infinity"] == 6
assert supersingular["frobenius_trace"] == 0
assert supersingular["hasse_coefficient"] == 0

# On a cyclic p-torsion subgroup any additive map has p times its value zero.
# A nonzero injective Frobenius action on that subgroup cannot equal p times it.
p = 5
no_p_division_of_nonzero_torsion_action = all(
    (p * c * 1) % p != 1 for c in range(p)
)
assert no_p_division_of_nonzero_torsion_action

# Prime-to-p denominators also cannot act as unrestricted divisions of the
# integral point group: this is the obstruction on a cyclic l-torsion subgroup.
ell = 2
no_half_identity_on_two_torsion = all(
    (ell * c * 1) % ell != 1 for c in range(ell)
)
assert no_half_identity_on_two_torsion

report = {
    "field": "F_5",
    "ordinary_test_curve": ordinary,
    "supersingular_test_curve": supersingular,
    "classification_input": "For an elliptic curve in characteristic p, a nonzero "
                            "Hasse coefficient means ordinary; zero means supersingular.",
    "geometric_p_torsion_enumerated": False,
    "positive_checks": {
        "ordinary_count_trace_and_hasse_match": True,
        "supersingular_count_trace_and_hasse_match": True,
        "ordinary_p_torsion_division_obstruction": no_p_division_of_nonzero_torsion_action,
        "prime_to_p_unrestricted_division_obstruction": no_half_identity_on_two_torsion,
    },
    "negative_controls": {
        "classify_supersingular_curve_as_ordinary": supersingular["hasse_coefficient"] != 0,
        "classify_ordinary_curve_as_supersingular": ordinary["hasse_coefficient"] == 0,
        "solve_p_times_hom_equals_identity_on_cyclic_p_torsion": any(
            (p * c) % p == 1 for c in range(p)
        ),
    },
    "exposure": "Ordinary Frobenius/Verschiebung example and prime-to-p argument "
                "had already been read in the inherited basic section. These are "
                "new exact controls, not a blind rediscovery claim.",
    "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
assert all(report["positive_checks"].values())
assert not any(report["negative_controls"].values())
print(json.dumps(report, indent=2))

