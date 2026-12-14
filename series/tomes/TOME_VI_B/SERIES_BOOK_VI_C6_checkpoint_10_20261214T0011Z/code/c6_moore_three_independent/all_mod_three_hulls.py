#!/usr/bin/env python3
"""All projective F3-balanced-form hulls for a 3x4 minimal band.

Definition-only completeness domain for an integral H2=Z/3 lower test.
Unlike form_hulls.py this permits repeated points and periodic actors.
No source/historical Moore construction or output is read.
"""
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json
from form_hulls import ROW_MAPS, ROW_PERMS, COL_PERMS, ROW_ID, COL_ID
from form_hulls import aug, points, normalized, relabel
from search_models import relation_matrix, rank_mod

HERE = Path(__file__).resolve().parent
FIXED = [(ROW_ID, COL_ID)] + [((i, i, i), (j, j, j, j))
                              for i in range(3) for j in range(4)]

def all_hull(form):
    pp = points(form)
    fibers = {}
    for j, p in enumerate(pp):
        fibers.setdefault(p, []).append(j)
    result = []
    for sigma in ROW_MAPS:
        aa = aug(sigma)
        for t0 in range(4):
            translation = pp[t0]
            images = [tuple((sum(x[k] * aa[k][i] for k in range(2))
                             + translation[i]) % 3 for i in range(2))
                      for x in pp[1:]]
            if not all(x in fibers for x in images):
                continue
            for tail in product(*(fibers[x] for x in images)):
                result.append((sigma, (t0,) + tail))
    return sorted(set(result))

def rational_column_rank(rows):
    pivots = {}
    for column in zip(*rows):
        v = list(map(Fraction, column))
        for i in sorted(pivots):
            if v[i]:
                c = v[i]
                v = [x - c*y for x,y in zip(v,pivots[i])]
        i = next((i for i,x in enumerate(v) if x),None)
        if i is not None:
            c=v[i];pivots[i]=[x/c for x in v]
            if len(pivots)==len(rows):
                return len(rows)
    return len(pivots)

def main():
    forms={normalized(x) for x in product(range(3),repeat=6) if any(x)}
    assert len(forms)==364
    remaining=set(forms);records=[]
    while remaining:
        form=min(remaining)
        orbit={relabel(form,r,c) for r in ROW_PERMS for c in COL_PERMS}
        assert orbit<=forms
        remaining-=orbit
        hull=all_hull(form)
        assert set(FIXED)<=set(hull)
        optional=[a for a in hull if a not in FIXED]
        relations=relation_matrix(optional)
        rank3=rank_mod(relations,3)
        rankq=rational_column_rank(relations)
        rec={'index':len(records),'form':form,'orbit_size':len(orbit),
             'form_rank':rank_mod([list(form[i:i+2]) for i in (0,2,4)],3),
             'point_fiber_sizes':sorted([points(form).count(x) for x in set(points(form))]),
             'hull_order':len(hull),'optional':optional,
             'full_relation_rank_F3':rank3,'full_relation_rank_Q':rankq,
             'subset_bound_through_three':sum(comb(len(optional),k) for k in range(4))}
        rec['potential_H2_Z3']=rank3==5 and rankq==6
        records.append(rec)
    assert sum(r['orbit_size'] for r in records)==364
    summary={'all_projective_forms':364,'row_column_orbits':len(records),
             'potential_hulls':[r['index'] for r in records if r['potential_H2_Z3']],
             'potential_subset_bound':sum(r['subset_bound_through_three'] for r in records if r['potential_H2_Z3'])}
    (HERE/'all_mod_three_hulls.json').write_text(json.dumps({'summary':summary,'hulls':records},indent=2)+'\n')
    print(json.dumps(summary,indent=2))
    for r in records:
        print({k:v for k,v in r.items() if k!='optional'})

if __name__=='__main__':
    main()
