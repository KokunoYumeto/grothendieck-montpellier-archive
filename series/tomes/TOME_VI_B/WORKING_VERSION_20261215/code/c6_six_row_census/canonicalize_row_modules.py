"""Rational row-module normalization, then the actual monoid/module quotient.

The source normalizes modules for a fixed literal source table.  This file
also minimizes over every isomorphism to a canonical source monoid, so it
does quotient by source automorphisms and duplicate opposite orientations.
Only fresh C6 tables and homomorphisms are input.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import gzip
import json
import time

HERE = Path(__file__).parent


def normal_form(matrices):
    alpha = tuple(Q(m[0]) for m in matrices)
    beta = tuple(Q(m[3]) for m in matrices)
    c = [Q(m[1]) for m in matrices]
    d = [a-b for a, b in zip(alpha, beta)]
    j = next(i for i, x in enumerate(d) if x)
    shear = -c[j]/d[j]
    c = [x+shear*y for x, y in zip(c, d)]
    j = next(i for i, x in enumerate(c) if x)
    scale = c[j]
    key = alpha, beta, tuple(x/scale for x in c)
    return key, (scale, shear, Q(0), Q(1))


def encoded_key(key):
    return [[str(x) for x in row] for row in key]


def canonical_orders(record):
    q = record['contracted_table']
    t = [[x if x >= 0 else 6 for x in row]+[6] for row in q]+[[6]*7]
    word = record['monoid_isomorphism_key']
    canonical = [[int(word[7*i+j]) for j in range(7)] for i in range(7)]
    z = next(a for a in range(7) if all(canonical[a][b] == canonical[b][a] == a for b in range(7)))
    slots = [a for a in range(7) if a not in (0, z)]
    answer = []
    for permutation in permutations(range(1, 6)):
        order = [0]*7
        order[z] = 6
        for i, a in zip(slots, permutation):
            order[i] = a
        inverse = [0]*7
        for i, a in enumerate(order):
            inverse[a] = i
        if all(inverse[t[order[i]][order[j]]] == canonical[i][j]
               for i in range(7) for j in range(7)):
            answer.append(tuple(order))
    assert answer
    return answer


def main():
    start = time.monotonic()
    with gzip.open(HERE/'contracted_algebras.jsonl.gz', 'rt') as f:
        algebras = {a['index']: a for a in map(json.loads, f)}
    target = json.loads((HERE/'row_target.json').read_text())
    matrices = target['matrices']
    literal = {}
    for line in (HERE/'row_homs.txt').read_text().splitlines():
        sid, kind, *images = map(int, line.split())
        if kind != 3:
            continue
        mats = [matrices[i] for i in images]
        key, change = normal_form(mats[:6])
        k = sid, key
        if k not in literal:
            literal[k] = {'type_index': len(literal), 'source_index': sid,
                'matrices': mats[:6], 'top_character': list(map(int, key[1])),
                'extension_normal_form': encoded_key(key), 'literal_homomorphisms': []}
        literal[k]['literal_homomorphisms'].append(images)
    order_cache = {}
    pairs = {}
    family_records = Counter()
    family_pairs = defaultdict(set)
    witnesses = []
    with gzip.open(HERE/'row_modules.jsonl.gz', 'wt') as f:
        for m in literal.values():
            sid = m['source_index']
            a = algebras[sid]
            if sid not in order_cache:
                order_cache[sid] = canonical_orders(a)
            mats = m['matrices']+[[0,0,0,0]]
            possibilities = [(normal_form([mats[i] for i in order])[0], order,
                              normal_form([mats[i] for i in order])[1])
                             for order in order_cache[sid]]
            key, order, change = min(possibilities)
            pairkey = a['monoid_isomorphism_key'], key
            m.update(canonical_source_order=order,
                     canonical_basis_change=[str(x) for x in change],
                     actual_source_automorphism_order=len(order_cache[sid]))
            if pairkey not in pairs:
                pairs[pairkey] = (len(pairs), m['type_index'])
            m['actual_pair_index'], m['actual_pair_representative'] = pairs[pairkey]
            raw = a.get('raw_pd2_algebra_type')
            if raw:
                fam = raw['family']
                family_records[fam] += 1
                family_pairs[fam].add(m['actual_pair_index'])
            f.write(json.dumps(m)+'\n')
    summary = {'literal_full_triangular_homomorphisms': sum(len(m['literal_homomorphisms']) for m in literal.values()),
        'rational_modules_per_literal_source': len(literal),
        'actual_monoid_and_rational_module_isomorphism_classes': len(pairs),
        'source_tables_with_full_triangular_modules': len(order_cache),
        'named_algebra_types_after_row_gate_literal_modules': dict(family_records),
        'named_algebra_types_after_row_gate_actual_pair_classes': {k: len(v) for k,v in family_pairs.items()},
        'seconds': time.monotonic()-start}
    (HERE/'row_module_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == '__main__':
    main()
