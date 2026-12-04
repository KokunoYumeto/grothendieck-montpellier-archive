"""Independent coset-graph audit in dihedral and quaternion groups."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import json


def dihedral(n):
    el = [(a, b) for a in range(n) for b in range(2)]
    index = {x: i for i, x in enumerate(el)}
    table = [[index[((a + (-1)**b * c) % n, (b + d) % 2)]
              for c, d in el] for a, b in el]
    return table


def quaternion():
    # Indices represent 1,i,j,k,-1,-i,-j,-k.
    unit = [[0, 1, 2, 3], [1, 4, 3, 6],
            [2, 7, 4, 1], [3, 2, 5, 4]]
    return [[(unit[a % 4][b % 4] + 4*(a//4 + b//4)) % 8
             for b in range(8)] for a in range(8)]


def check_group(name, mul):
    n = len(mul)
    G = frozenset(range(n))
    inv = [next(b for b in G if mul[a][b] == mul[b][a] == 0) for a in G]
    assert all(mul[mul[a][b]][c] == mul[a][mul[b][c]]
               for a, b, c in product(G, repeat=3))

    def closure(seed):
        H = {0, *seed}
        while True:
            more = {mul[a][b] for a in H for b in H} | H
            if more == H:
                return frozenset(H)
            H = more

    subgroups = {frozenset({0})}
    queue = list(subgroups)
    while queue:
        H = queue.pop()
        for g in G - H:
            K = closure(H | {g})
            if K not in subgroups:
                subgroups.add(K)
                queue.append(K)

    def conjugate(H, g):
        return frozenset(mul[mul[g][h]][inv[g]] for h in H)

    def cosets(H):
        blocks = sorted({frozenset(mul[g][h] for h in H) for g in G}, key=min)
        where = {x: i for i, b in enumerate(blocks) for x in b}
        return blocks, where

    statistics = Counter()
    for H in subgroups:
        darts, D = cosets(H)
        NH = {g for g in G if conjugate(H, g) == H}
        coreH = set.intersection(*(set(conjugate(H, g)) for g in G))
        dart_kernel = {g for g in G
                       if all(D[mul[g][min(d)]] == i for i, d in enumerate(darts))}
        assert coreH == dart_kernel
        for K in subgroups:
            if not H <= K:
                continue
            vertices, V = cosets(K)
            src = [V[min(d)] for d in darts]
            coreK = set.intersection(*(set(conjugate(K, g)) for g in G))
            vertex_kernel = {g for g in G
                             if all(V[mul[g][min(v)]] == i for i, v in enumerate(vertices))}
            assert coreK == vertex_kernel and coreH <= coreK
            for r in NH - H:
                if mul[r][r] not in H:
                    continue
                statistics['triples'] += 1
                if mul[r][r] != 0:
                    statistics['nontrivial_reversal_square'] += 1
                reverse = [D[mul[min(d)][r]] for d in darts]
                assert all(len({D[mul[x][r]] for x in d}) == 1 for d in darts)
                assert all(reverse[reverse[i]] == i != reverse[i] for i in range(len(darts)))
                target = [src[reverse[i]] for i in range(len(darts))]
                endpoint = list(zip(src, target))
                loops = all(a == b for a, b in endpoint)
                assert loops == (r in K)
                J = K & conjugate(K, r)
                assert J == K & conjugate(K, inv[r]) and H <= J
                simple = len(set(endpoint)) == len(endpoint)
                assert simple == (not loops and J == H)
                if simple:
                    assert coreK == coreH
                if not loops:
                    multiplicities = Counter(endpoint)
                    assert set(multiplicities.values()) == {len(J)//len(H)}
                    for v in range(len(vertices)):
                        assert len({b for a, b in endpoint if a == v}) == len(K)//len(J)
                else:
                    assert all(src.count(v)//2 == len(K)//len(H)//2 for v in range(len(vertices)))

                # Direct graph traversal, independent of subgroup generation.
                unseen = set(range(len(vertices)))
                components = []
                while unseen:
                    C = {min(unseen)}
                    while True:
                        extended = C | {b for a, b in endpoint if a in C}
                        if extended == C:
                            break
                        C = extended
                    unseen -= C
                    components.append(C)
                Q = closure(K | {r})
                assert len(components) == n//len(Q)
                assert len(components[0]) == len(Q)//len(K)

                # Construct every commuting automorphism from an admissible
                # base-dart image, checking well-definedness and incidence.
                actual = set()
                for t in (min(d) for d in darts):
                    images = [{D[mul[g][t]] for g in d} for d in darts]
                    if any(len(s) != 1 for s in images):
                        continue
                    p = tuple(next(iter(s)) for s in images)
                    if len(set(p)) != len(darts):
                        continue
                    vertex_images = [{src[p[i]] for i in range(len(darts)) if src[i] == v}
                                     for v in range(len(vertices))]
                    if any(len(s) != 1 for s in vertex_images):
                        continue
                    if len({next(iter(s)) for s in vertex_images}) != len(vertices):
                        continue
                    if any(p[reverse[i]] != reverse[p[i]] for i in range(len(darts))):
                        continue
                    actual.add(p)
                S = {a for a in NH if conjugate(K, a) == K
                     and D[mul[mul[a][r]][inv[a]]] == D[r]}
                predicted = {tuple(D[mul[min(d)][inv[a]]] for d in darts) for a in S}
                assert actual == predicted and len(actual) == len(S)//len(H)
                statistics['commuting_automorphism_total'] += len(actual)
    return {'group': name, 'order': n, 'subgroups': len(subgroups), **statistics}


records = [check_group(f'D_{2*n}', dihedral(n)) for n in (3, 4, 5, 6)]
records.append(check_group('Q_8', quaternion()))

# The isolated-circle sector is the reversal centralizer: three pairs.
tau = (1, 0, 3, 2, 5, 4)
circle_centralizer = [p for p in permutations(range(6))
                     if all(p[tau[i]] == tau[p[i]] for i in range(6))]
assert len(circle_centralizer) == 2**3 * 6

# Independently check the path's monodromy and graph automorphisms.
sigma = (0, 2, 1, 3)
iota = (1, 0, 3, 2)
identity = tuple(range(4))
generated = {identity}
queue = [identity]
while queue:
    p = queue.pop()
    for s in (sigma, iota):
        q = tuple(s[p[i]] for i in range(4))
        if q not in generated:
            generated.add(q)
            queue.append(q)
centralizer = [p for p in permutations(range(4))
               if all(p[s[i]] == s[p[i]] for s in (sigma, iota) for i in range(4))]
assert len(generated) == 8 and len(centralizer) == 2
assert set(centralizer) == {identity, (3, 2, 1, 0)}
assert {iota[i] for i in (1, 2)} == {0, 3}

record = {'status': 'PASS', 'groups': records,
          'total_triples': sum(r['triples'] for r in records),
          'nonidentity_squares_in_H': sum(r.get('nontrivial_reversal_square', 0) for r in records),
          'three_circle_reversal_centralizer': len(circle_centralizer),
          'path_monodromy': len(generated), 'path_centralizer': len(centralizer),
          'scope': 'Finite convention checks; the general all-group proofs are separately audited.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
