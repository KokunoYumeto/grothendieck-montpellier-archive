"""Exact independent controls for the alternating and Chow-retraction formulas.

Finite algebra controls; these do not prove nilpotence for Chow motives.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))


def alternating(m):
    return {p: sign(p) for p in itertools.permutations(range(m))}


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def multiply(a, b):
    out = defaultdict(int)
    for p, cp in a.items():
        for q, cq in b.items():
            out[compose(p, q)] += cp * cq
    return {p: c for p, c in out.items() if c}


def partial_trace(a, dimension):
    out = defaultdict(int)
    for p, c in a.items():
        n = len(p)
        if p[-1] == n - 1:
            out[p[:-1]] += dimension * c
        else:
            predecessor = p.index(n - 1)
            q = list(p[:-1])
            q[predecessor] = p[-1]
            out[tuple(q)] += c
    return {p: c for p, c in out.items() if c}


def scale(a, scalar):
    return {p: scalar * c for p, c in a.items() if scalar * c}


def mm(a, b):
    assert len(a[0]) == len(b)
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def ms(a, scalar):
    return [[scalar * x for x in row] for row in a]


def ma(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


checks = []


def check(name, condition, kind="positive"):
    checks.append({"name": name, "kind": kind, "passed": bool(condition)})
    if not condition:
        raise AssertionError(name)


for m in range(2, 6):
    d = alternating(m)
    square = multiply(d, d)
    check(f"D_{m} squared has factorial normalization", square == scale(d, math.factorial(m)))
    check(f"D_{m} itself is not idempotent", square != d, "negative")
    for t in range(1, 5):
        check(f"partial trace m={m}, dimension={t}", partial_trace(d, t) == scale(alternating(m - 1), t - m + 1))

for t in range(1, 5):
    d = alternating(t + 1)
    check(f"critical partial trace t={t}", not partial_trace(d, t))
    check(f"formal alternating operator remains nonzero t={t}", d[tuple(range(t + 1))] == 1)
    check(f"dimension shift destroys critical vanishing t={t}", bool(partial_trace(d, t + 1)), "negative")

# Realization of the critical operator on tensor basis words, including repeated letters.
for t in range(1, 4):
    n = t + 1
    d = alternating(n)
    all_zero = True
    for word in itertools.product(range(t), repeat=n):
        image = defaultdict(int)
        for p, coefficient in d.items():
            image[tuple(word[p[i]] for i in range(n))] += coefficient
        all_zero = all_zero and all(value == 0 for value in image.values())
    check(f"critical operator realization is zero in dimension {t}", all_zero)

# Typed maps M=Q^2 -> N=Q^3 and back; R is nonzero and square zero.
identity = [[Q(1), Q(0)], [Q(0), Q(1)]]
r = [[Q(0), Q(3)], [Q(0), Q(0)]]
lam = Q(2)
s = ma(ms(identity, lam), r)
u = [[Q(1), Q(0)], [Q(0), Q(1)], [Q(0), Q(0)]]
v = [[s[0][0], s[0][1], Q(5)], [s[1][0], s[1][1], Q(7)]]
inverse = ma(ms(identity, 1 / lam), ms(r, -1 / (lam * lam)))
w = mm(inverse, v)
p = mm(u, w)
check("vu has the prescribed nonzero nilpotent correction", mm(v, u) == s and mm(r, r) == ms(identity, 0) and r != ms(identity, 0))
check("finite series is a two-sided inverse", mm(inverse, s) == identity and mm(s, inverse) == identity)
check("typed Chow-retraction formula wu=1", mm(w, u) == identity)
check("image projector on N is idempotent", mm(p, p) == p)
check("dropping the nilpotent correction fails", mm(ms(v, 1 / lam), u) != identity, "negative")

# Formal realization A=QxQ -> Q: invertibility after realization need not lift.
unit, s, r, killed = (Q(1), Q(1)), (Q(1), Q(0)), (Q(0), Q(-1)), (Q(0), Q(1))
prod = lambda a, b: tuple(x * y for x, y in zip(a, b))
check("homological invertibility does not give algebraic inverse", s[0] == 1 and prod(s, killed) == (0, 0) and killed != (0, 0), "negative")
check("the omitted hypothesis is exactly nonnilpotence", prod(r, r) == (0, 1) and prod(prod(r, r), r) == r, "negative")

result = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "description": "Independent finite algebra controls, not a nilpotence theorem for Chow motives",
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "positive_count": sum(c["kind"] == "positive" for c in checks),
    "negative_count": sum(c["kind"] == "negative" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "checks": checks,
}
(ROOT / "records/CH03_CRITICAL_RETRACTION_EXACT_CONTROLS.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items() if key != "checks"}, indent=2))
