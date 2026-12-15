#!/usr/bin/env python3
"""Exhaustive capped 3x4 action-image census for integral H2=Z/3.

Bound: exactly 7,966,576 raw subsets of <=3 optional actors in the six
possible form hulls.  No actor aperiodicity or column distinctness filter.
Only closed sets undergo modular and exact integral matrix reduction.
For retained candidates, record actual local cyclic-group suspension
witnesses using fixed rows or columns and the unique nonzero F3 form.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from form_hulls import mul, points
from all_mod_three_hulls import FIXED
from search_models import relation_matrix, rank_mod

HERE = Path(__file__).resolve().parent

def local_cycles(actors, table):
    groups={}
    for a in range(len(actors)):
        path=[];seen={};x=a
        while x not in seen:
            seen[x]=len(path);path.append(x);x=table[x][a]
        cyc=path[seen[x]:]
        if len(cyc)>1:
            key=tuple(sorted(cyc))
            q=next(x for x in cyc if table[x][x]==x)
            groups[key]=q
    return [(list(g),q) for g,q in sorted(groups.items())]

def suspension_witnesses(actors,table,form):
    pp=points(form);result=[]
    for group,q in local_cycles(actors,table):
        if len(group)%3:
            continue
        qrow,qcol=actors[q]
        fixed_rows=[i for i in range(3) if all(actors[g][0][i]==i for g in group)]
        fixed_cols=[j for j in range(4) if all(actors[g][1][j]==j for g in group)]
        for g in group:
            row,col=actors[g]
            for j,k in combinations(fixed_cols,2):
                # u = e_{sigma_g(0)}-e_{sigma_q(0)}.
                u=[int(row[0]==i)-int(qrow[0]==i) for i in (1,2)]
                value=sum((pp[j][i]-pp[k][i])*u[i] for i in range(2))%3
                if value:
                    result.append({'local_group':group,'identity':q,'generator':g,
                                   'orientation':'fixed_columns','fixed_labels':[j,k],
                                   'evaluation_mod_three':value})
            for i,k in combinations(fixed_rows,2):
                v=[pp[col[0]][z]-pp[qcol[0]][z] for z in range(2)]
                value=sum(v[z]*(int(i==z+1)-int(k==z+1)) for z in range(2))%3
                if value:
                    result.append({'local_group':group,'identity':q,'generator':g,
                                   'orientation':'fixed_rows','fixed_labels':[i,k],
                                   'evaluation_mod_three':value})
    return result

def main():
    data=json.loads((HERE/'all_mod_three_hulls.json').read_text())
    total_raw=0;total_closed=Counter();candidates=[];hull_counts=[]
    for rec in data['hulls']:
        if not rec['potential_H2_Z3']:
            continue
        optional=[tuple(map(tuple,a)) for a in rec['optional']]
        fixed=set(FIXED);lookup={a:i for i,a in enumerate(optional)}
        products=[]
        for a in optional:
            row=[]
            for b in optional:
                c=mul(a,b)
                row.append(-1 if c in fixed else lookup[c])
            products.append(row)
        closed=Counter();rank_pass=Counter();raw=0;start=len(candidates)
        for k in range(4):
            for selected in combinations(range(len(optional)),k):
                raw+=1
                if any(products[i][i]!=-1 and products[i][i] not in selected for i in selected):
                    continue
                if any(products[i][j]!=-1 and products[i][j] not in selected
                       for i in selected for j in selected if i!=j):
                    continue
                closed[k]+=1
                extras=[optional[i] for i in selected]
                relations=relation_matrix(extras)
                if rank_mod(relations,3)!=5 or rank_mod(relations,5)!=6:
                    continue
                rank_pass[k]+=1
                smith=smith_normal_form(Matrix(relations),domain=ZZ)
                invariants=[abs(int(smith[i,i])) for i in range(6)]
                if invariants!=[1,1,1,1,1,3]:
                    continue
                actors=FIXED+extras
                actor_lookup={a:i for i,a in enumerate(actors)}
                table=[[actor_lookup[mul(a,b)] for b in actors] for a in actors]
                witnesses=suspension_witnesses(actors,table,rec['form'])
                candidates.append({'index':len(candidates),'hull':rec['index'],
                                   'form_mod_three':rec['form'],'optional_indices':selected,
                                   'order':len(actors),'actors':actors,'table':table,
                                   'h2_relation_matrix':relations,'h2_smith_diagonal':invariants,
                                   'suspension_witnesses':witnesses})
        assert raw==rec['subset_bound_through_three']
        total_raw+=raw;total_closed.update(closed)
        counts={'hull':rec['index'],'raw_subsets':raw,
                'closed_by_optional_count':dict(closed),
                'modular_rank_pass_by_optional_count':dict(rank_pass),
                'H2_Z3_candidates':len(candidates)-start}
        hull_counts.append(counts)
        print(json.dumps(counts),flush=True)
    assert total_raw==7966576
    summary={'all_projective_forms':364,'form_orbits':13,
             'potential_hulls':data['summary']['potential_hulls'],
             'subsets_tested':total_raw,'closed_by_optional_count':dict(total_closed),
             'H2_Z3_candidates':len(candidates),
             'candidate_orders':dict(Counter(r['order'] for r in candidates)),
             'candidates_with_suspension_witness':sum(bool(r['suspension_witnesses']) for r in candidates),
             'unwitnessed_candidates':[r['index'] for r in candidates if not r['suspension_witnesses']]}
    out={'scope':'All 3x4 action images of order <=16 with integral H2=Z/3, up to row/column form relabelling; no finite-CW assumption in the enumeration',
         'summary':summary,'hull_counts':hull_counts,'candidates':candidates}
    (HERE/'capped_band_lower.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)

if __name__=='__main__':
    main()
