#!/usr/bin/env python3
"""Exact post-derivation controls. No input manuscript is read."""
import hashlib
import itertools
import json
from datetime import datetime, timezone
from fractions import Fraction
from math import comb
from pathlib import Path
import sympy as sp


def wedge_pair(pair, mask):
    a, b = pair
    bits = (1 << a) | (1 << b)
    if mask & bits:
        return None
    crossings = (mask & ((1 << a) - 1)).bit_count()
    crossings += (mask & ((1 << b) - 1)).bit_count()
    return mask | bits, (-1) ** crossings


def actual_rank(dimension, degree, active_pairs):
    if degree < 0 or degree + 2 > dimension:
        return 0
    pivots = {}
    for selected in itertools.combinations(range(dimension), degree):
        mask = sum(1 << i for i in selected)
        col = {}
        for pair in active_pairs:
            term = wedge_pair(pair, mask)
            if term:
                out, coefficient = term
                col[out] = col.get(out, Fraction(0)) + coefficient
        while col:
            lead = min(col)
            if lead not in pivots:
                coefficient = col[lead]
                pivots[lead] = {i: x / coefficient for i, x in col.items()}
                break
            coefficient = col[lead]
            for i, x in pivots[lead].items():
                col[i] = col.get(i, Fraction(0)) - coefficient * x
                if col[i] == 0:
                    del col[i]
    return len(pivots)


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def inertia(matrix):
    """Use exact real algebraic roots of the characteristic polynomial."""
    assert matrix == matrix.conjugate().T
    roots = matrix.charpoly().as_poly().all_roots()
    positive = sum(bool(x > 0) for x in roots)
    negative = sum(bool(x < 0) for x in roots)
    zero = sum(bool(x == 0) for x in roots)
    assert positive + negative + zero == matrix.rows
    return [positive, negative, zero]


def main():
    started = datetime.now(timezone.utc).isoformat()
    rank_cases = []
    assertions = 0
    for r, t in [(1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0)]:
        dimension = 2 * (r + t + 1)
        active = [(2 * i, 2 * i + 1) for i in range(r)]
        extra = (2 * r, 2 * r + 1)
        primitive_dimension = choose(2 * r, r) - choose(2 * r, r - 2)
        rows = []
        for k in range(dimension + 1):
            old = actual_rank(dimension, k, active)
            new = actual_rank(dimension, k, active + [extra])
            expected = primitive_dimension * choose(2 * t, k - r)
            assert new - old == expected
            assertions += 1
            rows.append([k, old, new, expected])
        rank_cases.append({'r': r, 't': t, 'rows_k_old_new_increment': rows})

    addition_cases = []
    examples = [
        ('diagonal_with_radical', sp.diag(0, 0, 1), sp.diag(-2, 0, 1), [0, 1], 1),
        ('nonzero_cross_pairings', sp.diag(0, 0, 2, 2),
         sp.Matrix([[-1, 0, 1, 1], [0, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 1]]), [0, 1], 1),
        ('positive_endpoint_radical_direction', sp.diag(0, 0, 0, 2),
         sp.diag(-1, 3, 0, 4), [0, 1, 2], 1),
    ]
    for name, semidefinite, curvature, indices, bound in examples:
        restriction = curvature.extract(indices, indices)
        assert inertia(semidefinite)[1] == 0
        assert inertia(curvature)[1] <= bound
        assert inertia(restriction)[1] == bound
        actual = inertia(semidefinite + curvature)
        assert actual[1] == bound
        r0 = []
        for vector in restriction.nullspace():
            lifted = sp.zeros(semidefinite.rows, 1)
            for i, coordinate in zip(indices, vector):
                lifted[i] = coordinate
            r0.append(lifted)
        assert all((semidefinite + curvature) * v == sp.zeros(v.rows, 1) for v in r0)
        assert actual[2] == len(r0)
        assertions += 6
        addition_cases.append({'name': name, 'S': str(semidefinite), 'N': str(curvature),
                               'inertia_N': inertia(curvature), 'inertia_N_on_R': inertia(restriction),
                               'inertia_S_plus_N': actual})

    # This control satisfies sharpness ON R but violates the all-E bound.
    s = sp.diag(0, 0, 1)
    n = sp.Matrix([[-1, 0, 0], [0, 0, 1], [0, 1, 0]])
    assert inertia(n.extract([0, 1], [0, 1])) == [0, 1, 1]
    assert inertia(n)[1] == 2
    assert inertia(s + n)[1] == 2
    assert inertia(s + n)[2] == 0
    assertions += 4
    adverse_all_domain = {'inertia_N_on_R': inertia(n.extract([0, 1], [0, 1])),
                          'inertia_N': inertia(n), 'inertia_S_plus_N': inertia(s + n),
                          'wrong_restricted_only_prediction': [1, 1],
                          'expected_rejection': True}

    # This control keeps the N hypotheses but removes S >= 0.
    s = sp.diag(0, 0, -2)
    n = sp.diag(-1, 0, 1)
    assert inertia(n)[1] == 1
    assert inertia(n.extract([0, 1], [0, 1]))[1] == 1
    assert inertia(s + n)[1] == 2
    assertions += 3
    adverse_semidefinite = {'inertia_S': inertia(s), 'inertia_N': inertia(n),
                            'inertia_S_plus_N': inertia(s + n), 'expected_rejection': True}
    return {'status': 'PASS', 'started_utc': started,
            'completed_utc': datetime.now(timezone.utc).isoformat(),
            'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'arithmetic': 'signed exterior bitsets and Fraction elimination; exact characteristic roots for Hermitian matrices',
            'assertions': assertions, 'rank_cases': rank_cases, 'addition_cases': addition_cases,
            'adverse_all_domain_bound': adverse_all_domain,
            'adverse_semidefinite_endpoint_average': adverse_semidefinite,
            'scope': 'finite post-derivation controls of two analytic lemmas; not a proof of the all-weight theorem'}


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
