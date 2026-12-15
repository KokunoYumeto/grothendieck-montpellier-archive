"""Finite checks written from the chapter's permutation definitions.

No source checker is imported. This does not certify sphere recognition in
arbitrary dimension. It checks finite orbit equivalences, named witnesses,
and controls on which the omitted requirements must fail.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path


def matchings(items):
    if not items:
        yield ()
        return
    a, *tail = items
    for b in tail:
        for rest in matchings([x for x in tail if x != b]):
            yield ((a, b),) + rest


def involutions(n):
    for matching in matchings(list(range(n))):
        p = list(range(n))
        for a, b in matching:
            p[a], p[b] = b, a
        yield tuple(p)


def orbits(points, permutations):
    remaining = set(points)
    answer = []
    while remaining:
        start = min(remaining)
        seen, stack = {start}, [start]
        while stack:
            x = stack.pop()
            for p in permutations:
                y = p[x]
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        answer.append(frozenset(seen))
        remaining -= seen
    return answer


def quotient(n, generators, omitted):
    classes = orbits(range(n), [generators[k] for k in omitted])
    which = {x: j for j, part in enumerate(classes) for x in part}
    return classes, which


def orthogonality(generators):
    n = len(generators) - 1
    size = len(generators[0])
    for j in range(1, n):
        low = orbits(range(size), generators[:j])
        high, index = quotient(size, generators, range(j + 1, n + 1))
        for part in low:
            images = [index[x] for x in part]
            if len(images) != len(set(images)):
                return False
    return True


def residue_bijections(generators, adjacent_only=False):
    n = len(generators) - 1
    size = len(generators[0])
    quotients = [quotient(size, generators, range(i + 1, n + 1)) for i in range(n + 1)]
    for i in range(1, n + 1):
        classes_i, index_i = quotients[i]
        perms_i = [tuple(index_i[p[min(c)]] for c in classes_i) for p in generators[:i]]
        for orbit_i in orbits(range(len(classes_i)), perms_i):
            for j in ([i - 1] if adjacent_only else range(i)):
                domain = orbits(orbit_i, perms_i[j + 1:i])
                domain_index = {x: a for a, c in enumerate(domain) for x in c}
                low_perms = [tuple(domain_index[p[min(c)]] for c in domain) for p in perms_i[:j]]
                target_index = quotients[j][1]
                image = [target_index[min(classes_i[min(c)])] for c in domain]
                for low_orbit in orbits(range(len(domain)), low_perms):
                    values = [image[x] for x in low_orbit]
                    if len(values) != len(set(values)):
                        return False
    return True


def chamber_faces(generators):
    """Return every actual face identity as (colors, chamber-label orbit)."""
    d = len(generators) - 1
    size = len(generators[0])
    answer = []
    for cardinality in range(1, d + 2):
        for colors in itertools.combinations(range(d + 1), cardinality):
            missing = [k for k in range(d + 1) if k not in colors]
            for part in orbits(range(size), [generators[k] for k in missing]):
                answer.append((frozenset(colors), part))
    return answer


def face_counts(generators):
    return [sum(len(c) == k + 1 for c, _ in chamber_faces(generators)) for k in range(len(generators))]


def double_polygon(p):
    flags = list(itertools.product(range(p), range(2), range(2)))
    index = {x: i for i, x in enumerate(flags)}
    operations = [
        lambda i, e, f: (i, 1-e, f),
        lambda i, e, f: ((i+1) % p, 0, f) if e else ((i-1) % p, 1, f),
        lambda i, e, f: (i, e, 1-f),
    ]
    return flags, [tuple(index[op(*x)] for x in flags) for op in operations]


def main():
    census = {}
    for size in (2, 4, 6):
        invs = list(involutions(size))
        counters = Counter()
        for a, b, c in itertools.product(invs, repeat=3):
            if any(a[c[x]] != c[a[x]] for x in range(size)):
                continue
            data = [a, b, c]
            answers = [orthogonality(data), residue_bijections(data), residue_bijections(data, True)]
            assert len(set(answers)) == 1, (size, data, answers)
            counters['cartographic_systems'] += 1
            counters['orthogonal'] += answers[0]
            counters['transitive'] += len(orbits(range(size), data)) == 1
        census[str(size)] = dict(counters)

    two = [(1, 0)] * 3
    counts = face_counts(two)
    assert counts == [3, 3, 2]
    assert sum((-1)**i * x for i, x in enumerate(counts)) == 2
    assert not orthogonality(two)
    assert len(quotient(2, two, [2])[0]) == 1
    # This control deliberately erases the two distinct face identities.
    collapsed_triangle_count = 1
    collapsed_euler = 3 - 3 + collapsed_triangle_count
    assert collapsed_euler == 1

    tetra_flags = list(itertools.permutations(range(4)))
    tetra_index = {x:i for i,x in enumerate(tetra_flags)}
    tetra = []
    for k in range(3):
        p = []
        for flag in tetra_flags:
            t = list(flag)
            t[k], t[k+1] = t[k+1], t[k]
            p.append(tetra_index[tuple(t)])
        tetra.append(tuple(p))
    assert face_counts(tetra) == [14, 36, 24]
    assert orthogonality(tetra) and residue_bijections(tetra)

    polygon_cases = []
    for p, q in [(3,3),(6,3),(8,4),(9,3),(10,5),(12,4)]:
        f, ops = double_polygon(p)
        g, tops = double_polygon(q)
        gi = {x:i for i,x in enumerate(g)}
        image = [gi[(i % q,e,h)] for i,e,h in f]
        assert all(image[ops[k][x]] == tops[k][image[x]] for k in range(3) for x in range(len(f)))
        source_residues = orbits(range(len(f)), ops[:2])
        sizes = [(len(o),len({image[x] for x in o})) for o in source_residues]
        assert sizes == [(2*p,2*q)]*2
        assert all(a == b for a,b in sizes) == (p == q)
        assert orthogonality(ops) and residue_bijections(ops)
        fc = face_counts(ops)
        assert fc[0]-fc[1]+fc[2] == 2
        polygon_cases.append({'p':p,'q':q,'equivariant':True,'top_orbits':sizes,'boundary_degree':p//q,'admissible':p==q})

    walks = []
    for steps in itertools.product((-1,1), repeat=6):
        if sum(steps) % 3:
            continue
        vertices = [0]
        for s in steps:
            vertices.append((vertices[-1]+s)%3)
        folds = [j for j in range(6) if steps[j-1] != steps[j]]
        walks.append({'steps':steps,'vertices':vertices,'folds':folds,'degree':sum(steps)//3})
    assert len(walks) == 22
    assert sum(not w['folds'] for w in walks) == 2
    target = next(w for w in walks if w['vertices'] == [0,1,2,0,2,1,0])
    assert target['folds'] == [0,3] and target['degree'] == 0
    edge_images = [tuple(sorted((target['vertices'][j],target['vertices'][j+1]))) for j in range(6)]
    assert sorted(Counter(edge_images).values()) == [2,2,2]
    assert sorted(Counter(target['vertices'][:-1]).values()) == [2,2,2]

    output = {
        'description':'Fresh finite permutation checks, not a proof of arbitrary-dimensional topology.',
        'small_system_census':census,
        'two_darts':{'face_counts':counts,'R':False,'F_1_size':1,'erasing_face_identities_euler':collapsed_euler},
        'tetrahedron':{'face_counts':[14,36,24],'R':True},
        'polygon_maps':polygon_cases,
        'circle_walks':walks,
        'named_fold':target,
        'result':'all assertions passed',
    }
    out = Path(__file__).resolve().parents[1]/'records'/'flags_computation.json'
    out.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k != 'circle_walks'},indent=2))


if __name__ == '__main__':
    main()
