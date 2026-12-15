#!/usr/bin/env python3
"""Literal order-20 images in the recovered rank-two hulls 137 and 188.

This calculation addresses only these two hulls and their order-20
submonoids. It supplies explicit definitions, not the full six-hull
classification or a statement about nonfaithful sources.
"""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import json
import time

import flint

from recover_rank_two_hulls import augmentation


def multiply(a, b):
    sigma, tau = a
    alpha, beta = b
    return tuple(sigma[x] for x in alpha), tuple(beta[x] for x in tau)


def relabel(a, p, q, opposite):
    if opposite:
        a = a[1], a[0]
    ip = tuple(p.index(i) for i in range(4))
    iq = tuple(q.index(i) for i in range(4))
    return tuple(p[a[0][ip[i]]] for i in range(4)), tuple(q[a[1][iq[i]]] for i in range(4))


def differential(actors, degree, prime=None):
    """Normalized two-sided bar over the contracted unital algebra."""
    n = len(actors)
    index = {x: i for i, x in enumerate(actors)}
    letters = list(range(17, n))
    table = [[index[multiply(a, b)] for b in actors] for a in actors]
    source = [(j, word, i) for j in range(3)
              for word in product(letters, repeat=degree) for i in range(3)]
    target = [(j, word, i) for j in range(3)
              for word in product(letters, repeat=degree - 1) for i in range(3)]
    ix = {x: i for i, x in enumerate(target)}
    matrix = flint.nmod_mat(len(target), len(source), prime) if prime else flint.fmpz_mat(len(target), len(source))
    aug = {x: (augmentation(actors[x][0]), augmentation(actors[x][1])) for x in letters}

    def add(key, column, value):
        if value:
            row = ix[key]
            matrix[row, column] = (int(matrix[row, column]) + value) % prime if prime else int(matrix[row, column]) + value

    for column, (j, word, i) in enumerate(source):
        for jj in range(3):
            add((jj, word[1:], i), column, aug[word[0]][1][jj][j])
        for k in range(degree - 1):
            m = table[word[k]][word[k + 1]]
            if m in letters:
                add((j, word[:k] + (m,) + word[k + 2:], i), column, (-1)**(k + 1))
        for ii in range(3):
            add((j, word[:-1], ii), column, (-1)**degree * aug[word[-1]][0][ii][i])
    return matrix


def main():
    start = time.monotonic()
    path = Path(__file__).with_name('recovered_rank_two_hulls.json')
    records = json.loads(path.read_text())['hulls']
    band = [((i,) * 4, (j,) * 4) for i in range(4) for j in range(4)]
    one = tuple(range(4)), tuple(range(4))
    output = {'scope': 'order-20 submonoids of recovered hulls 137 and 188', 'hulls': [], 'images': []}
    for record in records:
        lex = [tuple(map(tuple, x)) for x in record['actors_lexicographic']]
        actors = band + [a for a in lex if a not in band]
        index = {a: i for i, a in enumerate(actors)}
        identity = index[one]
        table = [[index[multiply(a, b)] for b in actors] for a in actors]
        forbidden = []
        for a in range(len(actors)):
            powers = []
            x = a
            while x not in powers:
                powers.append(x)
                x = table[x][a]
            group = powers[powers.index(x):]
            if len(group) == 1:
                continue
            e = next(g for g in group if table[g][g] == g)
            g = table[e][a]
            chars = [sum(f[3 * (actors[h][1][0] - 1) + actors[g][0][0] - 1]
                         if actors[h][1][0] and actors[g][0][0] else 0 for h in group) % len(group)
                     for f in record['balanced_forms']]
            if any(chars):
                forbidden.append(a)
        options = [a for a in range(16, len(actors)) if a != identity and a not in forbidden]
        candidates = {}
        closed = 0
        for choice in combinations(options, 3):
            inds = list(range(16)) + [identity] + list(choice)
            subset = set(inds)
            if any(table[a][b] not in subset for a in subset for b in subset):
                continue
            closed += 1
            selected = [actors[a] for a in inds]
            d1 = differential(selected, 1, 2)
            if d1.rank() != 7:
                continue
            d2 = differential(selected, 2, 2)
            if 27 - 7 - d2.rank() != 0:
                continue
            d3 = differential(selected, 3, 2)
            b4 = 81 - d2.rank() - d3.rank()
            assert d1 * d2 == flint.nmod_mat(d1.nrows(), d2.ncols(), 2)
            assert d2 * d3 == flint.nmod_mat(d2.nrows(), d3.ncols(), 2)
            if b4:
                candidates[choice] = {'H2_H4_F2': [2, 0, b4]}
        permutations_of_hull = []
        for p in permutations(range(4)):
            for q in permutations(range(4)):
                for opposite in (False, True):
                    changed = [relabel(a, p, q, opposite) for a in actors]
                    if all(a in index for a in changed):
                        permutations_of_hull.append(tuple(index[a] for a in changed))
        unseen = set(candidates)
        representatives = []
        while unseen:
            first = min(unseen)
            orbit = {tuple(sorted(g[x] for x in first)) for g in permutations_of_hull}
            assert orbit <= unseen
            unseen.difference_update(orbit)
            representatives.append((first, sorted(orbit)))
        output['hulls'].append({'orbit': record['orbit'], 'forbidden_actor_indices': forbidden,
                                 'order20_closed_subsets': closed, 'retained_labelled': len(candidates),
                                 'retained_orbits': len(representatives),
                                 'automorphisms_and_anti': len(permutations_of_hull)})
        for choice, orbit in representatives:
            selected = [actors[x] for x in list(range(16)) + [identity] + list(choice)]
            d = [differential(selected, i) for i in range(1, 5)]
            assert all(d[i] * d[i + 1] == flint.fmpz_mat(d[i].nrows(), d[i + 1].ncols()) for i in range(3))
            ranks = [x.rank() for x in d]
            betti = [9 - ranks[0]] + [9 * 3**i - ranks[i - 1] - ranks[i] for i in range(1, 4)]
            image = {'hull': record['orbit'], 'outside_hull_indices': [identity] + list(choice),
                     'literal_orbit': orbit, 'actors_band_first_identity16': selected,
                     'table': [[selected.index(multiply(a, b)) for b in selected] for a in selected],
                     'H2_H4_F2': candidates[choice]['H2_H4_F2'],
                     'rational_differential_ranks_1_to_4': ranks, 'H2_H5_Q': betti}
            output['images'].append(image)
        print('Hull', record['orbit'], output['hulls'][-1], flush=True)
    output['seconds'] = round(time.monotonic() - start, 3)
    Path(__file__).with_name('recovered_rank_two_images.json').write_text(json.dumps(output, indent=2) + '\n')
    print('Images', len(output['images']), 'H2-H5', [x['H2_H5_Q'] for x in output['images']], flush=True)


if __name__ == '__main__':
    main()
