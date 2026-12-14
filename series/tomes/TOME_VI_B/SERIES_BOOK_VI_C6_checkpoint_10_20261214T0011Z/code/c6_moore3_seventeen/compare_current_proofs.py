"""Compare completed source-side and separate-proof certificates.

This compares current outputs; it does not rerun either bounded census.
It also checks the proper one-sided corner of the seven unreduced images.
"""
from pathlib import Path
from itertools import permutations
import json, sys

HERE = Path(__file__).resolve().parent
INDEPENDENT = HERE.parent / 'c6_moore_three_independent'
sys.path.insert(0, str(INDEPENDENT))
from form_hulls import relabel

source = json.loads((HERE / 'rank_two_actor_bound.json').read_text())
independent = json.loads((INDEPENDENT / 'all_mod_three_hulls.json').read_text())
bounded = json.loads((INDEPENDENT / 'capped_band_lower.json').read_text())
counts = {r['hull']: r for r in bounded['hull_counts']}
records = []
for row in source['orbits']:
    f = row['form']
    column_major = tuple(f[j] for j in (0, 3, 1, 4, 2, 5))
    orbit = {relabel(column_major, r, c)
             for r in permutations(range(3))
             for c in permutations(range(4))}
    matching = [r for r in independent['hulls'] if tuple(r['form']) in orbit]
    assert len(matching) == 1
    target = matching[0]
    assert target['form_rank'] == 2
    assert len(orbit) == row['projective_orbit_size'] == target['orbit_size']
    assert row['hull_order'] == target['hull_order']
    rec = dict(source_form=f, independent_hull=target['index'],
               orbit_size=len(orbit), hull_order=row['hull_order'],
               full_relation_rank_Q=target['full_relation_rank_Q'])
    if target['index'] in counts:
        comparison = [counts[target['index']]['closed_by_optional_count'].get(str(k), 0)
                      for k in range(4)]
        assert comparison == row['closed_sets_by_extra_size']
        rec['matching_closed_counts'] = comparison
    else:
        assert target['full_relation_rank_Q'] == 5
        rec['independent_exclusion'] = 'Every subimage has nonzero rational H2'
    assert not row['Q0_F3dim1_cases']
    records.append(rec)

corners = []
for candidate in bounded['candidates']:
    table = candidate['table']
    witness = candidate['suspension_witnesses'][0]
    q = witness['identity']
    right_ideal = {table[m][q] for m in range(len(table))}
    corner = {table[table[q][m]][q] for m in range(len(table))}
    assert corner == right_ideal and len(corner) == 9 < len(table)
    corners.append(dict(candidate=candidate['index'], order=len(table),
                        local_identity=q, corner_order=len(corner),
                        equality='qHq=Hq', proper=True))

upper_source = json.loads((HERE / 'source_upper_check.json').read_text())
upper_ind = json.loads((INDEPENDENT / 'upper_resolution.json').read_text())
def idempotents(table):
    return [i for i in range(len(table)) if table[i][i] == i]
source_ids = idempotents(upper_source['multiplication_table'])
ind_ids = idempotents(upper_ind['table'])
assert len(source_ids) == 15 and len(ind_ids) == 14

result = dict(scope='Comparison of completed current proof outputs, no census replay',
              rank_two_orbits=records, unreduced_image_corners=corners,
              source_upper_idempotents=source_ids,
              independent_upper_idempotents=ind_ids,
              upper_models_nonisomorphic=True)
(HERE / 'current_proof_comparison.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
