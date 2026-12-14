#!/usr/bin/env python3
"""Summarize only the independently completed original B583 census.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
import collections
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    rows=[];by_order=collections.Counter();h3positive=collections.Counter()
    for target in (216,217,221):
        d=json.loads((HERE/f'target_{target}_census.json').read_text())
        assert not d['unclosed_images']
        reasons=collections.Counter(x['reason'] for x in d['h3_zero_images'])
        torsion=collections.Counter(tuple(x['h2_torsion']) for x in d['h3_zero_images'])
        for image in d['h3_zero_images']:
            assert image['primitive_verified_on_every_column']
            by_order[image['order']]+=1
        for order,dimension,count in d['h3_histogram']:
            if dimension:
                h3positive[(order,dimension)]+=count
        rows.append({'target':target,'full_hull_order':d['full_hull_order'],
                     'forbidden_actors':len(d['forbidden_actors']),
                     'optional_actors':d['optional_actor_count'],'closed_subsets':d['closed_subsets'],
                     'rank_one_images':d['rank_one_images'],'h3_zero_images':len(d['h3_zero_images']),
                     'square_obstructions':dict(reasons),
                     'h2_torsion_diagnostics':[{'torsion':list(k),'count':v} for k,v in sorted(torsion.items())],
                     'elapsed_seconds':d['elapsed_seconds']})
    out={'attribution':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','volume':'TOME_VI_B',
         'series':'SERIES_BOOK_VI_C6','target':'B-00583','original_statement_complete':True,
         'targets':rows,'total_closed_subsets':sum(x['closed_subsets'] for x in rows),
         'total_rank_one_images':sum(x['rank_one_images'] for x in rows),
         'total_h3_zero_images':sum(x['h3_zero_images'] for x in rows),
         'h3_zero_by_order':dict(sorted(by_order.items())),
         'h3_positive_without_saved_cup_tests':[[*k,n] for k,n in sorted(h3positive.items())],
         'unclosed_original_cases':0}
    (HERE/'census_summary.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
