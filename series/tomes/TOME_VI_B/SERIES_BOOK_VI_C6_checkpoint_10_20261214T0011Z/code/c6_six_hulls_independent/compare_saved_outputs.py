#!/usr/bin/env python3
"""Compare saved six-hull outputs, without new homology arithmetic."""
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
SRC = json.loads((BASE / 'code/c6_rank_two/six_rank_two_hulls_exact.json').read_text())
IND = json.loads((BASE / 'code/c6_six_hulls_independent/six_hull_independent_output.json').read_text())
NEUTRAL = json.loads((BASE / 'code/c6_rank_two/six_rank_two_hulls_neutral_definition.json').read_text())

def actor(x):
    return tuple(map(tuple, x))

summary = []
for sh, ih, nh in zip(SRC['hulls'], IND['hulls'], NEUTRAL['hulls']):
    h = sh['orbit']
    assert ih['name'] == nh['name'] == f'H{h}'
    sa, ia = list(map(actor, sh['actors_band_first'])), list(map(actor, nh['actors']))
    assert set(sa) == set(ia)
    index = {x: j for j, x in enumerate(ia)}
    stoin = {j: index[x] for j, x in enumerate(sa)}
    assert {stoin[j] for j in sh['forbidden_indices']} == set(ih['deleted'])
    subset_to_source_orbit = {}
    for orbit_index, orbit in enumerate(sh['orbits']):
        for selected in orbit:
            key = tuple(sorted(stoin[j] for j in selected if stoin[j] >= 17))
            assert key not in subset_to_source_orbit
            subset_to_source_orbit[key] = orbit_index
    independent_subsets = {
        tuple(j + 17 for j in range(len(ia) - 17) if mask & (1 << j))
        for mask in ih['eligible_masks']
    }
    assert set(subset_to_source_orbit) == independent_subsets
    assert len(sh['orbits']) == ih['orbit_count']
    sr = [r for r in SRC['representatives'] if r['hull'] == h]
    source_by_orbit = {}
    for r in sr:
        key = tuple(sorted(stoin[j] for j in r['outside_indices'] if stoin[j] >= 17))
        k = subset_to_source_orbit[key]
        assert k not in source_by_orbit
        source_by_orbit[k] = r
    sw = {}
    for w in SRC['rational_H3_witnesses']:
        if w['hull'] == h:
            key = tuple(sorted(stoin[j] for j in w['outside_indices'] if stoin[j] >= 17))
            sw[subset_to_source_orbit[key]] = w
    reached = set()
    for r in ih['orbits']:
        k = subset_to_source_orbit[tuple(r['representative'])]
        assert k not in reached
        reached.add(k)
        s = source_by_orbit[k]
        assert r['size'] == len(sh['orbits'][k]) == s['orbit_size']
        assert r['binary_b2_b3_b4'] == s['H2_H4_F2']
        if s['binary_bar_ranks'] is not None:
            assert r['binary_d1_d2_d3_ranks'] == s['binary_bar_ranks']
        else:
            assert s['reuses_eight_image_homology']
            assert r['binary_d1_d2_d3_ranks'] == [7, 20, 60]
        if k in sw:
            assert sw[k]['pairing'] in [-1, 1]
            assert r['rational_d1_d2_ranks'] == sw[k]['rational_bar_ranks_1_2']
            assert r['rational_b2_b3'][1] == s['H3_Q_dimension']
    assert len(reached) == ih['orbit_count']
    summary.append(dict(hull=h, labelled_subsets=len(independent_subsets),
                        orbits=len(reached), all_binary_profiles_match=True,
                        all_shared_binary_ranks_match=True,
                        prior_image_ranks_not_recomputed_in_source=sum(
                            r['binary_bar_ranks'] is None for r in sr),
                        rational_witness_rank_matches=len(sw),
                        independent_lower_orders_closed={
                            str(n): ih['closed_order_histogram'].get(str(n), 0)
                            for n in [17, 18, 19]},
                        independent_lower_orders_retained={
                            str(n): ih['eligible_order_histogram'].get(str(n), 0)
                            for n in [17, 18, 19]}))

result = dict(scope='Comparison of saved certificates only; no differential, rank or closure calculation repeated.',
              hulls=summary, subset_total=sum(x['labelled_subsets'] for x in summary),
              orbit_total=sum(x['orbits'] for x in summary), mismatches=0)
dest = Path(__file__).with_name('saved_output_comparison.json')
dest.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
