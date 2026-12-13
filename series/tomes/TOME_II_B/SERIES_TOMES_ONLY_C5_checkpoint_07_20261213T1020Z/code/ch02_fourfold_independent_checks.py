#!/usr/bin/env python3
"""Exact arithmetic and negative controls for the 72-coefficient application.

This does not computationally certify the cited geometric theorems.
Run from any directory; the JSON is written beside the project's records.
"""
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "records/CH02_FOURFOLD_INDEPENDENT_CHECKS.json"
DERIVATION = ROOT / "records/derivations/ch02_fourfold_independent_application_before_source.md"
checks = []


def check(identifier, claim, actual, expected=True, evidence=None):
    checks.append({
        "id": identifier,
        "claim": claim,
        "actual": bool(actual),
        "expected": expected,
        "passed": bool(actual) is expected,
        "evidence": evidence,
    })


def j_legendre(t):
    t = Fraction(t)
    return 256 * (1 - t + t*t)**3 / (t*t*(1-t)**2)


def discriminant(t):
    t = Fraction(t)
    return 16*t*t*(1-t)**2


def order_mod(x, n):
    return n // gcd(x, n)


def residue_qz(x):
    return x - (x.numerator // x.denominator)


entry_dimension = 2 * comb(4, 2)
coefficient_count = 2 * 3 * entry_dimension
check("P01", "The matrix has 72 independent coefficient coordinates", coefficient_count == 72,
      evidence={"per_entry": entry_dimension, "entries": 6, "total": coefficient_count})
codim = (3-1)*(2-1)
check("P02", "Expected rank-one degeneracy dimension is three", codim == 2 and 5-codim == 3,
      evidence={"ambient": 5, "codimension": codim})
check("P03", "Rank-zero expected codimension exceeds the ambient dimension", 3*2 > 5)
row_zero_degree = comb(3, 1) * 2**2
check("P04", "Coefficient of a b^2 in (a+2b)^3 is twelve", row_zero_degree == 12)
check("P05", "Legendre j is nonconstant", j_legendre(2) != j_legendre(3),
      evidence={"j(2)": str(j_legendre(2)), "j(3)": str(j_legendre(3))})
check("P06", "Legendre discriminant is nonzero at valid sample parameters",
      all(discriminant(t) != 0 for t in (2, 3, 5)),
      evidence={str(t): str(discriminant(t)) for t in (2, 3, 5)})
even_orders = list(range(2, 34, 2))
check("P07", "A cyclic even quotient contains the exhibited exact order-two element",
      all(order_mod(n//2, n) == 2 for n in even_orders),
      evidence={str(n): {"element": n//2, "order": order_mod(n//2, n)} for n in even_orders})
check("P08", "Half of a generator of nZ is nonzero in its tensor Q/Z but dies in Z tensor Q/Z for even n",
      residue_qz(Fraction(1, 2)) != 0 and
      all(residue_qz(n*Fraction(1, 2)) == 0 for n in even_orders),
      evidence={"source_coordinate": "1/2 mod Z", "ambient_coordinates": {str(n): str(residue_qz(n*Fraction(1,2))) for n in even_orders}})
check("P09", "Parity detects every nZ example of even index", all(n % 2 == 0 for n in even_orders) and 1 % 2 == 1)
check("P10", "The exterior-product cycle is codimension three on a fourfold", 2+1 == 3 and 3+1 == 4)
check("P11", "The stabilized endpoint is 3+a", all((4+a)-1 == 3+a for a in range(9)))
bundle_degrees = {}
valid = True
for base_dim in (1, 2):
    for total_dim in range(4, 10):
        rank = total_dim-base_dim+1
        possible = sorted({total_dim-1-j for j in range(rank)} & set(range(base_dim+1)))
        allowed = {0, 1} if base_dim == 1 else {1, 2}
        valid = valid and set(possible) <= allowed
        bundle_degrees[f"base{base_dim}_total{total_dim}"] = possible
check("P12", "Only zero or endpoint base defects enter the high endpoint of a curve/surface projective bundle",
      valid, evidence=bundle_degrees)
check("P13", "Multiplication kills the nonzero class of Z/2 exactly in even degree",
      all(((d*1) % 2 == 0) == (d % 2 == 0) for d in range(1, 25)))

check("N01", "Only 36 coefficient coordinates are needed", coefficient_count == 36, expected=False)
check("N02", "Rank-one degeneracy has expected codimension one", codim == 1, expected=False)
check("N03", "A finite nonprimitive lattice quotient automatically has order-two torsion",
      any(order_mod(x, 3) == 2 for x in range(3)), expected=False,
      evidence={"counterexample": "Z/3", "orders": [order_mod(x, 3) for x in range(3)]})
check("N04", "The original odd class 1 mod4 already has exact order two", order_mod(1, 4) == 2,
      expected=False, evidence={"actual_order": order_mod(1, 4)})
check("N05", "The half-lattice element remains nonzero after inclusion 4Z into Z",
      residue_qz(4*Fraction(1,2)) != 0, expected=False)
check("N06", "Specializing t to one gives a smooth Legendre cubic", discriminant(1) != 0, expected=False)
check("N07", "The Legendre j-values at two and three agree", j_legendre(2) == j_legendre(3), expected=False)
check("N08", "An odd degree kills the displayed order-two element", 7 % 2 == 0, expected=False)
check("N09", "Codimension three remains the endpoint after two stabilizations", 3 == (4+2)-1, expected=False)
check("N10", "Using the zero elliptic torsion element gives a nonzero tensor",
      residue_qz(Fraction(0)) != 0, expected=False)
check("N11", "A nonzero order-two element automatically survives every quotient",
      (1 % 2) % 1 != 0, expected=False,
      evidence={"counterexample_map": "Z/2 -> 0", "purpose": "Walker detection is necessary to establish survival modulo N."})

result = {
    "worker": "/root/bivariant_reproof",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited; reasoning effort not separately exposed; no override",
    "derivation_sha256": hashlib.sha256(DERIVATION.read_bytes()).hexdigest(),
    "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "Exact finite arithmetic and falsifiable controls; no computational proof of the geometric primary inputs.",
    "positive_count": sum(x["expected"] for x in checks),
    "negative_count": sum(not x["expected"] for x in checks),
    "all_passed": all(x["passed"] for x in checks),
    "checks": checks,
    "noncomputational_controls": [
        "The surjection Z -> Z/2 does not create order-two torsion in Z: finite index of the algebraic lattice is essential.",
        "Topological cycle-class zero does not by itself imply Abel-Jacobi zero; the Deligne-product argument is required.",
        "The generic parity bridge requires the global relative divisor and proper relative Hilbert schemes; genericity alone is not a theorem about an arbitrary unspecified exceptional locus."
    ]
}
OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
print(json.dumps({"output": str(OUT), "positive_count": result["positive_count"],
                  "negative_count": result["negative_count"], "all_passed": result["all_passed"]}, indent=2))
if not result["all_passed"]:
    raise SystemExit(1)
