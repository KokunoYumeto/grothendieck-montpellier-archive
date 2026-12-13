#!/usr/bin/env python3
"""Exact formal matrix controls for the Picard-projector conjugation.

This verifies the sign algebra in a rational matrix model.  It does not
decide rational equivalence of geometric cycles; the accompanying referee
record supplies the universal correspondence calculation.
"""
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json

N = 4
def zero():
    return [[Fraction(0) for _ in range(N)] for _ in range(N)]
def unit(i, j):
    a = zero()
    a[i][j] = Fraction(1)
    return a
def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(N)] for i in range(N)]
def neg(a):
    return [[-x for x in row] for row in a]
def sub(a, b):
    return add(a, neg(b))
def mul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(N)), Fraction(0))
             for j in range(N)] for i in range(N)]

I = zero()
for i in range(N):
    I[i][i] = Fraction(1)
P, Q, u, v = unit(0, 0), unit(3, 3), unit(0, 1), unit(2, 3)
pi = sub(sub(I, P), Q)
n = sub(v, u)
pi_o = sub(sub(pi, u), v)
Z = zero()
checks = []
def positive(name, condition):
    checks.append({"name": name, "kind": "positive", "passed": bool(condition)})
def negative(name, false_claim):
    checks.append({"name": name, "kind": "negative_control", "passed": not bool(false_claim)})

positive("outer and middle projectors are orthogonal", all(
    mul(x, y) == (x if i == j else Z)
    for i, x in enumerate([P, pi, Q]) for j, y in enumerate([P, pi, Q])))
positive("all products of u and v vanish", all(mul(x, y) == Z for x in [u, v] for y in [u, v]))
positive("pi_u_zero_u_pi_u", mul(pi, u) == Z and mul(u, pi) == u)
positive("pi_v_v_v_pi_zero", mul(pi, v) == v and mul(v, pi) == Z)
positive("N_squared_zero", mul(n, n) == Z)
positive("two_sided_inverse", mul(add(I, n), sub(I, n)) == I and mul(sub(I, n), add(I, n)) == I)
positive("conjugation_has_minus_u_minus_v", mul(mul(add(I, n), pi), sub(I, n)) == pi_o)
positive("translated_middle_is_idempotent", mul(pi_o, pi_o) == pi_o)
positive("translated_outer_and_middle_are_orthogonal", all(
    mul(x, y) == (x if i == j else Z)
    for i, x in enumerate([add(P, u), pi_o, add(Q, v)])
    for j, y in enumerate([add(P, u), pi_o, add(Q, v)])))
negative("wrong_conjugator_sign", mul(mul(sub(I, n), pi), add(I, n)) == pi_o)
negative("omitting_v", mul(mul(sub(I, u), pi), add(I, u)) == pi_o)
negative("omitting_u", mul(mul(add(I, v), pi), sub(I, v)) == pi_o)

assert all(c["passed"] for c in checks), checks
out = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "model": "Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "provenance": "Post-comparison exposed referee control; not a new statement-only reproof",
    "scope": "Exact rational 4 by 4 matrix model of the universal correspondence multiplication table",
    "limitation": "No computation of geometric Chow groups or rational equivalence",
    "code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "positive_count": sum(c["kind"] == "positive" for c in checks),
    "negative_count": sum(c["kind"] == "negative_control" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "checks": checks,
}
destination = Path(__file__).resolve().parents[1] / "records/CH03_PICARD_PROJECTOR_CONJUGATION_CHECKS.json"
destination.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({k: out[k] for k in ["positive_count", "negative_count", "all_passed"]}))
