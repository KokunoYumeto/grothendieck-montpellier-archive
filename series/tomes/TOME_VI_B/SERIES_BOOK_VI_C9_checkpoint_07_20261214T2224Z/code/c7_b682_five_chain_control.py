#!/usr/bin/env python3
"""Literal nerve control for the decisive five-chain face in B682.

No target proof, archived census, or producer data is imported. The actual
finite categories are specified by their arrows and composition below.
"""
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


def rank(matrix, prime=None):
    a = [[Fraction(x) if prime is None else x % prime for x in row]
         for row in matrix]
    if not a:
        return 0
    lead = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(lead, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[lead], a[pivot] = a[pivot], a[lead]
        inv = 1/a[lead][col] if prime is None else pow(a[lead][col], -1, prime)
        a[lead] = [x*inv if prime is None else x*inv % prime for x in a[lead]]
        for i in range(len(a)):
            if i == lead or not a[i][col]:
                continue
            coefficient = a[i][col]
            a[i] = [x-coefficient*y if prime is None else (x-coefficient*y) % prime
                    for x, y in zip(a[i], a[lead])]
        lead += 1
        if lead == len(a):
            break
    return lead


def multiply(a, b):
    rows = len(a)
    shared = len(b)
    cols = len(b[0]) if b else 0
    assert all(len(row) == shared for row in a)
    return [[sum(a[i][h]*b[h][j] for h in range(shared))
             for j in range(cols)] for i in range(rows)]


def make_category(levels, binary_pairs=()):
    k = len(levels)
    arrows = [(i, i, 0) for i in range(k)]
    arrows += [(i, j, t) for i, j in product(range(k), repeat=2)
               if levels[i] < levels[j]
               for t in range(2 if (i, j) in binary_pairs else 1)]
    available = set(arrows)

    def compose(f, g):
        # Chronological f then g, so the resulting label denotes g after f.
        assert f[1] == g[0]
        if f[0] == f[1]:
            return g
        if g[0] == g[1]:
            return f
        result = (f[0], g[1], 0)
        assert result in available
        return result

    equations = 0
    for f, g, h in product(arrows, repeat=3):
        if f[1] == g[0] and g[1] == h[0]:
            assert compose(compose(f, g), h) == compose(f, compose(g, h))
            equations += 1
    strict = [a for a in arrows if a[0] != a[1]]
    basis = {0: list(range(k)), 1: [(a,) for a in strict]}
    for degree in range(2, 6):
        basis[degree] = [word+(a,) for word in basis[degree-1]
                         for a in strict if word[-1][1] == a[0]]
    assert not basis[5]
    index = {n: {word: i for i, word in enumerate(words)}
             for n, words in basis.items()}
    boundaries = {}
    face_matrices = {}
    for degree in range(1, 5):
        faces = [[[0 for _ in basis[degree]] for _ in basis[degree-1]]
                 for _ in range(degree+1)]
        for column, word in enumerate(basis[degree]):
            for face in range(degree+1):
                if degree == 1:
                    result = word[0][1] if face == 0 else word[0][0]
                elif face == 0:
                    result = word[1:]
                elif face == degree:
                    result = word[:-1]
                else:
                    result = word[:face-1]+(compose(word[face-1], word[face]),)+word[face+1:]
                faces[face][index[degree-1][result]][column] += 1
        boundaries[degree] = [[sum((-1)**i * faces[i][r][c] for i in range(degree+1))
                               for c in range(len(basis[degree]))]
                              for r in range(len(basis[degree-1]))]
        face_matrices[degree] = faces
    for degree in range(2, 5):
        assert all(x == 0 for row in multiply(boundaries[degree-1], boundaries[degree]) for x in row)
    ranks = {n: rank(boundaries[n]) for n in range(1, 5)}
    ranks2 = {n: rank(boundaries[n], 2) for n in range(1, 5)}
    betti = {n: len(basis[n])-ranks.get(n, 0)-ranks.get(n+1, 0) for n in range(5)}
    betti2 = {n: len(basis[n])-ranks2.get(n, 0)-ranks2.get(n+1, 0) for n in range(5)}
    edges = {(a[0], a[1]) for a in strict}
    report = dict(objects=k, arrows=len(arrows), literal_arrows=arrows,
                  associativity_equations=equations,
                  support_edges=len(edges), D=0, P=len(strict)-len(edges), R=len(edges)-k+1,
                  chain_dimensions={n: len(basis[n]) for n in range(5)},
                  boundary_ranks_over_Q=ranks, boundary_ranks_over_F2=ranks2,
                  betti_over_Q=betti, betti_over_F2=betti2,
                  integral_boundary_composites_zero=True)
    return report, basis, boundaries, face_matrices


started = datetime.now(timezone.utc).isoformat()
thin, _, _, _ = make_category((0, 1, 2, 3, 4))
assert thin['betti_over_Q'] == {0: 1, 1: 0, 2: 0, 3: 0, 4: 0}
sphere, _, _, _ = make_category((0, 0, 1, 1, 2, 2))
assert sphere['R'] == 7
assert sphere['betti_over_Q'] == {0: 1, 1: 0, 2: 1, 3: 0, 4: 0}
square, _, _, _ = make_category((0, 0, 1, 1))
assert square['R'] == 1 and square['betti_over_F2'][1] == 1
target, basis, boundaries, faces = make_category((0, 1, 2, 3, 4), ((0, 1), (3, 4)))
assert (target['objects'], target['arrows'], target['D'], target['P'], target['R']) == (5, 17, 0, 2, 6)
assert target['betti_over_Q'][4] == 0 and len(basis[4]) == 4
rows = [i for i, word in enumerate(basis[3])
        if (word[0][0],)+tuple(a[1] for a in word) == (0, 1, 3, 4)]
selected = [faces[4][2][i] for i in rows]
assert len(rows) == 4 and selected == [[int(i == j) for j in range(4)] for i in range(4)]
omitted = [[x-y for x, y in zip(row, face)]
           for row, face in zip(boundaries[4], faces[4][2])]
bad_composite = multiply(boundaries[3], omitted)
nonzero = [(i, j, x) for i, row in enumerate(bad_composite)
           for j, x in enumerate(row) if x]
assert nonzero and rank(omitted) == 3
target['deletion_of_middle_object_face_matrix'] = selected
target['degree_four_boundary_rank'] = rank(boundaries[4])
target['omitted_middle_face_control'] = dict(
    failure_detected=True, resulting_degree_four_rank=rank(omitted),
    nonzero_boundary_composite_entries=nonzero,
    scope='Omitting the decisive face destroys the chain identity and loses injectivity; this is a detected invalid boundary, not a homology computation.')
report = dict(started_at_utc=started,completed_at_utc=datetime.now(timezone.utc).isoformat(),
    script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
    scope='Definition-based exact nerve controls for the five-chain face and the low-support-rank inputs of B682. Four explicit finite categories only; no census or proof of the universal theorem.',
    thin_five_chain_simplex=thin,
    three_two_point_levels_octahedral_sphere=sphere,
    omitted_support_H1_hypothesis_square=square,
    five_chain_with_two_binary_end_crossings=target,
    all_checks_passed=True)
destination = Path(__file__).resolve().parents[1]/'work_notes/c7_b682_five_chain_control.json'
with destination.open('x') as output:
    json.dump(report,output,indent=2)
    output.write('\n')
print(json.dumps(dict(output=str(destination),sha256=sha256(destination.read_bytes()).hexdigest(),
                     completed_at_utc=report['completed_at_utc'],all_checks_passed=True),indent=2))
