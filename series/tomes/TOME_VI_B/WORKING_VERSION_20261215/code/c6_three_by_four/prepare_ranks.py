#!/usr/bin/env python3
from pathlib import Path
import json
import sympy as sp
from classify import PAIRS,IDENTITY,BAND,AR,AC,mul

HERE=Path(__file__).resolve().parent
data=json.loads((HERE/'classification_output.json').read_text())
selected=[];decisions={}
for item in data['representatives']:
    number=item['number']
    if item['H2_dimension'] not in (1,2):
        decisions[number]='wrong_H2_dimension';continue
    reduction=item['rank_one_reduction']
    if reduction['all_rank_one']:
        decisions[number]='all_forms_rank_one';continue
    if len(item['column_classes'])<4:
        decisions[number]='fewer_column_values';continue
    if reduction.get('spanned_by_rank_one_over_extension'):
        t=sp.Symbol('t')
        polynomial=sp.Poly(sp.sympify(reduction['common_minors_polynomial']),t)
        rational_roots=sum(1 for factor,multiplicity in sp.factor_list(polynomial)[1]
                             if factor.degree()==1)
        rational_roots+=int(reduction['rank_one_at_infinity'])
        if rational_roots>=2:
            decisions[number]='two_rational_rank_one_forms';continue
    decisions[number]='bar_or_exception';selected.append(item)
with (HERE/'bar_input.txt').open('w') as stream:
    stream.write(str(len(selected))+'\n')
    for item in selected:
        hull=set(item['hull_actors'])
        ordered=[IDENTITY]+sorted(BAND)+sorted(hull-BAND-{IDENTITY})
        position={actor:i for i,actor in enumerate(ordered)}
        stream.write(f"{item['number']} {len(ordered)}\n")
        for a in ordered:stream.write(' '.join(str(position[mul(a,b)]) for b in ordered)+'\n')
        for actor in ordered[13:]:
            s,t=PAIRS[actor]
            stream.write(' '.join(str(x) for row in AR[s] for x in row)+'\n')
            stream.write(' '.join(str(x) for row in AC[t] for x in row)+'\n')
(HERE/'initial_dispositions.json').write_text(json.dumps(decisions,indent=2)+'\n')
print('Bar cases:',[item['number'] for item in selected])
print('Disposition counts:',{name:list(decisions.values()).count(name) for name in set(decisions.values())})
