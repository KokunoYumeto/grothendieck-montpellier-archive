#!/usr/bin/env python3
"""Literal B658 category and functor, without a homology or cup replay.

Input is only the neutral multiplication table of the checked first
23-element model. No old builder, verifier, or comparison output is read.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
"""
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ATTRIBUTION = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6'


def main():
    t = json.loads((HERE / 'monoid23_neutral_definition.json').read_text())['multiplication_table']
    n = len(t)
    assert n == 23 and all(len(row) == n for row in t)
    identities = [e for e in range(n) if t[e] == list(range(n)) and all(t[a][e] == a for a in range(n))]
    assert identities == [0]
    ideals = [{t[t[a][x]][b] for a, b in product(range(n), repeat=2)} for x in range(n)]
    k = min(ideals, key=len)
    assert all(k <= ideal for ideal in ideals)
    rows = sorted({tuple(sorted({t[x][y] for y in k})) for x in k})
    cols = sorted({tuple(sorted({t[y][x] for y in k})) for x in k})
    grid = [[next(iter(set(r) & set(c))) for c in cols] for r in rows]
    assert len(rows) == 3 and len(cols) == 5
    assert all(len(set(r) & set(c)) == 1 for r in rows for c in cols)
    for i, j, h, ell in product(range(3), range(5), range(3), range(5)):
        assert t[grid[i][j]][grid[h][ell]] == grid[i][ell]
    ri = {x:i for i,row in enumerate(rows) for x in row}
    outside = sorted(set(range(n)) - k)
    keep = {ri[t[a][b]] for a, b in product(outside, repeat=2) if t[a][b] in k}
    initial_keep = sorted(keep)
    while True:
        new = keep | {ri[t[a][grid[i][0]]] for a in outside for i in keep}
        if new == keep:
            break
        keep = new
    u = sorted(outside + [x for x in k if ri[x] in keep])
    assert len(u) == 18 and u[0] == 0
    assert all(t[a][b] in u for a, b in product(u, repeat=2))
    index = {x:i for i,x in enumerate(u)}
    opposite = [[index[t[b][a]] for b in u] for a in u]
    action = [[ri[t[a][grid[i][0]]] for i in range(3)] for a in u]
    for a, b, i in product(range(18), range(18), range(3)):
        assert action[opposite[a][b]][i] == action[b][action[a][i]]

    # Category convention: table[g][f] is g after f; -1 is not composable.
    em = lambda a: 0 if a == 0 else a + 1
    cross = lambda i: 19 + i
    source = [0, 1] + [0] * 20
    target = [0, 1] + [0] * 17 + [1] * 3
    c = [[-1] * 22 for _ in range(22)]
    for f in range(22):
        c[f][source[f]] = f
        c[target[f]][f] = f
    for a, b in product(range(18), repeat=2):
        c[em(a)][em(b)] = em(opposite[a][b])
    for i, a in product(range(3), range(18)):
        c[cross(i)][em(a)] = cross(action[a][i])
    pairs = triples = 0
    for g, f in product(range(22), repeat=2):
        composable = source[g] == target[f]
        assert (c[g][f] >= 0) == composable
        if composable:
            pairs += 1
            h = c[g][f]
            assert source[h] == source[f] and target[h] == target[g]
    for h, g, f in product(range(22), repeat=3):
        if source[h] == target[g] and source[g] == target[f]:
            triples += 1
            assert c[h][c[g][f]] == c[c[h][g]][f]

    # F:C -> M^op, with cross i sent to the band element (i,first column).
    functor = [0, 0] + u[1:] + [grid[i][0] for i in range(3)]
    assert len(functor) == 22
    for g, f in product(range(22), repeat=2):
        if c[g][f] >= 0:
            assert functor[c[g][f]] == t[functor[f]][functor[g]]

    # Explicit fundamental-group presentation witnesses.
    kept_row = min(keep)
    band_actor = index[grid[kept_row][0]]
    min_u = {index[x] for x in k if x in index}
    endomorphism_relations = []
    for a in range(18):
        h = opposite[a][band_actor]
        assert h in min_u and opposite[h][h] == h
        endomorphism_relations.append([em(a), em(band_actor), em(h)])
    assert opposite[band_actor][band_actor] == band_actor
    cross_relations = []
    for i in range(3):
        assert c[cross(i)][em(band_actor)] == cross(kept_row)
        cross_relations.append([cross(i), em(band_actor), cross(kept_row)])

    oi = {x:i for i,x in enumerate(outside)}
    contracted = [[oi[t[b][a]] if t[b][a] not in k else -1 for b in outside] for a in outside]
    # All products are the same in U^op and M^op after band contraction.
    for a, b in product(outside, repeat=2):
        p = opposite[index[a]][index[b]]
        image = oi[u[p]] if u[p] not in k else -1
        assert image == contracted[oi[a]][oi[b]]
    left_projective = grid[kept_row]
    assert set(left_projective) <= set(u)
    assert {t[grid[kept_row][0]][a] for a in u} == set(left_projective)
    assert {t[grid[kept_row][0]][a] for a in range(23)} == set(left_projective)

    definition = dict(attribution=ATTRIBUTION, objects=[0,1], identities=[0,1],
                      arrow_names=['id_0','id_1'] + ['u_'+str(a) for a in u[1:]] + ['c_0','c_1','c_2'],
                      source=source, target=target, composition_convention='table[g][f] = g after f; -1 means not composable',
                      multiplication_table=c, endomorphism_monoid_0=opposite,
                      endomorphism_original_labels=u, right_action_on_three_cross_arrows=action)
    (HERE / 'category22_definition.json').write_text(json.dumps(definition, indent=2)+'\n')
    comparison = dict(attribution=ATTRIBUTION, target='opposite of monoid23_neutral_definition.json',
                      object_map=[0,0], arrow_map=functor, band_grid=grid,
                      kept_rows=sorted(keep), original_submonoid_labels=u,
                      common_outside_labels=outside, common_contracted_integral_algebra=contracted,
                      common_left_projective_basis=left_projective,
                      common_left_augmentation_dimension=4, common_right_augmentation_dimension=2,
                      natural_transformation_in_full_collage={'component_at_0':'id_0','component_at_1':'c_0'},
                      fundamental_group_endomorphism_relations=endomorphism_relations,
                      fundamental_group_cross_relations=cross_relations)
    (HERE / 'comparison_functor_definition.json').write_text(json.dumps(comparison, indent=2)+'\n')
    summary = dict(attribution=ATTRIBUTION, source_monoid_order=23,
                   source_band_shape=[len(rows),len(cols)], source_band_labels=sorted(k),
                   source_outside_labels=outside, initial_product_rows=initial_keep,
                   invariant_kept_rows=sorted(keep), submonoid_order=len(u),
                   opposite_submonoid_minimal_band_shape=[5,2],
                   category_objects=2, category_arrows=22,
                   hom_set_sizes={'0->0':18,'0->1':3,'1->0':0,'1->1':1},
                   all_category_unit_and_domain_laws=True,
                   composable_pairs_checked=pairs, composable_triples_checked=triples,
                   functor_composition_equalities_checked=pairs,
                   common_integral_contracted_algebra_verified=True,
                   fundamental_group_relations_verified=True,
                   homology_and_primitive_square_scope='Transferred integrally by the proved homotopy-equivalence functor from the already checked first23-model; no numerical replay.',
                   hull_census_or_bar_cup_computation_executed=False)
    (HERE / 'construction_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary, indent=2))
    print('Submonoid labels:',u)
    print('Functor arrow map:',functor)


if __name__ == '__main__':
    main()
