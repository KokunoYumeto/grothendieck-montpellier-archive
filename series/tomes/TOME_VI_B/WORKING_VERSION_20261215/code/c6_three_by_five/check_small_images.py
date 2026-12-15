#!/usr/bin/env python3
"""Every order-at-most-22 closed allowed image in the three-by-five hull164.

H2 is tested integrally before any higher-homology filter. Nonfaithful
sources are covered by natural H2 invariance and zero-square pullback;
the positive-H4 images have full order22, hence any source of order at
most22 mapping onto one of them is isomorphic to that image.
"""
from collections import Counter
from pathlib import Path
from time import monotonic
import json

from bar_tools import Bar,restricted

HERE=Path(__file__).resolve().parent


def main():
    start=monotonic()
    full=json.loads((HERE/'hull_checks.json').read_text())
    assert full['complete']
    h=next(h for h in full['hulls'] if h['orbit']==164)
    actors=[tuple(map(tuple,a)) for a in h['actors_band_first']]
    table=h['table_band_first']
    safe=h['safe_subsets']
    records=[];exceptions=[];h2_counts=Counter();bounded=0
    output={'scope':'All closed allowed images in hull164 with order at most22; no H3 prefilter',
            'safe_submonoids_all_orders':len(safe),'bounded_order':22,'records':records,
            'exceptions':exceptions,'complete':False}
    for index,subset in enumerate(safe):
        if 15+len(subset)>22:continue
        bounded+=1
        a,t=restricted(actors,table,subset)
        bar=Bar(a,t)
        h2=bar.h2_integral()
        h2_counts[(h2['rank'],tuple(h2['torsion']))]+=1
        if h2!={'rank':1,'torsion':[]}:continue
        data=bar.homology()
        item={'index':index,'outside_hull_indices':subset,'order':len(a),
              'integral_H2':h2,**data}
        records.append(item)
        if data['H2_H4_F5'][2]:
            exceptions.append({k:v for k,v in item.items() if k!='rank_witnesses'})
            print('exception',index,len(a),data['H2_H4_F5'],flush=True)
        if len(records)%100==0:
            output['seconds']=round(monotonic()-start,3)
            (HERE/'small_image_checks.json').write_text(json.dumps(output,indent=2)+'\n')
            print('H2=Z images',len(records),'seconds',output['seconds'],flush=True)
    output.update({'bounded_closed_submonoids':bounded,
                   'H2_counts':[{'rank':r,'torsion':list(t),'count':n} for (r,t),n in sorted(h2_counts.items())],
                   'H2_Z_images':len(records),'H4_zero_images':sum(x['H2_H4_F5'][2]==0 for x in records),
                   'seconds':round(monotonic()-start,3),'complete':True})
    (HERE/'small_image_checks.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k not in ('records',)},indent=2),flush=True)


if __name__=='__main__':
    main()
