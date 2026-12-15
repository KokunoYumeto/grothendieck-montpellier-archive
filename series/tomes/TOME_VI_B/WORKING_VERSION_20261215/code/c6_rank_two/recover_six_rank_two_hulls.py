#!/usr/bin/env python3
"""Recover only four additional named hull definitions through index 225.

The definitions already computed for 137/188 are reused unchanged. The
deterministic ordering prefix is reconstructed because the earlier short
run did not persist its enumeration queue. This run saves that partial
queue outside the deliverable so later extensions can resume directly.
It makes no completeness assertion about the full relation lattice.
"""
from itertools import permutations, product
from pathlib import Path
import gzip
import json
import pickle
import time

import numpy as np

from recover_rank_two_hulls import canonical, null_basis, augmentation, actor_rows, annihilates

ROOT = Path(__file__).parent
CACHE = ROOT.parents[3] / 'work_notes' / 'rank_two_partial_ordering_225.pickle.gz'


def main():
    start = time.monotonic()
    maps = list(product(range(4), repeat=4))
    aug = [augmentation(f) for f in maps]
    actors_by_relation = {}
    for i, a in enumerate(aug):
        for j, b in enumerate(aug):
            space = actor_rows(a, b)
            if len(space) < 9:
                actors_by_relation.setdefault(space, []).append((i, j))
    relations = sorted(actors_by_relation, key=lambda x: (len(x), x))
    nonzero = [x for x in relations if x]
    group = np.array([np.kron(augmentation(q), augmentation(p))
                      for p in permutations(range(4))
                      for q in permutations(range(4))], dtype=np.int64)
    seen = {()}
    queue = [()]
    sizes = [1]
    at = 0
    next_relation = 0
    stop = False
    while not stop:
        space = queue[at]
        forms = null_basis(space)
        for j in range(next_relation, len(nonzero)):
            other = nonzero[j]
            if len(other) < len(space) and annihilates(other, forms):
                continue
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
            if len(queue) - 1 in (169, 172, 222, 225):
                print('new requested definition', len(queue) - 1,
                      'seconds', round(time.monotonic() - start, 2), flush=True)
            if len(queue) > 225:
                stop = True
                next_relation = j + 1
                break
        if not stop:
            at += 1
            next_relation = 0
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(CACHE, 'wb') as f:
        pickle.dump({'actors_by_relation': actors_by_relation,
                     'queue': queue, 'sizes': sizes, 'seen': seen,
                     'current_space_index': at, 'next_relation_index': next_relation}, f)
    previous = json.loads((ROOT / 'recovered_rank_two_hulls.json').read_text())
    hulls = {h['orbit']: h for h in previous['hulls']}
    for number in (169, 172, 222, 225):
        forms = null_basis(queue[number])
        indices = sorted(pair for rows, pairs in actors_by_relation.items()
                         if annihilates(rows, forms) for pair in pairs)
        actors = [(maps[i], maps[j]) for i, j in indices]
        assert canonical(tuple(row for i, j in indices
                               for row in actor_rows(aug[i], aug[j]))) == queue[number]
        assert len(forms) == 2
        hulls[number] = {'orbit': number, 'balanced_forms': forms,
                         'relation_space': queue[number],
                         'actors_lexicographic': actors, 'order': len(actors)}
    result = {'scope': 'six named hull definitions only; ordering prefix stopped after 225',
              'hulls': [hulls[i] for i in sorted(hulls)],
              'seconds': round(time.monotonic() - start, 3)}
    (ROOT / 'six_rank_two_hulls_definitions.json').write_text(json.dumps(result, indent=2) + '\n')
    print('definitions', [(h['orbit'], h['order']) for h in result['hulls']],
          'seconds', result['seconds'], flush=True)


if __name__ == '__main__':
    main()
