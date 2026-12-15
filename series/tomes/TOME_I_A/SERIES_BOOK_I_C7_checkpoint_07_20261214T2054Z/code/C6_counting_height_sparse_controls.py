#!/usr/bin/env python3
"""Reproducible bounded controls for the C6 counting/height/sparse readers.

Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode.

The original controls were executed inline on 2026-12-13 at 21:49--21:50 UTC.
This durable program was reconstructed from their mathematical definitions and
the retained output; durable-source closure was 22:02:56 UTC; it is not represented as a byte-for-byte copy
of the former transient command. It recomputes every mathematical field in
records/C6_counting_height_sparse_controls.json. Historical timestamps/resource
measurements are not reproduced: a replay records its own measurements.

Examples (run from any directory):
  python C6_counting_height_sparse_controls.py --compare ../records/C6_counting_height_sparse_controls.json
  python C6_counting_height_sparse_controls.py --output /absolute/path/replay.json

No third-party packages, network access, random choices or floating point are
used. --compare checks mathematical payloads and static checks, disregarding
historical times/resources. No existing artifact is overwritten by default.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from itertools import product
import json
from math import factorial, prod
from pathlib import Path
import re
import shutil


def valuation(n: int, p: int) -> int:
    n = abs(n)
    assert n
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def affine_or_gates() -> list[dict]:
    result = []
    for p in (3, 5, 7):
        rows = []
        for a, b, z in product((0, 1), repeat=3):
            forms = [(b - 1 + 2*z) % p, (a - 2*b + z - 1) % p]
            accepted = all(forms)
            assert accepted == (z == (a or b))
            rows.append(dict(bits=[a, b, z], forms=forms, accepted=accepted))
        result.append(dict(field=f"F_{p}", eta=2, rows=rows))
    # F_4 elements are represented by a+bt as a+2b, with t^2=t+1.
    # Only addition and multiplication by Boolean scalars are needed here.
    rows = []
    for a, b, z in product((0, 1), repeat=3):
        forms = [b ^ 1 ^ (2*z), a ^ (2*b) ^ z ^ 1]
        accepted = all(forms)
        assert accepted == (z == (a or b))
        rows.append(dict(bits=[a, b, z], forms=forms, accepted=accepted))
    result.append(dict(field="F_2[t]/(t^2+t+1)", eta="t", rows=rows))
    return result


def projective_points(p: int, d: int):
    # A unique representative has its first nonzero homogeneous coordinate 1.
    for first in range(d):
        for tail in product(range(p), repeat=d-first-1):
            yield (0,)*first + (1,) + tail


def projective_sign_controls() -> list[dict]:
    result = []
    for p, u, Q, coeff in ((2, 1, 4, 0), (2, 1, 4, 1),
                            (3, 1, 3, 0), (3, 1, 3, 1), (3, 2, 6, 1)):
        d, m = Q+1, Q-1
        count = 0
        for point in projective_points(p, d):
            x, y, z = point[:m], point[m], point[m+1]
            G = coeff * prod(x[:u])
            A = G * prod(x[u:]) + x[0]**m
            F = y*z*A + y**d + sum(t**d for t in x) - x[0]*z**Q
            count += (F % p == 0)
        Hp = pow(coeff, p-1, p)
        expected = (1 + (-1)**d * Hp) % p
        assert count % p == expected
        result.append(dict(p=p, u=u, Q=Q, d=d, G_coefficient=coeff,
                           projective_points=count, residue=count % p,
                           H_p=Hp, predicted_residue=expected))
    return result


def solve_full_column_rank(matrix: list[list[int]], rhs: list[int]):
    rows, cols = len(matrix), len(matrix[0])
    work = [[Fraction(x) for x in row] + [Fraction(y)]
            for row, y in zip(matrix, rhs)]
    pivot_rows = {}
    row = 0
    for col in range(cols):
        pivot = next((i for i in range(row, rows) if work[i][col]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        lead = work[row][col]
        work[row] = [x/lead for x in work[row]]
        for i in range(rows):
            if i != row and work[i][col]:
                lead = work[i][col]
                work[i] = [x-lead*y for x, y in zip(work[i], work[row])]
        pivot_rows[col] = row
        row += 1
    assert all(any(line[:cols]) or line[-1] == 0 for line in work)
    assert row == cols
    solution = [work[pivot_rows[j]][-1] for j in range(cols)]
    assert all(v.denominator == 1 for v in solution)
    return row, [int(v) for v in solution]


def seed_control(p: int, h: int) -> dict:
    N = p**h-1
    nu = [1]*(2*p-1)
    for a in range(1, h-1):
        nu.extend([p**a]*(2*p-2))
    nu.extend([p**(h-1)]*(p-2))
    s = (2*h-1)*(p-1)
    assert len(nu) == s and sum(nu) == N
    w = nu[1:]
    prefixes = {}
    total = 0
    for j, weight in enumerate(w):
        total += weight
        prefixes[total] = [int(i <= j) for i in range(s-1)]
    U = []
    for t in range(N):
        if t in prefixes:
            bits = prefixes[t]
        else:
            bits, remainder = [0]*(s-1), t
            for j in range(s-2, -1, -1):
                if w[j] <= remainder:
                    bits[j] = 1
                    remainder -= w[j]
            assert remainder == 0
        assert sum(a*b for a, b in zip(w, bits)) == t
        U.append(bits)
    assert U[0] == [0]*(s-1) and U[-1] == [1]*(s-1)
    matrix = [[N] + [0]*(s-1)]
    for t in range(1, N):
        matrix.append([0]+[1+U[t][j]-U[t-1][j] for j in range(s-1)])
    degrees = [sum(row[j] for row in matrix) for j in range(s)]
    assert degrees == [N]*s
    rank, multiplicities = solve_full_column_rank(matrix, [N]*N)
    assert multiplicities == nu
    B = factorial(N) // prod(factorial(v) for v in nu)
    v = valuation(B, p)
    assert v == h-1
    return dict(p=p, h=h, N=N, s=s, nu=nu, matrix_rank=rank,
                all_column_degrees=N, unique_diagonal_multiplicities=multiplicities,
                B_p_to_h=B, valuation=v,
                prior_nonzero_r_smaller_than_N=all(0 < p**j-1 < N for j in range(1, h)),
                stabilized_degree=p**h+p+1)


def replica_factors() -> list[dict]:
    result = []
    for p in (2, 3, 5):
        for j in (1, 2, 3):
            k = (p**j-1)//(p-1)
            C = (-1)**k * (factorial(p**j-1)//factorial(k)**(p-1))
            v, residue = valuation(C, p), C % p
            assert v == 0 and residue == 1
            result.append(dict(p=p, j=j, k_j=k, valuation=v, residue=residue))
    return result


def poly_add(A, B, p):
    C = Counter(A)
    C.update(B)
    return {e: c % p for e, c in C.items() if c % p}


def poly_mul(A, B, p):
    C = Counter()
    for e, c in A.items():
        for f, d in B.items():
            C[tuple(a+b for a, b in zip(e, f))] += c*d
    return {e: c % p for e, c in C.items() if c % p}


def poly_pow(A, n, p):
    B = {(0, 0): 1}
    while n:
        if n & 1:
            B = poly_mul(B, A, p)
        A = poly_mul(A, A, p)
        n >>= 1
    return B


def sparse_controls():
    x, y = {(1, 0): 1}, {(0, 1): 1}
    cases = [(2, 4, x, [1, 1], 0),
             (3, 3, poly_add(x, y, 3), [1], 0),
             (2, 4, x, [0, 1], 1)]
    expected = [{(4, 0): 1, (2, 2): 1, (1, 3): 1},
                {(3, 0): 1, (1, 2): 1, (0, 3): 2},
                {(4, 0): 1, (2, 2): 1, (0, 4): 1}]
    symbolic = []
    for (p, Q, U, coefficients, beta), target in zip(cases, expected):
        F = poly_pow(U, Q, p)
        for i, a in enumerate(coefficients):
            term = poly_mul(poly_pow(y, Q-p**i, p), poly_pow(U, p**i, p), p)
            F = poly_add(F, {e: a*c for e, c in term.items()}, p)
        F = poly_add(F, {e: beta*c for e, c in poly_pow(y, Q, p).items()}, p)
        assert F == target
        symbolic.append(dict(exponents=[dict(exponent=list(e), coefficient=F[e])
                                          for e in sorted(F)], passed=True))
    gamma, M = (2, 2), 2
    floors = [a//M for a in gamma]
    corrected = [floors[0]-1, floors[1]]
    assert corrected == [0, 1]
    edges = [
        dict(case="absent monomial at equality in the gap", p=2, Q=4, s=1, d=1,
             U="x", V="y", F="x^4+x^2*y^2+x*y^3", M=M,
             chosen_surviving_exponent=list(gamma), coordinate_floor=floors,
             subtract_first_coordinate=corrected, correct_V_exponent=[0, 1],
             explanation="The additional unit-subtraction candidates are necessary at q*d=M."),
        dict(case="present monomial coefficient rescaling", p=3, Q=3, s=0, d=1,
             a_0=1, lambda_=2, U="x+y", V="y", F="x^3+x*y^2+2*y^3",
             E_Q="x+2*y", recovered="x+y"),
        dict(case="affine normalization at the gap endpoint", p=2, Q=4, s=1, d=1,
             a_0=0, a_1=1, beta=1, U="x", V="y", F="x^4+x^2*y^2+y^4",
             E_Q="x+y", input_support=3, output_total_support=2),
    ]
    edges[1]["lambda"] = edges[1].pop("lambda_")
    return edges, symbolic


def static_checks(records: Path):
    result = []
    for name in ("C6_counting_geometry.tex", "C6_sparse_recognition.tex", "C6_formal_height.tex"):
        text = (records/name).read_text()
        stack = []
        for match in re.finditer(r"\\(begin|end)\{([^}]+)\}", text):
            kind, env = match.groups()
            if kind == "begin":
                stack.append(env)
            else:
                assert stack and stack.pop() == env
        assert not stack
        labels = re.findall(r"\\label\{([^}]+)\}", text)
        assert len(labels) == len(set(labels))
        math_ok = text.count(r"\(") == text.count(r"\)") and text.count(r"\[") == text.count(r"\]")
        assert math_ok
        result.append(dict(file=name, lines=len(text.splitlines()), labels=labels,
                           environments_balanced=True, math_delimiters_balanced=math_ok))
    return result


def run(records: Path):
    edges, symbolic = sparse_controls()
    result = dict(
        credit="GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        scope="Bounded recomputations for originals 893–899 and the supporting seed construction. These are controls, not substitutes for the proofs.",
        affine_OR_gates=affine_or_gates(),
        projective_sign_controls=projective_sign_controls(),
        explicit_seed_controls=[seed_control(p, h) for p, h in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2))],
        replica_factors=replica_factors(), sparse_edge_controls=edges,
        static_checks=static_checks(records), sparse_symbolic_checks=symbolic,
        closed_utc=datetime.now(timezone.utc).isoformat())
    resources = {"disk_available_bytes": shutil.disk_usage(records).free}
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        for line in meminfo.read_text().splitlines():
            key, value = line.split(":", 1)
            if key in ("MemTotal", "MemAvailable"):
                resources[key] = int(value.split()[0])*1024
    result["resources"] = resources
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=Path, default=Path(__file__).resolve().parents[1]/"records")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--compare", type=Path)
    args = parser.parse_args()
    result = run(args.records)
    if args.compare:
        old = json.loads(args.compare.read_text())
        keys = ("affine_OR_gates", "projective_sign_controls", "explicit_seed_controls",
                "replica_factors", "sparse_edge_controls", "static_checks", "sparse_symbolic_checks")
        for key in keys:
            assert result[key] == old[key], f"Replay differs in {key}"
        result["comparison"] = {"against": str(args.compare.resolve()), "all_selected_payloads_equal": True}
    encoded = json.dumps(result, indent=2, ensure_ascii=False)+"\n"
    if args.output:
        # Exclusive creation prevents accidental destruction of retained output.
        with args.output.open("x") as stream:
            stream.write(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
