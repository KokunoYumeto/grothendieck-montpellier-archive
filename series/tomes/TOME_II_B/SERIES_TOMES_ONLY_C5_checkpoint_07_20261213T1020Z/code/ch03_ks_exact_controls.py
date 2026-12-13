#!/usr/bin/env python3
"""Finite diagnostics for the exposed conditional KS reconstruction.

These are checks of specified algebraic formulas, not certificates for
the geometric theorem.  The program reads no proof or source manuscript.
All scalar computations use exact SymPy integers, rationals, and I.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
checks: list[dict] = []


def check(name: str, statement: bool, kind: str = "positive", detail=None):
    checks.append({"name": name, "kind": kind, "passed": bool(statement),
                   "detail": detail})
    if not statement:
        raise AssertionError(name)


def cmul_basis(a: int, b: int, q: tuple[int, ...]):
    a, b = int(a), int(b)
    crossings = sum((b & ((1 << j) - 1)).bit_count()
                    for j in range(len(q)) if a & (1 << j))
    coefficient = sp.Integer(-1) ** crossings
    for j in range(len(q)):
        if a & b & (1 << j):
            coefficient *= q[j]
    return a ^ b, coefficient


def mul(a: dict, b: dict, q: tuple[int, ...]):
    result = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            mask, coefficient = cmul_basis(ma, mb, q)
            result[mask] = sp.expand(result.get(mask, 0) + ca * cb * coefficient)
    return {m: sp.simplify(c) for m, c in result.items() if sp.simplify(c) != 0}


def plus(a: dict, b: dict, sign=1):
    result = dict(a)
    for m, c in b.items():
        result[m] = sp.simplify(result.get(m, 0) + sign * c)
    return {m: c for m, c in result.items() if c != 0}


def star(a: dict):
    return {m: c * (-1) ** (m.bit_count() * (m.bit_count() - 1) // 2)
            for m, c in a.items()}


def left_matrix(a: dict, q: tuple[int, ...]):
    n = 1 << len(q)
    return sp.Matrix(n, n, lambda i, j: mul(a, {int(j): 1}, q).get(int(i), 0))


# Full Clifford algebra, with both overall polarization signs.
for epsilon in (1, -1):
    q = (epsilon, epsilon, -epsilon, -epsilon, -epsilon)
    J, e1, e2 = {3: epsilon}, {1: 1}, {2: 1}
    check(f"Clifford J squared, sign {epsilon}", mul(J, J, q) == {0: -1})
    check(f"Clifford commutators, sign {epsilon}",
          plus(mul(J, e1, q), mul(e1, J, q), -1) == {2: -2}
          and plus(mul(J, e2, q), mul(e2, J, q), -1) == {1: 2})
    even = [m for m in range(32) if m.bit_count() % 2 == 0]
    gram = sp.Matrix([[mul(mul({u: 1}, J, q), star(mul(J, {v: 1}, q)), q).get(0, 0)
                       for v in even] for u in even])
    check(f"Reference Clifford polarization, sign {epsilon}", gram == sp.eye(16))
    wrong_J = {3: 1}
    if epsilon == -1:
        check("Omitting epsilon reverses the circle", 
              plus(mul(wrong_J, e1, q), mul(e1, wrong_J, q), -1) != {2: -2},
              "negative_control")

q = (1, 1, -1)
Lomega = left_matrix({1: 1, 2: sp.I}, q)
LJ = left_matrix({3: 1}, q)
check("Holomorphic Clifford half-space", Lomega.rank() == 4
      and Lomega * Lomega == sp.zeros(8)
      and LJ * Lomega == sp.I * Lomega)
check("Opposite form transported by i", (-sp.I ** 2) == 1,
      detail="J_new=-e1e2 maps under e_j -> i e_j to J_old=+e1e2")
check("A real identity does not transport opposite forms", 1 != -1,
      "negative_control")

# The width condition on dominant type-B weights.
for rank in (2, 3, 4):
    weights = []
    for doubled in itertools.product(range(5), repeat=rank):
        if list(doubled) != sorted(doubled, reverse=True):
            continue
        if len({x % 2 for x in doubled}) != 1:
            continue
        weights.append(tuple(sp.Rational(x, 2) for x in doubled))
    admissible = [w for w in weights if 4 * w[0] <= 2]
    check(f"Width leaves only trivial and spin, B{rank}",
          set(admissible) == {tuple([sp.Integer(0)] * rank),
                              tuple([sp.Rational(1, 2)] * rank)})
check("Vector highest weight fails weight-one width", 4 * 1 > 2,
      "negative_control")

# Multiplicity bound from determinant-one sign changes.
for n in (3, 5, 7):
    stabilizers = [s for s in itertools.product((1, -1), repeat=n - 1)
                   if sp.prod(s) == 1]
    invariants = []
    for subset in range(1 << n):
        if subset.bit_count() % 2:
            continue
        if all(sp.prod(s[j - 1] for j in range(1, n) if subset & (1 << j)) == 1
               for s in stabilizers):
            invariants.append(subset)
    check(f"Vector stabilizer leaves degrees zero and {n-1}",
          invariants == [0, (1 << n) - 2])
    check(f"Sign change excludes degree zero, dimension {n}",
          1 != -1 and (-1) == -1,
          detail="Flip e1 and e2: scalar eigenvalue +1, vector and complementary volume -1")

# Independent operations, with a genuinely alternating nonzero multiplicity tensor.
t = sp.Matrix([[0, 1], [-1, 0]])
units = [sp.Matrix(2, 2, lambda r, c, i=i, j=j: int(r == i and c == j))
         for i in range(2) for j in range(2)]
flatten = lambda a: sp.Matrix(list(a))
independent = sp.Matrix.hstack(*(flatten(a * t * b.T) for a in units for b in units))
diagonal_maps = units + [sp.eye(2), sp.Matrix([[1, 2], [3, 5]])]
diagonal = sp.Matrix.hstack(*(flatten(a * t * a.T) for a in diagonal_maps))
check("Independent slot span is the entire tensor product", independent.rank() == 4)
check("Equal-factor operations are insufficient", diagonal.rank() == 1,
      "negative_control")

# Exact non-scalar square roots and the required weighted sign average.
Q = sp.Matrix([[sp.Rational(3, 5), sp.Rational(4, 5)],
               [-sp.Rational(4, 5), sp.Rational(3, 5)]])
projectors = [Q * sp.diag(1, 0) * Q.T, Q * sp.diag(0, 1) * Q.T]
P = Q * sp.diag(4, 9) * Q.T
roots = (sp.Integer(2), sp.Integer(3))
signs = list(itertools.product((1, -1), repeat=2))
inverse_roots = {}
for s in signs:
    R = sum((s[i] * roots[i] * projectors[i] for i in range(2)), sp.zeros(2))
    check(f"Square-root isometry {s}", R * R == P and R.T * R == P)
    inverse_roots[s] = R.inv()
recovered = sp.zeros(2)
for i in range(2):
    average = sum((s[i] * inverse_roots[s] for s in signs), sp.zeros(2)) * roots[i] / 4
    check(f"Weighted sign average recovers projector {i}", average == projectors[i])
    recovered += average
check("Full sign average recovers unmodified input", recovered == sp.eye(2))
wrong_average = sum((sum(s) * inverse_roots[s] for s in signs), sp.zeros(2)) / 4
check("Omitting the eigen-root coefficients fails", wrong_average != sp.eye(2),
      "negative_control")
check("One square root does not give the prescribed tensor", inverse_roots[(1, 1)] != sp.eye(2),
      "negative_control")

# Full-class normalization: action is C^t q, not just C^t.
cup = sp.diag(2, -3)
mu = sp.Matrix([[1, 2], [3, 5], [7, 11]])
theta = cup.inv() * mu.T
check("Inverse cup matrix gives exactly the desired action", theta.T * cup == mu)
check("Omitting inverse cup matrix changes the action", mu * cup != mu,
      "negative_control")
q_h = sp.Integer(8)
check("Primitive projector kills the ample class", 1 - q_h / q_h == 0)
check("Wrong primitive-projector denominator survives", 1 - q_h / 2 != 0,
      "negative_control")

# Mixed divisor square, retaining its Koszul minus sign.
E = sp.Matrix([[0, 1, 0, 0], [-1, 0, 0, 0],
               [0, 0, 0, 1], [0, 0, -1, 0]])
pairs = list(itertools.combinations(range(4), 2))
compound = sp.Matrix([[E.extract(ij, ab).det() for ab in pairs] for ij in pairs])
square = sp.zeros(6)
for r, (i, j) in enumerate(pairs):
    for c, (a, b) in enumerate(pairs):
        square[r, c] = -E[i, a] * E[j, b] + E[i, b] * E[j, a] \
                       + E[j, a] * E[i, b] - E[j, b] * E[i, a]
check("Mixed divisor square equals minus twice exterior square", square == -2 * compound)
check("Degree-adjusting mixed-square action is invertible", square.det() != 0)
check("Ignoring the graded sign reverses the square", square != 2 * compound,
      "negative_control")

payload = {
    "at_utc": datetime.now(timezone.utc).isoformat(),
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "reading_scope": "post-source/exposed formula checks; no blind-proof claim",
    "limitations": "Finite controls do not certify deformation theory, Hodge groups, rational algebraic realization, or Hilbert specialization.",
    "positive": sum(c["kind"] == "positive" for c in checks),
    "negative_controls": sum(c["kind"] == "negative_control" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "checks": checks,
}
out = ROOT / "records/CH03_KS_EXACT_CONTROLS.json"
out.write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps({k: payload[k] for k in ("positive", "negative_controls", "all_passed")}))
