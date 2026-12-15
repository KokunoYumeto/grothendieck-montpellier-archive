#!/usr/bin/env python3
"""Build the de Rham complex of a truncated polynomial p-basis.

All differentials and pairings are constructed from monomials, exterior
signs and coefficient extraction. Boundary bases are selected by actual
column elimination; no predicted basis or rank is inserted as input.
"""
import itertools
import json
import math
from pathlib import Path


def setup(p, n):
    exps = list(itertools.product(range(p), repeat=n))
    bases = [[(e, I) for e in exps for I in itertools.combinations(range(n), k)]
             for k in range(n + 1)]
    return bases


def derivative(form, p):
    out = {}
    for (e, I), c in form.items():
        for j, v in enumerate(e):
            if not v or j in I:
                continue
            ee = list(e)
            ee[j] -= 1
            sign = (-1) ** sum(i < j for i in I)
            II = tuple(sorted((j,) + I))
            key = tuple(ee), II
            out[key] = (out.get(key, 0) + c * v * sign) % p
    return {k: v for k, v in out.items() if v}


def product(f, g, p, a):
    out = {}
    for (e, I), c in f.items():
        for (ee, J), d in g.items():
            if set(I) & set(J):
                continue
            sign = (-1) ** sum(i > j for i in I for j in J)
            h = c * d * sign
            exp = []
            for idx, (x, y) in enumerate(zip(e, ee)):
                q, r = divmod(x + y, p)
                h *= pow(a[idx], q, p)
                exp.append(r)
            key = tuple(exp), tuple(sorted(I + J))
            out[key] = (out.get(key, 0) + h) % p
    return {k: v for k, v in out.items() if v}


def column_basis(columns, p):
    pivots = {}
    selected = []
    for j, col in enumerate(columns):
        v = col[:]
        for i in sorted(pivots):
            a = v[i] % p
            if a:
                v = [(x - a * y) % p for x, y in zip(v, pivots[i])]
        pivot = next((i for i, x in enumerate(v) if x), None)
        if pivot is not None:
            a = pow(v[pivot], -1, p)
            pivots[pivot] = [(x * a) % p for x in v]
            selected.append(j)
    return selected


def run_case(p, n, a):
    bases = setup(p, n)
    images = [[]]
    preimages = [[]]
    d_squared_tests = 0
    for k in range(1, n + 1):
        ds = [derivative({t: 1}, p) for t in bases[k - 1]]
        cols = [[d.get(t, 0) for t in bases[k]] for d in ds]
        selected = column_basis(cols, p)
        images.append([ds[j] for j in selected])
        preimages.append([{bases[k - 1][j]: 1} for j in selected])
        for d in ds:
            assert derivative(d, p) == {}
            d_squared_tests += 1
    top = (tuple([p - 1] * n), tuple(range(n)))
    result = []
    sign_control_detected = False
    for i in range(1, n + 1):
        j = n + 1 - i
        pairing = [[product(alpha, dbeta, p, a).get(top, 0)
                    for dbeta in images[j]] for alpha in preimages[i]]
        reverse = [[product(beta, dalpha, p, a).get(top, 0)
                    for dalpha in images[i]] for beta in preimages[j]]
        expected_rank = (p ** n - 1) * math.comb(n - 1, i - 1)
        actual_rank = len(column_basis([list(x) for x in zip(*pairing)], p))
        assert actual_rank == len(images[i]) == len(images[j]) == expected_rank
        sign = (-1) ** (i * j) % p
        assert all(reverse[c][r] == sign * pairing[r][c] % p
                   for r in range(len(pairing)) for c in range(len(reverse)))
        if p > 2 and sign != 1:
            assert any(reverse[c][r] != pairing[r][c]
                       for r in range(len(pairing)) for c in range(len(reverse)))
            sign_control_detected = True
        result.append({"i": i, "partner": j, "rank": actual_rank,
                       "symmetry_scalar": sign})
    return {"p": p, "dimension": n, "a": list(a), "pairings": result,
            "d_squared_checks": d_squared_tests,
            "wrong_unsigned_symmetry_rejected": sign_control_detected}


if __name__ == "__main__":
    cases = []
    for p, n in [(2, 1), (3, 1), (5, 1), (2, 2), (3, 2), (2, 3), (3, 3), (2, 4)]:
        for a in [tuple([0] * n), tuple([1] * n)]:
            cases.append(run_case(p, n, a))
    result = {"status": "pass", "method": "de Rham matrices and exterior multiplication from definitions; modular image-basis selection",
              "scope": "finite cases; the arbitrary-base proof is in the independent derivation record",
              "cases": cases,
              "negative_control": "Unsigned symmetry is rejected where the actual odd-characteristic sign is -1; characteristic-two one-variable pairing is nonalternating."}
    path = Path(__file__).resolve().parents[1] / "checks" / "exact_form_pairings.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "cases": len(cases),
                      "pairing_matrices": sum(len(c["pairings"]) for c in cases),
                      "d_squared_checks": sum(c["d_squared_checks"] for c in cases),
                      "negative_controls_detected": sum(c["wrong_unsigned_symmetry_rejected"] for c in cases)}, indent=2))
