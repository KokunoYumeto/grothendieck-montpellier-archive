#!/usr/bin/env python3
"""Operator-transport repair, checked in exterior models of mixed dimensions.

This imports only elementary exact exterior arithmetic and the trace-adjoint
solver from the independently saved odd-shift obstruction checker.
"""
from functools import lru_cache
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
from odd_shift_trace_obstruction_checks import (
    add, basis, linear, mul, scale, solve_left_adjoint, substitute
)


def parity_sign(k):
    return -1 if k % 2 else 1


def homogeneous_degree(a):
    degrees = {m.bit_count() for m in a}
    if not degrees:
        return None
    assert len(degrees) == 1
    return next(iter(degrees))


def shift(a, places):
    return {m << places: c for m, c in a.items()}


@lru_cache(None)
def p2_push(d, e):
    pull = {m: basis(m << d) for m in range(1 << e)}
    return solve_left_adjoint(pull, e, d + e)


@lru_cache(None)
def p13_push(d, e, f):
    low = (1 << d) - 1
    pull = {m: basis((m & low) | ((m >> d) << (d + e)))
            for m in range(1 << (d + f))}
    return solve_left_adjoint(pull, d + f, d + e + f)


@lru_cache(None)
def diagonal(d):
    images = [basis(1 << j) for _ in range(2) for j in range(d)]
    pull = {m: substitute(basis(m), images) for m in range(1 << (2 * d))}
    return solve_left_adjoint(pull, 2 * d, d)[0]


def old_action(k, a, d, e):
    return linear(p2_push(d, e), mul(k, a))


def normalized_action(k, a, d, e):
    # Apply source parity to each input component, including inhomogeneous ones.
    changed = {m: c * parity_sign(d * m.bit_count()) for m, c in a.items()}
    return old_action(k, changed, d, e)


def old_convolution(later, earlier, d, e, f):
    return linear(p13_push(d, e, f), mul(shift(later, d), earlier))


def diamond(later, earlier, d, e, f):
    if not earlier or not later:
        return {}
    r = homogeneous_degree(earlier) - d
    return scale(parity_sign(e * r + d * f),
                 old_convolution(later, earlier, d, e, f))


def operator(k, d, e):
    return {m: normalized_action(k, basis(m), d, e) for m in range(1 << d)}


def compose_operators(later, earlier):
    return {m: linear(later, a) for m, a in earlier.items()}


def swap(k, d, e):
    images = ([basis(1 << (e + i)) for i in range(d)]
              + [basis(1 << j) for j in range(e)])
    return substitute(k, images)


def dagger_kernel(k, d, e):
    if not k:
        return {}
    r = homogeneous_degree(k) - d
    t = r + d - e
    swapped = swap(k, d, e)
    low = (1 << e) - 1
    return {m: c * parity_sign(r + e + t * (m & low).bit_count())
            for m, c in swapped.items()}


def main():
    dims = range(3)
    composition_cases = 0
    dagger_cases = 0
    iso_cases = 0
    unit_cases = 0

    for d, e in itertools.product(dims, repeat=2):
        matrix_entries = set()
        for m in range(1 << (d + e)):
            k = basis(m)
            op = operator(k, d, e)
            entries = [(a, b, c) for a, v in op.items() for b, c in v.items()]
            assert len(entries) == 1
            a, b, c = entries[0]
            assert c in (1, -1)
            assert (a, b) not in matrix_entries
            matrix_entries.add((a, b))
            iso_cases += 1

            actual_adjoint = solve_left_adjoint(op, d, e)
            proposed_adjoint = operator(dagger_kernel(k, d, e), e, d)
            assert actual_adjoint == proposed_adjoint
            dagger_cases += 1

            assert diamond(diagonal(e), k, d, e, e) == k
            assert diamond(k, diagonal(d), d, d, e) == k
            unit_cases += 2
        assert len(matrix_entries) == (1 << (d + e))

    for d, e, f in itertools.product(dims, repeat=3):
        for km in range(1 << (d + e)):
            k = basis(km)
            kop = operator(k, d, e)
            for lm in range(1 << (e + f)):
                l = basis(lm)
                lop = operator(l, e, f)
                transported = compose_operators(lop, kop)
                actual = operator(diamond(l, k, d, e, f), d, f)
                assert actual == transported
                composition_cases += 1

    # Direct small odd-model associativity control, without relying only on
    # already checked operator transport.
    all_odd_associators = True
    for i, j, k in itertools.product(range(4), repeat=3):
        earlier, middle, later = basis(i), basis(j), basis(k)
        left = diamond(diamond(later, middle, 1, 1, 1), earlier, 1, 1, 1)
        right = diamond(later, diamond(middle, earlier, 1, 1, 1), 1, 1, 1)
        all_odd_associators = all_odd_associators and left == right
    assert all_odd_associators

    # Omitted-factor controls at the exact same perfect odd model.
    delta = diagonal(1)
    x = basis(1)
    no_action_parity_fails = old_action(delta, x, 1, 1) != x
    no_composition_factor_fails = (
        operator(old_convolution(delta, delta, 1, 1, 1), 1, 1)
        != compose_operators(operator(delta, 1, 1), operator(delta, 1, 1))
    )
    transpose_control = None
    for d, e in itertools.product(dims, repeat=2):
        for m in range(1 << (d + e)):
            k = basis(m)
            adj = solve_left_adjoint(operator(k, d, e), d, e)
            naive = operator(swap(k, d, e), e, d)
            if adj != naive:
                transpose_control = {"d_X": d, "d_Y": e, "kernel_mask": m}
                break
        if transpose_control:
            break
    assert no_action_parity_fails and no_composition_factor_fails
    assert transpose_control is not None

    report = {
        "scope": "Finite-dimensional perfect graded Frobenius algebras with "
                 "ordinary tensor traces; operator-transport normalization",
        "dimensions_checked": [0, 1, 2],
        "kernel_basis_isomorphism_cases": iso_cases,
        "composition_basis_pair_cases": composition_cases,
        "trace_adjoint_transpose_basis_cases": dagger_cases,
        "two_sided_unit_cases": unit_cases,
        "all_64_direct_odd_basis_associators_passed": all_odd_associators,
        "negative_controls": {
            "omit_source_parity_in_action_fails": no_action_parity_fails,
            "omit_composition_normalization_fails": no_composition_factor_fails,
            "naive_flip_is_not_operator_trace_adjoint_witness": transpose_control,
        },
        "result": "All positive checks passed; all three omitted-normalization controls failed.",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "imported_code_sha256": hashlib.sha256(
            Path(__file__).with_name("odd_shift_trace_obstruction_checks.py").read_bytes()
        ).hexdigest(),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

