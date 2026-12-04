"""Exact finite checks for the known period-ring theorem's exposition.

The general localization and scheme-structure proof is authored in the
chapter; this certificate checks its low-degree integral and nilpotent data.
"""
from pathlib import Path
import json
import sympy as sp

U, T, E = sp.symbols('U T E')
S = {-1: sp.Integer(0), 0: sp.Integer(1)}
for j in range(1, 31):
    S[j] = sp.expand(U*S[j-1] - S[j-2])
F = {1: sp.Integer(1), 2: sp.Integer(1)}
for n in range(3, 61):
    F[n] = S[n//2] + S[n//2-1] if n % 2 else S[n//2-1]
    F[n] = sp.expand(F[n])

Psi = {}
norm_checks = []
for n in range(3, 61):
    lower = sp.prod(Psi[d] for d in sp.divisors(n) if 3 <= d < n)
    q, r = sp.div(F[n], lower, U)
    assert r == 0
    Psi[n] = sp.expand(q)
    half_degree = int(sp.totient(n)) // 2
    assert sp.expand(T**half_degree * Psi[n].subs(U, T+1/T) - sp.cyclotomic_poly(n, T)) == 0
    g = sp.prod(F[d] for d in sp.divisors(n) if d < n)
    norm = abs(int(sp.resultant(Psi[n], g, U)))
    assert norm != 0
    support = sorted(sp.factorint(norm))
    if sp.isprime(n) and n != 2 or n == 4:
        expected = []
    elif n % 2 == 0 and n//2 > 2 and sp.isprime(n//2):
        expected = [2]
    else:
        expected = sorted(sp.factorint(n))
    assert support == expected, (n, norm, support, expected)
    norm_checks.append({'n': n, 'lower_factor_norm': norm, 'excluded_primes': support})


def M(a):
    return sp.Matrix([[a, -1, 1], [1, 0, 0], [0, 0, 1]])


def reduce_nilpotent(f, p, h):
    f = sp.Poly(sp.expand(f), E, modulus=p)
    return sp.rem(f, sp.Poly(E**h, E, modulus=p)).as_expr()


wild_checks = []
for p in [3, 5, 7, 11, 13]:
    h = (p-1)//2
    for n, center in [(p, 2), (2*p, -2)]:
        expected = (U-center)**h
        assert sp.Poly(Psi[n]-expected, U, modulus=p).is_zero
        a = center + E
        power = M(a)**n - sp.eye(3)
        assert all(reduce_nilpotent(f, p, h) == 0 for f in power)
        residual = M(center)
        for d in sp.divisors(n):
            zero = all(int(x) % p == 0 for x in residual**d - sp.eye(3))
            assert zero == (d == n), (p, n, d)
        wild_checks.append({'p': p, 'n': n, 'nilpotent_length': h,
                            'closure_over_whole_fiber_ring': True, 'residual_exact_order': n})

square = M(0)
assert any(int(x) % 2 for x in square**2-sp.eye(3))
assert all(int(x) % 2 == 0 for x in square**4-sp.eye(3))

dual_third = (M(-1+E)**3-sp.eye(3)).applyfunc(lambda f: sp.rem(sp.expand(f), E**2, E))
assert dual_third != sp.zeros(3)
assert M(-1)**3 == sp.eye(3)
assert M(1)**6 == sp.eye(3) and M(1)**3 != sp.eye(3)

report = {
    'trace_factorization_and_excluded_prime_norms_n_3_through_60': norm_checks,
    'exceptional_fiber_quotient_ring_checks': wild_checks,
    'square_characteristic_two_affine_order': 4,
    'rational_dual_number_third_power_minus_identity': str(dual_third),
    'product_ring_scope_example_orders': [3, 6],
    'scope': 'known theorem checks; general all-ring and all-degree proof is separate'
}
Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({'trace_degrees': len(norm_checks), 'wild_fibers': len(wild_checks),
                  'scope_examples': 'passed', 'output': str(Path(__file__).with_suffix('.json'))}))
