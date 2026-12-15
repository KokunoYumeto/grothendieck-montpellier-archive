#!/usr/bin/env python3
"""Definition-only 3x4 actor hulls for a four-point rank-two F3 form.

No historical Moore model or source computation is read.  The input is
the set of four distinct points in F3^2, with point zero anchored at 0.
Only the upper-bound construction search is claimed at this stage.
"""
from itertools import product,permutations
from math import comb
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
ROW_MAPS=list(product(range(3),repeat=3))
ROW_PERMS=list(permutations(range(3)))
COL_PERMS=list(permutations(range(4)))
ROW_ID=(0,1,2)
COL_ID=(0,1,2,3)

def aug(s):
    n=len(s)
    return tuple(tuple(int(s[j]==i)-int(s[0]==i) for j in range(1,n))
                 for i in range(1,n))

def points(form):
    return ((0,0),)+tuple(tuple(form[2*j:2*j+2]) for j in range(3))

def normalized(form):
    first=next(x for x in form if x)
    return tuple((x*first)%3 for x in form)

def relabel(form,r,c):
    p=points(form);a=aug(r);base=p[c[0]]
    return normalized(tuple(sum((p[c[j]][k]-base[k])*a[k][i] for k in range(2))%3
                            for j in range(1,4) for i in range(2)))

def aperiodic(s):
    power=tuple(range(len(s)))
    for _ in range(len(s)+1):
        nxt=tuple(s[power[i]] for i in range(len(s)))
        if nxt==power:return True
        power=nxt
    return False

def mul(a,b):
    s,t=a;u,v=b
    return (tuple(s[u[i]] for i in range(3)),
            tuple(v[t[j]] for j in range(4)))

def hull(form):
    p=points(form);lookup={x:j for j,x in enumerate(p)}
    result=[]
    for s in ROW_MAPS:
        a=aug(s)
        for translation in p:
            images=[tuple((sum(x[k]*a[k][i] for k in range(2))+translation[i])%3
                          for i in range(2)) for x in p]
            if all(x in lookup for x in images):
                result.append((s,tuple(lookup[x] for x in images)))
    return sorted(set(result))

def main():
    all_forms={normalized(tuple(x for point in pp for x in point))
               for pp in permutations([x for x in product(range(3),repeat=2) if x!=(0,0)],3)}
    assert len(all_forms)==168
    remaining=set(all_forms);records=[]
    while remaining:
        form=min(remaining)
        orbit={relabel(form,r,c) for r in ROW_PERMS for c in COL_PERMS}
        assert orbit<=all_forms
        remaining-=orbit
        actors=hull(form)
        fixed=[(ROW_ID,COL_ID)]+[((i,i,i),(j,j,j,j)) for i in range(3) for j in range(4)]
        assert set(fixed)<=set(actors)
        optional=[a for a in actors if a not in fixed]
        good=[a for a in optional if aperiodic(a[0]) and aperiodic(a[1])]
        records.append({'index':len(records),'form':form,'orbit_size':len(orbit),
                        'hull_order':len(actors),'all_optional':optional,
                        'aperiodic_optional':good,
                        'aperiodic_subset_bound_through_four':sum(comb(len(good),k) for k in range(min(4,len(good))+1))})
    assert sum(r['orbit_size'] for r in records)==168
    summary={'projective_distinct_point_forms':168,'row_column_orbits':len(records),
             'maximum_hull_order':max(r['hull_order'] for r in records),
             'total_aperiodic_subset_bound_through_four':sum(r['aperiodic_subset_bound_through_four'] for r in records)}
    result={'scope':'Upper-model search only: four distinct mod-three column points, rank-two form, and aperiodic actors',
            'summary':summary,'hulls':records}
    (HERE/'form_hulls.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
    for r in records:print(r['index'],r['form'],r['orbit_size'],r['hull_order'],len(r['aperiodic_optional']),r['aperiodic_subset_bound_through_four'])

if __name__=='__main__':main()
