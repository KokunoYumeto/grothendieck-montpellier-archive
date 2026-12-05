"""Independent finite check of the characteristic-two detector in Stacks 07LJ.

TOME_II_A / sources; GPT-6 Astra (OpenAI), ChatGPT Pro mode;
inherited effort setting not exposed; 2026-12-05.

Basis: 1, x, y, x^2, xy, y^2, u, v, uv. Coefficients are F_2.
Only nonunit products x*x, x*y, y*y and u*v are nonzero.
The PD ideal is (x^2,xy,y^2,u,v), of dimension six.
This program is exhaustive for that finite ring, not an all-prime proof.
"""

from itertools import product
from math import comb, factorial
import json

NAMES = ['1', 'x', 'y', 'x2', 'xy', 'y2', 'u', 'v', 'uv']
ONE, X, Y, X2, XY, Y2, U, V, UV = [1 << i for i in range(9)]


def mul(a, b):
    value = 0
    for i in range(9):
        if not (a >> i) & 1:
            continue
        for j in range(9):
            if not (b >> j) & 1:
                continue
            if i == 0:
                value ^= 1 << j
            elif j == 0:
                value ^= 1 << i
            else:
                pair = tuple(sorted((i, j)))
                k = {(1, 1): 3, (1, 2): 4, (2, 2): 5,
                     (6, 7): 8}.get(pair)
                if k is not None:
                    value ^= 1 << k
    return value


def power(a, n):
    ans = ONE
    for _ in range(n):
        ans = mul(ans, a)
    return ans


def coefficient(a, bit):
    return int(bool(a & bit))


def gamma(n, z, corrected=True):
    a, c, d, e = (coefficient(z, bit) for bit in (X2, Y2, U, V))
    if n == 0:
        return ONE
    if n == 1:
        return z
    if n == 2:
        return a * U ^ c * V ^ ((d * e * UV) if corrected else 0)
    if n == 3:
        return ((d * c + e * a) % 2) * UV
    if n == 4:
        return a * c * UV
    return 0


def readable(z):
    return ' + '.join(NAMES[i] for i in range(9) if (z >> i) & 1) or '0'


def main():
    basis = [1 << i for i in range(9)]
    ideal = [z for z in range(1 << 9) if z & (ONE | X | Y) == 0]
    assert len(ideal) == 64
    for a, b, c in product(basis, repeat=3):
        assert mul(mul(a, b), c) == mul(a, mul(b, c))
    # Failure required of the uncorrected printed formula.
    printed_lhs = gamma(2, U ^ V, corrected=False)
    printed_rhs = gamma(2, U, corrected=False) ^ mul(U, V) ^ gamma(2, V, corrected=False)
    assert printed_lhs == 0 and printed_rhs == UV and printed_lhs != printed_rhs

    counts = dict(addition=0, scalar=0, product=0, iteration=0)
    # n <= 8 suffices: for larger n no pair of nonzero gamma_i terms survives.
    for a, b in product(ideal, repeat=2):
        for n in range(9):
            rhs = 0
            for i in range(n + 1):
                rhs ^= mul(gamma(i, a), gamma(n - i, b))
            assert gamma(n, a ^ b) == rhs, ('addition', a, b, n)
            counts['addition'] += 1
    # gamma_n vanishes identically for n >= 5.
    for r in range(1 << 9):
        for z in ideal:
            for n in range(5):
                assert gamma(n, mul(r, z)) == mul(power(r, n), gamma(n, z)), ('scalar', r, z, n)
                counts['scalar'] += 1
    for z in ideal:
        for m, n in product(range(5), repeat=2):
            lhs = mul(gamma(m, z), gamma(n, z))
            rhs = (comb(m + n, m) % 2) * gamma(m + n, z)
            assert lhs == rhs, ('product', z, m, n)
            counts['product'] += 1
        for m, n in product(range(1, 5), repeat=2):
            factor = factorial(m * n) // (factorial(m) * factorial(n) ** m)
            assert gamma(m, gamma(n, z)) == (factor % 2) * gamma(m * n, z), ('iteration', z, m, n)
            counts['iteration'] += 1
    result = dict(
        ring_size=512, ideal_size=64,
        printed_formula_control=dict(lhs=readable(printed_lhs), rhs=readable(printed_rhs),
                                     expected_failure_observed=True),
        corrected_full_pd_checks=counts,
        corrected_full_pd_checks_pass=True,
        scope='Original Stacks 07LJ detector in characteristic two only.',
    )
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
