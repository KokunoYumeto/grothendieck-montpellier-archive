"""Exact finite certificates for unit017; no semantic reading records generated."""
from itertools import combinations, permutations
from collections import Counter
from pathlib import Path
import json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def orbit_partition(points, operations):
    remaining = set(points)
    result = []
    while remaining:
        seed = min(remaining)
        orbit, todo = {seed}, [seed]
        while todo:
            x = todo.pop()
            for op in operations:
                y = op[x]
                if y not in orbit:
                    orbit.add(y)
                    todo.append(y)
        assert orbit <= remaining
        remaining -= orbit
        result.append(frozenset(orbit))
    return result


def chamber_faces(operations):
    dimension = len(operations) - 1
    points = range(len(operations[0]))
    faces = []
    for size in range(1, dimension + 2):
        for colors in combinations(range(dimension + 1), size):
            omitted = [operations[k] for k in range(dimension + 1) if k not in colors]
            for orbit in orbit_partition(points, omitted):
                faces.append((frozenset(colors), orbit))
    return faces


def below(a, b):
    return a[0] < b[0] and b[1] <= a[1]


def cellular_boundaries(faces, dimension):
    by_dimension = [[f for f in faces if len(f[0]) == k + 1]
                    for k in range(dimension + 1)]
    matrices = {}
    for k in range(1, dimension + 1):
        low, high = by_dimension[k - 1], by_dimension[k]
        matrix = sp.zeros(len(low), len(high))
        for col, f in enumerate(high):
            for position, color in enumerate(sorted(f[0])):
                restricted = f[0] - {color}
                rows = [r for r, g in enumerate(low)
                        if g[0] == restricted and f[1] <= g[1]]
                assert len(rows) == 1
                matrix[rows[0], col] = (-1) ** position
        matrices[k] = matrix
    if dimension == 2:
        assert matrices[1] * matrices[2] == sp.zeros(len(by_dimension[0]), len(by_dimension[2]))
    return by_dimension, matrices


def integral_homology_connected(faces, dimension):
    layers, bd = cellular_boundaries(faces, dimension)
    v, e = len(layers[0]), len(layers[1])
    parent = list(range(v))
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    non_tree = []
    for col in range(e):
        ends = [r for r in range(v) if bd[1][r, col]]
        assert len(ends) == 2
        a, b = map(root, ends)
        if a == b:
            non_tree.append(col)
        else:
            parent[a] = b
    assert len({root(x) for x in range(v)}) == 1
    cycle_rank = e - v + 1
    assert len(non_tree) == cycle_rank
    if dimension == 1:
        return {"H0_rank": 1, "H1_rank": cycle_rank, "torsion_H1": []}
    # Projection to non-tree edges identifies the integral cycle lattice
    # with Z^(e-v+1), since tree-path completions have integral coefficients.
    cycle_coordinates = bd[2].extract(non_tree, range(bd[2].cols))
    diagonal = smith_normal_form(cycle_coordinates, domain=sp.ZZ)
    invariants = [abs(int(diagonal[k, k]))
                  for k in range(min(diagonal.shape)) if diagonal[k, k]]
    return {"H0_rank": 1, "H1_rank": cycle_rank - len(invariants),
            "H2_rank": len(layers[2]) - len(invariants),
            "torsion_H1": [x for x in invariants if x > 1],
            "boundary2_smith_nonzero": invariants}


def subdivision(faces):
    simplices = set()
    def extend(chain, last):
        simplices.add(frozenset(chain))
        for nxt, face in enumerate(faces):
            if below(faces[last], face):
                extend(chain + [nxt], nxt)
    for index in range(len(faces)):
        extend([index], index)
    return simplices


def verify_surface_links(simplices):
    counts = Counter(len(s) - 1 for s in simplices)
    cycle_lengths = []
    for vertex in sorted(next(iter(s)) for s in simplices if len(s) == 1):
        link = {s - {vertex} for s in simplices if vertex in s and len(s) > 1}
        vertices = set().union(*link)
        edges = [s for s in link if len(s) == 2]
        adjacency = {v: set() for v in vertices}
        for e in edges:
            a, b = tuple(e)
            adjacency[a].add(b)
            adjacency[b].add(a)
        assert all(len(x) == 2 for x in adjacency.values())
        reached, todo = set(), [next(iter(vertices))]
        while todo:
            v = todo.pop()
            if v not in reached:
                reached.add(v)
                todo.extend(adjacency[v] - reached)
        assert reached == vertices
        cycle_lengths.append(len(vertices))
    for edge in (s for s in simplices if len(s) == 2):
        assert sum(edge < triangle for triangle in simplices if len(triangle) == 3) == 2
    return {"simplex_counts": [counts[k] for k in range(3)],
            "vertex_link_cycle_histogram": dict(sorted(Counter(cycle_lengths).items())),
            "all_vertex_links_cycles": True, "every_edge_two_triangles": True}


def cascade_certificate(operations):
    n = len(operations) - 1
    points = range(len(operations[0]))
    levels = [orbit_partition(points, operations[i + 1:]) for i in range(n + 1)]
    lookups = [{f: index for index, block in enumerate(level) for f in block} for level in levels]
    induced = []
    for i in range(n + 1):
        maps = []
        for k in range(i):
            values = []
            for block in levels[i]:
                targets = {lookups[i][operations[k][f]] for f in block}
                assert len(targets) == 1
                values.append(targets.pop())
            maps.append(values)
        induced.append(maps)
    boundaries, residuals = [], []
    for i in range(1, n + 1):
        for orbit in orbit_partition(range(len(levels[i])), induced[i]):
            ordered = sorted(orbit)
            relabel = {x: a for a, x in enumerate(ordered)}
            local_ops = [[relabel[op[x]] for x in ordered] for op in induced[i]]
            boundary_faces = chamber_faces(local_ops)
            boundary = {"level": i, "flags": len(orbit),
                        "face_counts": [sum(len(f[0]) == k + 1 for f in boundary_faces)
                                        for k in range(i)]}
            if i == 1:
                boundary["sphere"] = len(orbit) == 2
            else:
                homology = integral_homology_connected(boundary_faces, 1)
                boundary["homology"] = homology
                boundary["sphere"] = homology["H1_rank"] == 1
            boundaries.append(boundary)
            for j in range(i):
                internal_blocks = orbit_partition(orbit, induced[i][j + 1:i])
                internal_lookup = {x: a for a, block in enumerate(internal_blocks) for x in block}
                lower_ops = [[internal_lookup[op[next(iter(block))]] for block in internal_blocks]
                             for op in induced[i][:j]]
                images = []
                for block in internal_blocks:
                    possible = {lookups[j][f] for x in block for f in levels[i][x]}
                    assert len(possible) == 1
                    images.append(possible.pop())
                for lower_orbit in orbit_partition(range(len(internal_blocks)), lower_ops):
                    image = {images[x] for x in lower_orbit}
                    target_orbits = orbit_partition(range(len(levels[j])), induced[j])
                    assert image in target_orbits
                    residuals.append({"i": i, "j": j, "source_size": len(lower_orbit),
                                      "target_size": len(image),
                                      "bijective": len(image) == len(lower_orbit)})
    return {"level_sizes": list(map(len, levels)), "boundaries": boundaries,
            "residual_restrictions": residuals,
            "R_passes": all(x["bijective"] for x in residuals),
            "S_passes": all(x["sphere"] for x in boundaries)}


def run():
    two_dart = [[1, 0]] * 3
    td_faces = chamber_faces(two_dart)
    td = {"faces": [sum(len(f[0]) == k + 1 for f in td_faces) for k in range(3)],
          "homology": integral_homology_connected(td_faces, 2),
          "subdivision": verify_surface_links(subdivision(td_faces)),
          "cascade": cascade_certificate(two_dart)}
    assert td["faces"] == [3, 3, 2]
    assert td["subdivision"]["simplex_counts"] == [8, 18, 12]
    assert td["subdivision"]["vertex_link_cycle_histogram"] == {4: 6, 6: 2}
    assert td["homology"]["H1_rank"] == 0 and td["homology"]["H2_rank"] == 1
    assert td["homology"]["torsion_H1"] == []
    assert not td["cascade"]["R_passes"] and not td["cascade"]["S_passes"]
    assert td["cascade"]["level_sizes"] == [1, 1, 2]
    circle = cascade_certificate([[1, 0], [1, 0]])
    assert circle["level_sizes"] == [1, 2] and circle["R_passes"] and circle["S_passes"]
    flags = list(permutations(range(4)))
    lookup = {f: k for k, f in enumerate(flags)}
    tetra_ops = []
    for position in range(3):
        op = []
        for f in flags:
            g = list(f)
            g[position], g[position + 1] = g[position + 1], g[position]
            op.append(lookup[tuple(g)])
        tetra_ops.append(op)
    tetra_faces = chamber_faces(tetra_ops)
    tetra = {"flags": len(flags),
             "faces": [sum(len(f[0]) == k + 1 for f in tetra_faces) for k in range(3)],
             "homology": integral_homology_connected(tetra_faces, 2),
             "cascade": cascade_certificate(tetra_ops)}
    # Here different actual faces have different vertex sets, so K itself
    # is an ordinary simplicial complex; certify that rather than assuming it.
    vertices = [f for f in tetra_faces if len(f[0]) == 1]
    actual_simplices = {frozenset(k for k, vertex in enumerate(vertices)
                                  if vertex == face or below(vertex, face))
                       for face in tetra_faces}
    assert len(actual_simplices) == len(tetra_faces)
    tetra["links"] = verify_surface_links(actual_simplices)
    assert tetra["faces"] == [14, 36, 24]
    assert tetra["links"]["vertex_link_cycle_histogram"] == {4: 6, 6: 8}
    assert tetra["cascade"]["level_sizes"] == [4, 12, 24]
    assert tetra["cascade"]["S_passes"] and tetra["cascade"]["R_passes"]
    assert len(tetra["cascade"]["residual_restrictions"]) == 36
    assert tetra["homology"]["H1_rank"] == 0 and tetra["homology"]["H2_rank"] == 1
    assert tetra["homology"]["torsion_H1"] == []
    triangle_boundary = [frozenset(x) for r in [1, 2] for x in combinations(range(3), r)]
    vertex = frozenset({0})
    upper = [x for x in triangle_boundary if vertex < x]
    assert len(upper) == 2 and all(len(x) == 2 for x in upper)
    result = {"status": "PASS", "two_dart_sphere": td, "one_edge_circle": circle,
              "tetrahedron": tetra,
              "triangle_upper_interval": {"ambient_dimension": 1, "cell_rank": 0,
                                           "upper_points": 2, "sphere_dimension": 0},
              "scope": "Exact finite examples and integral homology only; no computer claim for the topological recognition proof."}
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({"status": "PASS", "output": str(output),
                      "two_dart": td["faces"], "subdivision": td["subdivision"]["simplex_counts"],
                      "tetrahedron": tetra["faces"], "residual_checks": 36}))


if __name__ == '__main__':
    run()
