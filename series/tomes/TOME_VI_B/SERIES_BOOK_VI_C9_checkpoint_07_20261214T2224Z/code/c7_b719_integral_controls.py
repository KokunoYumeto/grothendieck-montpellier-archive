#!/usr/bin/env python3
"""Definition-based controls for B719, with no imported monoid data.

This verifies the literal three-row image classification and the integral
cup primitive on a defined eight-element source.  It is not a census of
all finite sources or acts and is not the proof of the theorem.
"""

from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product, permutations
from pathlib import Path
import json


ROWS = tuple(product(range(3), repeat=3))
ID_ROW = (0, 1, 2)
ID_COL = (0, 1)
CONSTANTS = tuple((i, i, i) for i in range(3))
ZERO = (0, 0, 0, 0)
IDENTITY = (1, 0, 0, 1)


def compose(f, g):
    """The actual left composite f after g."""
    return tuple(f[x] for x in g)


def augmentation_matrix(f):
    coordinates = ((0, 0), (1, 0), (0, 1))
    return tuple(coordinates[f[j + 1]][i] - coordinates[f[0]][i]
                 for i in range(2) for j in range(2))


def multiply_matrix(a, b):
    return tuple(sum(a[2 * i + k] * b[2 * k + j] for k in range(2))
                 for i in range(2) for j in range(2))


def matrix_vector(a, v):
    return tuple(sum(a[2 * i + j] * v[j] for j in range(2))
                 for i in range(2))


def covector_matrix(v, a):
    return tuple(sum(v[i] * a[2 * i + j] for i in range(2))
                 for j in range(2))


def canonical_line(a):
    pivot = next(x for x in a if x)
    return tuple(Fraction(x, pivot) for x in a)


def in_dual_plane(a, n):
    scalar = Fraction(a[0] + a[3], 2)
    residual = tuple(Fraction(a[i]) - scalar * IDENTITY[i]
                     for i in range(4))
    pivot = next(i for i, x in enumerate(n) if x)
    multiple = residual[pivot] / n[pivot]
    return residual == tuple(multiple * x for x in n)


def label(f):
    return ''.join(map(str, f))


def paired_product(a, b):
    # Row actions are left actions; column actions are right actions.
    return compose(a[0], b[0]), compose(b[1], a[1])


def literal_monoid(pairs, names):
    assert len(set(pairs)) == len(pairs) == len(names)
    index = {x: i for i, x in enumerate(pairs)}
    table = [[index[paired_product(a, b)] for b in pairs] for a in pairs]
    n = len(pairs)
    assert all(table[0][i] == table[i][0] == i for i in range(n))
    for a, b, c in product(range(n), repeat=3):
        assert table[table[a][b]][c] == table[a][table[b][c]]
    band = {index[((i, i, i), (j, j))]
            for i in range(3) for j in range(2)}
    for i, j, h, k in product(range(3), range(2), range(3), range(2)):
        x = index[((i, i, i), (j, j))]
        y = index[((h, h, h), (k, k))]
        assert table[x][y] == index[((i, i, i), (k, k))]
    ideals = []
    for x in range(n):
        generated = {table[table[a][x]][b]
                     for a, b in product(range(n), repeat=2)}
        assert band <= generated
        if x in band:
            assert generated == band
        ideals.append(sorted(generated))
    row_image = {p[0] for p in pairs}
    matrices = {augmentation_matrix(f) for f in row_image}
    nil = next(a for a in matrices if a != ZERO and
               multiply_matrix(a, a) == ZERO)
    assert all(in_dual_plane(a, nil) for a in matrices)
    assert IDENTITY in matrices and nil != ZERO
    assert canonical_line(nil) != canonical_line(IDENTITY)
    return table, {
        'names': names,
        'row_column_pairs': [[label(r), label(c)] for r, c in pairs],
        'multiplication_table': table,
        'associativity_triples': n ** 3,
        'minimal_rectangular_band': sorted(band),
        'two_sided_principal_ideals': ideals,
        'row_image': sorted(label(f) for f in row_image),
        'dual_number_image_verified': True,
    }


def control_row_images():
    matrices = {f: augmentation_matrix(f) for f in ROWS}
    for f, a in matrices.items():
        assert a[0] + a[3] == sum(f[i] == i for i in range(3)) - 1
    nil_maps = [f for f, a in matrices.items()
                if a != ZERO and multiply_matrix(a, a) == ZERO]
    lines = sorted({canonical_line(matrices[f]) for f in nil_maps})
    images = set()
    line_details = []
    required = frozenset((ID_ROW,) + CONSTANTS)
    for n in lines:
        allowed = {f for f, a in matrices.items() if in_dual_plane(a, n)}
        optional = sorted(allowed - required)
        assert required <= allowed and len(optional) == 2
        for size in (1, 2):
            for chosen in combinations(optional, size):
                image = required | frozenset(chosen)
                assert all(compose(f, g) in image for f in image for g in image)
                assert all(f == ID_ROW or
                           multiply_matrix(matrices[f], matrices[f]) == ZERO
                           for f in image)
                images.add(image)
        line_details.append({'nil_line': [str(x) for x in n],
                             'allowed_maps': sorted(label(f) for f in allowed)})
    image_orbits = []
    remaining = set(images)
    while remaining:
        start = min(remaining, key=lambda x: sorted(x))
        orbit = set()
        for permutation in permutations(range(3)):
            inverse = tuple(permutation.index(i) for i in range(3))
            orbit.add(frozenset(compose(permutation, compose(f, inverse))
                                for f in start))
        assert orbit <= images
        remaining -= orbit
        image_orbits.append(len(orbit))
    assert len(nil_maps) == 6 and len(lines) == 3 and len(images) == 9
    assert sorted(image_orbits) == [3, 6]
    semisimple = (0, 1, 1)
    a = matrices[semisimple]
    assert a != ZERO and a != IDENTITY and multiply_matrix(a, a) == a
    assert a[0] * a[3] - a[1] * a[2] == 0
    return {
        'all_three_row_maps': len(ROWS),
        'trace_identities_checked': len(ROWS),
        'nonzero_square_zero_maps': sorted(label(f) for f in nil_maps),
        'nil_lines': line_details,
        'literal_dual_row_image_monoids':
            sorted([sorted(label(f) for f in x) for x in images]),
        'number_of_images': len(images),
        'relabeling_orbit_sizes': sorted(image_orbits),
        'omitted_nonsemisimplicity_control': {
            'row_map': label(semisimple), 'augmentation_matrix': a,
            'matrix_squared_equals_itself': True,
            'matrix_is_neither_identity_nor_square_zero': True,
            'scope': 'Failure of the actor lemma after omitting nonsemisimplicity; '
                     'not a counterexample to a weakened cup-product theorem.',
        },
    }


def control_cup_primitive():
    band_pairs = [((i, i, i), (j, j))
                  for i in range(3) for j in range(2)]
    pairs = [(ID_ROW, ID_COL)] + band_pairs + [((0, 0, 1), (0, 0))]
    names = ['1'] + ['k%d%d' % (i, j) for i in range(3) for j in range(2)] + ['h']
    table, report = literal_monoid(pairs, names)
    n = len(pairs)
    states = (0, 1)
    for s, a, b in product(states, range(n), range(n)):
        assert pairs[table[a][b]][1][s] == pairs[b][1][pairs[a][1][s]]
    matrices = [augmentation_matrix(p[0]) for p in pairs]
    row_coordinates = ((0, 0), (1, 0), (0, 1))
    vectors = [row_coordinates[p[0][0]] for p in pairs]
    covector = (0, 1)
    c = [p[1][0] for p in pairs]
    chi = [p[1][1] - p[1][0] for p in pairs]
    ell = [(0, 0), covector]
    for m in range(n):
        assert covector_matrix(covector, matrices[m]) == tuple(chi[m] * x for x in covector)
        for s in states:
            right = covector_matrix(ell[s], matrices[m])
            assert ell[pairs[m][1][s]] == tuple(right[i] + c[m] * covector[i]
                                               for i in range(2))

    def dot(v, w):
        return sum(x * y for x, y in zip(v, w))

    def f_source(a, b):
        return c[b] * dot(covector, vectors[a])

    def f_state(a, s):
        return dot(ell[s], vectors[a])

    def t_source(a, b, d):
        return dot(covector, vectors[a]) * c[b] * f_source(b, d)

    def t_state(a, b, s):
        return dot(covector, vectors[a]) * c[b] * f_state(b, s)

    source_arrows = tuple(range(1, n))
    cocycle_checks = 0
    for a, b, d in product(source_arrows, repeat=3):
        value = f_source(b, d) - f_source(table[b][a], d) + f_source(a, table[d][b]) - f_source(a, b)
        assert value == 0
        cocycle_checks += 1
    for a, b, s in product(source_arrows, source_arrows, states):
        value = f_state(b, s) - f_state(table[b][a], s) + f_state(a, pairs[b][1][s]) - f_source(a, b)
        assert value == 0
        cocycle_checks += 1
    primitive_checks = 0
    nonzero_cup_values = 0
    for a, b, d, t in product(source_arrows, repeat=4):
        value = (t_source(b, d, t) - t_source(table[b][a], d, t)
                 + t_source(a, table[d][b], t) - t_source(a, b, table[t][d])
                 + t_source(a, b, d))
        cup = f_source(a, b) * f_source(d, t)
        assert value == cup
        primitive_checks += 1
        nonzero_cup_values += (cup != 0)
    for a, b, d, s in product(source_arrows, source_arrows, source_arrows, states):
        value = (t_state(b, d, s) - t_state(table[b][a], d, s)
                 + t_state(a, table[d][b], s) - t_state(a, b, pairs[d][1][s])
                 + t_source(a, b, d))
        cup = f_source(a, b) * f_state(d, s)
        assert value == cup
        primitive_checks += 1
        nonzero_cup_values += (cup != 0)

    # A literal integral 2-cycle in the original source subcategory.
    # z = [k20-k00 | k01-k00], extended bilinearly.
    k20, k00, k01, k21 = [names.index(x) for x in ('k20', 'k00', 'k01', 'k21')]
    z = Counter()
    for a, u in ((k20, 1), (k00, -1)):
        for b, v in ((k01, 1), (k00, -1)):
            z[(a, b)] += u * v
    boundary = Counter()
    for (a, b), coefficient in z.items():
        boundary[b] += coefficient
        if table[b][a] != 0:
            boundary[table[b][a]] -= coefficient
        boundary[a] += coefficient
    assert all(x == 0 for x in boundary.values())
    evaluation = sum(coefficient * f_source(a, b) for (a, b), coefficient in z.items())
    assert evaluation == 1 and nonzero_cup_values > 0

    a, b, d, s = k20, k21, k21, 0
    faces = [t_state(b, d, s), -t_state(table[b][a], d, s),
             t_state(a, table[d][b], s), -t_state(a, b, pairs[d][1][s]),
             t_source(a, b, d)]
    cup = f_source(a, b) * f_state(d, s)
    assert sum(faces) == cup == 0
    assert sum(faces[:-1]) - cup == -1
    report.update({
        'right_act': {'states': list(states),
                      'maps_by_actor': [list(p[1]) for p in pairs],
                      'action_law_checks': 2 * n ** 2},
        'integral_covector': list(covector),
        'state_covectors': [list(v) for v in ell],
        'extension_form_checks': 3 * n,
        'normalized_cocycle_checks': cocycle_checks,
        'normalized_primitive_checks': primitive_checks,
        'nonzero_cup_cochain_values': nonzero_cup_values,
        'nonzero_integral_class_cycle': {
            'terms': [{'coefficient': coefficient, 'string': [names[a], names[b]]}
                      for (a, b), coefficient in sorted(z.items())],
            'boundary_zero': True, 'cocycle_evaluation': evaluation,
        },
        'omitted_final_face_control': {
            'four_string': [names[a], names[b], names[d], 'state_0'],
            'signed_five_face_values': faces, 'cup_value': cup,
            'full_boundary_value': sum(faces),
            'boundary_minus_cup_after_omission': sum(faces[:-1]) - cup,
            'failure_detected': True,
        },
    })
    return report


def control_zero_covector_branch():
    rows = (ID_ROW,) + CONSTANTS + ((0, 0, 1), (1, 1, 0))
    pairs = [(r, ID_COL) for r in rows]
    pairs += [((i, i, i), (j, j)) for i in range(3) for j in range(2)]
    names = ['row_' + label(r) for r in rows]
    names[0] = '1'
    names += ['k%d%d' % (i, j) for i in range(3) for j in range(2)]
    table, report = literal_monoid(pairs, names)
    del table
    nonconstant = [p[0] for p in pairs if p[1][0] != p[1][1]]
    fixed_rows = [i for i in range(3) if all(f[i] == i for f in nonconstant)]
    assert not fixed_rows
    annihilator = names.index('row_000')
    assert augmentation_matrix(pairs[annihilator][0]) == ZERO
    assert pairs[annihilator][1] == ID_COL
    report.update({
        'common_fixed_rows_for_nonconstant_column_actors': fixed_rows,
        'actor_forcing_every_extension_lambda_zero': names[annihilator],
        'forcing_identity': 'lambda * 0 = 1 * lambda, hence lambda = 0 over Z',
        'omitted_zero_covector_branch_failure_detected': True,
        'scope': 'This source meets the theorem and has no common fixed row; '
                 'it tests the necessity of retaining the zero-covector proof branch.',
    })
    return report


def main():
    report = {
        'task': 'B-00719 / E:FINMON:C:dual-row-all-act-cups',
        'executed_at_utc': datetime.now(timezone.utc).isoformat(),
        'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Definition-based exact integer/rational controls. No archival '
                 'monoid tables, target proof, target metadata, or producer code used. '
                 'The general integral proof is separate.',
        'row_images': control_row_images(),
        'eight_element_integral_cup_control': control_cup_primitive(),
        'twelve_element_zero_covector_control': control_zero_covector_branch(),
        'all_checks_passed': True,
    }
    destination = Path('work_notes/c7_b719_integral_controls.json')
    with destination.open('x', encoding='utf-8') as output:
        json.dump(report, output, indent=2)
        output.write('\n')
    print(json.dumps({
        'output': str(destination), 'sha256': sha256(destination.read_bytes()).hexdigest(),
        'executed_at_utc': report['executed_at_utc'],
        'row_image_monoids': report['row_images']['number_of_images'],
        'cocycle_checks': report['eight_element_integral_cup_control']['normalized_cocycle_checks'],
        'primitive_checks': report['eight_element_integral_cup_control']['normalized_primitive_checks'],
        'all_checks_passed': True,
    }, indent=2))


if __name__ == '__main__':
    main()
