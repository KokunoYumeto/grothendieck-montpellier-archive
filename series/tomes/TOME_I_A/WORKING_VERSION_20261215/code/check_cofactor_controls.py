#!/usr/bin/env python3
"""Exact finite controls for C7 cofactor proofs; not universal certificates."""
from collections import defaultdict
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
import hashlib
import json


def add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        out[e] = (out.get(e, 0) + c) % p
        if not out[e]:
            del out[e]
    return out


def mul(a, b, p):
    out = defaultdict(int)
    for e, c in a.items():
        for f, d in b.items():
            ef = tuple(x + y for x, y in zip(e, f))
            out[ef] = (out[ef] + c * d) % p
    return {e: c for e, c in out.items() if c}


def power(a, k, p, n):
    out = {(0,) * n: 1}
    while k:
        if k & 1:
            out = mul(out, a, p)
        k >>= 1
        if k:
            a = mul(a, a, p)
    return out


def cartier(a, p):
    out = {}
    for e, c in a.items():
        if all(x % p == p - 1 for x in e):
            out[tuple((x - p + 1) // p for x in e)] = c
    return out


def rank(rows, p, width):
    a = [list(row) for row in rows]
    r = 0
    for col in range(width):
        pivot = next((j for j in range(r, len(a)) if a[j][col] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][col] % p, -1, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for j in range(len(a)):
            if j != r and a[j][col] % p:
                c = a[j][col] % p
                a[j] = [(x - c * y) % p for x, y in zip(a[j], a[r])]
        r += 1
    return r


def fermat(n, d):
    return {tuple(d if j == i else 0 for j in range(n)): 1 for i in range(n)}


def cofactor_line():
    results = []
    n = 3
    for p in (2, 7):
        g = fermat(n, 3)
        basis = [tuple(1 if j == i else 0 for j in range(n)) for i in range(n)]
        h = [{e: 1} for e in basis]
        f = [mul(g, hi, p) for hi in h]
        eqs = {}
        for j in (1, 2):
            for var_i in range(3):
                for mon_i, e in enumerate(basis):
                    if var_i not in (0, j):
                        continue
                    poly = f[0] if var_i == j else f[j]
                    sign = 1 if var_i == j else -1
                    for exp, c in mul(poly, {e: 1}, p).items():
                        key = (j, exp)
                        row = eqs.setdefault(key, [0] * 9)
                        row[3 * var_i + mon_i] += sign * c
        nullity = 9 - rank(eqs.values(), p, 9)
        assert nullity == 1
        gp = power(g, p - 1, p, n)
        alpha_poly = cartier(gp, p)
        alpha = alpha_poly.get((0, 0, 0), 0)
        assert set(alpha_poly).issubset({(0, 0, 0)})
        for hi in h:
            lhs = cartier(mul(gp, power(hi, p, p, n), p), p)
            rhs = {e: alpha * c % p for e, c in hi.items() if alpha * c % p}
            assert lhs == rhs
        results.append({"p": p, "unknowns": 9, "nullity": nullity, "scalar": alpha})
    return results


def cartier_projection():
    count = 0
    for p in (2, 3, 5):
        for i, j, k in product(range(4), repeat=3):
            a = add({(i, j): 1}, {(j + 1, k): p - 1}, p)
            b = add({(k, i): 1}, {(0, j + 1): 1}, p)
            lhs = cartier(mul(a, power(b, p, p, 2), p), p)
            rhs = mul(cartier(a, p), b, p)
            assert lhs == rhs
            count += 1
    return count


def support_growth():
    fixed = []
    for r in range(1, 8):
        g = fermat(3, 3)
        h = power(g, 2**r - 1, 2, 3)
        assert len(h) == 3**r and set(h.values()) == {1}
        assert len(power(g, 2**r, 2, 3)) == 3
        fixed.append({"r": r, "original_cofactor_terms": len(h), "input_power_terms": 3})
    varying = []
    for r in range(1, 4):
        q = 2**r
        g = fermat(q + 1, q + 1)
        h = power(g, q - 1, 2, q + 1)
        assert len(h) == (q + 1)**r and set(h.values()) == {1}
        assert len(power(g, q, 2, q + 1)) == q + 1
        assert all(sum(e) == q*q - 1 for e in h)
        varying.append({"r": r, "N": q, "original_b": q*q - 1,
                        "input_terms": 2*(q + 1), "residual_R": 1,
                        "original_cofactor_terms": len(h)})
    return {"fixed_dimension": fixed, "varying_dimension": varying}


def multiplier_markers():
    tests = []
    for p, exponents in [(2, [(1, 3), (2, 2)]), (7, [(1, 4), (4, 1)])]:
        total = [sum(e) for e in exponents]
        assert total[0] == total[1]
        fixed_markers = [[pow(2, e[j], p) for j in range(2)] for e in exponents]
        assert fixed_markers[0] == fixed_markers[1]
        variable_markers = [[(e[j], sum(e)) for j in range(2)] for e in exponents]
        assert variable_markers[0] != variable_markers[1]
        tests.append({"p": p, "exponents": exponents, "unmarked_y_degree": total[0],
                      "fixed_multiplier_coefficients": fixed_markers,
                      "variable_marker_u_y_exponents": variable_markers})
    return tests


def main():
    result = {
        "credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Source-aware finite algebraic controls; output-growth and universal algorithm bounds are proved in the text.",
        "cofactor_line_and_scalar": cofactor_line(),
        "cartier_projection_identities": cartier_projection(),
        "whole_power_output_growth": support_growth(),
        "fixed_multiplier_obstruction_and_variable_marker": multiplier_markers(),
        "status": "all assertions passed",
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out = Path(__file__).resolve().parents[1] / "records/C7_cofactor_controls_output.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
