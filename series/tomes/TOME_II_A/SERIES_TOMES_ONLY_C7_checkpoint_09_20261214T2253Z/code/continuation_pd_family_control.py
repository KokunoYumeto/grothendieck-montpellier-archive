#!/usr/bin/env python3
"""Finite homogeneous PD-quotient controls, from monomial multiplication.

This checks small cases by Gaussian elimination, independently of the printed
corner functional. It is an exact finite computation, not a proof certificate
for all primes or levels.
"""
from pathlib import Path
from math import comb, factorial
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def monomials(degree):
    a, b, c = degree
    if min(degree) < 0:
        return []
    return [(a-m-n, b-m, c-n, m, n)
            for m in range(min(a, b)+1)
            for n in range(min(a-m, c)+1)]


def multiply(left, right):
    # Polynomial factors multiply ordinarily. Divided-power factors multiply
    # with the defining factorial coefficients, with no division modulo p.
    out = tuple(a+b for a, b in zip(left, right))
    coefficient = comb(out[3], left[3])*comb(out[4], left[4])
    return out, coefficient


def add_to_span(vector, pivots, p):
    v = [x % p for x in vector]
    for column, row in sorted(pivots.items()):
        if v[column]:
            scale = v[column]
            v = [(x-scale*y) % p for x, y in zip(v, row)]
    if not any(v):
        return False
    column = next(i for i, x in enumerate(v) if x)
    unit = pow(v[column], -1, p)
    pivots[column] = [(unit*x) % p for x in v]
    return True


def valuation(n, p):
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer


def run_case(p, j):
    r, s = p**j, p**(j+1)
    degree = (s+r, s, s)
    basis = monomials(degree)
    index = {x:i for i, x in enumerate(basis)}
    generators = [((1, 1, 0), (0, 0, 0, 1, 0), (1, 1, 0, 0, 0)),
                  ((1, 0, 1), (0, 0, 0, 0, 1), (1, 0, 1, 0, 0))]
    generators += [((h, h, h), (0, 0, h, h, 0), (0, h, 0, 0, h))
                   for h in range(1, s+1)]
    pivots = {}
    relation_count = 0
    for gd, positive, negative in generators:
        residual = tuple(a-b for a, b in zip(degree, gd))
        for multiplier in monomials(residual):
            row = [0]*len(basis)
            for sign, term in [(1, positive), (-1, negative)]:
                product, coefficient = multiply(multiplier, term)
                row[index[product]] += sign*coefficient
            add_to_span(row, pivots, p)
            relation_count += 1
    before = len(pivots)
    tau = [0]*len(basis)
    tau[index[(0, 0, s-r, s, r)]] += 1
    tau[index[(0, s-r, 0, r, s)]] -= 1
    independent = add_to_span(tau, pivots, p)
    expected = j >= 1
    assert independent == expected, (p, j, independent)
    alpha = factorial(s)//factorial(r)**p
    assert valuation(alpha, p) == 1
    return {'p':p, 'j':j, 'r':r, 's':s, 'basis_size':len(basis),
            'relation_count':relation_count, 'relation_rank_mod_p':before,
            'rank_after_tau':len(pivots), 'tau_nonzero_mod_p':independent,
            'expected_tau_nonzero_mod_p':expected,
            'factorial_multiplier_p_valuation':valuation(alpha, p)}


if __name__ == '__main__':
    cases = [run_case(p, j) for p, j in
             [(2, 0), (3, 0), (5, 0), (2, 1), (3, 1), (5, 1), (2, 2)]]
    record = {'created_utc':datetime.now(timezone.utc).isoformat(),
              'method':'Exact row reduction over F_p of all homogeneous monomial multiples of the PD-presentation ideal generators; no corner detector used.',
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'cases':cases, 'result':'pass',
              'negative_control':'The same proposed tau at j=0 lies in the relation span for p=2,3,5.',
              'limit':'Finite controls only; the symbolic proof supplies the general theorem.',
              'formal_verification':'none', 'human_review':'none recorded'}
    path = ROOT/'checks/CONTINUATION_PD_FAMILY_CONTROL.json'
    path.write_text(json.dumps(record, indent=2)+'\n')
    print(json.dumps(record, indent=2))
