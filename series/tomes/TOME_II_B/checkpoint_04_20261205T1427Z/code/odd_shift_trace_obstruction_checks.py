#!/usr/bin/env python3
"""Exact obstruction to the unchanged kernel conventions in odd trace dimension.

No imported theorem checker or inherited proof is used.  Every pushforward here
is solved from its defining left-test trace-adjoint equation over Fraction.
The exterior algebra is represented by bit masks in tensor-block order.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def add(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, Fraction(0)) + c
        if not out[m]:
            del out[m]
    return out


def scale(c, a):
    return {m: c * v for m, v in a.items() if c * v}


def mul(a, b):
    out = {}
    for u, cu in a.items():
        for v, cv in b.items():
            if u & v:
                continue
            inversions = sum((v & ((1 << j) - 1)).bit_count()
                             for j in range(u.bit_length()) if u & (1 << j))
            out = add(out, {u | v: cu * cv * (-1 if inversions % 2 else 1)})
    return out


def basis(m):
    return {m: Fraction(1)}


def linear(table, a):
    out = {}
    for m, c in a.items():
        out = add(out, scale(c, table[m]))
    return out


def substitute(a, generator_images):
    out = {}
    for m, c in a.items():
        term = {0: c}
        for j in range(len(generator_images)):
            if m & (1 << j):
                term = mul(term, generator_images[j])
        out = add(out, term)
    return out


def embed(a, d, blocks):
    images = [basis(1 << (d * target + j))
              for target in blocks for j in range(d)]
    return substitute(a, images)


def trace(a, number_of_generators):
    return a.get((1 << number_of_generators) - 1, Fraction(0))


def solve_left_adjoint(pull_table, output_generators, input_generators):
    """Solve k_out(b Q(a)) = k_in(P(b) a), using the signed pairing."""
    output_top = (1 << output_generators) - 1
    result = {}
    for a in range(1 << input_generators):
        qa = {}
        for b in range(1 << output_generators):
            t = trace(mul(pull_table[b], basis(a)), input_generators)
            if t:
                complement = output_top ^ b
                gram_entry = trace(mul(basis(b), basis(complement)),
                                   output_generators)
                assert gram_entry in (1, -1)
                qa[complement] = t / gram_entry
        result[a] = qa
    # Exhaustive verification of the defining equation, independent of later
    # convolution, action and expected-sign formulas.
    for a in range(1 << input_generators):
        for b in range(1 << output_generators):
            lhs = trace(mul(basis(b), result[a]), output_generators)
            rhs = trace(mul(pull_table[b], basis(a)), input_generators)
            assert lhs == rhs
    return result


class Model:
    def __init__(self, d):
        self.d = d
        self.p2_pull = {m: embed(basis(m), d, [1]) for m in range(1 << d)}
        self.p2_push = solve_left_adjoint(self.p2_pull, d, 2 * d)
        self.p13_pull = {m: embed(basis(m), d, [0, 2])
                         for m in range(1 << (2 * d))}
        self.p13_push = solve_left_adjoint(self.p13_pull, 2 * d, 3 * d)
        diagonal_images = [basis(1 << j) for _ in range(2) for j in range(d)]
        self.diagonal_pull = {
            m: substitute(basis(m), diagonal_images)
            for m in range(1 << (2 * d))
        }
        self.diagonal_push = solve_left_adjoint(self.diagonal_pull, 2 * d, d)
        self.delta = self.diagonal_push[0]

    def action(self, kernel, a):
        return linear(self.p2_push, mul(kernel, embed(a, self.d, [0])))

    def input_left_action(self, kernel, a):
        return linear(self.p2_push, mul(embed(a, self.d, [0]), kernel))

    def convolution(self, later, earlier):
        return linear(self.p13_push,
                      mul(embed(later, self.d, [1, 2]),
                          embed(earlier, self.d, [0, 1])))

    def swap(self, kernel):
        return embed(kernel, self.d, [1, 0])


def serial(a):
    return {str(k): str(v) for k, v in sorted(a.items())}


def matrix(table, output_order, input_order):
    return [[str(table[m].get(n, 0)) for m in input_order] for n in output_order]


def main():
    odd = Model(1)
    u, a, b, c = basis(0), basis(2), basis(1), basis(3)
    d = odd.delta
    basis_order = [0, 2, 1, 3]  # 1⊗1, 1⊗x, x⊗1, x⊗x
    expected_delta = add(a, scale(-1, b))
    right_associated = odd.convolution(b, odd.convolution(b, u))
    left_associated = odd.convolution(odd.convolution(b, b), u)
    odd_associative = 0
    odd_nonassociative = 0
    for i, j, k in itertools.product(range(4), repeat=3):
        earlier, middle, later = basis(i), basis(j), basis(k)
        left = odd.convolution(odd.convolution(later, middle), earlier)
        right = odd.convolution(later, odd.convolution(middle, earlier))
        if left == right:
            odd_associative += 1
        else:
            odd_nonassociative += 1

    even = Model(2)
    even_basis = [basis(m) for m in range(16)]
    even_units = all(even.convolution(even.delta, k) == k and
                     even.convolution(k, even.delta) == k for k in even_basis)
    even_actions = all(even.action(even.delta, basis(m)) == basis(m)
                       for m in range(4))
    even_associativity = all(
        even.convolution(even.convolution(later, middle), earlier)
        == even.convolution(later, even.convolution(middle, earlier))
        for earlier, middle, later in itertools.product(even_basis, repeat=3)
    )

    checks = [
        {"name": "odd_diagonal_solved_from_left_trace_adjoint", "passed": d == expected_delta},
        {"name": "odd_p2_sign_solved_from_pairings", "passed":
         odd.p2_push[1] == scale(-1, basis(0)) and odd.p2_push[3] == basis(1)},
        {"name": "odd_diagonal_kernel_left_action_is_parity", "passed":
         odd.action(d, basis(0)) == basis(0) and
         odd.action(d, basis(1)) == scale(-1, basis(1))},
        {"name": "odd_diagonal_input_left_action_is_identity", "passed":
         all(odd.input_left_action(d, basis(m)) == basis(m) for m in range(2))},
        {"name": "odd_diagonal_convolution_is_minus_diagonal", "passed":
         odd.convolution(d, d) == scale(-1, d)},
        {"name": "odd_explicit_associator_values", "passed":
         right_associated == u and left_associated == scale(-1, u)},
        {"name": "odd_trace_is_anti_invariant_under_swap", "passed":
         trace(odd.swap(c), 2) == -trace(c, 2) == -1},
        {"name": "even_dimension_all_basis_units", "passed": even_units},
        {"name": "even_dimension_all_basis_diagonal_actions", "passed": even_actions},
        {"name": "even_dimension_all_4096_basis_associativity_cases", "passed": even_associativity},
    ]
    failed_extension_claims = [
        {"name": "odd_swap_preserves_ordinary_product_trace",
         "claim_holds": trace(odd.swap(c), 2) == trace(c, 2)},
        {"name": "odd_unsigned_projection_base_change",
         "claim_holds": odd.p2_push[1] == basis(0)},
        {"name": "odd_diagonal_is_kernel_left_action_identity",
         "claim_holds": odd.action(d, basis(1)) == basis(1)},
        {"name": "odd_diagonal_is_later_left_convolution_unit",
         "claim_holds": odd.convolution(d, d) == d},
        {"name": "odd_later_left_convolution_is_associative",
         "claim_holds": right_associated == left_associated},
        {"name": "odd_action_represents_later_left_convolution",
         "claim_holds":
         odd.action(odd.convolution(d, d), basis(0))
         == odd.action(d, odd.action(d, basis(0)))},
    ]
    assert all(c["passed"] for c in checks)
    assert all(not c["claim_holds"] for c in failed_extension_claims)
    report = {
        "scope": "ordinary tensor traces, current left-test trace adjoints, "
                 "kernel-left action, unchanged later-left convolution",
        "field": "Q",
        "model": "Exterior algebra on d generators of degree 1, trace of top monomial 1",
        "pushforwards": "Solved and exhaustively verified from left-test trace adjoints",
        "basis_order_for_display": ["1⊗1", "1⊗x", "x⊗1", "x⊗x"],
        "odd_dimension": 1,
        "odd_projection_p2_matrix": matrix(odd.p2_push, [0, 1], basis_order),
        "odd_diagonal_push_matrix": matrix(odd.diagonal_push, basis_order, [0, 1]),
        "odd_diagonal": serial(d),
        "odd_delta_star_delta": serial(odd.convolution(d, d)),
        "odd_associator": {
            "u": serial(u), "b": serial(b),
            "b_star_b_star_u_right_associated": serial(right_associated),
            "b_star_b_star_u_left_associated": serial(left_associated),
        },
        "odd_basis_triples": {
            "associative": odd_associative, "nonassociative": odd_nonassociative,
            "total": 64,
        },
        "even_control_dimension": 2,
        "positive_checks": checks,
        "extension_claims_that_must_fail": failed_extension_claims,
        "result": "All positive checks passed; all six false odd-extension claims failed.",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

