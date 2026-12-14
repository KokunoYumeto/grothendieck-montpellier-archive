#!/usr/bin/env python3
"""Source-exposed H4(F5) scan for B581, excluding only its allowed targets.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
The old B581 proof has now been read. No old certificate is input.
All73 remaining non-elementary candidate hulls outside216,217,221 are
computed, including the source's positive-H4 cases; no old result filter
is used. The C6 sparse normalized bar engine is reused explicitly.
"""
from pathlib import Path
from time import monotonic
import json,sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'c6_rank_two'))
from check_four_by_four_h4 import monoid
from bar_tools import Bar


def main():
    start=monotonic()
    elementary=json.loads((HERE/'elementary_reductions.json').read_text())
    candidates=[x for x in elementary['records'] if x['elementary_category']=='remaining' and x['orbit'] not in (216,217,221)]
    output={'scope':'All non-elementary dimension-one4x4hulls outside the three allowed targets',
            'source_exposure':'Old B581proof read; no old homology certificate used',
            'hulls':[],'complete':False}
    print('candidate count',len(candidates),'maximum q',max(h['order']-17 for h in candidates),flush=True)
    for h in candidates:
        actors,table,identity=monoid(h['actors_lexicographic'])
        result=Bar(actors,table).homology()
        output['hulls'].append({'orbit':h['orbit'],'order':len(actors),'balanced_form':h['balanced_form'],
                                'actors_band_first':actors,'table_band_first':table,
                                'identity':identity,**result})
        output['seconds']=round(monotonic()-start,3)
        (HERE/'h4_results.json').write_text(json.dumps(output,indent=2)+'\n')
        print(h['orbit'],len(actors),result['H2_H4_F5'],'seconds',output['seconds'],flush=True)
    output['complete']=True
    output['zero_H4_count']=sum(x['H2_H4_F5'][2]==0 for x in output['hulls'])
    output['positive_H4_orbits']=[x['orbit'] for x in output['hulls'] if x['H2_H4_F5'][2]]
    (HERE/'h4_results.json').write_text(json.dumps(output,indent=2)+'\n')
    print('COMPLETE',output['zero_H4_count'],output['positive_H4_orbits'],flush=True)


if __name__=='__main__':main()
