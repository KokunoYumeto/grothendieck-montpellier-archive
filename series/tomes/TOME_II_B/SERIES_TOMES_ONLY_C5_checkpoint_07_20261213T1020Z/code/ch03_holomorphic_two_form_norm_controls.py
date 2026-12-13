"""Exact exterior-algebra controls for the short (2,0)-positivity deduction.

Gaussian integer arithmetic; interleaved generators dz_j,dbar(z_j).
Finite controls check normalization and failed hypotheses, not general Hodge theory.
"""
import json
from itertools import combinations
from math import factorial


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def scale(a, q):
    return (q*a[0], q*a[1])


def wedge(a, b):
    result = {}
    for left, x in a.items():
        for right, y in b.items():
            if left & right:
                continue
            inversions = sum((right & ((1 << j)-1)).bit_count()
                             for j in range(left.bit_length()) if left & (1 << j))
            term = scale(mul(x, y), -1 if inversions % 2 else 1)
            key = left | right
            result[key] = add(result.get(key, (0, 0)), term)
    return {key: value for key, value in result.items() if value != (0, 0)}


def power(a, k):
    result = {0: (1, 0)}
    for _ in range(k):
        result = wedge(result, a)
    return result


def kahler(n, weights=None):
    weights = weights or [1]*n
    return {(1 << (2*j)) | (1 << (2*j+1)): (0, weights[j]) for j in range(n)}


def two_form(pair, conjugate=False, coefficient=(1, 0)):
    shift = int(conjugate)
    mask = sum(1 << (2*j+shift) for j in pair)
    return {mask: coefficient}


def main():
    positive = []
    for n in range(2, 7):
        omega = kahler(n)
        full = (1 << (2*n))-1
        volume = power(omega, n)[full]
        assert volume[0] % factorial(n) == volume[1] % factorial(n) == 0
        volume = (volume[0] // factorial(n), volume[1] // factorial(n))
        pairs = list(combinations(range(n), 2))
        checks = 0
        for a in pairs:
            for b in pairs:
                got = wedge(wedge(two_form(a), two_form(b, True)), power(omega, n-2))
                expected = scale(volume, factorial(n-2)) if a == b else (0, 0)
                assert got.get(full, (0, 0)) == expected, (n, a, b, got, expected)
                checks += 1
        positive.append({"dimension": n, "exact_Gram_entries": checks, "normalization": "(n-2)! times identity relative to dV=omega^n/n!"})
    eta = two_form((0, 1), coefficient=(0, 1))
    correct = wedge(eta, two_form((0, 1), True, (0, -1)))
    wrong = wedge(eta, two_form((0, 1), True, (0, 1)))
    assert correct != wrong
    pos = wedge(wedge(two_form((0, 1)), two_form((0, 1), True)), kahler(3))
    indefinite = wedge(wedge(two_form((0, 1)), two_form((0, 1), True)), kahler(3, [1, 1, -1]))
    assert pos[63] == scale(indefinite[63], -1)
    print(json.dumps({
        "positive_controls": positive,
        "total_exact_Gram_entries": sum(x["exact_Gram_entries"] for x in positive),
        "negative_controls": [
            {"error": "omit conjugation of the coefficient of i dz1 wedge dz2", "required_failure_observed": correct != wrong},
            {"error": "drop positivity of the Hermitian form", "required_failure_observed": pos[63] == scale(indefinite[63], -1)},
        ],
        "scope": "Exact finite exterior-algebra checks only; general identity follows by orthogonality of distinct two-form basis monomials and the common complementary-volume term. No new proof of Hodge–Riemann or a global geometric theorem is claimed.",
    }, indent=2))


if __name__ == "__main__":
    main()
