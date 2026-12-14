"""Prepare the exact 13-element augmentation-matrix target and fresh sources.

Source-exposed reconstruction of the S13 row-image gate.  All matrix ranks
are computed over Q, and all source tables come from the new C6 census.
"""
from itertools import product
from pathlib import Path
import gzip
import json
from algebra_census import flint

HERE = Path(__file__).parent


def build_target():
    identity = (0, 1, 2)
    maps = [None, identity] + [f for f in product(range(3), repeat=3)
        if f != identity and len(set(f)) > 1
        and (f[0] == f[1] or set(f[:2]) == {0, 1})]
    matrices = [(0, 0, 0, 0)] + [tuple(int(f[j] == i) - int(f[0] == i)
        for i in (1, 2) for j in (1, 2)) for f in maps[1:]]
    assert len(maps) == len(set(matrices)) == 13
    index = {m: i for i, m in enumerate(matrices)}
    def mm(a, b):
        return tuple(sum(a[2*i+k] * b[2*k+j] for k in range(2))
                     for i in range(2) for j in range(2))
    table = [[index[mm(a, b)] for b in matrices] for a in matrices]
    perm = (1, 0, 2)
    conjugates = [0] + [maps.index(tuple(perm[f[perm[i]]] for i in range(3)))
                         for f in maps[1:]]
    types = []
    for mask in range(1 << 13):
        kind = 0
        if mask & 3 == 3:
            rows = [matrices[i] for i in range(13) if mask >> i & 1]
            rank = flint.fmpq_mat(rows).rank()
            if rank == 3:
                kind = 3
            elif rank == 2:
                for a, b, c, d in rows:
                    if (a+d)**2 == 4*(a*d-b*c) and (b or c or a != d):
                        kind = 2
        types.append(kind)
    return {'maps': maps, 'matrices': matrices, 'table': table,
            'conjugation_by_swap01': conjugates, 'exact_mask_types': types}


def main():
    target = build_target()
    sources = []
    with gzip.open(HERE / 'contracted_algebras.jsonl.gz', 'rt') as f:
        for line in f:
            a = json.loads(line)
            if a['status'] in ('semisimple', 'local'):
                continue
            q = a['contracted_table']
            table = [[x if x >= 0 else 6 for x in row] + [6] for row in q]
            table.append([6]*7)
            assert table[0] == list(range(7))
            sources.append((a['index'], table))
    (HERE / 'row_target.json').write_text(json.dumps(target, indent=2) + '\n')
    with (HERE / 'row_homs_input.txt').open('w') as f:
        f.write(str(len(sources)) + '\n')
        for row in target['table']:
            f.write(' '.join(map(str, row)) + '\n')
        f.write(' '.join(map(str, target['conjugation_by_swap01'])) + '\n')
        f.write(' '.join(map(str, target['exact_mask_types'])) + '\n')
        for sid, table in sources:
            f.write(str(sid) + ' ' + ' '.join(str(x) for r in table for x in r) + '\n')
    print(json.dumps({'source_records': len(sources), 'target_order': 13,
                      'image_rank_coefficient_field': 'Q'}), flush=True)


if __name__ == '__main__':
    main()
