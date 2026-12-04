"""Exact finite certificates for the two permutation obstructions in unit 018.

This verifies the worked finite cases, not the general topological proofs.
Only Python's standard library is needed; no source files are modified.
"""
from collections import Counter
from pathlib import Path
import json


def components(points, generators):
    unseen = set(points)
    answer = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        todo = [seed]
        while todo:
            a = todo.pop()
            for g in generators:
                b = g(a)
                if b not in orbit:
                    orbit.add(b)
                    todo.append(b)
        unseen -= orbit
        answer.append(orbit)
    return answer


def circle_changes(p):
    return (
        lambda a: (a[0], 1 - a[1]),
        lambda a: ((a[0] + (1 if a[1] else -1)) % p, 1 - a[1]),
    )


walk = [0, 1, 2, 0, 2, 1]
source = [(i, e) for i in range(6) for e in range(2)]
target = [(i, e) for i in range(3) for e in range(2)]
source_changes = circle_changes(6)
target_changes = circle_changes(3)


def folded_flag(a):
    i, e = a
    u, v = walk[i], walk[(i + 1) % 6]
    if (v - u) % 3 == 1:
        return (u, e)
    assert (u - v) % 3 == 1
    return (v, 1 - e)


fold_defects = {}
for j in range(2):
    fold_defects[j] = [
        a for a in source
        if folded_flag(source_changes[j](a))
        != target_changes[j](folded_flag(a))
    ]
assert fold_defects[0] == []
assert fold_defects[1] == [(0, 0), (2, 1), (3, 0), (5, 1)]
assert Counter(walk) == Counter({0: 2, 1: 2, 2: 2})
edge_targets = [folded_flag((i, 0))[0] for i in range(6)]
assert Counter(edge_targets) == Counter({0: 2, 1: 2, 2: 2})
signs = [1 if (walk[(i + 1) % 6] - walk[i]) % 3 == 1 else -1
         for i in range(6)]
assert signs == [1, 1, 1, -1, -1, -1]
assert sum(signs) == 0


def doubled_changes(p):
    return (
        lambda a: (a[0], 1 - a[1], a[2]),
        lambda a: ((a[0] + (1 if a[1] else -1)) % p,
                   1 - a[1], a[2]),
        lambda a: (a[0], a[1], 1 - a[2]),
    )


polygon = {}
for p in (6, 3):
    points = [(i, e, s) for i in range(p) for e in range(2) for s in range(2)]
    gs = doubled_changes(p)
    assert all(g(g(a)) == a and g(a) != a for g in gs for a in points)
    assert all(gs[0](gs[2](a)) == gs[2](gs[0](a)) for a in points)
    orbits = components(points, gs[:2])
    assert len(orbits) == 2 and sorted(map(len, orbits)) == [2 * p, 2 * p]
    assert len(components(points, gs)) == 1
    polygon[p] = {'points': points, 'changes': gs, 'orbits': orbits}

reduce_flag = lambda a: (a[0] % 3, a[1], a[2])
assert all(reduce_flag(polygon[6]['changes'][j](a))
           == polygon[3]['changes'][j](reduce_flag(a))
           for a in polygon[6]['points'] for j in range(3))
face_certificates = []
for orbit in polygon[6]['orbits']:
    fibre_sizes = Counter(reduce_flag(a) for a in orbit)
    assert len(fibre_sizes) == 6 and set(fibre_sizes.values()) == {2}
    face_certificates.append({'source_size': len(orbit),
                              'target_size': len(fibre_sizes),
                              'all_fibre_sizes': sorted(fibre_sizes.values())})

report = {
    'status': 'PASS',
    'scope': 'Exact 12-to-6 circle incidence calculation and 24-to-12 doubled-polygon flag calculation; no claim to mechanically prove the topology.',
    'folded_circle': {
        'vertex_fibres': dict(Counter(walk)),
        'edge_fibres': dict(Counter(edge_targets)),
        'oriented_signs': signs,
        'degree': sum(signs) // 3,
        'sigma0_defects': fold_defects[0],
        'sigma1_defects': fold_defects[1],
    },
    'doubled_six_gon_to_triangle': {
        'all_three_changes_equivariant': True,
        'face_orbits': face_certificates,
        'boundary_edge_word': [i % 3 for i in range(6)],
        'boundary_degree': 2,
    },
}
path = Path(__file__).with_suffix('.json')
path.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report))

