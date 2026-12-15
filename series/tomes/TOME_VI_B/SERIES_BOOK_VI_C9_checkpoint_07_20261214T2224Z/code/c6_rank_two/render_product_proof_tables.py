#!/usr/bin/env python3
"""Render existing exact B586 records; do not repeat their arithmetic."""
from pathlib import Path
import json
from collections import defaultdict
HERE=Path(__file__).resolve().parent
TOME=HERE.parents[1]
lat=json.loads((HERE/'full_relation_lattice.json').read_text())
lattice={e['orbit']:e for e in lat['entries']}
h4=json.loads((HERE/'four_by_four_hull_h4.json').read_text())
hulls={e['orbit']:e for e in h4['hulls']}
definitions=json.loads((HERE/'rank_two_cup_definitions.json').read_text())['hulls']
certs=json.loads((HERE/'rank_two_cup_primitives.json').read_text())['records']
assert set(h4['positive_H4_orbits'])=={x['orbit'] for x in certs}|{346}
for d in definitions:
 h=d['orbit']; assert d['balanced_forms']==lattice[h]['balanced_forms']==hulls[h]['balanced_forms']
 assert sorted(d['actors'])==sorted(hulls[h]['actors_band_first'])
for c in certs:
 h=c['orbit'];assert c['balanced_forms']==lattice[h]['balanced_forms']
 assert sorted(c['actors'])==sorted(hulls[h]['actors_band_first'])
 identity=[[0,1,2,3],[0,1,2,3]]
 assert c['actors']==[identity]+[a for a in sorted(c['actors']) if a!=identity]

def mat(f):
 return r'\begin{pmatrix}'+r'\\'.join('&'.join(map(str,f[i:i+3])) for i in (0,3,6))+r'\end{pmatrix}'
form_lines=[r'\begingroup\small',r'\begin{longtable}{r r c c}',r'\(h\)&\(|\Gamma_h|\)&\(L_0\)&\(L_1\)\\\hline',r'\endfirsthead',r'\(h\)&\(|\Gamma_h|\)&\(L_0\)&\(L_1\)\\\hline',r'\endhead']
for h in sorted(h4['positive_H4_orbits']):
 forms=lattice[h]['balanced_forms'];form_lines.append(f"{h}&{hulls[h]['order']}&\\({mat(forms[0])}\\)&\\({mat(forms[1])}\\)\\\\[5pt]")
form_lines += [r'\end{longtable}',r'\endgroup']
(TOME/'chapters/finmon_four_by_four_forms.tex').write_text('\n'.join(form_lines)+'\n')
selected=[]
for c in sorted(certs,key=lambda c:c['orbit']):
 by={tuple(p['pair']):p for p in c['primitives']}
 radical=0 if (0,0) in by and (0,1) in by else 1
 pairs=[(0,0),(0,1)] if radical==0 else [(0,1),(1,1)]
 for pair in pairs:selected.append((c['orbit'],pair,by[pair]))
lines=[r'\begingroup\footnotesize',r'\setlength{\tabcolsep}{3pt}',r'\begin{longtable}{r c r p{.65\linewidth}}',r'\(h\)&\((u,v)\)&\(D\)&nonzero entries \((n,j,i,c)\)\\\hline',r'\endfirsthead',r'\(h\)&\((u,v)\)&\(D\)&nonzero entries \((n,j,i,c)\)\\\hline',r'\endhead']
for h,pair,p in selected:
 entries=p['nonzero_matrix_entries']
 body=r'\( '+r',\allowbreak\ '.join('('+','.join(map(str,e))+')' for e in entries)+r'\)'
 lines.append(f"{h}&\\({pair[0]}{pair[1]}\\)&{p['denominator']}&{body}\\\\[3pt]")
lines += [r'\end{longtable}',r'\endgroup']
(TOME/'chapters/finmon_four_by_four_primitives.tex').write_text('\n'.join(lines)+'\n')
source=(HERE/'four_by_four_h4_rank_rows.tex').read_text()
source=source.replace(r'\begin{center}',r'\begingroup').replace(r'\end{center}',r'\endgroup').replace(r'\begin{tabular}',r'\begin{longtable}').replace(r'\end{tabular}',r'\end{longtable}')
(TOME/'chapters/finmon_four_by_four_zero_ranks.tex').write_text(source)
report={'scope':'Exact equality of saved definitions, completed lattice, literal hull actors and current cup records; no rank or primitive arithmetic repeated','lattice_spaces':len(lattice),'hull_rank_records':len(hulls),'primitive_hulls':len(certs),'selected_primitives':len(selected),'printed_sparse_entries':sum(len(p['nonzero_matrix_entries']) for _,_,p in selected),'disagreements':0}
(HERE/'product_proof_saved_comparison.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
