#!/usr/bin/env python3
"""Print the saved third-product witnesses; do not repeat their arithmetic.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; 2026-12-13.
The original current-run producer checked all three products when possible.
B586 printed two per hull. B610 also needs these already saved squares.
This program audits literal actor/form identity and formats the extra rows.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1]
SOURCE = HERE.parent / 'c6_rank_two' / 'rank_two_cup_primitives.json'
HULLS = HERE.parent / 'c6_rank_two' / 'four_by_four_hull_h4.json'
TARGETS = (141, 161, 189, 237, 400, 476, 477, 482, 518, 519, 551, 552)


def key(actor):
    return tuple(map(tuple, actor))


def main():
    source = json.loads(SOURCE.read_text())
    hulls = {x['orbit']: x for x in json.loads(HULLS.read_text())['hulls']}
    records = {x['orbit']: x for x in source['records']}
    tex = [r'\begingroup\footnotesize', r'\setlength{\tabcolsep}{3pt}',
           r'\begin{longtable}{r r p{.73\linewidth}}',
           r'\(h\)&\(D\)&nonzero entries \((n,j,i,c)\) for \(L=K=L_1\)\\\hline',
           r'\endfirsthead',
           r'\(h\)&\(D\)&nonzero entries \((n,j,i,c)\) for \(L=K=L_1\)\\\hline',
           r'\endhead']
    audit = []
    for orbit in TARGETS:
        record, hull = records[orbit], hulls[orbit]
        actors = list(map(key, record['actors']))
        assert actors[0] == (tuple(range(4)), tuple(range(4)))
        assert actors[1:] == sorted(actors[1:])
        assert len(set(actors)) == len(actors) == record['order'] == hull['order']
        assert set(actors) == set(map(key, hull['actors_band_first']))
        assert record['balanced_forms'] == hull['balanced_forms']
        primitive = next(p for p in record['primitives'] if p['pair'] == [1, 1])
        entries = primitive['nonzero_matrix_entries']
        assert primitive['denominator'] > 0
        assert len({tuple(v[:3]) for v in entries}) == len(entries)
        assert all(1 <= n < len(actors) and 0 <= j < 3 and 0 <= i < 3 and c != 0
                   for n, j, i, c in entries)
        expected = 9 * (len(actors) - 1) ** 2
        assert primitive['integer_matrix_equations_checked'] == expected
        values = ',\\allowbreak\\ '.join('(%s)' % ','.join(map(str, row))
                                           for row in entries)
        tex.append('%d&%d&\\( %s\\)\\\\[3pt]' %
                   (orbit, primitive['denominator'], values))
        audit.append(dict(hull=orbit, order=len(actors),
                          denominator=primitive['denominator'],
                          nonzero_entries=len(entries),
                          previously_checked_scalar_identities=expected,
                          literal_actor_and_form_identity=True))
    tex.extend([r'\end{longtable}', r'\endgroup'])
    (BOOK / 'chapters' / 'finmon_rank_two_rational_squares.tex').write_text(
        '\n'.join(tex) + '\n')
    result = dict(source=str(SOURCE.relative_to(BOOK)),
                  operation='Literal-data audit and display only; no arithmetic replay',
                  hulls=audit, extra_square_count=len(audit),
                  nonzero_entries=sum(x['nonzero_entries'] for x in audit),
                  previously_checked_scalar_identities=sum(
                      x['previously_checked_scalar_identities'] for x in audit))
    (HERE / 'extra_square_display_audit.json').write_text(
        json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'hulls'}))


if __name__ == '__main__':
    main()
