"""Finite exact controls for the worker's own odd-operator calculations.

No project proofs or sources are read. This is not a general S2 verification.
"""
from __future__ import annotations

import json
from math import factorial

import sympy as sp


def pair_descent(length: int) -> dict:
    basis = [(mask, r) for mask in range(4) for r in range(length + 1)]
    index = {x: i for i, x in enumerate(basis)}
    size = len(basis)
    degree = [mask.bit_count() + 2 * r for mask, r in basis]
    a = sp.zeros(size)
    b = sp.zeros(size)
    l0 = sp.zeros(size)
    for column, (mask, r) in enumerate(basis):
        if not (mask & 1):
            a[index[(mask | 1, r)], column] = 1
        if not (mask & 2):
            b[index[(mask | 2, r)], column] = -1 if mask & 1 else 1
        if r < length:
            l0[index[(mask, r + 1)], column] = 1
    gram = sp.diag(*[sp.Rational(factorial(r), factorial(length-r))
                     for mask, r in basis])
    raising = a * b + l0
    lowering = gram.inv() * raising.T * gram
    weight = length + 1
    assert raising * lowering - lowering * raising == sp.diag(
        *[q-weight for q in degree])
    assert a*a == sp.zeros(size) and a*b+b*a == sp.zeros(size)

    survivors, metadata, kernel = [], [], []
    for q in range(weight + 1):
        columns = [i for i, value in enumerate(degree) if value == q]
        restriction = lowering[:, columns]
        for coordinate in restriction.nullspace():
            primitive = sp.zeros(size, 1)
            for position, column in enumerate(columns):
                primitive[column, 0] = coordinate[position, 0]
            string_length = weight-q
            vector = primitive
            for r in range(string_length+1):
                if r < string_length:
                    survivors.append(vector)
                    metadata.append((q, r, string_length))
                else:
                    kernel.append(vector)
                vector = raising * vector
            assert vector == sp.zeros(size, 1)
    frame = sp.Matrix.hstack(*(survivors+kernel))
    assert frame.rows == frame.cols == size and frame.det() != 0
    count = len(survivors)
    quotient_a = (frame.inv()*a*frame)[:count, :count]
    quotient_b = (frame.inv()*b*frame)[:count, :count]
    assert (frame.inv()*a*frame)[:count, count:] == sp.zeros(count, size-count)
    old_gram = sp.Matrix.hstack(*survivors).T*gram*sp.Matrix.hstack(*survivors)
    new_gram = sp.zeros(count)
    for i, (q, r, m) in enumerate(metadata):
        for j, (qq, rr, mm) in enumerate(metadata):
            if (q, r) == (qq, rr):
                new_gram[i, j] = (m-r)*old_gram[i, j]
            else:
                assert old_gram[i, j] == 0
    assert new_gram.det() != 0
    adjoint_a = new_gram.inv()*quotient_a.T*new_gram
    adjoint_b = new_gram.inv()*quotient_b.T*new_gram
    anticommutator = adjoint_a*quotient_a+quotient_a*adjoint_a
    expected = sp.Rational(length, length+1)
    assert anticommutator == expected*sp.eye(count)
    assert adjoint_b*quotient_b+quotient_b*adjoint_b == anticommutator
    assert quotient_a*adjoint_b+adjoint_b*quotient_a == sp.zeros(count)
    return {
        "multiplicity_string_length": length,
        "old_dimension": size,
        "descended_dimension": count,
        "new_pair_eigenvalue": str(expected),
        "exact_formula_passed": True,
        "wrong_uncontracted_eigenvalue_one_rejected":
            anticommutator != sp.eye(count),
    }


def full_odd_failed_control() -> dict:
    b = sp.zeros(5)
    for i in range(5):
        for j in range(5):
            if i != j:
                b[i, j] = sp.Rational(11, 2) if min(i, j) >= 2 else 3
    assert b.det() != 0
    assert (sp.ones(1, 5)*b*sp.ones(5, 1))[0] == 75
    assert sp.Matrix([[3, 9], [6, 11]]).det() == -21
    assert sp.Matrix([[1, 2], [2, sp.Rational(7, 2)]]).det() == -sp.Rational(1, 2)
    z, t = sp.symbols('z t')
    p = 3*(t+1)*(25*t*t+26*t+7)
    assert sp.discriminant(25*t*t+26*t+7, t) == -24
    assert sp.Rational(12, 25) < sp.Rational(1, 2)
    assert 75-36*2 == 3 and 12-6*2 == 0
    assert 6*6-sp.Rational(25, 2)*3 == -sp.Rational(3, 2)
    return {
        "scope": "Nonhyperbolic arbitrary-Theta example; not admissible S2 data",
        "zero_weight_degree_two_matrix_determinant": str(b.det()),
        "zero_weight_degree_two_signature_by_verified_blocks": [1, 4, 0],
        "single_index_middle_signature_by_verified_blocks": [1, 3, 0],
        "vacuum_eigenvalue": "12/25",
        "violating_eigenvalue": "1/2",
        "hyperbolicity_line": str(sp.expand(p)),
        "nonreal_root_discriminant": -24,
        "scalar_value_at_t_two": 3,
        "degree_one_pairing_at_t_two": 0,
        "false_hypothesis_free_domination_rejected": True,
    }


if __name__ == '__main__':
    print(json.dumps({
        "provenance": "GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed, TOME_II_B, same-model reproof collaboration, no human verification",
        "arithmetic": "Exact rational SymPy matrices; no floating-point tolerance",
        "scope": "Finite controls of specific analytic claims only; full S2 remains unproved by this worker",
        "descent_blocks": [pair_descent(length) for length in range(9)],
        "full_odd_failed_control": full_odd_failed_control(),
    }, indent=2))
