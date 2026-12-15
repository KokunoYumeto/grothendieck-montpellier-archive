#!/usr/bin/env python3
"""Evaluate every new hull in the complete three-by-five classification.

Source-exposed fresh reconstruction. Exact product/module identities and
integral cocycle identities precede the finite-field bar calculations.
Pruning is exhaustive subset testing, not the old producer's closure
queue. No pre-existing rank or cup certificate is input.
"""
from collections import Counter
from pathlib import Path
from time import monotonic
import json

from bar_tools import (Bar,monoid,restricted,cocycles_and_characters,
                       allowed_closed_subsets)

HERE=Path(__file__).resolve().parent


def main():
    start=monotonic()
    classification=json.loads((HERE/'classification.json').read_text())
    assert classification['complete']
    definitions=[h for h in classification['hulls'] if h.get('reduction')=='new hull']
    output={'scope':'All66 new hulls for shape3x5; local-character pruning of every H4(F5)-positive hull',
            'hulls':[],'complete':False}
    for h in definitions:
        actors,table,identity=monoid(h['actors_lexicographic'])
        bar=Bar(actors,table)
        data=bar.homology()
        assert data['H2_H4_F5'][0]==h['dimension']
        item={'orbit':h['orbit'],'order':len(actors),'dimension':h['dimension'],
              'actors_band_first':actors,'table_band_first':table,'identity':identity,
              'balanced_forms':h['balanced_forms'],**data}
        if data['H2_H4_F5'][2]:
            cocycles,characters=cocycles_and_characters(actors,table,h['balanced_forms'])
            item['forbidden_characters']=characters
            if characters:
                safe,tested=allowed_closed_subsets(table,identity,[c['actor'] for c in characters])
                maximal=[s for s in safe if not any(set(s)<set(t) for t in safe)]
                item['safe_subsets']=safe
                item['subsets_tested']=tested
                item['maximal_allowed']=[]
                for subset in maximal:
                    a,t=restricted(actors,table,subset)
                    computation=Bar(a,t).homology()
                    item['maximal_allowed'].append({'outside_hull_indices':subset,
                                                    'order':len(a),**computation})
            else:
                item['maximal_allowed']=[{'outside_hull_indices':list(range(15,len(actors))),
                                         'order':len(actors),'same_as_full_hull':True,
                                         'H2_H4_F5':data['H2_H4_F5']}]
        output['hulls'].append(item)
        output['seconds']=round(monotonic()-start,3)
        (HERE/'hull_checks.json').write_text(json.dumps(output,indent=2)+'\n')
        print(h['orbit'],'order',len(actors),'H2--H4(F5)',data['H2_H4_F5'],
              'forbidden',len(item.get('forbidden_characters',[])),
              'seconds',output['seconds'],flush=True)
    output['complete']=True
    output['zero_H4_hulls']=sum(h['H2_H4_F5'][2]==0 for h in output['hulls'])
    output['positive_H4_orbits']=[h['orbit'] for h in output['hulls'] if h['H2_H4_F5'][2]]
    (HERE/'hull_checks.json').write_text(json.dumps(output,indent=2)+'\n')
    print('COMPLETE',output['zero_H4_hulls'],'zero H4;',output['positive_H4_orbits'],flush=True)


if __name__=='__main__':
    main()
