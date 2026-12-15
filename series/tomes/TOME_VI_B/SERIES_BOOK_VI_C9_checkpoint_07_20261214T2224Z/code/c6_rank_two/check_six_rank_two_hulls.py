#!/usr/bin/env python3
"""Bounded closure, binary homology, and rational H3 in six literal hulls.

This verifies only the explicit six-hull assertions. It is not a check
of the global 577-orbit classification. Existing eight-image homology
is reused by exact literal transformation-subset identification.
"""
from collections import Counter, deque
from itertools import combinations, permutations, product
from pathlib import Path
import json
import time

import flint

from recover_rank_two_images import multiply, relabel, differential
from check_rank_two_lift_tor import kernel, cols_matrix

ROOT = Path(__file__).parent


def elements(mask):
    result = []
    while mask:
        bit = mask & -mask
        result.append(bit.bit_length() - 1)
        mask -= bit
    return result


def main():
    start = time.monotonic()
    definitions = json.loads((ROOT / 'six_rank_two_hulls_definitions.json').read_text())['hulls']
    previous = json.loads((ROOT / 'recovered_rank_two_images.json').read_text())['images']
    known = {(h['hull'], tuple(sorted(h['outside_hull_indices'][1:]))): h for h in previous}
    result = {'scope': 'six explicit hulls only', 'hulls': [], 'representatives': [], 'rational_H3_witnesses': []}
    for definition in definitions:
        number = definition['orbit']
        lex = [tuple(map(tuple, a)) for a in definition['actors_lexicographic']]
        band = [((i,) * 4, (j,) * 4) for i in range(4) for j in range(4)]
        actors = band + [a for a in lex if a not in band]
        index = {a: i for i, a in enumerate(actors)}
        n = len(actors)
        one = index[(tuple(range(4)), tuple(range(4)))]
        table = [[index[multiply(a, b)] for b in actors] for a in actors]
        assert all(table[table[a][b]][c] == table[a][table[b][c]]
                   for a, b, c in product(range(n), repeat=3))
        forms = definition['balanced_forms']
        assert any(abs(forms[0][i] * forms[1][j] - forms[0][j] * forms[1][i]) == 1
                   for i, j in combinations(range(9), 2))
        cocycles = []
        for form in forms:
            cocycle = [[form[3 * (a[1][0] - 1) + b[0][0] - 1]
                        if a[1][0] and b[0][0] else 0 for b in actors] for a in actors]
            assert all(cocycle[b][c] - cocycle[table[a][b]][c]
                       + cocycle[a][table[b][c]] - cocycle[a][b] == 0
                       for a, b, c in product(range(n), repeat=3))
            cocycles.append(cocycle)
        forbidden = []
        cyclic_characters = []
        for a in range(n):
            powers = []
            x = a
            while x not in powers:
                powers.append(x)
                x = table[x][a]
            group = powers[powers.index(x):]
            e = next(g for g in group if table[g][g] == g)
            g = table[e][a]
            residues = [sum(c[h][g] for h in group) % len(group) for c in cocycles]
            cyclic_characters.append({'actor': a, 'group': group, 'identity': e,
                                      'generator': g, 'residues': residues})
            if any(residues):
                forbidden.append(a)
        bad_mask = sum(1 << x for x in forbidden)
        initial = (1 << 16) - 1 | (1 << one)
        allowed = [x for x in range(n) if x not in forbidden]

        def closure(mask):
            previous_mask = -1
            while mask != previous_mask:
                previous_mask = mask
                current = elements(mask)
                for a in current:
                    for b in current:
                        mask |= 1 << table[a][b]
                if mask & bad_mask or mask.bit_count() > 22:
                    return None
            return mask

        seen = {initial}
        queue = deque([initial])
        retained = {}
        while queue:
            mask = queue.popleft()
            selected = list(range(16)) + [one] + [x for x in elements(mask) if x >= 16 and x != one]
            if len(selected) >= 20:
                d1 = differential([actors[a] for a in selected], 1)
                if d1.rank() == 7:
                    retained[tuple(sorted(elements(mask)))] = d1
            for a in allowed:
                if not (mask >> a & 1):
                    new = closure(mask | 1 << a)
                    if new is not None and new not in seen:
                        seen.add(new)
                        queue.append(new)
        symmetries = []
        for p in permutations(range(4)):
            for q in permutations(range(4)):
                for opposite in (False, True):
                    changed = [relabel(a, p, q, opposite) for a in actors]
                    if all(a in index for a in changed):
                        permutation = tuple(index[a] for a in changed)
                        assert {permutation[a] for a in forbidden} == set(forbidden)
                        symmetries.append(permutation)
        remaining = set(retained)
        counts = Counter()
        orbit_count = 0
        orbit_sets = []
        while remaining:
            representative = min(remaining)
            orbit = {tuple(sorted(g[x] for x in representative)) for g in symmetries}
            assert orbit <= remaining
            remaining.difference_update(orbit)
            orbit_sets.append(sorted(orbit))
            orbit_count += 1
            optional = tuple(a for a in representative if a >= 16 and a != one)
            selected = list(range(16)) + [one] + list(optional)
            selected_actors = [actors[a] for a in selected]
            d1 = retained[representative]
            d1_mod2 = flint.nmod_mat([[int(d1[i, j]) % 2 for j in range(d1.ncols())]
                                     for i in range(d1.nrows())], 2)
            assert d1_mod2.rank() == 7
            reused = (number, optional) in known
            if reused:
                betti = known[number, optional]['H2_H4_F2']
                assert len(selected) == 20
                ranks = None
            else:
                d2 = differential(selected_actors, 2, 2)
                d3 = differential(selected_actors, 3, 2)
                assert d1_mod2 * d2 == flint.nmod_mat(d1_mod2.nrows(), d2.ncols(), 2)
                assert d2 * d3 == flint.nmod_mat(d2.nrows(), d3.ncols(), 2)
                ranks = [7, d2.rank(), d3.rank()]
                q = len(selected) - 17
                betti = [2, 9 * q - ranks[0] - ranks[1], 9 * q * q - ranks[1] - ranks[2]]
            record = {'hull': number, 'outside_indices': [one] + list(optional),
                      'order': len(selected), 'orbit_size': len(orbit),
                      'H2_H4_F2': betti, 'binary_bar_ranks': ranks,
                      'reuses_eight_image_homology': reused}
            if betti[2] == 0:
                counts['H4_F2_zero'] += 1
                record['conclusion'] = 'H4_Q_zero'
            elif betti[1] == 0:
                assert reused
                counts['eight_images'] += 1
                record['conclusion'] = 'known_order20_image'
                invariant_subsets = []
                for opposite in (False, True):
                    outside_acts = [actors[a] for a in [one] + list(optional)]
                    if opposite:
                        outside_acts = [(b, a) for a, b in outside_acts]
                    for subset in combinations(range(4), 2):
                        S = set(subset)
                        if all({tau[j] for j in S} <= S for sigma, tau in outside_acts):
                            assert all(len({tau[j] for j in S}) == 1
                                       for sigma, tau in outside_acts[1:])
                            invariant_subsets.append({'opposite': opposite, 'columns': subset})
                record['invariant_two_subsets'] = invariant_subsets
            else:
                d2_integer = differential(selected_actors, 2)
                assert d1 * d2_integer == flint.fmpz_mat(d1.nrows(), d2_integer.ncols())
                rank2 = d2_integer.rank()
                b3 = d1.ncols() - 7 - rank2
                assert b3 > 0
                cycles = kernel(d1)
                cocycles1 = kernel(d2_integer.transpose())
                witness = next((z, c, sum(x * y for x, y in zip(z, c)))
                               for z in cycles for c in cocycles1
                               if sum(x * y for x, y in zip(z, c)))
                z, c, pairing = witness
                assert d1 * cols_matrix([z]) == flint.fmpz_mat(d1.nrows(), 1)
                assert d2_integer.transpose() * cols_matrix([c]) == flint.fmpz_mat(d2_integer.ncols(), 1)
                record['H3_Q_dimension'] = b3
                record['conclusion'] = 'H3_Q_nonzero'
                counts[f'H3_Q_dimension_{b3}'] += 1
                result['rational_H3_witnesses'].append({'hull': number, 'outside_indices': record['outside_indices'],
                                                        'cycle': z, 'cocycle': c, 'pairing': pairing,
                                                        'rational_bar_ranks_1_2': [7, rank2]})
            result['representatives'].append(record)
        hull = {'orbit': number, 'order': n, 'balanced_forms': forms,
                'actors_band_first': actors, 'forbidden_indices': forbidden,
                'cyclic_characters': cyclic_characters, 'all_bounded_closed_subsets': len(seen),
                'rank_two_closed_subsets': len(retained), 'rank_two_orbits': orbit_count,
                'symmetry_count': len(symmetries), 'counts': dict(counts), 'orbits': orbit_sets}
        result['hulls'].append(hull)
        print('hull', number, 'closed rank two', len(retained), 'orbits', orbit_count,
              dict(counts), 'seconds', round(time.monotonic() - start, 2), flush=True)
    result['seconds'] = round(time.monotonic() - start, 3)
    result['complete_for_six_hulls'] = True
    (ROOT / 'six_rank_two_hulls_exact.json').write_text(json.dumps(result, separators=(',', ':')) + '\n')
    print('representatives', len(result['representatives']), 'rational witnesses',
          len(result['rational_H3_witnesses']), 'seconds', result['seconds'], flush=True)


if __name__ == '__main__':
    main()
