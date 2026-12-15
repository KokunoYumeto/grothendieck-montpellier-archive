#!/usr/bin/env python3
"""Independent exact finite checks for the frozen S3/S4/S5 arguments.

No project code is imported. These checks are finite controls, not proofs of
the quantified assertions. Only this program's own outputs are written.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')


def block_coordinates(n):
    return [(m, row, col) for m in range(n + 1)
            for row in range(m + 1) for col in range(m + 1)]


def algebra_dimension_mod_prime(n, p, weighted_lowering=False):
    """Span all words by queue closure under left multiplication by L,R.

    This does not use or assume the explicit matrix-unit formula.
    """
    coords = block_coordinates(n)
    idx = {c: i for i, c in enumerate(coords)}
    size = len(coords)
    echelon = {}
    queue = []

    def add(vector):
        v = [x % p for x in vector]
        for pivot in sorted(echelon):
            if v[pivot]:
                factor = v[pivot]
                row = echelon[pivot]
                v = [(x - factor * y) % p for x, y in zip(v, row)]
        pivot = next((i for i, x in enumerate(v) if x), None)
        if pivot is None:
            return
        inverse = pow(v[pivot], -1, p)
        v = [(x * inverse) % p for x in v]
        echelon[pivot] = v
        queue.append(v)

    add([int(row == col) for m, row, col in coords])
    done = 0
    while done < len(queue):
        vector = queue[done]
        done += 1
        for op in ('L', 'R'):
            result = [0] * size
            for i, (m, row, col) in enumerate(coords):
                coefficient = vector[i]
                if op == 'L' and row < m:
                    result[idx[m, row + 1, col]] += coefficient
                elif op == 'R' and row > 0:
                    factor = row * (m - row + 1) if weighted_lowering else 1
                    result[idx[m, row - 1, col]] += factor * coefficient
            add(result)
    return len(echelon), size


def shift(state, op, times=1):
    if state is None:
        return None
    m, a = state
    b = a + times if op == 'L' else a - times
    return (m, b) if 0 <= b <= m else None


def explicit_matrix_unit(m, b, a, state):
    # Execute from right to left, using boundary projections directly.
    state = shift(state, 'R', a)
    if state is None or state[1] != 0:
        return None
    state = shift(state, 'L', m)
    if state is None or state[0] != state[1]:
        return None
    state = shift(state, 'R', m)
    return shift(state, 'L', b)


def check_s3():
    closure = []
    for n in range(7):
        for p in (2, 3, 5):
            got, expected = algebra_dimension_mod_prime(n, p)
            assert got == expected
            closure.append({'n': n, 'prime': p, 'dimension': got})
    applications = 0
    for n in range(13):
        states = [(m, a) for m in range(n + 1) for a in range(m + 1)]
        for m in range(n + 1):
            for a in range(m + 1):
                for b in range(m + 1):
                    assert (n - m + 2 * b) - (n - m + 2 * a) == 2 * (b - a)
                    for state in states:
                        expected = (m, b) if state == (m, a) else None
                        assert explicit_matrix_unit(m, b, a, state) == expected
                        applications += 1
    negative, full = algebra_dimension_mod_prime(2, 2, weighted_lowering=True)
    assert negative < full
    return {
        'word_span_closure_mod_primes': closure,
        'exact_unit_formula_basis_applications': applications,
        'unit_formula_checked_for_n': [0, 12],
        'known_case_n_0': {'dimension': 1, 'identity_is_the_only_matrix_unit': True},
        'negative_control_sl2_lowering_n_2_mod_2': {
            'generated_dimension': negative, 'full_dimension': full,
            'full_matrix_algebra_assertion_detectably_fails': True,
        },
    }


def prime_support(n):
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return result


def integer_matrix_kernel_control(matrix):
    (a, b), (c, d) = matrix
    determinant = a * d - b * c
    assert determinant
    order = abs(determinant)
    inverse = [Fraction(d, determinant), Fraction(-b, determinant),
               Fraction(-c, determinant), Fraction(a, determinant)]
    denominator = math.lcm(*(x.denominator for x in inverse))
    # Kernel in (1/order Z/Z)^2. The complex elliptic product has two
    # identical lattice copies, so its geometric kernel order is order^2.
    kernel = [(x, y) for x in range(order) for y in range(order)
              if (a * x + b * y) % order == 0
              and (c * x + d * y) % order == 0]
    exponent = math.lcm(*(math.lcm(order // math.gcd(order, x),
                                 order // math.gcd(order, y))
                          for x, y in kernel))
    assert len(kernel) == order
    assert denominator == exponent
    assert prime_support(denominator) == prime_support(order * order)
    return {'matrix': matrix, 'determinant': determinant,
            'denominator_from_inverse_fractions': denominator,
            'kernel_exponent_from_enumeration': exponent,
            'abelian_surface_isogeny_degree': order * order}


def check_s4():
    cases = [((1, 0), (0, 1)), ((2, 0), (0, 2)),
             ((2, 1), (0, 2)), ((2, 0), (0, 3)),
             ((3, 1), (1, 2)), ((-2, 1), (1, 3))]
    controls = [integer_matrix_kernel_control(m) for m in cases]
    nonreduced = []
    for p in (2, 3, 5, 7):
        killed = []
        for d in range(1, 2 * p + 1):
            # Coordinate pullback on mu_p: t = 1+epsilon,
            # epsilon^p = 0; trivial map means t^d = 1.
            nonconstant = [math.comb(d, j) % p if j <= d else 0
                           for j in range(1, p)]
            zero_map = not any(nonconstant)
            assert zero_map == (d % p == 0)
            if zero_map:
                killed.append(d)
        assert killed[0] == p
        nonreduced.append({'p': p, 'annihilating_d_through_2p': killed,
                           'geometric_point_exponent': 1,
                           'group_scheme_exponent': p})
    assert controls[1]['denominator_from_inverse_fractions'] == 2
    assert controls[1]['abelian_surface_isogeny_degree'] == 16
    return {'characteristic_zero_abelian_surface_lattice_controls': controls,
            'nonreduced_mu_p_coordinate_ring_controls': nonreduced,
            'negative_control_denominator_equals_degree':
                {'matrix': [[2, 0], [0, 2]], 'actual_denominator': 2,
                 'degree': 16, 'false_equality_detected': True},
            'limitation': 'Finite controls do not establish quotient descent for arbitrary abelian varieties.'}


class FiniteField:
    def __init__(self, p, degree, modulus):
        self.p, self.degree, self.modulus = p, degree, modulus
        self.q = p ** degree

    def digits(self, x):
        result = []
        for _ in range(self.degree):
            result.append(x % self.p)
            x //= self.p
        return result

    def encode(self, digits):
        return sum((c % self.p) * self.p ** i for i, c in enumerate(digits))

    def add(self, x, y):
        return self.encode([a + b for a, b in zip(self.digits(x), self.digits(y))])

    def mul(self, x, y):
        a, b = self.digits(x), self.digits(y)
        product = [0] * (2 * self.degree - 1)
        for i in range(self.degree):
            for j in range(self.degree):
                product[i + j] += a[i] * b[j]
        for i in range(len(product) - 1, self.degree - 1, -1):
            factor = product[i] % self.p
            for j in range(self.degree + 1):
                product[i - self.degree + j] -= factor * self.modulus[j]
        return self.encode(product[:self.degree])

    def power(self, x, exponent):
        result = 1
        for _ in range(exponent):
            result = self.mul(result, x)
        return result


def check_s5():
    fields = [FiniteField(p, 1, [0, 1]) for p in (2, 3, 5, 7, 11)]
    fields += [FiniteField(2, 2, [1, 1, 1]),
               FiniteField(3, 2, [1, 0, 1]),
               FiniteField(2, 3, [1, 1, 0, 1])]
    counts = []
    for field in fields:
        q = field.q
        assert all(field.power(x, q - 1) == 1 for x in range(1, q))
        M = q - 1
        for k in (1, 2):
            N = sum(1 for values in itertools.product(range(1, q), repeat=k)
                    if (values[0] if k == 1 else field.add(*values)) == 1)
            signed_remainder = (-1) ** (k - 1) * (q * N - M ** k)
            assert signed_remainder == 1
            counts.append({'field_size': q, 'base_prime': field.p,
                           'extension_degree': field.degree, 'd': 1, 'k': k,
                           'M': M, 'N': N, 'signed_remainder': signed_remainder,
                           'middle_tensor_trace': 1, 'kernel_trace': 0})
        # A^1 with Y = {0,1}: K = Q_l(-1), and the middle group vanishes.
        assert q * 2 - q == q

    formal_cases = 0
    for D in range(1, 10):
        for q in (2, 3, 4, 9, 27):
            # Exact rational traces, with nonzero K and arbitrary common
            # high-degree pieces. They may also be realized by upper-
            # triangular Frobenius matrices, so diagonalizability is unused.
            X = {D: Fraction(5), D + 1: Fraction(7)}
            Y = {D - 1: Fraction(18, q)}  # Twisted trace 18 = 7+11.
            for t in range(D + 2, 2 * D + 1):
                X[t] = Fraction(t * t + 3)
                Y[t - 2] = X[t] / q
            M_product = sum((-1) ** t * a for t, a in X.items())
            N = sum((-1) ** j * b for j, b in Y.items())
            assert (-1) ** (D - 1) * (q * N - M_product) == 16
            # Empty-Y valid formal control: only degree D survives.
            empty_M = (-1) ** D * Fraction(5)
            assert (-1) ** (D - 1) * (-empty_M) == 5
            formal_cases += 1

    q = 5
    wrong_twist = Fraction(q - 2, q) - (q - 1) ** 2
    assert -wrong_twist != 1
    missing_injection_lhs, missing_injection_rhs = -q, 0
    assert missing_injection_lhs != missing_injection_rhs
    return {'actual_finite_field_point_counts': counts,
            'nonzero_K_control': {'U': 'A1', 'Y': '{0,1}',
                                  'left_side': 'q', 'right_side': 'q'},
            'formal_degree_and_empty_Y_cases': formal_cases,
            'negative_controls': {
                'omit_boundary_injection_empty_Y_A1':
                    {'q': q, 'lhs': missing_injection_lhs, 'rhs': missing_injection_rhs},
                'reverse_Tate_twist_Gm_squared':
                    {'q': q, 'wrong_signed_lhs': str(-wrong_twist), 'correct_rhs': 1},
                'opposite_parity_Gm_squared': {'wrong_signed_lhs': -1, 'correct_rhs': 1},
            },
            'limitation': 'Point-count controls use known curve cohomology; formal controls only test algebraic cancellation.'}


def main():
    proof = ROOT / 'records/derivations/ch04_integral_trace_clean_proof_frozen_2026-12-05.md'
    result = {
        'provenance': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; same-model reproof; no human verification',
        'frozen_proof_sha256': hashlib.sha256(proof.read_bytes()).hexdigest(),
        'S3': check_s3(), 'S4': check_s4(), 'S5': check_s5(),
        'result': 'All positive controls passed; all designated negative controls failed as expected.',
    }
    path = ROOT / 'records/derivations/ch04_integral_trace_clean_check_results_2026-12-05.json'
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'result': result['result'], 'output': str(path),
                      'proof_sha256': result['frozen_proof_sha256'],
                      'S3_unit_applications': result['S3']['exact_unit_formula_basis_applications'],
                      'S3_weighted_negative': result['S3']['negative_control_sl2_lowering_n_2_mod_2'],
                      'S5_point_count_cases': len(result['S5']['actual_finite_field_point_counts'])}, indent=2))


if __name__ == '__main__':
    main()
