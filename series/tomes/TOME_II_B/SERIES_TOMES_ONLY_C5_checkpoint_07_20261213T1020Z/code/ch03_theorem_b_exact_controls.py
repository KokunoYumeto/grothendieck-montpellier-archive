#!/usr/bin/env python3
"""Exact parity, controlled-tree and exterior-module elimination controls.

No numerical Chow computation and no attempt to evaluate the enormous
uniform bound for a realistic cohomology table is made.
"""
from __future__ import annotations

from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

import sympy as sp


def small_bad_tree_height(t, d):
    nodes = 0

    def candidates(t, bound, prefix=()):
        if t == 0:
            yield prefix
            return
        for j in range(bound + 1):
            yield from candidates(t - 1, bound - j, prefix + (j,))

    def extend(history):
        nonlocal nodes
        nodes += 1
        best = len(history)
        for alpha in candidates(t, d * 2 ** len(history)):
            if any(all(a <= b for a, b in zip(old, alpha)) for old in history):
                continue
            best = max(best, extend(history + (alpha,)))
        return best

    return extend(()), nodes


def exterior_product(left, right, odd_count):
    if left & right:
        return None, 0
    inversions = sum(bool(left & (1 << i)) and bool(right & (1 << j))
                     for i in range(odd_count) for j in range(i))
    return left | right, (-1) ** inversions


def module_elimination(even_variables, relations, odd_count,
                       retained_even, retained_odd_count):
    """Use linear z encoding plus all quadratic z-products, then eliminate."""
    z = sp.symbols(f"z0:{2 ** odd_count}")
    module_generators = []
    for relation in relations:
        for left in range(2 ** odd_count):
            encoded = 0
            for right, coefficient in relation.items():
                mask, sign = exterior_product(left, right, odd_count)
                if sign:
                    encoded += sign * coefficient * z[mask]
            if encoded:
                module_generators.append(sp.expand(encoded))
    square_zero = [z[i] * z[j] for i in range(len(z)) for j in range(i, len(z))]
    retained_masks = list(range(2 ** retained_odd_count))
    hidden_z = [z[i] for i in range(len(z)) if i not in retained_masks]
    keep_z = [z[i] for i in retained_masks]
    hidden_even = [x for x in even_variables if x not in retained_even]
    variables = hidden_even + hidden_z + list(retained_even) + keep_z
    basis = sp.groebner(module_generators + square_zero, *variables, order="lex")
    forbidden = set(hidden_even + hidden_z)
    linear_retained = []
    for polynomial in basis.polys:
        expression = polynomial.as_expr()
        if expression.free_symbols & forbidden:
            continue
        zdegrees = {sum(monomial) for monomial, coefficient
                    in sp.Poly(expression, *z).terms() if coefficient}
        if zdegrees == {1}:
            linear_retained.append(sp.expand(expression))
    return linear_retained, z, [p.as_expr() for p in basis.polys]


def main():
    positives = []
    negatives = []
    details = []

    def check(name, passed, negative=False, detail=None):
        assert passed, name
        (negatives if negative else positives).append(name)
        if detail is not None:
            details.append({"check": name, "detail": detail})

    parity_cases = 0
    for u in range(4):
        for v in range(4):
            if u + v == 0:
                continue
            for q in range(1, 5):
                even = odd = 0
                for m in range(1, q + 1):
                    for word in product(range(u + v), repeat=m):
                        if sum(letter >= u for letter in word) % 2:
                            odd += 1
                        else:
                            even += 1
                total = sum((u + v) ** m for m in range(1, q + 1))
                difference = sum((u - v) ** m for m in range(1, q + 1))
                assert 2 * even == total + difference
                assert 2 * odd == total - difference
                parity_cases += 1
    check("Parity dimensions equal the M0/M1 formulas in all finite cases", True,
          detail={"tested_u_v_q_cases": parity_cases, "range_u_v": [0, 3], "range_q": [1, 4]})
    check("Replacing u-v by its absolute value corrupts odd word counts",
          ((0 + 1) - (0 - 1)) // 2 == 1 and
          ((0 + 1) - abs(0 - 1)) // 2 == 0, negative=True)

    for d in range(1, 6):
        height, nodes = small_bad_tree_height(1, d)
        check(f"Controlled bad-sequence height L(1,{d}) is {d+1}", height == d + 1,
              detail={"height": height, "enumerated_nodes": nodes})
    height, nodes = small_bad_tree_height(2, 1)
    check("Controlled bad-sequence height L(2,1) is 4", height == 4,
          detail={"height": height, "enumerated_nodes": nodes})
    growing = [(i, 0) for i in range(10)]
    correct_bad = all(not all(a <= b for a, b in zip(growing[j], growing[i]))
                      for i in range(len(growing)) for j in range(i))
    reversed_bad = all(not all(a <= b for a, b in zip(growing[i], growing[j]))
                       for i in range(len(growing)) for j in range(i))
    check("Reversing the divisibility comparison falsely admits a growing path",
          reversed_bad and not correct_bad, negative=True)

    x, t = sp.symbols("x t")
    # Odd bit 0 is theta (retained), bit 1 is eta (eliminated).
    orbit_relations = [{0: x - t}, {1: 1, 2: -t}]
    linear, z, basis = module_elimination([x, t], orbit_relations, 2, [x], 1)
    check("Schematic map x->t, theta->t*eta has zero retained kernel", linear == [],
          detail={"linear_retained_basis": [str(g) for g in linear],
                  "full_Groebner_basis_size": len(basis)})
    body_linear, z, basis = module_elimination([x, t], orbit_relations + [{2: 1}], 2, [x], 1)
    check("Replacing the target by its even body falsely kills theta",
          body_linear == [z[1]], negative=True,
          detail={"spurious_linear_retained_basis": [str(g) for g in body_linear]})

    linear, z, basis = module_elimination([x], [{1: x, 2: 1}], 2, [x], 1)
    check("Ideal(x*theta+eta) has zero intersection with Q[x] exterior(theta)", linear == [],
          detail={"linear_retained_basis": [str(g) for g in linear]})
    linear, z, basis = module_elimination([x], [{1: x}, {2: 1, 1: -1}], 2, [x], 1)
    check("Ideal(x*theta,eta-theta) eliminates to the ideal(x*theta)", linear == [x * z[1]],
          detail={"linear_retained_basis": [str(g) for g in linear]})

    # A pure odd monomial theta of weight q has encoding degree one but
    # nonzero V-arity; the exterior contribution M1 is indispensable locally.
    q, D, M1 = 3, 1, 1
    check("Dropping M1 loses the arity of a pure odd monomial",
          q * (D - 1) == 0 and q * (D - 1 + M1) == q, negative=True)
    check("A module coefficient degree D-1 plus an odd subset has the stated bound",
          all(q0 * (D0 - 1 + m0) >= q0 * (d0 + j0)
              for q0 in range(1, 5) for D0 in range(1, 5) for m0 in range(4)
              for d0 in range(D0) for j0 in range(m0 + 1)))

    output = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "integer tree enumeration and exact rational polynomial Groebner bases",
        "sympy_version": sp.__version__,
        "positive_count": len(positives), "negative_count": len(negatives),
        "positive": positives, "negative": negatives, "details": details,
        "all_expected_outcomes_verified": True,
        "limits": ["No Chow-group computation", "No realistic B value evaluated",
                   "Finite tests supplement the written general proof"],
    }
    target = Path(__file__).resolve().parents[1] / "records/CH03_THEOREM_B_EXACT_CONTROLS.json"
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(target), "positive_count": len(positives),
                      "negative_count": len(negatives), "all_expected_outcomes_verified": True}))


if __name__ == "__main__":
    main()
