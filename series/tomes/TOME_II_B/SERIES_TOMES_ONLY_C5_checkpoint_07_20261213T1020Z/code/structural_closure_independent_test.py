#!/usr/bin/env python3
"""Exact exterior-algebra controls for the independent closure derivation.

This checks its explicit examples, not the general kernel-calculus theorem.
Only Python's standard library is used.
"""

from fractions import Fraction
import json
from pathlib import Path


def clean(v):
    return {m: Fraction(c) for m, c in v.items() if c}


def add(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) + c
    return clean(out)


def scale(c, a):
    return clean({m: c * x for m, x in a.items()})


def wedge(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            if ma & mb:
                continue
            inversions = sum(
                (mb & ((1 << i) - 1)).bit_count()
                for i in range(ma.bit_length()) if ma & (1 << i)
            )
            m = ma | mb
            out[m] = out.get(m, 0) + ((-1) ** inversions) * ca * cb
    return clean(out)


def generator(i):
    return {1 << i: Fraction(1)}


def rank(vectors):
    if not vectors:
        return 0
    masks = sorted(set().union(*(v.keys() for v in vectors)))
    rows = [[Fraction(v.get(m, 0)) for v in vectors] for m in masks]
    pivot_row = 0
    for column in range(len(vectors)):
        pivot = next((r for r in range(pivot_row, len(rows))
                      if rows[r][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        z = rows[pivot_row][column]
        rows[pivot_row] = [x / z for x in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][column]:
                z = rows[r][column]
                rows[r] = [x - z * y for x, y in
                           zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def in_span(v, basis):
    return rank(basis + [v]) == rank(basis)


def closure_failures(basis):
    return [(i, j) for i, a in enumerate(basis) for j, b in enumerate(basis)
            if not in_span(wedge(a, b), basis)]


def trace(v, dimension=8):
    return v.get((1 << dimension) - 1, Fraction(0))


def first_factor_pushforward(v, dimension=8):
    full = (1 << dimension) - 1
    out = {}
    for mask, coefficient in v.items():
        if mask & full == full:
            result = mask >> dimension
            out[result] = out.get(result, 0) + coefficient
    return clean(out)


def display(v):
    names = ('u', 'a', 'b', 'c', 'd', 'e', 'f', 'g')
    return {
        '*'.join(names[i] for i in range(8) if mask & (1 << i)) or '1': str(c)
        for mask, c in sorted(v.items())
    }


one = {0: Fraction(1)}
u, a, b, c, d, e = (generator(i) for i in range(6))
even_seed = wedge(a, b)
odd_seed = wedge(wedge(c, d), e)
s = add(even_seed, odd_seed)
s2 = wedge(s, s)
su = wedge(s, u)
us = wedge(u, s)
normal = [one, u, s, su, s2, wedge(s2, u)]

assert rank(normal) == 6
assert rank(normal + [us]) == 7
assert not in_span(us, normal)
assert in_span(su, normal)
assert not wedge(s2, s)
assert all(trace(v) == 0 for v in normal)
assert all(mask < (1 << 6) for v in normal for mask in v)
kernel_left_normal = [one, u, s, us, s2, wedge(u, s2)]
assert rank(kernel_left_normal) == 6
assert rank(kernel_left_normal + [su]) == 7
assert not in_span(su, kernel_left_normal)
assert in_span(us, kernel_left_normal)

even_case = [one, s, s2]
homogeneous_case = [one, u, even_seed, odd_seed,
                    wedge(even_seed, u), wedge(odd_seed, u),
                    wedge(even_seed, odd_seed),
                    wedge(wedge(even_seed, odd_seed), u)]
assert not closure_failures(even_case)
assert rank(homogeneous_case) == 8
assert not closure_failures(homogeneous_case)
assert in_span(us, homogeneous_case)
assert not in_span(even_seed, even_case)
assert not in_span(odd_seed, even_case)

# The diagonal on a real eight-dimensional torus, in two ordered factors.
diagonal = one
for i in range(8):
    diagonal = wedge(diagonal,
                     add(generator(i), scale(-1, generator(i + 8))))
assert len(diagonal) == 256
assert first_factor_pushforward(diagonal) == one
assert not wedge(diagonal, diagonal)
assert not in_span(diagonal, [one])

result = {
    'status': 'PASS',
    'arithmetic': 'exact rational exterior algebra and Gaussian elimination',
    'geometric_model': 'rational Betti cohomology of X=E^4',
    'top_degree': 8,
    'seed_support_dimension': 6,
    'odd_C_inhomogeneous_seed_control': {
        'normal_form_dimension': rank(normal),
        'dimension_after_adjoining_u_times_s': rank(normal + [us]),
        'u_times_s_in_normal_form': in_span(us, normal),
        's_times_u_in_normal_form': in_span(su, normal),
        'u_times_s': display(us),
        's_times_u': display(su),
        'all_normal_form_traces_zero': all(trace(v) == 0 for v in normal),
        'failure_pairs_in_six_element_basis': closure_failures(normal),
    },
    'even_C_arbitrary_seed_control': {
        'dimension': rank(even_case),
        'algebra_closed': not closure_failures(even_case),
        'contains_even_seed_component': in_span(even_seed, even_case),
        'contains_odd_seed_component': in_span(odd_seed, even_case),
    },
    'kernel_left_counterexample_control': {
        'normal_form_dimension': rank(kernel_left_normal),
        'dimension_after_adjoining_s_times_u': rank(kernel_left_normal + [su]),
        'u_times_s_in_normal_form': in_span(us, kernel_left_normal),
        's_times_u_in_normal_form': in_span(su, kernel_left_normal),
    },
    'graded_C_homogeneous_seeds_control': {
        'dimension': rank(homogeneous_case),
        'algebra_closed': not closure_failures(homogeneous_case),
        'contains_u_times_s': in_span(us, homogeneous_case),
    },
    'diagonal_control': {
        'terms': len(diagonal),
        'first_factor_integral_is_one': first_factor_pushforward(diagonal) == one,
        'square_is_zero': not wedge(diagonal, diagonal),
        'belongs_to_constant_subtheory': in_span(diagonal, [one]),
    },
}
output = Path(__file__).resolve().parents[1] / 'records' / 'STRUCTURAL_CLOSURE_INDEPENDENT_TEST.json'
output.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
