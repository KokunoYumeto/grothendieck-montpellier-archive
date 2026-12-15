#!/usr/bin/env python3
"""Render the fresh B583 exact data without repeating its arithmetic."""
from collections import Counter,defaultdict
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
zero=defaultdict(Counter)
cup_rows=[]
all_counts=Counter()
definitions=[]
for hull in (216,217,221):
    data=json.loads((HERE/f'hull_{hull}_images.json').read_text())
    residual=json.loads((HERE/f'hull_{hull}_residual.json').read_text())
    assert data['complete_binary_scan'] and residual['complete']
    for c in data['representatives']:
        if not c['H2_H4_F2'][2]:
            zero[(c['order']-17,*c['bar_ranks_F2'])][hull]+=1
    all_counts.update(residual['counts'])
    for c in residual['cases']:
        if 'cup_certificate' not in c:
            continue
        cert=c['cup_certificate']
        assert cert['denominator']==1 and cert['all_matrix_equations_hold']
        entries=[]
        for offset,actor in enumerate(c['optional_actors']):
            for i in range(3):
                for j in range(3):
                    value=cert['correction_coefficients'][9*offset+3*i+j]
                    if value:
                        entries.append((actor,i+1,j+1,value))
        cup_rows.append((hull,c['optional_actors'],entries))
    definitions.append((hull,data['forbidden_characters']))

lines=[r'\begingroup\small',r'\begin{center}',
       r'\begin{tabular}{rrrr|rrr}',
       r'\(q\)&\(r_1\)&\(r_2\)&\(r_3\)&\(216\)&\(217\)&\(221\)\\\hline']
for row,counts in sorted(zero.items()):
    lines.append('&'.join(map(str,(*row,*(counts[h] for h in (216,217,221)))))+r'\\')
lines += [r'\end{tabular}',r'\end{center}',r'\endgroup']
(HERE/'zero_h4_rank_rows.tex').write_text('\n'.join(lines)+'\n')

lines=[r'\begingroup\footnotesize',r'\setlength{\tabcolsep}{3pt}',
       r'\begin{longtable}{r p{.26\linewidth} p{.61\linewidth}}',
       r'\(h\)&optional actors \(S\)&nonzero entries \((a,i,j,c)\) of \(X_a\)\\\hline',
       r'\endfirsthead',
       r'\(h\)&optional actors \(S\)&nonzero entries \((a,i,j,c)\) of \(X_a\)\\\hline',
       r'\endhead']
for hull,actors,entries in cup_rows:
    a=r'\('+','.join(map(str,actors))+r'\)'
    e=r'\('+r',\allowbreak\ '.join('('+','.join(map(str,z))+')' for z in entries)+r'\)' if entries else r'\(0\)'
    lines.append(f'{hull}&{a}&{e}'+r'\\[3pt]')
lines += [r'\end{longtable}',r'\endgroup']
(HERE/'cup_primitives_table.tex').write_text('\n'.join(lines)+'\n')

lines=[r'\begingroup\small',r'\begin{longtable}{r p{.84\linewidth}}',
       r'\(h\)&forbidden actor indices\\\hline']
for hull,forbidden in definitions:
    lines.append(str(hull)+r'&\('+r',\allowbreak\ '.join(str(x['actor']) for x in forbidden)+r'\)\\[3pt]')
lines += [r'\end{longtable}',r'\endgroup']
(HERE/'forbidden_actors.tex').write_text('\n'.join(lines)+'\n')
summary=dict(zero_H4_representatives=sum(sum(x.values()) for x in zero.values()),
             residual_dispositions=dict(all_counts),
             cup_rows=len(cup_rows),nonzero_correction_entries=sum(len(x[2]) for x in cup_rows),
             all_cup_denominators_one=True)
assert summary['zero_H4_representatives']==17410
assert summary['cup_rows']==43
(HERE/'printed_data_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
