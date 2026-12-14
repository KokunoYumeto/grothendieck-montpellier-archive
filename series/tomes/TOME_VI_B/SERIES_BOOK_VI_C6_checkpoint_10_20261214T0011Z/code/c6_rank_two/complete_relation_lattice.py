#!/usr/bin/env python3
"""Complete the rational 4-by-4 relation lattice, with exact orbit closure.

This is source-exposed reconstruction.  --resume may use the current
continuation's own partial ordering cache, preserving its exact mid-loop
position.  With no cache, all 65536 actor relations are generated afresh.
Termination is exhaustion of the queue, not a prescribed orbit count.
No homology, cup product or topological assertion is inferred here.
"""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import pickle
import time

import numpy as np
from recover_rank_two_hulls import (
    canonical, null_basis, augmentation, actor_rows, annihilates)

HERE = Path(__file__).resolve().parent


def fresh():
    maps = list(product(range(4), repeat=4))
    aug = [augmentation(f) for f in maps]
    actors = {}
    for i, a in enumerate(aug):
        for j, b in enumerate(aug):
            rows = actor_rows(a, b)
            if len(rows) < 9:
                actors.setdefault(rows, []).append((i, j))
    return dict(actors_by_relation=actors, queue=[()], sizes=[1],
                seen={()}, current_space_index=0, next_relation_index=0)


def elementary_classification(forms):
    """Classify a two-dimensional form space by exact quadratic minors."""
    if len(forms) != 2:
        return None
    mats = [np.array(x, dtype=np.int64).reshape(3, 3) for x in forms]
    def rank_at_most_one(a):
        return all(int(a[i, j])*int(a[k, l]) == int(a[i, l])*int(a[k, j])
                   for i in range(3) for k in range(i+1, 3)
                   for j in range(3) for l in range(j+1, 3))
    if all(rank_at_most_one(a) for a in (mats[0], mats[1], mats[0]+mats[1])):
        return 'all forms have rank at most one'
    full = []
    for a in mats:
        c = np.zeros((4, 4), dtype=np.int64)
        c[1:, 1:] = a
        full.append(c)
    for i in range(4):
        for j in range(i+1, 4):
            if all(np.array_equal(a[i, :], a[j, :]) for a in full):
                return 'common repeated row or column'
            if all(np.array_equal(a[:, i], a[:, j]) for a in full):
                return 'common repeated row or column'
    return 'remaining two-dimensional form space'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--resume', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    provenance = {'mode': 'fresh generation of every actor relation'}
    if args.resume:
        data = args.resume.read_bytes()
        provenance = {'mode': 'continued own current-run exact partial closure',
                      'input_path': str(args.resume), 'input_bytes': len(data),
                      'input_sha256': hashlib.sha256(data).hexdigest()}
        with gzip.open(args.resume, 'rb') as f:
            state = pickle.load(f)
    else:
        state = fresh()
    actors = state['actors_by_relation']
    relations = sorted(actors, key=lambda x: (len(x), x))
    nonzero = [x for x in relations if x]
    queue, seen, sizes = state['queue'], state['seen'], state['sizes']
    at, j0 = state['current_space_index'], state['next_relation_index']
    provenance.update(initial_orbits=len(queue), initial_processed=at,
                      initial_relation_offset=j0)
    group = np.array([np.kron(augmentation(q), augmentation(p))
                      for p in permutations(range(4))
                      for q in permutations(range(4))], dtype=np.int64)
    joins = 0
    while at < len(queue):
        space = queue[at]
        forms = null_basis(space)
        for j in range(j0, len(nonzero)):
            other = nonzero[j]
            if len(other) < len(space) and annihilates(other, forms):
                continue
            joins += 1
            new = canonical(space + other)
            if len(new) == 9 or new in seen:
                continue
            assert max(abs(x) for row in new for x in row) * 9 < 2**62
            changed = np.matmul(group, np.array(new, dtype=np.int64).T).transpose(0, 2, 1)
            orbit = {canonical(x.tolist()) for x in changed}
            assert new in orbit and not (orbit & seen)
            seen.update(orbit)
            queue.append(new)
            sizes.append(len(orbit))
        at += 1
        j0 = 0
        if at <= 10 or at % 20 == 0 or at == len(queue):
            print('processed', at, 'orbits', len(queue), 'labelled_spaces', len(seen),
                  'seconds', round(time.monotonic()-start, 2), flush=True)
        if at % 20 == 0:
            state.update(current_space_index=at, next_relation_index=0)
            cache = HERE.parents[3] / 'work_notes' / 'full_relation_lattice_progress.pickle.gz'
            with gzip.open(cache, 'wb') as f:
                pickle.dump(state, f)
    entries = []
    for number, (rows, size) in enumerate(zip(queue, sizes)):
        forms = null_basis(rows)
        entries.append(dict(orbit=number, relation_space=rows,
                            orbit_size=size, rational_H2_dimension=len(forms),
                            balanced_forms=forms,
                            rank_two_class=elementary_classification(forms)))
    result = dict(
        scope='Complete rational proper relation-space lattice under independent row and column relabeling; no homology conclusion',
        attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6; root',
        source_exposure='Deterministic ordering and exact RREF method follow the recovered FINMON source and current C6 prefix generator.',
        provenance=provenance, ambient_actor_pairs=65536,
        individual_proper_spaces=len(relations),
        individual_rank_counts=dict(Counter(map(len, relations))),
        orbit_count=len(queue), labelled_proper_spaces=len(seen),
        queue_exhausted=(at == len(queue)),
        rank_two_counts=dict(Counter(e['rank_two_class'] for e in entries if e['rank_two_class'])),
        H2_dimension_counts=dict(Counter(e['rational_H2_dimension'] for e in entries)),
        joins_computed_after_resume=joins, entries=entries,
        seconds=round(time.monotonic()-start, 3))
    destination = HERE/'full_relation_lattice.json'
    destination.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'entries'}, indent=2), flush=True)


if __name__ == '__main__':
    main()
