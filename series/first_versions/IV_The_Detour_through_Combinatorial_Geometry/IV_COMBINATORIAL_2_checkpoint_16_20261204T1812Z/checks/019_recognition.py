"""Finite certificates for unit 019; no implementation of sphere recognition.

Enumerates the 24 tetrahedral flags, all residual bijections, the actual
chamber faces, and exact integer simplicial boundary matrices.  Smith normal
forms verify the worked homology calculation rather than only its ranks.
"""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def orbits(points, generators):
    unseen = set(points)
    result = []
    while unseen:
        seed = min(unseen)
        done = {seed}
        todo = [seed]
        while todo:
            a = todo.pop()
            for g in generators:
                b = g(a)
                if b not in done:
                    done.add(b)
                    todo.append(b)
        unseen -= done
        result.append(frozenset(done))
    return result


def swap(a, k):
    a = list(a)
    a[k], a[k + 1] = a[k + 1], a[k]
    return tuple(a)


flags = list(permutations(range(4)))
changes = [lambda a, k=k: swap(a, k) for k in range(3)]
assert all(g(g(a)) == a and g(a) != a for a in flags for g in changes)
assert all(changes[0](changes[2](a)) == changes[2](changes[0](a))
           for a in flags)

F = [orbits(flags, changes[i + 1:]) for i in range(3)]
proj = [{a: min(o) for o in partition for a in o} for partition in F]
reps = [[min(o) for o in partition] for partition in F]
induced = [[lambda a, k=k, i=i: proj[i][changes[k](a)]
            for k in range(i)] for i in range(3)]
lower = [orbits(reps[i], induced[i]) for i in range(3)]
assert list(map(len, F)) == [4, 12, 24]
assert [[len(o) for o in lower[i]] for i in range(3)] == [
    [1] * 4, [2] * 6, [6] * 4]

residuals = []
for i in (1, 2):
    for O in lower[i]:
        for j in range(i):
            domain = orbits(O, induced[i][j + 1:])
            domain_projection = {a: min(u) for u in domain for a in u}
            domain_points = [min(u) for u in domain]
            gs = [lambda a, k=k: domain_projection[induced[i][k](a)]
                  for k in range(j)]
            for U in orbits(domain_points, gs):
                images = [proj[j][u] for u in U]
                target = next(o for o in lower[j] if images[0] in o)
                assert len(images) == len(set(images))
                assert set(images) == set(target)
                residuals.append({'i': i, 'j': j,
                                  'source_size': len(U),
                                  'target_size': len(target)})

# Actual faces of the chamber quotient, with colors retained in each label.
face_counts = []
actual_faces = {}
for size in (1, 2, 3):
    count = 0
    for colors in combinations(range(3), size):
        partition = orbits(flags, [changes[k] for k in range(3)
                                  if k not in colors])
        actual_faces[colors] = partition
        count += len(partition)
    face_counts.append(count)
assert face_counts == [14, 36, 24]

# Identify K_2(F) with the ordinary barycentric subdivision of the tetrahedron
# boundary. A vertex is a nonempty proper subset of {0,1,2,3}.
vertices = [tuple(s) for k in (1, 2, 3)
            for s in combinations(range(4), k)]
vertex_id = {s: i for i, s in enumerate(vertices)}
chambers = [tuple(vertex_id[tuple(sorted(a[:k]))] for k in (1, 2, 3))
            for a in flags]
simplices = [sorted(set(tuple(sorted(t))
                        for chamber in chambers
                        for t in combinations(chamber, k + 1)))
             for k in range(3)]
assert list(map(len, simplices)) == face_counts
assert len(set(chambers)) == 24


def boundary(k):
    rows = {s: i for i, s in enumerate(simplices[k - 1])}
    result = Matrix.zeros(len(rows), len(simplices[k]))
    for j, s in enumerate(simplices[k]):
        for q in range(k + 1):
            result[rows[s[:q] + s[q + 1:]], j] = (-1) ** q
    return result


d1, d2 = boundary(1), boundary(2)
assert d1 * d2 == Matrix.zeros(14, 24)


def smith_entries(matrix):
    s = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(s[i, i])) for i in range(min(s.shape)) if s[i, i]]


s1, s2 = smith_entries(d1), smith_entries(d2)
assert s1 == [1] * 13 and s2 == [1] * 23
links = []
for v in range(len(vertices)):
    edges = [tuple(x for x in t if x != v) for t in simplices[2] if v in t]
    degree = Counter(x for edge in edges for x in edge)
    assert set(degree.values()) == {2}
    adjacency = {x: set() for x in degree}
    for x, y in edges:
        adjacency[x].add(y)
        adjacency[y].add(x)
    done, todo = set(), [next(iter(degree))]
    while todo:
        x = todo.pop()
        if x not in done:
            done.add(x)
            todo.extend(adjacency[x] - done)
    assert done == set(degree)
    length = len(degree)
    assert length == (4 if len(vertices[v]) == 2 else 6)
    links.append({'subset': vertices[v], 'length': length})

# The barycentric subdivision of this already ordinary chamber triangulation
# uses chains of its actual faces and has this larger f-vector.
all_faces = [s for layer in simplices for s in layer]
additional_f = [len(all_faces)]
additional_f.append(sum(set(a) < set(b) for a in all_faces for b in all_faces))
additional_f.append(sum(set(a) < set(b) < set(c)
                        for a in simplices[0]
                        for b in simplices[1]
                        for c in simplices[2]))
assert additional_f == [74, 216, 144]

report = {
    'status': 'PASS',
    'scope': 'Exact finite example only; no mechanical proof of the deep sphere or manifold theorems.',
    'flags': len(flags),
    'cascade_sizes': list(map(len, F)),
    'lower_orbit_sizes': [[len(o) for o in layer] for layer in lower],
    'residual_orbit_checks': len(residuals),
    'residuals': residuals,
    'actual_chamber_f_vector': face_counts,
    'further_actual_face_subdivision_f_vector': additional_f,
    'boundary_shapes': [list(d1.shape), list(d2.shape)],
    'boundary_smith_nonzero_entries': [s1, s2],
    'integral_homology': {'H0': 'Z', 'H1': '0', 'H2': 'Z'},
    'vertex_links': links,
    'torsion_example': {'boundary_multipliers_d1_d2_d3': [0, 2, 0],
                        'H0': 'Z', 'H1': 'Z/2', 'H2': '0', 'H3': 'Z'},
}
Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k: v for k, v in report.items()
                  if k not in ('residuals', 'vertex_links')}, indent=2))
