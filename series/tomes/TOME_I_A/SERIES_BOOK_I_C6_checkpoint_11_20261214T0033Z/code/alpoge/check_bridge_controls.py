#!/usr/bin/env python3
"""Exact independent controls for the corrected elementary bridge arguments.

These computations are checks, not a proof of RH or of any external input.
"""
from fractions import Fraction as Q
import itertools
import json


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x+y for x, y in zip(aa, bb)] for aa, bb in zip(a, b)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def main():
    eye = [[1, 0], [0, 1]]
    nil = [[0, 1], [0, 0]]
    assert mul(nil, nil) == [[0, 0], [0, 0]]
    assert add(mul(transpose(nil), eye), mul(eye, nil)) != [[0, 0], [0, 0]]
    # The real symmetric part alone already forces H[0,0] = 0. Check the
    # claimed formula for its independent coefficients on a basis.
    for a, b, d in itertools.product(range(-3, 4), repeat=3):
        h = [[a, b], [b, d]]
        assert add(mul(transpose(nil), h), mul(h, nil)) == [[0, a], [a, 2*b]]
    rotations = [[0, -1], [1, 0]]
    assert add(transpose(rotations), rotations) == [[0, 0], [0, 0]]
    # Control which must fail: the nontrivial Jordan action is not isometric.
    norms = {str(t): t*t+1 for t in (0, 1, 2, 10)}
    assert norms["1"] != norms["0"]
    triples = ((p, q, r) for p in range(2, 101)
               for q in range(p, 101) for r in range(q, 101))
    reciprocal = [(Q(1,p)+Q(1,q)+Q(1,r), (p,q,r)) for p,q,r in triples
                  if Q(1,p)+Q(1,q)+Q(1,r) < 1]
    largest, maximizer = max(reciprocal)
    assert largest == Q(41,42) and maximizer == (2,3,7)
    assert 1-Q(41,42)*Q(43,42) == Q(1,1764)
    assert 1-Q(11,12)*Q(13,12) == Q(1,144)
    # These are finite checks; the complete exponent case split is in the note.
    result = {
        "jordan_square_zero": True,
        "hermitian_metric_obstruction": "N*H+HN has (1,2) entry H(1,1); positivity forbids zero",
        "jordan_standard_norm_squared_e2": norms,
        "skew_symmetric_generator_control": "passed with identity metric",
        "reciprocal_finite_test": {"range": "2 <= p <= q <= r <= 100", "maximum_below_one": str(largest), "at": maximizer},
        "fermat_catalan_exponent": "1764",
        "beal_finite_range_exponent": "144",
        "interpretation": "exact controls only; no external theorem is formally certified"
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
