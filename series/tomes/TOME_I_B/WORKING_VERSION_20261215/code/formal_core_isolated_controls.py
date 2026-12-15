#!/usr/bin/env python3
"""Finite arithmetic controls for the independent formal-group reconstruction.

These controls are not an all-orders proof or a formal proof certificate.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from math import factorial
from pathlib import Path
import json


def vp_int(x: int, p: int):
    if x == 0:
        return float("inf")
    x = abs(x)
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def vp(x: Fraction, p: int):
    x = Fraction(x)
    if x == 0:
        return float("inf")
    return vp_int(x.numerator, p) - vp_int(x.denominator, p)


def factorial_vp(n: int, p: int) -> int:
    ans = 0
    while n:
        n //= p
        ans += n
    return ans


def E(n: int, p: int, h: int) -> int:
    ans, j, d = 0, 1, p
    while d <= n:
        if j % h:
            ans += n // d
        j += 1
        d *= p
    return ans


def ceil_fraction(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


def bound(n: int, p: int, h: int) -> int:
    c = Fraction(1, p - 1) - Fraction(1, p**h - 1)
    return max(E(n, p, h), ceil_fraction(c * n - h + 1), 0)


def modp(x: Fraction, p: int) -> int:
    x = Fraction(x)
    assert x.denominator % p
    return (x.numerator * pow(x.denominator, -1, p)) % p


def unit_factorial(n: int, p: int) -> int:
    return factorial(n) // p**factorial_vp(n, p)


@dataclass(frozen=True)
class Ramified:
    p: int
    e: int
    coeffs: tuple[Fraction, ...]

    def coerce(self, other):
        if isinstance(other, Ramified):
            assert (self.p, self.e) == (other.p, other.e)
            return other
        return Ramified(self.p, self.e, (Fraction(other),) + (Fraction(0),) * (self.e - 1))

    def __add__(self, other):
        other = self.coerce(other)
        return Ramified(self.p, self.e, tuple(a + b for a, b in zip(self.coeffs, other.coeffs)))

    __radd__ = __add__

    def __neg__(self):
        return Ramified(self.p, self.e, tuple(-a for a in self.coeffs))

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        out = [Fraction(0)] * self.e
        for i, a in enumerate(self.coeffs):
            if not a:
                continue
            for j, b in enumerate(other.coeffs):
                if b:
                    k = i + j
                    out[k % self.e] += a * b * (self.p if k >= self.e else 1)
        return Ramified(self.p, self.e, tuple(out))

    __rmul__ = __mul__

    def __truediv__(self, other: int):
        return Ramified(self.p, self.e, tuple(a / other for a in self.coeffs))

    def __pow__(self, n: int):
        ans = self.coerce(1)
        base = self
        while n:
            if n & 1:
                ans = ans * base
            base = base * base
            n //= 2
        return ans

    def __bool__(self):
        return any(self.coeffs)

    def valuation(self):
        if not self:
            return float("inf")
        return min(self.e * vp(c, self.p) + i for i, c in enumerate(self.coeffs) if c)

    def serial(self):
        return [str(c) for c in self.coeffs]


def poly_mul(a, b, N):
    zero = a[0] * 0
    out = [zero] * (N + 1)
    for i, ai in enumerate(a[: N + 1]):
        if not ai:
            continue
        for j, bj in enumerate(b[: N + 1 - i]):
            if bj:
                out[i + j] += ai * bj
    return out


def poly_pow(a, k, N):
    zero = a[0] * 0
    one = zero + 1
    out = [one] + [zero] * N
    while k:
        if k & 1:
            out = poly_mul(out, a, N)
        a = poly_mul(a, a, N)
        k //= 2
    return out


def logarithm(p, parameters, N, zero=Fraction(0)):
    lam = [zero + 1]
    i = 1
    while p**i <= N:
        lam.append(sum(lam[i - j] * parameters.get(j, zero) ** (p ** (i - j)) for j in range(1, i + 1)) / p)
        i += 1
    L = [zero] * (N + 1)
    for i, x in enumerate(lam):
        L[p**i] = x
    return L


def invariant_series(L):
    N = len(L) - 1
    zero, one = L[0] * 0, L[0] * 0 + 1
    d = [(j + 1) * L[j + 1] for j in range(N)] + [zero]
    g = [one] + [zero] * N
    for n in range(1, N + 1):
        g[n] = -sum(d[j] * g[n - j] for j in range(1, n + 1))
    return g


def moments(g, N):
    zero, one = g[0] * 0, g[0] * 0 + 1
    rows = [[one]]
    for n in range(1, N + 1):
        prev = rows[-1]
        row = [zero]
        for m in range(1, n + 1):
            row.append(m * sum(g[k - m + 1] * prev[k] for k in range(m - 1, n)))
        rows.append(row)
    return rows


def p_series_coefficient(L, p, q):
    zero = L[0] * 0
    H = [zero] * (q + 1)
    H[1] = zero + p
    indices = [j for j, x in enumerate(L[: q + 1]) if j >= 2 and x]
    for n in range(2, q + 1):
        H[n] = p * L[n] - sum(L[j] * poly_pow(H, j, n)[n] for j in indices if j <= n)
    return H[q]


def strict_coordinate_change(g, N):
    zero, one = g[0] * 0, g[0] * 0 + 1
    u = [zero, one, one] + [zero] * max(N - 2, 0)
    power = [one] + [zero] * N
    composed = [zero] * (N + 1)
    for gi in g:
        composed = [a + gi * b for a, b in zip(composed, power)]
        power = poly_mul(power, u, N)
    inverse_derivative = [(-2) ** i for i in range(N + 1)]
    return poly_mul(composed, inverse_derivative, N)


def check_unramified_case(p, h, params, N, coordinate_change=False):
    q = p**h
    L = logarithm(p, {i: Fraction(v) for i, v in params.items()}, max(N, q))
    aq = p_series_coefficient(L, p, q)
    g = invariant_series(L)[: N + 1]
    if coordinate_change:
        g = strict_coordinate_change(g, N)
    rows = moments(g, N)
    checked = 0
    for n, row in enumerate(rows):
        a = bound(n, p, h)
        for m, value in enumerate(row):
            assert vp(value, p) >= a, (p, h, n, m, value, a)
            checked += 1
    sharp = []
    r = 0
    while p ** (h * r) <= N:
        for s in range(h):
            n, m = p ** (h * r + s), p**s
            if n > N:
                continue
            M = m * (q**r - 1) // (q - 1)
            normalized = rows[n][m] / p ** E(n, p, h)
            actual = modp(normalized, p)
            predicted = (unit_factorial(m, p) * pow((-unit_factorial(q, p) * modp(aq, p)) % p, M, p)) % p
            assert actual == predicted, (p, h, n, m, actual, predicted)
            if modp(aq, p):
                assert vp(rows[n][m], p) == E(n, p, h)
            sharp.append({"n": n, "monomial_degree": m, "valuation": vp(rows[n][m], p), "E": E(n, p, h), "normalized_mod_p": actual})
        r += 1
    return {"p": p, "h": h, "parameters": params, "max_n": N, "strict_coordinate_change": coordinate_change, "a_q": str(aq), "a_q_mod_p": modp(aq, p), "coefficient_checks": checked, "sharp_checks": sharp}


def check_ramified_case(p, h, e, max_s):
    zero = Ramified(p, e, (Fraction(0),) * e)
    pi = Ramified(p, e, (Fraction(0), Fraction(1)) + (Fraction(0),) * (e - 2))
    N = p ** max_s
    L = logarithm(p, {1: -pi, h: zero + 1}, max(N, p**h), zero)
    g = invariant_series(L)[: N + 1]
    assert all(x.valuation() >= 0 for x in g)
    rows = moments(g, N)
    assert rows[p][1] == factorial(p - 1) * pi
    results = []
    for s in range(max_s + 1):
        n = p**s
        M = (n - 1) // (p - 1)
        value = rows[n][1]
        assert value.valuation() == M, (p, h, e, s, value.serial(), value.valuation(), M)
        results.append({"s": s, "n": n, "pi_valuation": value.valuation(), "p_valuation": str(Fraction(value.valuation(), e)), "expected_p_valuation": str(Fraction(n - 1, e * (p - 1))), "coefficient_basis": value.serial()})
    return {"p": p, "h": h, "e": e, "max_s": max_s, "results": results, "must_fail_height_only_at_n_p": rows[p][1].valuation() < e}


def main():
    start = datetime.now(timezone.utc).isoformat(timespec="microseconds")
    factorial_checks = 0
    affine_failures = []
    for p in (2, 3, 5, 7):
        for h in range(1, 5):
            q = p**h
            c = Fraction(1, p - 1) - Fraction(1, q - 1)
            for n in range(1025):
                assert factorial_vp(n, p) >= c * n - h + 1
                factorial_checks += 1
            n = q - 1
            v = factorial_vp(n, p)
            assert v == c * n - h + 1
            false_requirement = ceil_fraction(c * n - (Fraction(h - 1) - Fraction(1, 2)))
            assert false_requirement > v
            affine_failures.append({"p": p, "h": h, "n": n, "actual_valuation": v, "false_improved_requirement": false_requirement})
    cases = [
        (2, 1, {1: 1}, 32, False),
        (3, 1, {1: 1}, 27, False),
        (5, 1, {1: 1}, 25, False),
        (2, 2, {2: 1}, 64, False),
        (2, 2, {1: 2, 2: 3, 3: 1}, 32, True),
        (3, 2, {2: 1}, 81, False),
        (3, 2, {1: 3, 2: 2, 3: 1}, 27, True),
        (2, 3, {3: 1}, 64, False),
        (2, 3, {1: 2, 2: -2, 3: 3}, 32, True),
    ]
    unramified = []
    for args in cases:
        result = check_unramified_case(*args)
        unramified.append(result)
        print(json.dumps({"completed": "unramified", "p": args[0], "h": args[1], "N": args[3], "coordinate_change": args[4]}), flush=True)
    ramified = []
    for args in [(2, 2, 3, 5), (2, 3, 5, 5), (3, 2, 4, 3), (3, 3, 4, 3)]:
        ramified.append(check_ramified_case(*args))
        print(json.dumps({"completed": "ramified", "p": args[0], "h": args[1], "e": args[2], "max_s": args[3]}), flush=True)
    sign_case = next(c for c in unramified if c["p"] == 3 and c["h"] == 2 and c["parameters"] == {2: 1})
    sign_value = next(x for x in sign_case["sharp_checks"] if x["n"] == 9)["normalized_mod_p"]
    assert sign_value == 2 and sign_value != 1
    multiplicative_rows = moments([Fraction(1), Fraction(1)] + [Fraction(0)] * 63, 64)
    assert all(multiplicative_rows[n][1] == 1 for n in range(1, 65))
    additive = {"D_power_t_at_n_gt_1": 0, "a_q": 0, "exactness_without_unit_condition": "must fail"}
    end = datetime.now(timezone.utc).isoformat(timespec="microseconds")
    result = {"start_utc": start, "end_utc": end, "status": "all finite controls passed", "scope": "Finite arithmetic only; the all-orders arguments are in the prose proof. No Lean certificate is asserted.", "factorial_checks": factorial_checks, "affine_constant_must_fail_controls": affine_failures, "unramified_cases": unramified, "ramified_cases": ramified, "multiplicative_checks": 64, "sign_mutation_control": {"p": 3, "h": 2, "n": 9, "actual_mod_p": sign_value, "false_formula_without_minus_sign": 1, "mutation_rejected": True}, "additive_exactness_control": additive}
    root = Path(__file__).resolve().parent.parent / "records" / "independent"
    data = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode()
    output = root / "FORMAL_CORE_ISOLATED_CONTROL_RESULTS.json"
    with output.open("xb") as f:
        f.write(data)
    output.chmod(0o444)
    print(json.dumps({"output": str(output), "sha256": sha256(data).hexdigest(), "bytes": len(data), "end_utc": end, "status": result["status"]}), flush=True)


if __name__ == "__main__":
    main()
