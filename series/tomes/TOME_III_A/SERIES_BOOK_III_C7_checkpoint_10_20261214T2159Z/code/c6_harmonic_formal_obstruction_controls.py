#!/usr/bin/env python3
"""Exact bounded controls of the formal harmonic obstruction; no GT sampling."""
import json
from pathlib import Path

PRIMES = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

def valuation(n, p):
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out

def main():
    residue = []
    crt_cases = 0
    coordinate_cases = 0
    negative_cases = 0
    for p in PRIMES:
        chi = 1 if p % 4 == 1 else -1
        h = (p - chi) // 2
        counts = [sum(j % 4 == k for j in range(p)) for k in range(4)]
        assert counts[1] + counts[2] == h
        m = p - chi
        squares = {(2 * a) % m for a in range(m)}
        half_kernel = {a for a in range(m) if a * h % m == 0}
        assert squares == half_kernel and 1 not in half_kernel
        assert h % m == m // 2
        residue.append({'prime': p, 'chi_minus4': chi, 'counts_mod4': counts,
                        'harmonic_exponent': h, 'norm_one_order': m})
        for s in range(2, 8):
            for r in range(1, 5):
                two, prime_power = 2 ** s, p ** r
                modulus = two * prime_power
                e2 = (prime_power * pow(prime_power, -1, two)) % modulus
                ep = (1 - e2) % modulus
                assert e2 % two == 1 and e2 % prime_power == 0
                assert ep % two == 0 and ep % prime_power == 1
                assert (e2 * e2 - e2) % modulus == 0
                assert (ep * ep - ep) % modulus == 0
                assert e2 * ep % modulus == 0
                crt_cases += 1
                for n in list(range(1, 51)) + [p, p * p, 2 * p, 4 * p]:
                    rho_n = 2 * valuation(n, p) * e2
                    assert ep * rho_n % modulus == 0
                    exponent = -n * rho_n
                    assert exponent % prime_power == 0
                    if n == p:
                        assert exponent % 4 == 2  # i^exponent = -1.
                        assert exponent % 4 != 0  # dropping the torsion constant fails.
                        negative_cases += 1
                    coordinate_cases += 1
                for j in range(12):
                    assert valuation(2 ** j, p) == 0
                assert (ep * (2 * ep)) % prime_power != 0
                negative_cases += 1  # using ep instead of e2 does not kill Kummer data.
    result = {'status': 'PASS', 'residue_counts': residue, 'crt_cases': crt_cases,
              'coordinate_cases': coordinate_cases, 'negative_cases': negative_cases,
              'scope': 'Exact finite CRT/idempotent identities, residue multiplicities and cyclic square tests. The proof supplies all-prime/inverse-limit assertions and the actual arithmetic seed. No GT realization is tested or inferred.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'residue_counts'}, indent=2))

if __name__ == '__main__':
    main()
