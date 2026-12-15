#!/usr/bin/env python3
"""Independent bounded B568 family and integral lattice certificates.

No old census, target program, or target output is read. The only literal
input is the five-element contracted table and the stated image sizes.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
"""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json
import time

HERE = Path(__file__).resolve().parent
ATTRIBUTION = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6'
OUTSIDE = ['1', 'e', 'a', 'b', 'c']
CONTRACTED = [[0, 1, 2, 3, 4], [1, 1, 2, -1, 4],
              [2, -1, -1, 4, -1], [3, 3, -1, -1, -1],
              [4, 4, -1, -1, -1]]


def compose(s, t):
    return tuple(s[t[i]] for i in range(len(t)))


def conjugate(t, p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(p[t[inv[j]]] for j in range(len(p)))


def action_word(actions):
    return tuple(x for t in actions for x in t)


def check_actions(actions, sizes, right=False):
    n = len(actions[0])
    assert actions[0] == tuple(range(n))
    assert tuple(len(set(t)) for t in actions) == tuple(sizes)
    for i, j in product(range(5), repeat=2):
        c = compose(actions[j], actions[i]) if right else compose(actions[i], actions[j])
        u = CONTRACTED[i][j]
        assert c == actions[u] if u >= 0 else len(set(c)) == 1


def centralizer(e):
    return [p for p in permutations(range(len(e))) if conjugate(e, p) == e]


def orbit_records(e, candidates, tag):
    group = centralizer(e)
    candidates = sorted(set(candidates), key=action_word)
    candidate_set = set(candidates)
    canonical = {}
    fixed_counts = []
    for p in group:
        fixed_counts.append(sum(tuple(conjugate(t, p) for t in a) == a for a in candidates))
    for actions in candidates:
        orbit = {tuple(conjugate(t, p) for t in actions) for p in group}
        assert orbit <= candidate_set
        rep = min(orbit, key=action_word)
        canonical[rep] = orbit
    records = []
    covered = set()
    for rep, orbit in sorted(canonical.items(), key=lambda item: action_word(item[0])):
        assert not covered.intersection(orbit)
        covered.update(orbit)
        stabilizer = [p for p in group if tuple(conjugate(t, p) for t in rep) == rep]
        assert len(orbit) * len(stabilizer) == len(group)
        records.append(dict(actions=rep, stabilizer=stabilizer,
                            centralizer_orbit_size=len(orbit),
                            full_point_orbit_size=factorial(len(e)) // len(stabilizer)))
    assert covered == candidate_set
    assert sum(fixed_counts) == len(group) * len(records)
    summary = dict(fiber_sizes=tag, canonical_idempotent=e,
                   canonical_idempotent_centralizer_order=len(group),
                   labelled_candidates=len(candidates), point_orbits=len(records),
                   centralizer_permutations=group, burnside_fixed_counts=fixed_counts,
                   stabilizer_orders=dict(sorted(Counter(len(r['stabilizer']) for r in records).items())))
    return records, summary


def difference(a, b, n):
    return [int(a == i) - int(b == i) for i in range(1, n)]


def matrix_from_columns(cols):
    return [list(row) for row in zip(*cols)]


def augment(t):
    return matrix_from_columns([difference(t[j], t[0], len(t)) for j in range(1, len(t))])


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def determinant(a):
    a = [row[:] for row in a]
    n = len(a)
    den, sign = 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % den == 0
                a[i][j] = numerator // den
            a[i][k] = 0
        den = pivot
    return sign * a[-1][-1]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def zero(n):
    return [[0] * n for _ in range(n)]


ROW_STANDARD = [identity(2), [[1, 0], [0, 0]], zero(2),
                [[0, 0], [1, 0]], zero(2)]
we = zero(5)
we[1][1] = we[3][3] = 1
wb = zero(5)
wb[1][0] = wb[3][2] = 1
COLUMN_STANDARD = [identity(5), we, zero(5), wb, zero(5)]
BALANCED_FORMS = [
    [[0, 1], [1, 0], [0, 0], [0, 0], [0, 0]],
    [[0, 0], [0, 0], [0, 1], [1, 0], [0, 0]],
]


def lattice_check(actions, basis, standard):
    basis_matrix = matrix_from_columns(basis)
    det = determinant(basis_matrix)
    assert abs(det) == 1
    for actual, normal in zip(actions, standard):
        assert multiply(augment(actual), basis_matrix) == multiply(basis_matrix, normal)
    return dict(basis_columns=basis, determinant=det,
                all_five_integral_intertwining_equations=True)


def row_lattice(actions):
    e, b = actions[1], actions[3]
    fixed = [i for i in range(3) if e[i] == i]
    ve = difference(fixed[1], fixed[0], 3)
    vf = difference(b[fixed[1]], b[fixed[0]], 3)
    return lattice_check(actions, [ve, vf], ROW_STANDARD)


def column_lattice(actions):
    e, b = actions[1], actions[3]
    fixed = [i for i in range(6) if e[i] == i]
    leaves = [i for i in range(6) if e[i] != i]
    z = b[fixed[0]]
    assert all(b[i] == z for i in fixed)
    t1, t2 = [i for i in fixed if i != z]
    x1 = next(i for i in leaves if b[i] == t1)
    x2 = next(i for i in leaves if b[i] == t2)
    x0 = next(i for i in leaves if i not in (x1, x2))
    w1, w2 = difference(t1, z, 6), difference(t2, z, 6)
    v1, v2 = difference(x1, e[x1], 6), difference(x2, e[x2], 6)
    v0 = difference(x0, e[x0], 6)
    if b[x0] == t1:
        v0 = [x - y for x, y in zip(v0, v1)]
    elif b[x0] == t2:
        v0 = [x - y for x, y in zip(v0, v2)]
    else:
        assert b[x0] == z
    result = lattice_check(actions, [v1, w1, v2, w2, v0], COLUMN_STANDARD)
    result.update(fixed_points=fixed, common_b_value=z,
                  b_target_basis=[t1, t2], primitive_preimages=[x1, x2],
                  residual_leaf=x0)
    return result


def band(i, j):
    return 5 + 6 * i + j


def make_source(row, col):
    table = [[None] * 23 for _ in range(23)]
    for x, y in product(range(5), repeat=2):
        u = CONTRACTED[x][y]
        if u >= 0:
            table[x][y] = u
        else:
            rho = compose(row[x], row[y])
            tau = compose(col[y], col[x])
            assert len(set(rho)) == len(set(tau)) == 1
            table[x][y] = band(rho[0], tau[0])
    for x in range(5):
        for i, j in product(range(3), range(6)):
            table[x][band(i, j)] = band(row[x][i], j)
            table[band(i, j)][x] = band(i, col[x][j])
    for i, j, k, ell in product(range(3), range(6), range(3), range(6)):
        table[band(i, j)][band(k, ell)] = band(i, ell)
    assert table[0] == list(range(23))
    assert [r[0] for r in table] == list(range(23))
    for x in range(23):
        for y in range(23):
            row_xy, row_x, row_y = table[table[x][y]], table[x], table[y]
            for z in range(23):
                assert row_xy[z] == row_x[row_y[z]]
        for i, j in product(range(3), range(6)):
            assert table[table[band(i, 0)][x]][band(0, j)] == band(i, j)
    # Actual image labels: 1,e,b followed by the same eighteen band labels.
    quotient = [0, 1, None, 2, None] + list(range(3, 21))
    for x in (2, 4):
        assert len(set(row[x])) == len(set(col[x])) == 1
        quotient[x] = 3 + 6 * row[x][0] + col[x][0]
    representatives = [0, 1, 3] + list(range(5, 23))
    image_table = [[quotient[table[x][y]] for y in representatives] for x in representatives]
    for x, y in product(range(23), repeat=2):
        assert quotient[table[x][y]] == image_table[quotient[x]][quotient[y]]
    image_pairs = {(row[x], col[x]) for x in range(5)}
    image_pairs |= {(tuple([i] * 3), tuple([j] * 6))
                    for i, j in product(range(3), range(6))}
    assert len(image_pairs) == 21
    expected_image_contracted = [[0, 1, 2], [1, 1, -1], [2, 2, -1]]
    assert [[v if v < 3 else -1 for v in r[:3]] for r in image_table[:3]] == expected_image_contracted
    return table, quotient


def main():
    started = time.monotonic()
    row_e = (0, 0, 2)
    row_candidates = []
    for b in [(0, 0, 1), (1, 1, 0)]:
        for p in [0, 2]:
            a = tuple([p] * 3)
            actions = (tuple(range(3)), row_e, a, b, a)
            check_actions(actions, (3, 2, 1, 2, 1))
            row_candidates.append(actions)
    rows, row_summary = orbit_records(row_e, row_candidates, [2, 1])
    for i, row in enumerate(rows):
        row.update(row_type=i, integral_lattice=row_lattice(row['actions']))

    columns, column_summaries = [], []
    for fiber_sizes, e in [([4, 1, 1], (0, 0, 0, 0, 4, 5)),
                           ([3, 2, 1], (0, 0, 0, 3, 3, 5)),
                           ([2, 2, 2], (0, 0, 2, 2, 4, 4))]:
        fixed = [i for i in range(6) if e[i] == i]
        leaves = [i for i in range(6) if e[i] != i]
        candidates = []
        for z in fixed:
            for values in product(fixed, repeat=3):
                if set(values) | {z} != set(fixed):
                    continue
                b = [z] * 6
                for i, value in zip(leaves, values):
                    b[i] = value
                b = tuple(b)
                for p in range(6):
                    actions = (tuple(range(6)), e, tuple([p] * 6), b, tuple([b[p]] * 6))
                    check_actions(actions, (6, 3, 1, 3, 1), right=True)
                    candidates.append(actions)
        records, summary = orbit_records(e, candidates, fiber_sizes)
        for record in records:
            record.update(column_type=len(columns), fiber_sizes=fiber_sizes,
                          integral_lattice=column_lattice(record['actions']))
            columns.append(record)
        column_summaries.append(summary)
    labelled_rows = sum(r['full_point_orbit_size'] for r in rows)
    labelled_columns = sum(r['full_point_orbit_size'] for r in columns)
    assert labelled_columns == sum(factorial(6) // s['canonical_idempotent_centralizer_order']
                                  * s['labelled_candidates'] for s in column_summaries)
    for l in BALANCED_FORMS:
        for w, v in zip(COLUMN_STANDARD, ROW_STANDARD):
            assert multiply(transpose(w), l) == multiply(l, v)

    for filename, records in [('row_types.json', rows), ('column_types.json', columns)]:
        (HERE / filename).write_text(json.dumps(records, indent=2) + '\n')
    family_count = 0
    with (HERE / 'family_sources.jsonl').open('w') as stream:
        for row, col in product(rows, columns):
            table, quotient = make_source(row['actions'], col['actions'])
            stream.write(json.dumps(dict(source_index=family_count,
                                         row_type=row['row_type'], column_type=col['column_type'],
                                         table=table, actual_image_quotient=quotient),
                                    separators=(',', ':')) + '\n')
            family_count += 1
    definitions = dict(attribution=ATTRIBUTION, outside_labels=OUTSIDE,
                       contracted_table=CONTRACTED, band_label='5+6*i+j; 0<=i<3, 0<=j<6',
                       source_identity_label=0, row_standard_matrices=ROW_STANDARD,
                       column_standard_matrices=COLUMN_STANDARD,
                       column_standard_basis=['f_1','b_1','f_2','b_2','simple_f'],
                       row_standard_basis=['bar_e','bar_b'],
                       balanced_form_basis=BALANCED_FORMS,
                       actual_image_label='0=1,1=e,2=b; band=3+6*i+j',
                       image_contracted_table=[[0,1,2],[1,1,-1],[2,2,-1]])
    (HERE / 'definitions.json').write_text(json.dumps(definitions, indent=2) + '\n')
    summary = dict(attribution=ATTRIBUTION, row_orbits=len(rows), column_orbits=len(columns),
                   family_sources=family_count, labelled_row_actions=labelled_rows,
                   labelled_column_actions=labelled_columns,
                   row_orbit_summary=row_summary, column_orbit_summaries=column_summaries,
                   source_associativity_equalities=family_count * 23 ** 3,
                   source_minimal_band_equalities=family_count * 23 * 18,
                   quotient_homomorphism_equalities=family_count * 23 ** 2,
                   all_source_identities_and_minimal_bands_checked=True,
                   all_integral_module_basis_determinants_are_units=True,
                   all_actual_action_images_have_order_21=True,
                   rank_correction_matrix=[[0,1],[1,0]], rank_correction_determinant=-1,
                   homology_by_uniform_integral_resolution={'0':'Z','1':'0','2':'Z^2','3':'0','4':'Z','n>4':'0'},
                   integral_cup_proof='Actual image quotient has projective integral row module; integral H2 pullback is an isomorphism.',
                   bar_homology_or_cup_census_executed=False,
                   elapsed_seconds=round(time.monotonic()-started, 6))
    (HERE / 'family_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps({k:v for k,v in summary.items()
                      if k not in ('row_orbit_summary','column_orbit_summaries')}, indent=2))
    print('Column orbit counts by fiber type:')
    for s in column_summaries:
        print(json.dumps(dict(fiber_sizes=s['fiber_sizes'], orbits=s['point_orbits'],
                              centralizer=s['canonical_idempotent_centralizer_order'],
                              stabilizers=s['stabilizer_orders'], fixed_counts=s['burnside_fixed_counts'])))


if __name__ == '__main__':
    main()
