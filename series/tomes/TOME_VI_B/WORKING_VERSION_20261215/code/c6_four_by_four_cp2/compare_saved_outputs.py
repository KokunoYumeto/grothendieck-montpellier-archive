#!/usr/bin/env python3
"""Root comparison of completed B581 records; no arithmetic repeated."""
from pathlib import Path
from itertools import product
import json,re
S=Path(__file__).resolve().parent;B=S.parents[1];I=S.parent/'c6_four_by_four_cp2_independent'
a=json.loads((S/'elementary_reductions.json').read_text())['records']
b=json.loads((I/'line_analysis.json').read_text())['lines'];ind={x['name']:x for x in b}
assert {x['orbit'] for x in a}==set(ind) and len(a)==149
trans=list(product(range(4),repeat=4))
convert=lambda xs: sorted((tuple(trans[r]),tuple(trans[c])) for r,c in xs)
matched_hulls=0
for x in a:
 y=ind[x['orbit']];assert x['balanced_form']==y['forms'][0]
 assert x['matrix_rank']==y['matrix_rank']
 source_category=x['elementary_category']
 target_category='rank-one square zero' if y['matrix_rank']==1 else 'relative repeated-label reduction' if y['equal_rows'] or y['equal_columns'] else 'remaining'
 assert source_category==target_category
 if 'actors_lexicographic' in x:
  assert sorted((tuple(r),tuple(c)) for r,c in x['actors_lexicographic'])==convert(y['hull'])
  assert x['integral_H2']['rank']==y['h2_free_rank'] and x['integral_H2']['torsion']==y['h2_torsion']
  matched_hulls+=1
h4=json.loads((S/'h4_results.json').read_text());source_zero={x['orbit'] for x in h4['hulls'] if not x['H2_H4_F5'][2]}
rat=json.loads((I/'hull_square_results.json').read_text());ind_zero={x['name'] for x in rat if x['square_zero']}
assert ind_zero==source_zero|{223}
binary=json.loads((I/'integral_mod_two_results.json').read_text())
assert {x['name'] for x in binary if x.get('square_zero_mod_two')}=={448,454,455,495,499}
# Every literal printed rank-table entry is compared with its stored result.
ranks={x['orbit']:x for x in h4['hulls']};seen=[]
for line in (S/'h4_rank_rows.tex').read_text().splitlines():
 if not re.match(r'^\d',line):continue
 fields=line.split('&');names=[int(n) for n in fields[0].split(',')]
 q,r2,r3=[int(re.match(r'\d+',v)[0]) for v in fields[1:]]
 for name in names:
  h=ranks[name];assert h['order']-17==q and h['bar_ranks'][1:]==[r2,r3];seen.append(name)
assert len(seen)==len(set(seen))==66 and set(seen)==source_zero
cert={x['orbit']:x for x in json.loads((S/'matrix_primitives.json').read_text())['hulls'] if 'outside_indices'in x}
cert[359]=json.loads((S/'mod4_primitive.json').read_text())
expected={}
for h,c in cert.items():
 assert c['all_matrix_equations_hold']
 for j,n in enumerate(c['outside_indices']):
  v=c['correction_coefficients'][9*j:9*(j+1)]
  if any(v):expected[h,n]=v
printed={};rows=0
for line in (S/'matrix_corrections_table.tex').read_text().splitlines():
 if not re.match(r'^\d',line):continue
 h,actors,values=line.split('&');h=int(h);values=list(map(int,re.search(r'\\\((.*?)\\\)',values)[1].split(',')))
 for n in map(int,actors.split(',')):
  assert (h,n) not in printed;printed[h,n]=values
 rows+=1
assert printed==expected
full=json.loads((I/'classification_summary.json').read_text());assert full['complete']
cl=json.loads((I/'line_completeness.json').read_text());assert cl['complete_to_dimension_one'] and not cl['missing'] and not cl['overlapping_line_orbits']
report={'scope':'Root exact comparison of existing records and printed certificate rows; no homology, cup, Smith or closure arithmetic repeated','all_balanced_lines_matching':149,'remaining_literal_hulls_and_integral_H2_matching':matched_hulls,'source_zero_H4_hulls':66,'independent_rational_square_zero_hulls':67,'extra_rational_zero_hull_in_independent_set':223,'five_binary_cases_matching':True,'printed_rank_table_hulls_matching':len(seen),'printed_correction_table_rows_matching':rows,'nonzero_actor_correction_matrices_matching':len(printed),'scalar_matrix_identities_previously_verified':sum(x['matrix_equations_checked'] for x in cert.values()),'independent_labelled_lines':cl['distinct_labelled_lines'],'independent_359_route':'12forbidden cyclic actors;19containers;7maximal allowed monoids, with3rank exclusions and4binary square primitives','source_359_route':'Explicit ordinary three-cochain with delta Q=2u^2 modulo4 on the full hull','disagreements':0}
(S/'saved_output_comparison.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
