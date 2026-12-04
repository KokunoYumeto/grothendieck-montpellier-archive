"""Finite diagnostics supplementing, not certifying, the cited proofs.

Run with the system Python. Outputs only original computations and scope.
No source texts or third-party programs are copied here.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


def digit_sum(n, base):
    total = 0
    while n:
        n, r = divmod(n, base)
        total += r
    return total


def vp_integer(n, p):
    if not n:
        return float("inf")
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def factorial_valuation(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


out = []
count = 0
for p in (2, 3, 5, 7):
    for h in range(1, 7):
        q = p ** h
        c = Fraction(1, p - 1) - Fraction(1, q - 1)
        for n in range(1001):
            E, power, j = 0, p, 1
            while power <= n:
                if j % h:
                    E += n // power
                power *= p
                j += 1
            exact = c * n - Fraction(digit_sum(n, p), p - 1) + Fraction(digit_sum(n, q), q - 1)
            assert E == exact
            count += 1
        assert factorial_valuation(q - 1, p) == c * (q - 1) - (h - 1)
out.append({"statement_ids": ["C027", "C028"], "kind": "exact finite arithmetic",
            "scope": "Digit identity for p=2,3,5,7; 1<=h<=6; 0<=n<=1000; factorial endpoint in all 24 p,h cases.",
            "cases": count, "outcome": "all identities pass; no formal-group coefficient theorem certified"})

count, equality_count = 0, 0
for p in (2, 3, 5):
    c2 = Fraction(p, p * p - 1)
    for h in range(2, 11):
        q = p ** h
        for mask in range(1, (1 << h) - 1):
            A = {i for i in range(h) if mask & (1 << i)}
            gamma = [Fraction(sum(p ** ((i - j) % h) for j in range(h) if ((j in A) != (i in A))), q - 1) for i in range(h)]
            total = sum(gamma)
            m = len(A)
            boundary = sum(len(A ^ {(i + t) % h for i in A}) * p ** t for t in range(1, h))
            assert total == Fraction(boundary, q - 1)
            assert sum(gamma[i] for i in A) == total / 2
            sharp = Fraction(4 * m * (h - m), h) * c2
            assert total <= sharp <= h * c2
            alternating = h % 2 == 0 and all(((i in A) != ((i + 1) % h in A)) for i in range(h))
            assert (total == sharp) == alternating
            assert (total == h * c2) == alternating
            equality_count += alternating
            count += 1
out.append({"statement_ids": ["C031"], "kind": "exact finite arithmetic",
            "scope": "Every nonempty proper cyclic type for 2<=h<=10 and p=2,3,5; both inequalities and equality conditions.",
            "cases": count, "equality_cases": equality_count,
            "outcome": "all pass; finite enumeration is not a proof for unbounded h"})

import sympy as sp
x = sp.Symbol("x")
A = sp.Matrix([[1, -x ** 2, 0], [0, 1, -x ** 2], [-1 / x, 0, 1]])


def v_pi(expr):
    if expr == 0:
        return float("inf")
    shifted = sp.cancel(expr * x ** 6)
    poly = sp.rem(sp.Poly(shifted, x), sp.Poly(x ** 3 - 2, x))
    vals = []
    for (degree,), coefficient in poly.terms():
        numerator, denominator = map(int, sp.fraction(coefficient))
        vals.append(degree + 3 * (vp_integer(numerator, 2) - vp_integer(denominator, 2)) - 6)
    return min(vals)


minor_values = []
for size in (1, 2, 3):
    values = [v_pi(A.extract(rows, cols).det()) for rows in combinations(range(3), size) for cols in combinations(range(3), size)]
    minor_values.append(min(values))
assert minor_values == [-1, -1, 0]
assert [minor_values[0], minor_values[1]-minor_values[0], minor_values[2]-minor_values[1]] == [-1, 0, 1]
out.append({"statement_ids": ["C025"], "kind": "exact symbolic matrix calculation",
            "scope": "One comparison matrix over Q_2(pi), pi^3=2; all determinantal ideals.",
            "minor_valuations": minor_values, "elementary_exponents": [-1, 0, 1],
            "outcome": "pass; supports the stated worked example only"})

count = 0
for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    for n in range(2, 2*p):
        assert 1 + factorial_valuation(p, p) - factorial_valuation(n, p) >= 1
        assert 2 * factorial_valuation(p, p) - factorial_valuation(n, p) >= 1
        count += 1
out.append({"statement_ids": ["C080"], "kind": "finite denominator check",
            "scope": "Both lower-term factorial coefficients at odd primes through 31 and every 2<=n<2p.",
            "cases": count, "outcome": "pass; general proof uses v_p(n!)<=1 for n<2p"})

path = Path(__file__).with_name("computation_results.json")
path.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
