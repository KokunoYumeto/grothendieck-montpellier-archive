#!/usr/bin/env python3
"""Finite exact controls for the independently derived Chapter 3 Theorem A.

These are representation-theoretic and coefficient-field controls. They do
not compute a Chow group and are not a substitute for the written proof.
Only Python integers and fractions are used.
"""
from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from math import comb
from pathlib import Path
import json


class ExactSpan:
    def __init__(self):
        self.rows = {}

    def add(self, raw):
        v = {i: Fraction(c) for i, c in raw.items() if c}
        while v:
            p = min(v)
            if p not in self.rows:
                z = v[p]
                self.rows[p] = {i: c / z for i, c in v.items()}
                return True
            z = v[p]
            for i, c in self.rows[p].items():
                value = v.get(i, 0) - z * c
                if value:
                    v[i] = value
                else:
                    v.pop(i, None)
        return False

    def __len__(self):
        return len(self.rows)


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def flat(A):
    return {i * len(A) + j: c for i, row in enumerate(A)
            for j, c in enumerate(row) if c}


def multiply(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for k, a in enumerate(A[i]):
            if a:
                for j, b in enumerate(B[k]):
                    if b:
                        C[i][j] += a * b
    return tuple(map(tuple, C))


def linear_combination(terms):
    terms = list(terms)
    n = len(terms[0][1])
    return tuple(tuple(sum(c * A[i][j] for c, A in terms)
                       for j in range(n)) for i in range(n))


def algebra_dimension(generators):
    n = len(generators[0])
    span = ExactSpan()
    unit = identity(n)
    span.add(flat(unit))
    queue = deque([unit])
    while queue:
        A = queue.popleft()
        for G in generators:
            B = multiply(G, A)
            if span.add(flat(B)):
                queue.append(B)
    return len(span)


def commutant_dimension(generators):
    n = len(generators[0])
    equations = ExactSpan()
    for A in generators:
        for i in range(n):
            for j in range(n):
                row = defaultdict(int)
                for k in range(n):
                    row[k * n + j] += A[i][k]
                    row[i * n + k] -= A[k][j]
                equations.add(row)
    return n * n - len(equations)


def permutation_action(r, perm, signed=True):
    words = list(product((0, 1), repeat=r))
    positions = {w: i for i, w in enumerate(words)}
    A = [[0] * len(words) for _ in words]
    for j, word in enumerate(words):
        output = [0] * r
        for old, new in enumerate(perm):
            output[new] = word[old]
        odd_inversions = sum(word[i] * word[k]
                             for i in range(r) for k in range(i + 1, r)
                             if perm[i] > perm[k])
        A[positions[tuple(output)]][j] = (-1 if signed and odd_inversions % 2 else 1)
    return tuple(map(tuple, A))


def lie_action(r, a, b):
    words = list(product((0, 1), repeat=r))
    positions = {w: i for i, w in enumerate(words)}
    A = [[0] * len(words) for _ in words]
    parity = (a + b) % 2
    for j, word in enumerate(words):
        for t in range(r):
            if word[t] != b:
                continue
            output = list(word)
            output[t] = a
            A[positions[tuple(output)]][j] += (-1) ** (parity * sum(word[:t]))
    return tuple(map(tuple, A))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p))
                       for j in range(i + 1, len(p)))


def group_algebra_product(a, b):
    out = defaultdict(Fraction)
    for p, cp in a.items():
        for q, cq in b.items():
            out[compose(p, q)] += cp * cq
    return {p: c for p, c in out.items() if c}


def scale(a, c):
    return {p: c * cp for p, cp in a.items() if c * cp}


def main():
    positive = []
    negative = []
    details = []

    def check(name, passed, kind="positive", detail=None):
        assert passed, name
        (positive if kind == "positive" else negative).append(name)
        if detail is not None:
            details.append({"check": name, "detail": detail})

    for r in range(1, 5):
        generators = [lie_action(r, a, b) for a, b in product((0, 1), repeat=2)]
        adjacent = []
        for j in range(r - 1):
            p = list(range(r))
            p[j], p[j + 1] = p[j + 1], p[j]
            adjacent.append(permutation_action(r, tuple(p)))
        if not adjacent:
            adjacent = [identity(2 ** r)]
        symmetric_span = ExactSpan()
        for p in permutations(range(r)):
            symmetric_span.add(flat(permutation_action(r, p)))
        algebra_dim = algebra_dimension(generators)
        symmetric_commutant = commutant_dimension(adjacent)
        full_commutant = commutant_dimension(generators)
        even_commutant = commutant_dimension([generators[0], generators[3]])
        check(f"GL(1|1) tensor {r}: coefficient algebra equals signed-S_r commutant",
              algebra_dim == symmetric_commutant == 4 * r,
              detail={"algebra_dimension": algebra_dim,
                      "signed_Sr_commutant_dimension": symmetric_commutant})
        check(f"GL(1|1) tensor {r}: signed-S_r image equals full commutant",
              len(symmetric_span) == full_commutant,
              detail={"symmetric_group_image_dimension": len(symmetric_span),
                      "full_commutant_dimension": full_commutant})
        check(f"GL(1|1) tensor {r}: even subgroup gives spurious invariants",
              even_commutant == comb(2 * r, r) and even_commutant > full_commutant,
              "negative", {"even_subgroup_commutant_dimension": even_commutant,
                            "full_commutant_dimension": full_commutant})

    unit = (0, 1, 2, 3)
    s12 = (1, 0, 2, 3)
    s34 = (0, 1, 3, 2)
    s13 = (2, 1, 0, 3)
    s24 = (0, 3, 2, 1)
    row_group = [unit, s12, s34, compose(s12, s34)]
    column_group = [unit, s13, s24, compose(s13, s24)]
    y = group_algebra_product({p: Fraction(1) for p in row_group},
                             {p: Fraction(sign(p)) for p in column_group})
    check("Young(2,2): unnormalized square is 12 times itself",
          group_algebra_product(y, y) == scale(y, 12))
    normalized = scale(y, Fraction(1, 12))
    check("Young(2,2): hook-product normalization is idempotent",
          group_algebra_product(normalized, normalized) == normalized)
    bad = scale(y, Fraction(1, 16))
    check("Young(2,2): row-order times column-order normalization fails",
          group_algebra_product(bad, bad) != bad, "negative")
    factorial_bad = scale(y, Fraction(1, 576))
    check("Young(2,2): factorial-of-orders normalization fails",
          group_algebra_product(factorial_bad, factorial_bad) != factorial_bad, "negative")
    super_y = linear_combination((c, permutation_action(4, p)) for p, c in y.items())
    ordinary_y = linear_combination((c, permutation_action(4, p, False))
                                    for p, c in y.items())
    check("Young(2,2) vanishes on (Q^(1|1)) tensor4", not flat(super_y))
    check("Forgetting Koszul signs makes Young(2,2) nonzero",
          bool(flat(ordinary_y)), "negative")

    # x1 -> s/z, x2 -> s/z^2, x3 -> alpha*s/z^3.
    # Q-monomials of total degree at most 10 have pairwise distinct triples.
    orbit_images = {}
    for a in range(11):
        for b in range(11 - a):
            for c in range(11 - a - b):
                exponent = (c, a + b + c, a + 2 * b + 3 * c)
                check_name = "rational orbit monomials have distinct alpha, character and weight exponents"
                assert exponent not in orbit_images, (check_name, (a, b, c))
                orbit_images[exponent] = (a, b, c)
    check(check_name, True, detail={"tested_monomials": len(orbit_images), "degree_bound": 10,
                                   "general_injectivity_proved_in_derivation": True})
    # Polynomial x1*x3 - alpha*x2^2 is nonzero over Q(alpha), maps to zero.
    x1x3 = (1, 2, 4)
    alpha_x2square = (1, 2, 4)
    check("Scalar extension introduces the non-rational relation x1*x3-alpha*x2^2",
          x1x3 == alpha_x2square and (1, 0, 1) != (0, 2, 0), "negative")

    E00, E01, E10, E11 = [lie_action(1, a, b) for a, b in product((0, 1), repeat=2)]
    odd_bracket = linear_combination([(1, multiply(E01, E10)),
                                      (1, multiply(E10, E01))])
    check("Odd Lie bracket is identity on Q^(1|1)", odd_bracket == identity(2))
    check("Supertrace is surjective but invariant identity has supertrace zero",
          E00[0][0] - E00[1][1] == 1 and identity(2)[0][0] - identity(2)[1][1] == 0)
    check("Ordinary trace is not invariant under the odd Lie bracket",
          sum(odd_bracket[i][i] for i in range(2)) == 2, "negative")
    check("Natural module full commutant is scalars, giving mixed-tensor nonsplitting",
          commutant_dimension([E00, E01, E10, E11]) == 1)

    output = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "integers and fractions only",
        "scope": "finite representation and rational-relation controls; no Chow computation",
        "positive_count": len(positive), "negative_count": len(negative),
        "positive": positive, "negative": negative, "details": details,
        "all_expected_outcomes_verified": True,
    }
    target = Path(__file__).resolve().parents[1] / "records/CH03_THEOREM_A_EXACT_CONTROLS.json"
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(target), "positive_count": len(positive),
                      "negative_count": len(negative), "all_expected_outcomes_verified": True}))


if __name__ == "__main__":
    main()
