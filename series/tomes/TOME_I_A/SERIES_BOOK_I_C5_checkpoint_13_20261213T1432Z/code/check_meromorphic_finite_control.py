#!/usr/bin/env python3
"""Exact finite-product controls, derived from the product-ring definition.

These do not establish the infinite-family theorem.  They test its finite
specialization and refute replacing neighborhood regularity by global
regularity.  The first factor is Q[t]_(t), represented here by polynomials.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import datetime, hashlib, json

ROOT = Path(__file__).resolve().parents[1]

def mulpoly(a, b):
    out = [Fraction(0)] * max(1, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)

def mul(a, b):
    return mulpoly(a[0], b[0]), tuple(x*y for x, y in zip(a[1], b[1]))

def regular_on(a, retained):
    # Each factor is a domain; multiplication by a nonzero element is injective.
    return any(a[0]) and all(a[1][i] != 0 for i in retained)

samples = [(Fraction(1),), (Fraction(0), Fraction(1)),
           (Fraction(1), Fraction(1)), (Fraction(0), Fraction(0), Fraction(1)),
           (Fraction(-2), Fraction(3), Fraction(1))]
checks = 0
negative = []
sizes = []
for n in range(9):
    ids = tuple(range(n))
    cases = 0
    for poly in samples:
        diagonal = (poly, (poly[0],) * n)
        zeros = {i for i, v in enumerate(diagonal[1]) if v == 0}
        for size in range(n+1):
            for removed in combinations(ids, size):
                retained = set(ids) - set(removed)
                actual = regular_on(diagonal, retained)
                predicted = bool(any(poly)) and zeros.issubset(removed)
                assert actual == predicted
                cases += 1
        assert regular_on(diagonal, set())
    if n:
        t = ((Fraction(0), Fraction(1)), (Fraction(0),) * n)
        e = ((Fraction(0),), (Fraction(1),) + (Fraction(0),) * (n-1))
        product = mul(t, e)
        assert not any(product[0]) and not any(product[1])
        assert not regular_on(t, ids) and regular_on(t, set())
        negative.append({'number_of_added_points': n,
                         'nonzero_annihilator_exists_globally': True,
                         'regular_after_removing_all_added_points': True})
    checks += cases
    sizes.append({'number_of_added_points': n, 'restrictions_checked': cases})

out = {
    'computed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
    'type': 'computation or formal certificate',
    'certificate_boundary': 'Exact rational finite computation; not formal proof verification.',
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'definition': r'\(B_N=\mathbf Q[t]_{(t)}\times\mathbf Q^N\), with diagonal residue evaluations.',
    'known_case': r'For \(N=0\), the denominator \(t\) is regular and the stalk is \(\mathbf Q(t)\).',
    'positive_test': r'For every finite \(N\), removing all added points admits every regular element of \(\mathbf Q[t]_{(t)}\).',
    'negative_control': r'The proposed equality of global and neighborhood denominator sets fails for \(t\) at every tested \(N\ge1\).',
    'individual_sizes': sizes,
    'exact_restriction_checks': checks,
    'failed_assertions': 0,
    'negative_control_witnesses': negative,
    'infinite_family_claim_tested': False,
    'infinite_family_proof': 'records/independent/MEROMORPHIC_ISOLATED_REPROOF_DENOMINATOR_ADDENDUM.md'
}
target = ROOT/'records/MEROMORPHIC_FINITE_DENOMINATOR_CONTROL.json'
assert not target.exists()
target.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'checks': checks, 'negative_controls': len(negative),
                  'failures': 0, 'receipt_sha256': hashlib.sha256(target.read_bytes()).hexdigest()}))
