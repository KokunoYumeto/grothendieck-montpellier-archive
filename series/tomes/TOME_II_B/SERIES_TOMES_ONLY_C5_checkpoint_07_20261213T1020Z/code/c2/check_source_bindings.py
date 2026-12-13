"""Finite controls for three exposed source/proof binding checks.

These computations check examples and formula implementations; the accompanying
algebraic arguments, not these finite computations, prove the general assertions.
All matrices have integer entries. No external package is required.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import json


def zero(d):
    return [[0] * d for _ in range(d)]


def identity(d):
    a = zero(d)
    for j in range(d):
        a[j][j] = 1
    return a


def add(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def sub(a, b):
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def mul(a, b):
    d = len(a)
    c = zero(d)
    for i in range(d):
        for k in range(d):
            if a[i][k]:
                for j in range(d):
                    c[i][j] += a[i][k] * b[k][j]
    return c


def power(a, k):
    assert k >= 0
    r = identity(len(a))
    for _ in range(k):
        r = mul(r, a)
    return r


def product(*matrices):
    r = identity(len(matrices[0]))
    for a in matrices:
        r = mul(r, a)
    return r


def unit(d, row, col):
    a = zero(d)
    a[row][col] = 1
    return a


def nz(a):
    return [[i, j, x] for i, row in enumerate(a) for j, x in enumerate(row) if x]


def strings(n, multiplicities=None):
    multiplicities = multiplicities or [1] * (n + 1)
    basis = [(h, copy, a) for h in range(n + 1)
             for copy in range(multiplicities[h]) for a in range(n - h + 1)]
    index = {x: j for j, x in enumerate(basis)}
    degrees = [h + 2 * a for h, copy, a in basis]
    d = len(basis)
    raising, lowering = zero(d), zero(d)
    for j, (h, copy, a) in enumerate(basis):
        if a < n - h:
            raising[index[h, copy, a + 1]][j] = 1
        if a:
            lowering[index[h, copy, a - 1]][j] = 1
    pis = [zero(d) for _ in range(2 * n + 1)]
    for j, degree in enumerate(degrees):
        pis[degree][j][j] = 1
    inverses = {}
    for i in range(n):
        u = zero(d)
        shift = 2 * (n - i)
        for col, (h, copy, a) in enumerate(basis):
            if degrees[col] == 2 * n - i:
                u[index[h, copy, a - (n - i)]][col] = 1
            else:
                # Deliberately nonzero homogeneous extensions away from the
                # prescribed inverse degree, also mixing primitive strings.
                for row in range(d):
                    if degrees[row] == degrees[col] - shift:
                        u[row][col] = ((2 * row + col) % 5) - 2
        inverses[i] = u
    inverses[n] = pis[n]
    return basis, index, degrees, raising, lowering, pis, inverses


def generic_formula_control(n, multiplicities=None):
    basis, index, degrees, L, expected_lowering, pis, us = strings(n, multiplicities)
    d = len(basis)
    recovered, residual = {}, identity(d)
    for i in range(n):
        V = product(residual, power(L, n - i), residual)
        W = product(residual, us[i], residual)
        recovered[i] = mul(W, V)
        recovered[2 * n - i] = mul(V, W)
        assert recovered[i] == pis[i]
        assert recovered[2 * n - i] == pis[2 * n - i]
        residual = sub(sub(residual, recovered[i]), recovered[2 * n - i])
    recovered[n] = residual
    assert recovered[n] == pis[n]

    primitive, levels, lowering = {}, {}, zero(d)
    Js = {i: product(pis[i], us[i], pis[2 * n - i]) for i in range(n + 1)}
    for i in range(n + 1):
        p = pis[i] if i < 2 else sub(pis[i], product(L, Js[i - 2], power(L, n - i + 1), pis[i]))
        primitive[i] = p
        expected = zero(d)
        for j, (h, copy, a) in enumerate(basis):
            if h == i and a == 0:
                expected[j][j] = 1
        assert p == expected
        for a in range(n - i + 1):
            extraction = product(p, Js[i], power(L, n - i - a), pis[i + 2 * a])
            e = product(power(L, a), extraction)
            expected = zero(d)
            for j, (h, copy, b) in enumerate(basis):
                if h == i and b == a:
                    expected[j][j] = 1
            assert e == expected
            levels[i, a] = e
            if a:
                lowering = add(lowering, product(power(L, a - 1), extraction))
    assert lowering == expected_lowering
    total = zero(d)
    for e in levels.values():
        assert mul(e, e) == e
        total = add(total, e)
    assert total == identity(d)
    for key, e in levels.items():
        for other, f in levels.items():
            if key != other:
                assert mul(e, f) == zero(d)
    return {"n": n, "multiplicities": multiplicities or [1] * (n + 1),
            "dimension": d, "tested": ["two-sided cutoff degree recursion",
            "primitive projectors", "all string projectors", "orthogonality and sum",
            "coefficient-one lowering", "arbitrary off-degree inverse extensions"],
            "result": "pass"}


def single_cutoff_countercontrol():
    n, k = 3, 2
    basis, index, degrees, L, lowering, pis, us = strings(n)
    d = len(basis)
    u = zero(d)
    # Exact inverse on H^4 -> H^2, plus an allowed extension H^5 -> H^3.
    for col, (h, copy, a) in enumerate(basis):
        if degrees[col] == 4:
            u[index[h, copy, a - 1]][col] = 1
    u[index[1, 0, 1]][index[1, 0, 2]] = 1
    T = sub(sub(sub(sub(identity(d), pis[0]), pis[1]), pis[5]), pis[6])
    raw = product(u, L, T)
    corrected = product(T, u, T, L, T)
    col = index[1, 0, 1]
    assert raw[col][col] == 1 and pis[k][col][col] == 0
    assert corrected == pis[k]
    return {"source": "cote16 physical scan053, archive footer52, first displayed cutoff argument",
            "n": n, "k": k, "basis": basis, "degrees": degrees,
            "witness": r"\(x=Lv\in H^3\), with \(v\in P^1\); \(Lx=L^2v\in H^5\); \(u_2Lx=x\)",
            "raw_formula": r"\(u_2LT_2\)", "raw_minus_pi2_nonzero_entries": nz(sub(raw, pis[k])),
            "corrected_formula": r"\(T_2u_2T_2LT_2\)", "corrected_equals_pi2": True}


def primitive_cutoff_countercontrol():
    n, i, a = 3, 3, 1
    basis, index, degrees, L, lowering, pis, us = strings(n)
    d = len(basis)
    u = zero(d)
    # u_1 is inverse on H^5 -> H^1, but may also carry H^4 -> H^0.
    u[index[1, 0, 0]][index[1, 0, 2]] = 1
    u[index[0, 0, 0]][index[0, 0, 2]] = 1
    raw = product(L, u, L)
    corrected = product(L, u, L, pis[3])
    expected = unit(d, index[1, 0, 1], index[1, 0, 1])
    witness = index[0, 0, 1]
    assert raw[witness][witness] == 1
    assert corrected == expected
    return {"source": r"cote16 physical scans011–012, \(q_{i,\alpha}\) and formula (6.9)",
            "n": n, "i": i, "alpha": a,
            "witness": r"\(x=Lv\in H^2\), with \(v\in P^0\); \(Lu_1Lx=x\)",
            "raw_formula": r"\(Lu_1L\)", "corrected_formula": r"\(Lu_1L\pi_3\)",
            "raw_minus_expected_nonzero_entries": nz(sub(raw, expected)),
            "corrected_equals_string_projector": True,
            "qualification": r"The original restricted calculation on \(M^i\) is valid; the unrestricted identity requires \(\pi_i\) in place of \(1\)."}


def annihilator_controls():
    d = 3
    one = identity(d)
    first_corner = unit(d, 2, 0)
    first_expected = add(unit(d, 0, 0), unit(d, 1, 1))
    first_ann = add(unit(d, 1, 1), unit(d, 2, 2))
    assert mul(first_corner, first_ann) == zero(d)
    assert sub(one, first_ann) != first_expected
    second_corner = unit(d, 1, 0)
    second_expected = add(unit(d, 1, 1), unit(d, 2, 2))
    second_ann = add(unit(d, 0, 0), unit(d, 2, 2))
    assert mul(second_ann, second_corner) == zero(d)
    assert sub(one, second_ann) != second_expected
    return [
        {"weights": [0, 0, 2], "ring": r"all diagonal matrices plus \(k u_{31}\)",
         "omitted_hypothesis": "joint kernel zero", "retained_hypothesis": "spanning images",
         "joint_kernel": "second coordinate", "right_annihilator_identity": r"\(u_{22}+u_{33}\)",
         "recovered_bottom": r"\(u_{11}\)", "actual_bottom": r"\(u_{11}+u_{22}\)", "result": "failure detected"},
        {"weights": [0, 2, 2], "ring": r"all diagonal matrices plus \(k u_{21}\)",
         "omitted_hypothesis": "spanning images", "retained_hypothesis": "joint kernel zero",
         "image": "second coordinate only", "left_annihilator_identity": r"\(u_{11}+u_{33}\)",
         "recovered_top": r"\(u_{22}\)", "actual_top": r"\(u_{22}+u_{33}\)", "result": "failure detected"}
    ]


def projective_four_space_control():
    basis, index, degrees, L, lowering, pis, us = strings(4, [1, 0, 0, 0, 0])
    d = len(basis)
    T = sub(sub(sub(sub(identity(d), pis[0]), pis[1]), pis[7]), pis[8])
    u = power(lowering, 2)
    raw = product(u, power(L, 2), T)
    corrected = product(T, u, T, power(L, 2), T)
    assert raw == [[0, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0],
                   [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]
    assert corrected == pis[2]
    return {'printed_label': 'ex:ch04-single-cutoff-projector-failure',
            'basis': r'\((1,h,h^2,h^3,h^4)\)', 'raw_matrix': raw,
            'corrected_matrix': corrected,
            'conclusion': r'The raw operator fixes \(h^2\), whereas \(\pi_2(h^2)=0\); the corrected operator retains only \(h\).'}


if __name__ == "__main__":
    results = {"at_utc": datetime.now(timezone.utc).isoformat(),
               "reader": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_II_B; /root/sources_messages",
               "exposure": "Targeted checks after reading current printed proofs and source; not a blind independent proof.",
               "general_formula_controls": [generic_formula_control(0), generic_formula_control(1),
                                            generic_formula_control(3, [1, 2, 1, 1])],
               "single_cutoff_countercontrol": single_cutoff_countercontrol(),
               "primitive_cutoff_countercontrol": primitive_cutoff_countercontrol(),
               "annihilator_controls": annihilator_controls(),
               "projective_four_space_control": projective_four_space_control(),
               "scope": "Finite exact computations only; no general theorem certificate claimed."}
    out = Path(__file__).with_name("control_results.json")
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"output": str(out), "general_cases": len(results["general_formula_controls"]),
                      "failing_controls": 4, "result": "all assertions passed"}, indent=2))
