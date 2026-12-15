#!/usr/bin/env python3
"""Exact rational Tor_1/Tor_3 for the explicit rank-two profile lifts.

Every computation is over the actual contracted algebra of its literal
source.  Finite free prefixes are constructed by taking full rational
kernels and generating their complete A-spans.  The tensor differential
is obtained from the coefficients of each free generator's actual image.
No vanishing tail or higher-homology property of a quotient is used.
"""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import argparse
import json
import time

import flint
import numpy as np

from recover_rank_two_hulls import augmentation

ROOT = Path(__file__).parent


def cols_matrix(columns, rows=None):
    if not columns:
        return flint.fmpz_mat(rows or 0, 0)
    return flint.fmpz_mat(columns).transpose()


def kernel(matrix):
    raw, nullity = matrix.nullspace()
    result = []
    for j in range(nullity):
        col = [int(raw[i, j]) for i in range(matrix.ncols())]
        div = gcd(*col)
        assert div
        col = [x // div for x in col]
        if next(x for x in col if x) < 0:
            col = [-x for x in col]
        result.append(col)
    return result


def matrix_column(matrix, j):
    return [int(matrix[i, j]) for i in range(matrix.nrows())]


def image_normalization(image):
    """Find x,y,z=xy and the cyclic module kernel lines x+kz,y+lz."""
    table = image['multiplication']
    acts = image['actors']
    products = [(a, b, table[a][b]) for a in range(17, 20)
                for b in range(17, 20) if table[a][b] >= 17]
    assert len(products) == 1
    x, y, z = products[0]
    ordered = [0, x, y, z]
    actions = [[flint.fmpz_mat(augmentation(acts[a][side])) for a in ordered] for side in (0, 1)]
    parameters = []
    for side in (0, 1):
        basis = None
        for j in range(3):
            surjection = cols_matrix([matrix_column(m, j) for m in actions[side]])
            if surjection.rank() == 3:
                basis = surjection
                break
        assert basis is not None
        ker = kernel(basis)
        assert len(ker) == 1 and ker[0][0] == 0
        pivot = 1 if side == 0 else 2
        other = 2 if side == 0 else 1
        assert ker[0][other] == 0 and abs(ker[0][pivot]) == 1
        parameters.append(ker[0][3] // ker[0][pivot])
    return ordered, parameters


def reconstruct(image, item):
    """Full table, then an integral basis 1,x+kz,y+lz,z,n_1,n_2."""
    source = image['multiplication']
    extras = item['extras']
    n = 20 + len(extras)
    profiles = list(range(20)) + extras
    table = np.empty((n, n), dtype=np.int16)
    outside = list(range(17, n))
    values = item['outside_products']
    assert len(values) == len(outside)**2
    for a in range(n):
        for b in range(n):
            if a == 0:
                v = b
            elif b == 0:
                v = a
            elif 1 <= a <= 16 or 1 <= b <= 16:
                v = source[profiles[a]][profiles[b]]
            else:
                v = values[(a - 17) * len(outside) + b - 17]
            assert 0 <= v < n and profiles[v] == source[profiles[a]][profiles[b]]
            table[a, b] = v
    assert np.array_equal(table[table[:, :, None], np.arange(n)[None, None, :]],
                          table[np.arange(n)[:, None, None], table[None, :, :]])
    ordered, (kappa, lam) = image_normalization(image)
    ordered += list(range(20, n))
    q = len(ordered)
    ix = {a: i for i, a in enumerate(ordered)}
    # Columns express the new basis in the old contracted monoid basis.
    change = flint.fmpz_mat(q, q)
    for i in range(q):
        change[i, i] = 1
    change[3, 1] = kappa
    change[3, 2] = lam
    for j, p in enumerate(extras, 4):
        if p in ix:
            change[ix[p], j] = -1
    inverse = flint.fmpq_mat(change).inv()
    assert all(inverse[i, j].denominator == 1 for i in range(q) for j in range(q))
    inverse = flint.fmpz_mat([[int(inverse[i, j]) for j in range(q)] for i in range(q)])
    tensor = []
    for a in range(q):
        for b in range(q):
            old = [0] * q
            for i in range(q):
                for j in range(q):
                    result = int(table[ordered[i], ordered[j]])
                    if result in ix:
                        old[ix[result]] += int(change[i, a]) * int(change[j, b])
            vector = inverse * cols_matrix([old])
            tensor.extend(matrix_column(vector, 0))
    # The normalized modules have bases (v,yv,zv) and (w,wx,wz).
    # Check these conjugacies against all the actual profile actions.
    for side in (0, 1):
        old_actions = [flint.fmpz_mat(augmentation(image['actors'][profiles[a]][side])) for a in ordered]
        changed_actions = []
        for j in range(q):
            mat = flint.fmpz_mat(3, 3)
            for i in range(q):
                mat += int(change[i, j]) * old_actions[i]
            changed_actions.append(mat)
        cyclic = None
        for j in range(3):
            raw = cols_matrix([matrix_column(m, j) for m in old_actions[:4]])
            if raw.rank() == 3:
                cyclic = j
                break
        assert cyclic is not None
        selected = (0, 2, 3) if side == 0 else (0, 1, 3)
        coordinate = cols_matrix([matrix_column(changed_actions[t], cyclic) for t in selected])
        canonical_actions = module_actions(q, side)
        assert coordinate.rank() == 3
        assert all(changed_actions[a] * coordinate == coordinate * canonical_actions[a] for a in range(q))
    return q, tuple(tensor)


def module_actions(q, side):
    answer = [flint.fmpz_mat(3, 3) for _ in range(q)]
    for i in range(3):
        answer[0][i, i] = 1
    if side == 0:
        answer[1][2, 1] = 1
        answer[2][1, 0] = 1
    else:
        answer[1][1, 0] = 1
        answer[2][2, 1] = 1
    answer[3][2, 0] = 1
    return answer


def prefix(q, tensor):
    multiplication = [[tensor[(a * q + b) * q:(a * q + b + 1) * q]
                       for b in range(q)] for a in range(q)]
    sparse = [[[(c, v) for c, v in enumerate(multiplication[a][b]) if v]
               for b in range(q)] for a in range(q)]
    right = module_actions(q, 1)
    left = module_actions(q, 0)
    # Check the two module laws separately, in their proper handed order.
    for a in range(q):
        for b in range(q):
            lv = flint.fmpz_mat(3, 3)
            rv = flint.fmpz_mat(3, 3)
            for c, coefficient in sparse[a][b]:
                lv += coefficient * left[c]
                rv += coefficient * right[c]
            assert left[a] * left[b] == lv
            assert right[b] * right[a] == rv

    def orbit(v):
        columns = []
        for a in range(q):
            col = [0] * len(v)
            for block in range(len(v) // q):
                for b in range(q):
                    coefficient = v[block * q + b]
                    if coefficient:
                        for c, value in sparse[a][b]:
                            col[block * q + c] += coefficient * value
            columns.append(col)
        return columns

    def cover(basis):
        if not basis:
            return [], []
        dim = len(basis)
        candidates = list(basis)
        if dim > 1:
            candidates.append([sum(v[i] for v in basis) for i in range(len(basis[0]))])
            candidates.append([sum((j % 3 + 1) * v[i] for j, v in enumerate(basis)) for i in range(len(basis[0]))])
        covered = []
        generators = []
        rank = 0
        while rank < dim:
            best = None
            best_columns = None
            best_rank = rank
            for v in candidates:
                columns = orbit(v)
                new_rank = cols_matrix(covered + columns).rank()
                if new_rank > best_rank:
                    best, best_columns, best_rank = v, columns, new_rank
                    if new_rank == dim:
                        break
            assert best is not None
            generators.append(best)
            covered.extend(best_columns)
            rank = best_rank
        return generators, covered

    augmentation_matrix = cols_matrix([matrix_column(a, 0) for a in left])
    assert augmentation_matrix.rank() == 3
    last = augmentation_matrix
    generators_by_degree = []
    free_ranks = [1]
    tensor_matrices = []
    exact_ranks = []
    kernel_dimensions = []
    homology = {}
    for degree in range(1, 5):
        basis = kernel(last)
        generators, columns = cover(basis)
        differential = cols_matrix(columns, last.ncols())
        assert differential.nrows() == last.ncols()
        assert last * differential == flint.fmpz_mat(last.nrows(), differential.ncols())
        assert differential.rank() == len(basis)
        exact_ranks.append(differential.rank())
        kernel_dimensions.append(len(basis))
        source_rank = len(generators)
        target_rank = free_ranks[-1]
        tensor_matrix = flint.fmpz_mat(3 * target_rank, 3 * source_rank)
        for j, v in enumerate(generators):
            for i in range(target_rank):
                block = flint.fmpz_mat(3, 3)
                for a in range(q):
                    block += v[i * q + a] * right[a]
                for row in range(3):
                    for column in range(3):
                        tensor_matrix[3 * i + row, 3 * j + column] = block[row, column]
        if tensor_matrices:
            previous = tensor_matrices[-1]
            assert previous * tensor_matrix == flint.fmpz_mat(previous.nrows(), tensor_matrix.ncols())
        tensor_matrices.append(tensor_matrix)
        free_ranks.append(source_rank)
        generators_by_degree.append(generators)
        last = differential
        if degree == 2:
            homology[1] = 3 * free_ranks[1] - tensor_matrices[0].rank() - tensor_matrices[1].rank()
            assert homology[1] >= 0
            if homology[1]:
                break
        if degree == 4:
            homology[3] = 3 * free_ranks[3] - tensor_matrices[2].rank() - tensor_matrices[3].rank()
            assert homology[3] > 0
    assert homology[1] or homology.get(3, 0)
    return {'free_ranks': free_ranks, 'kernel_dimensions': kernel_dimensions,
            'exact_map_ranks': exact_ranks, 'generator_images': generators_by_degree,
            'tensor_map_ranks': [x.rank() for x in tensor_matrices], 'Tor_dimensions': homology}


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--limit', type=int)
    options = args.parse_args()
    start = time.monotonic()
    images = json.loads((ROOT / 'rank_two_eight_images_definition.json').read_text())['images']
    lifts = [json.loads(s) for s in (ROOT / 'rank_two_lifts.jsonl').read_text().splitlines()]
    if options.limit:
        lifts = lifts[:options.limit]
    algebras = {}
    assignments = []
    algebra_data = []
    counts = Counter()
    for number, item in enumerate(lifts):
        q, tensor = reconstruct(images[item['image']], item)
        key = q, tensor
        if key not in algebras:
            algebras[key] = len(algebra_data)
            proof = prefix(q, tensor)
            algebra_data.append({'dimension': q, 'multiplication_coefficients': tensor, **proof})
        index = algebras[key]
        assignments.append(index)
        result = algebra_data[index]['Tor_dimensions']
        kind = 'H3' if result[1] else 'H5'
        counts[20 + len(item['extras']), kind] += 1
        if number % 1000 == 0:
            print('sources', number + 1, 'algebras', len(algebra_data), 'seconds', round(time.monotonic() - start, 2), flush=True)
    result = {'complete': not options.limit, 'source_count': len(lifts),
              'distinct_normalized_algebras': len(algebra_data),
              'counts': {f'{a}_{b}': c for (a, b), c in sorted(counts.items())},
              'algebras': algebra_data, 'source_to_algebra': assignments,
              'seconds': round(time.monotonic() - start, 3)}
    filename = 'rank_two_lift_tor_exact.json' if not options.limit else 'rank_two_lift_tor_prefix_sample.json'
    (ROOT / filename).write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print({k: v for k, v in result.items() if k not in ('algebras', 'source_to_algebra')}, flush=True)


if __name__ == '__main__':
    main()
