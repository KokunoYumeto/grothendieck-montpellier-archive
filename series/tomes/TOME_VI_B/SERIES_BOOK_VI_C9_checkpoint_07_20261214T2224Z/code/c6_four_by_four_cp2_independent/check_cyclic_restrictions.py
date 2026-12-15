#!/usr/bin/env python3
"""Necessary actor restrictions from null local-group maps of finite-CW sources.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6. This is a new source-sensitive obstruction, not a
finite-CW assumption on the full hull.
"""
import json
import sys
from pathlib import Path
import numpy as np
from flint import fmpq_mat

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'c6_four_by_four_independent'
sys.path.insert(0,str(OLD))
from analyze_spaces import TRANS,IDENTITY,actor_product
from enumerate_images import small_bar


def periodic_group(actor):
    powers=[]; seen={}; x=actor
    while x not in seen:
        seen[x]=len(powers)
        powers.append(x)
        x=actor_product(x,actor)
    start=seen[x]; d=len(powers)-start
    cycle=powers[start:]
    # The unique idempotent is the local group identity.
    identity=next(a for a in cycle if actor_product(a,a)==a)
    generator=actor_product(identity,actor)
    group=[identity]
    for k in range(1,d):
        group.append(actor_product(group[-1],generator))
    assert len(set(group))==d and set(group)==set(cycle)
    assert actor_product(group[-1],generator)==identity
    return identity,generator,group


def restriction(form,actor):
    z=np.zeros((4,4),dtype=np.int64); z[1:,1:]=np.array(form).reshape(3,3)
    e,g,group=periodic_group(actor); d=len(group)
    raw=sum(int(z[TRANS[a[1]][0],TRANS[g[0]][0]]) for a in group)
    return {'period':d,'local_identity':e,'generator':g,'group':group,
            'raw_cocycle_sum':raw,'class_mod_period':raw%d}


def main():
    data=json.loads((HERE/'line_analysis.json').read_text())['lines']
    squares=json.loads((HERE/'hull_square_results.json').read_text())
    needed={s['name'] for s in squares if not s['square_zero']}
    out=[]
    for s in data:
        if s['name'] not in needed:
            continue
        good=[]; bad=[]
        for actor in map(tuple,s['hull']):
            r=restriction(s['forms'][0],actor)
            if r['class_mod_period']:
                bad.append({'actor':actor,**r})
            else:
                good.append(actor)
        d1=small_bar(good,1)
        rk=int(fmpq_mat(d1.tolist()).rank())
        out.append({'name':s['name'],'hull_size':s['hull_size'],'form':s['forms'][0],
                    'allowed_actors':good,'forbidden_actors':bad,
                    'allowed_balancing_constraint_rank':rk,'allowed_form_dimension':9-rk,
                    'excluded_by_dimension':rk<8})
        print('space',s['name'],'order',s['hull_size'],'forbidden',len(bad),
              'allowed form dimension',9-rk,flush=True)
    (HERE/'cyclic_restrictions.json').write_text(json.dumps(out,indent=2)+'\n')
    print('all six excluded',all(x['excluded_by_dimension'] for x in out))


if __name__=='__main__':
    main()
