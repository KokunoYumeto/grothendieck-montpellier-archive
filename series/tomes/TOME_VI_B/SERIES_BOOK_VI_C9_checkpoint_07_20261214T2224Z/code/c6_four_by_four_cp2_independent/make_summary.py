#!/usr/bin/env python3
"""Summarize and assert disjoint exhaustive coverage of the independent proof.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    lines=json.loads((HERE/'line_analysis.json').read_text())['lines']
    rational=json.loads((HERE/'hull_square_results.json').read_text())
    binary=json.loads((HERE/'integral_mod_two_results.json').read_text())
    final=json.loads((HERE/'maximal_allowed_359.json').read_text())
    complete=json.loads((HERE/'line_completeness.json').read_text())
    assert complete['complete_to_dimension_one'] and not complete['missing']
    assert final['all_maximal_cases_excluded']
    reasons={
        'rank_one_square_zero':sorted(x['name'] for x in lines if x['matrix_rank']==1),
        'relative_three_by_four':sorted(x['name'] for x in lines if x['matrix_rank']>1 and (x['equal_rows'] or x['equal_columns'])),
        'rational_square_primitive':sorted(x['name'] for x in rational if x['square_zero']),
        'mod_two_square_primitive':sorted(x['name'] for x in binary if x.get('square_zero_mod_two')),
        'cyclic_and_maximal_submonoids':[359],
        'theorem_target_hulls':[216,217,221],
    }
    covered=[n for names in reasons.values() for n in names]
    assert len(covered)==len(set(covered))==149
    assert set(covered)=={x['name'] for x in lines}
    out={'attribution':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','volume':'TOME_VI_B',
         'series':'SERIES_BOOK_VI_C6','target':'B-00581',
         'complete':True,'counts':{k:len(v) for k,v in reasons.items()},
         'spaces_by_reason':reasons,'line_orbits':complete['line_representatives'],
         'labelled_lines':complete['distinct_labelled_lines'],
         'hull359_search':final['search_statistics'],
         'hull359_maximal_orders':[x['order'] for x in final['maximal_monoids']],
         'hull359_maximal_h2_ranks':[x['h2_free_rank'] for x in final['maximal_monoids']]}
    (HERE/'classification_summary.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ('complete','counts','labelled_lines','hull359_maximal_orders')},indent=2))


if __name__=='__main__':
    main()
