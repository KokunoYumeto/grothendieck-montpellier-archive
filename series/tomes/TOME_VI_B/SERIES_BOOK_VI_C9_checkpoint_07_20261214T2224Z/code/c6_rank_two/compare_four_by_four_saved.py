#!/usr/bin/env python3
"""Compare completed source and independent data, without recomputing ranks."""
from pathlib import Path
import json
from itertools import product
from collections import Counter
B=Path(__file__).resolve().parents[2]
S=B/'code/c6_rank_two'; I=B/'code/c6_four_by_four_independent'
lattice=json.loads((S/'full_relation_lattice.json').read_text())
entries={x['orbit']:x for x in lattice['entries']}
ind=json.loads((I/'rank_two_analysis.json').read_text())
source=json.loads((S/'four_by_four_hull_h4.json').read_text())
trans=list(product(range(4),repeat=4))
convert=lambda h:sorted((tuple(trans[a]),tuple(trans[b])) for a,b in h)
ind_hulls={x['name']:x for x in ind if not(x['equal_rows'] or x['equal_columns'])}
assert len(ind_hulls)==170
for x in source['hulls']:
 y=ind_hulls[x['orbit']]
 assert x['balanced_forms']==y['forms']==entries[x['orbit']]['balanced_forms']
 assert sorted((tuple(a),tuple(b)) for a,b in x['actors_band_first'])==convert(y['hull'])
source_rank_one={x['orbit'] for x in lattice['entries'] if x['rank_two_class']=='all forms have rank at most one'}
source_repeat={x['orbit'] for x in lattice['entries'] if x['rank_two_class']=='common repeated row or column'}
assert source_rank_one=={x['name'] for x in ind if x['entire_rank_one']}
assert source_repeat=={x['name'] for x in ind if (x['equal_rows'] or x['equal_columns']) and not x['entire_rank_one']}
cups=json.loads((I/'small_image_cups.json').read_text())
images=json.loads((I/'small_image_enumeration.json').read_text())
assert {x['space'] for x in cups}==set(ind_hulls)=={x['space'] for x in images}
assert all(not x['nonzero_cup_images'] and set(x['cup_rank_counts'])<={'0'} for x in cups)
assert sum(sum(x['cup_rank_counts'].values()) for x in cups)==10111
closure=json.loads((I/'completeness_check.json').read_text())
assert closure['complete_to_dimension_two'] and not closure['missing'] and not closure['overlapping_orbit_pairs']
report={'scope':'Root comparison of completed source-exposed and independent B586 proof data; no homology or cup calculation repeated','exact_full_hulls_matching':170,'rank_one_spaces_matching':len(source_rank_one),'repeated_row_or_column_spaces_matching':len(source_repeat),'independent_labelled_space_count':closure['distinct_labelled_spaces'],'independent_closed_subsets':sum(x['closed_subsets'] for x in images),'independent_rank_two_images':sum(x['rank_two_images'] for x in images),'independent_H3_zero_images_with_all_products_zero':sum(len(x['h3_zero_images']) for x in images),'source_full_hulls_H4_F5_zero':151,'source_full_hulls_with_explicit_cup_radical':18,'source_remaining_hull346_bounded_images_H4_F5_zero':66,'disagreements':0,'comparison_limit':'The two proofs use different exclusions; no equality between rational H3 ranks and finite-field H4 ranks is asserted.'}
(S/'four_by_four_saved_comparison.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
