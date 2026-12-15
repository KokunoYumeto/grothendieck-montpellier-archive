"""Recover the source's literal record convention from the fresh complete census.

Source-exposed normalization: the element-invariant order in d_zero_enum.cpp
has been read. The input tables themselves were freshly generated in C6.
No original TSV or row/module certificate is an input.
"""
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path
import csv
import json

HERE = Path(__file__).parent


def canonical_source(table, opposite=False):
    invariants = []
    for a in range(7):
        left = len({table[b][a] for b in range(7)})
        right = len(set(table[a]))
        fix_left = sum(table[a][b] == b for b in range(7))
        fix_right = sum(table[b][a] == b for b in range(7))
        seen, z = {}, a
        while z not in seen:
            seen[z] = len(seen)
            z = table[z][a]
        period, preperiod = len(seen) - seen[z], seen[z]
        if opposite:
            left, right = right, left
            fix_left, fix_right = fix_right, fix_left
        invariants.append((a != 0, table[a][a] == a,
                           left, right, fix_left, fix_right, preperiod, period))
    blocks = defaultdict(list)
    for a, inv in enumerate(invariants):
        blocks[inv].append(a)
    choices = [list(permutations(blocks[k])) for k in sorted(blocks)]
    best = None
    for parts in product(*choices):
        order = sum(parts, ())
        inverse = [0] * 7
        for i, a in enumerate(order):
            inverse[a] = i
        word = ''.join(str(inverse[table[b][a] if opposite else table[a][b]])
                       for a in order for b in order)
        if best is None or word < best:
            best = word
    return best


def main():
    classes = defaultdict(lambda: {'labelled_count': 0, 'isomorphism_classes': 0})
    labelled = oriented = commutative = 0
    with (HERE / 'zero_seven_tables.tsv').open() as f:
        for row in csv.DictReader(f, delimiter='\t'):
            original = [[int(row['table'][7 * i + j]) for j in range(7)] for i in range(7)]
            # Fresh convention zero0/identity1 -> identity0/zero6.
            labels = [6, 0, 1, 2, 3, 4, 5]
            table = [[0] * 7 for _ in range(7)]
            for i, j in product(range(7), repeat=2):
                table[labels[i]][labels[j]] = labels[original[i][j]]
            key = min(canonical_source(table), canonical_source(table, True))
            mult = int(row['labelled_count'])
            classes[key]['labelled_count'] += mult
            classes[key]['isomorphism_classes'] += 1
            labelled += mult
            oriented += 1
            commutative += all(table[i][j] == table[j][i] for i, j in product(range(7), repeat=2))
    assert all(v['isomorphism_classes'] in (1, 2) for v in classes.values())
    with (HERE / 'source_convention_zero_seven.tsv').open('w') as f:
        f.write('table\tlabelled_count\tU_order\n')
        for key in sorted(classes):
            # Every monoid with zero has trivial universal group.
            f.write(f"{key}\t{classes[key]['labelled_count']}\t1\n")
    report = {
        'input': 'fresh zero_seven_tables.tsv; no historical table data',
        'isomorphism_classes': oriented,
        'iso_opposite_classes': len(classes),
        'labelled_tables': labelled,
        'commutative_classes': commutative,
        'self_opposite_isomorphism_classes': sum(v['isomorphism_classes'] == 1 for v in classes.values()),
        'literal_oriented_records': 2 * len(classes) - commutative,
        'extra_literal_records_due_to_noncommutative_self_opposites':
            2 * len(classes) - commutative - oriented,
    }
    (HERE / 'zero_seven_conventions.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
