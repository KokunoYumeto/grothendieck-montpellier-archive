#!/usr/bin/env python3
"""Independent exact control for Originals 403--404; definition-only input.

No root or other worker program is imported.  The 27 vectors and six
reflections are rebuilt here, and every configuration tested is unlabelled.
"""
from itertools import combinations, permutations
from collections import deque, Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json


def dot(a, b):
    return a[0] * b[0] - sum(x * y for x, y in zip(a[1:], b[1:]))


def xor_sum(xs):
    out = 0
    for x in xs:
        out ^= x
    return out


def main():
    started = datetime.now(timezone.utc).isoformat()
    labels, vectors = [], []
    for i in range(1, 7):
        v = [0] * 7
        v[i] = 1
        labels.append(f'E{i}')
        vectors.append(tuple(v))
    for i, j in combinations(range(1, 7), 2):
        v = [1] + [0] * 6
        v[i] = v[j] = -1
        labels.append(f'L{i}{j}')
        vectors.append(tuple(v))
    for i in range(1, 7):
        v = [2] + [-1] * 6
        v[i] = 0
        labels.append(f'Q{i}')
        vectors.append(tuple(v))
    pos = {v: i for i, v in enumerate(vectors)}
    by_label = {s: i for i, s in enumerate(labels)}
    adj = [frozenset(j for j in range(27) if j != i and dot(vectors[i], vectors[j]) == 1)
           for i in range(27)]
    assert all(len(n) == 10 for n in adj)
    roots = []
    for i in range(1, 6):
        r = [0] * 7
        r[i], r[i + 1] = 1, -1
        roots.append(tuple(r))
    roots.append((1, -1, -1, -1, 0, 0, 0))
    generators = []
    for r in roots:
        assert dot(r, r) == -2
        generators.append(tuple(pos[tuple(v[k] + dot(v, r) * r[k] for k in range(7))]
                                for v in vectors))
    identity = tuple(range(27))
    group = {identity}
    queue = deque([identity])
    while queue:
        p = queue.popleft()
        for g in generators:
            q = tuple(g[p[i]] for i in range(27))
            if q not in group:
                group.add(q)
                queue.append(q)
    group = sorted(group)
    assert len(group) == 51840
    assert all(all((p[j] in adj[p[i]]) == (j in adj[i]) for j in range(27))
               for p in generators for i in range(27))

    # Canonical representatives for F_2^5 / <11111> are 0,...,15.
    can = lambda m: min(m, m ^ 31)
    e = [can(1 << i) for i in range(5)]
    phi_to_vertex = {0: by_label['Q1']}
    for i in range(5):
        phi_to_vertex[31 ^ (1 << i)] = by_label[f'E{i + 2}']
    for i, j in combinations(range(5), 2):
        phi_to_vertex[(1 << i) | (1 << j)] = by_label[f'L{i + 2}{j + 2}']
    base_T = {m: phi_to_vertex[m ^ (31 if m.bit_count() % 2 else 0)] for m in range(16)}
    base_a = by_label['E1']
    base_X = [(by_label[f'L1{i + 2}'], by_label[f'Q{i + 2}']) for i in range(5)]
    assert set(base_T.values()) == set(range(27)) - {base_a} - set(adj[base_a])
    for m, n in combinations(range(16), 2):
        assert (base_T[n] in adj[base_T[m]]) == (can(m ^ n) in e)
    for m, t in base_T.items():
        u = m ^ (31 if m.bit_count() % 2 else 0)
        for i, pair in enumerate(base_X):
            assert pair[(u >> i) & 1] in adj[t]
            assert pair[1 - ((u >> i) & 1)] not in adj[t]

    transports = {}
    for g in group:
        transports.setdefault(g[base_a], g)
    assert len(transports) == 27
    squares = set()
    for c in combinations(range(27), 4):
        if all(len(adj[x].intersection(c)) == 2 for x in c):
            squares.add(frozenset(c))
    assert len(squares) == 1080
    centers, coordinate_records, cube_examples = {}, [], []
    for a in range(27):
        g = transports[a]
        T = {m: g[x] for m, x in base_T.items()}
        X = [(g[x], g[y]) for x, y in base_X]
        local_squares = set()
        for i, j in combinations(range(5), 2):
            for m in range(16):
                c = frozenset(T[can(m ^ d)] for d in (0, e[i], e[j], e[i] ^ e[j]))
                assert c in squares
                local_squares.add(c)
                if c in centers:
                    assert centers[c] == a
                centers[c] = a
        assert len(local_squares) == 40
        cubes = set()
        for J in combinations(range(5), 3):
            U = {xor_sum(e[J[k]] for k in range(3) if mask >> k & 1) for mask in range(8)}
            assert len(U) == 8
            for m in range(16):
                c = frozenset(T[can(m ^ d)] for d in U)
                assert all(len(adj[x].intersection(c)) == 3 for x in c)
                cubes.add(c)
        assert len(cubes) == 20
        coordinate_records.append({'point': a, 'T': [T[m] for m in range(16)],
                                   'incident_pairs': X, 'centered_squares': 40,
                                   'affine_three_cubes': 20})
        if a == base_a:
            cube_examples = [sorted(c) for c in sorted(cubes, key=lambda x: tuple(sorted(x)))]
    assert set(centers) == squares

    grids = {}
    for c in squares:
        sides = [frozenset((x, y)) for x, y in combinations(c, 2) if y in adj[x]]
        completion = []
        for x, y in (tuple(s) for s in sides):
            common = adj[x].intersection(adj[y])
            assert len(common) == 1
            completion.extend(common)
        grid = c | frozenset(completion) | {centers[c]}
        assert len(grid) == 9
        assert all(len(adj[x].intersection(grid)) == 4 for x in grid)
        grids[c] = grid
    assert len(set(grids.values())) == 120

    base_K = frozenset(i for i, s in enumerate(labels) if s.startswith('L'))
    knesers = sorted({frozenset(g[i] for i in base_K) for g in group}, key=lambda x: tuple(sorted(x)))
    assert len(knesers) == 36
    ladders = []
    for c in combinations(range(27), 6):
        degrees = sorted(len(adj[x].intersection(c)) for x in c)
        if degrees != [2, 2, 2, 2, 3, 3]:
            continue
        if any(z in adj[y] and z in adj[x] for x, y, z in combinations(c, 3) if y in adj[x]):
            continue
        degree_three = [x for x in c if len(adj[x].intersection(c)) == 3]
        if degree_three[1] not in adj[degree_three[0]]:
            continue
        # The degree-three vertices are adjacent; after removing their
        # edge, connectedness and triangle-freeness give the six-cycle.
        seen = {c[0]}
        todo = [c[0]]
        while todo:
            x = todo.pop()
            for y in adj[x].intersection(c) - seen:
                seen.add(y)
                todo.append(y)
        if len(seen) != 6:
            continue
        b = frozenset(c)
        cs = [frozenset(s) for s in combinations(c, 4) if frozenset(s) in squares]
        assert len(cs) == 2 and len(cs[0].intersection(cs[1])) == 2
        middle = cs[0].intersection(cs[1])
        assert next(iter(middle - {min(middle)})) in adj[min(middle)]
        assert centers[cs[0]] == centers[cs[1]]
        assert grids[cs[0]] != grids[cs[1]]
        containing = [k for k in knesers if b <= k]
        assert len(containing) == 1
        ladders.append((b, cs, containing[0]))
    assert len(ladders) == 6480
    b = frozenset(base_T[m] for m in (0, e[0], e[1], e[0] ^ e[1], e[2], e[0] ^ e[2]))
    rec = next(r for r in ladders if r[0] == b)
    orbit = {frozenset(g[x] for x in b) for g in group}
    assert orbit == {r[0] for r in ladders}
    stab = [g for g in group if frozenset(g[x] for x in b) == b]
    kernel = [g for g in stab if all(g[x] == x for x in b)]
    order_b = sorted(b)
    abstract = []
    for p in permutations(order_b):
        f = dict(zip(order_b, p))
        if all((f[y] in adj[f[x]]) == (y in adj[x]) for x, y in combinations(order_b, 2)):
            abstract.append(p)
    assert len(stab) == 8 and len(kernel) == 2 and len(abstract) == 4
    assert {tuple(g[x] for x in order_b) for g in stab} == set(abstract)
    assert all(all(g[x] == x for x in rec[2]) for g in kernel)

    # Complete extension test on one ladder; its verified W-orbit is all
    # ladders, so this proves the finite absence certificate globally.
    middle = rec[1][0].intersection(rec[1][1])
    ends = [c - middle for c in rec[1]]
    extensions = []
    for end in ends:
        u, v = sorted(end)
        for x in adj[u] - b:
            for y in adj[v] - b - {x}:
                if y not in adj[x]:
                    continue
                if adj[x].intersection(b) == {u} and adj[y].intersection(b) == {v}:
                    extensions.append((sorted(end), x, y))
    assert not extensions
    square_edge_extensions = Counter()
    for ladder, cs, _ in ladders:
        for c in cs:
            middle = cs[0].intersection(cs[1])
            square_edge_extensions[(c, middle)] += 1
    assert len(square_edge_extensions) == 4320
    assert set(square_edge_extensions.values()) == {3}
    certificate = {
        'started_utc': started, 'completed_utc': datetime.now(timezone.utc).isoformat(),
        'definitions': '27 integral vectors, dot-one adjacency, six simple-root reflections; no matching code imports',
        'labels': labels, 'adjacency': [sorted(n) for n in adj],
        'W_order': len(group), 'W_sha256': hashlib.sha256(json.dumps(group, separators=(',', ':')).encode()).hexdigest(),
        'all_point_coordinates': coordinate_records,
        'squares': len(squares), 'grids': len(set(grids.values())),
        'kneser_envelopes': len(knesers), 'bicarrés': len(ladders),
        'square_edge_attachment_multiplicity': dict(Counter(square_edge_extensions.values())),
        'bicarré_representative': sorted(b), 'bicarré_labels': [labels[x] for x in sorted(b)],
        'bicarré_center': centers[rec[1][0]], 'bicarré_squares': [sorted(c) for c in rec[1]],
        'bicarré_grids': [sorted(grids[c]) for c in rec[1]],
        'bicarré_unique_K': sorted(rec[2]), 'bicarré_stabilizer': stab,
        'bicarré_pointwise_kernel': kernel, 'abstract_ladder_automorphisms': abstract,
        'three_square_ladder_extensions': extensions, 'cube_examples_at_E1': cube_examples,
        'all_bicarré_certificate': [{'vertices': sorted(c), 'center': centers[sq[0]],
                                     'grid_pair': [sorted(grids[s]) for s in sq],
                                     'unique_K': sorted(k)} for c, sq, k in ladders]
    }
    out = Path(__file__).with_suffix('.json')
    out.write_text(json.dumps(certificate, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: certificate[k] for k in ('started_utc', 'completed_utc', 'W_order', 'squares', 'grids',
                                               'kneser_envelopes', 'bicarrés', 'square_edge_attachment_multiplicity',
                                               'bicarré_labels', 'bicarré_center', 'three_square_ladder_extensions')},
                     indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
