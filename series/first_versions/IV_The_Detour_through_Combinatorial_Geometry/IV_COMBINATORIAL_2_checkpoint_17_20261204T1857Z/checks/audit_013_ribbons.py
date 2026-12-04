"""Independent exact convention checks for unit 013; not the topology proof."""
from collections import Counter
from itertools import permutations, product, combinations
from pathlib import Path
import json


def cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        x = min(unseen)
        orbit = []
        y = x
        while y in unseen:
            unseen.remove(y)
            orbit.append(y)
            y = p[y]
        assert y == x
        result.append(orbit)
    return result


def orbit_partition(sigma, tau):
    unseen = set(range(len(sigma)))
    result = []
    while unseen:
        component = {min(unseen)}
        frontier = list(component)
        while frontier:
            x = frontier.pop()
            for y in (sigma[x], tau[x]):
                if y not in component:
                    component.add(y)
                    frontier.append(y)
        unseen -= component
        result.append(component)
    return result


def invariants(sigma, tau):
    vertices = cycles(sigma)
    edges = cycles(tau)
    boundary = cycles(tuple(sigma[tau[x]] for x in range(len(tau))))
    assert all(len(e) == 2 for e in edges)
    components = orbit_partition(sigma, tau)
    component_data = []
    for C in components:
        v = sum(set(x) <= C for x in vertices)
        e = sum(set(x) <= C for x in edges)
        b = sum(set(x) <= C for x in boundary)
        two_g = 2 - b - v + e
        assert two_g >= 0 and two_g % 2 == 0 and b >= 1
        component_data.append((v, e, b, two_g // 2))
    return boundary, component_data


tau = (1, 0, 3, 2, 5, 4)
profiles = Counter()
subdivisions = 0
for sigma in permutations(range(6)):
    boundary, data = invariants(sigma, tau)
    V, E, B, G = (sum(r[j] for r in data) for j in range(4))
    C = len(data)
    assert B == C + (E - V + C) - 2 * G
    # Isolated vertices add a disk, one boundary and one component each.
    for z in range(3):
        assert B + z == (C + z) + (E - (V + z) + (C + z)) - 2 * G
    weights = (3, 3, 5, 5, 7, 7)
    assert sum(sum(weights[x] for x in b) for b in boundary) == 30
    profiles[(C, G, B)] += 1
    # Subdivide each edge by a fresh bivalent vertex. Its two new darts
    # are a rotation cycle, while the two old darts now pair with them.
    for a in (0, 2, 4):
        b = tau[a]
        new_sigma = sigma + (7, 6)
        new_tau = list(tau) + [a, b]
        new_tau[a], new_tau[b] = 6, 7
        new_boundary, new_data = invariants(new_sigma, tuple(new_tau))
        assert len(new_boundary) == B
        assert len(new_data) == C
        assert sum(r[3] for r in new_data) == G
        assert sum(r[0] for r in new_data) == V + 1
        assert sum(r[1] for r in new_data) == E + 1
        subdivisions += 1

# Independent seam construction: joining different connected pieces adds
# genera, while a second seam within one assembled component adds a handle.
gluing_cases = 0
for entries in product(range(3), repeat=4):
    edges = [(i, j + 2) for i in range(2) for j in range(2)
             for _ in range(entries[2 * i + j])]
    degree = [sum(v in e for e in edges) for v in range(4)]
    if 0 in degree:
        continue
    for genus in product(range(2), repeat=4):
        parent = list(range(4))
        assembled_genus = list(genus)

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        for u, v in edges:
            a, b = find(u), find(v)
            if a == b:
                assembled_genus[a] += 1
            else:
                parent[b] = a
                assembled_genus[a] += assembled_genus[b]
        roots = {find(x) for x in range(4)}
        G = sum(assembled_genus[x] for x in roots)
        assert G == sum(genus) + len(edges) - 4 + len(roots)
        for punctures in product(range(2), repeat=2):
            P = sum(punctures)
            chi_pieces = sum(2 - 2 * genus[x] - degree[x] for x in range(4)) - P
            assert chi_pieces == 2 * len(roots) - 2 * G - P
            gluing_cases += 1

# All covers of every open in the interval cell poset, with the exact
# restriction data given in the chapter. Sections are compatible stalk tuples.
opens = [frozenset(), frozenset({0}), frozenset({1}),
         frozenset({0, 1}), frozenset({0, 1, 2})]
values = {0: ("*",), 1: ("a", "b"), 2: (0, 1)}


def sections(U):
    result = []
    labels = sorted(U)
    for value in product(*(values[x] for x in labels)):
        s = dict(zip(labels, value))
        if 2 in U:
            if s[0] != "*" or s[1] != ("a", "b")[s[2]]:
                continue
        result.append(s)
    return result


cover_count = matching_families = 0
for U in opens:
    choices = [V for V in opens if V <= U]
    for n in range(len(choices) + 1):
        for cover in combinations(choices, n):
            union = frozenset().union(*cover)
            if union != U:
                continue
            cover_count += 1
            for local in product(*(sections(V) for V in cover)):
                compatible = all(all(local[i][x] == local[j][x] for x in cover[i] & cover[j])
                                 for i in range(len(cover)) for j in range(i))
                if not compatible:
                    continue
                extensions = [s for s in sections(U)
                              if all(all(s[x] == t[x] for x in V)
                                     for V, t in zip(cover, local))]
                assert len(extensions) == 1
                matching_families += 1

record = {
    "status": "PASS",
    "three_edge_rotation_systems": sum(profiles.values()),
    "component_genus_boundary_profiles": [
        {"components": c, "genus": g, "boundary": b, "count": n}
        for (c, g, b), n in sorted(profiles.items())],
    "edge_subdivision_checks": subdivisions,
    "bipartite_gluing_cases_with_punctures": gluing_cases,
    "interval_sheaf_covers": cover_count,
    "interval_sheaf_matching_families": matching_families,
    "scope": "Exact finite convention checks; graph extension and surface classification audited from proofs separately."
}
Path(__file__).with_suffix('.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
