#!/usr/bin/env python3
"""Explicit finite simplicial model for reverse-excision counterexample.

Output is a finite combinatorial certificate plus exact integral homology
checks. Contractibility of the suspension uses the mathematical proof in
INDEPENDENT_REVERSE_EXCISION.md, not a homology-only inference.
"""
from __future__ import annotations

from collections import Counter
import hashlib
from itertools import combinations
import json
from pathlib import Path
import sys

import sympy as sp


def all_faces(facets):
    result = set()
    for facet in facets:
        facet = tuple(sorted(facet))
        for size in range(1, len(facet) + 1):
            result.update(combinations(facet, size))
    return result


def compose(p, q):
    return tuple(p[q[i] - 1] for i in range(len(p)))


def power(p, exponent):
    result = tuple(range(1, len(p) + 1))
    for _ in range(exponent):
        result = compose(result, p)
    return result


def inverse(p):
    result = [0] * len(p)
    for index, value in enumerate(p, 1):
        result[value - 1] = index
    return tuple(result)


def flat_connection(faces, relators, s, t):
    """An A5 edge cocycle on the actual K, controlling its nontrivial pi1."""
    identity = (1, 2, 3, 4, 5)
    labels = {}

    def assign(a, b, value):
        edge = tuple(sorted((a, b)))
        oriented_value = value if a < b else inverse(value)
        if edge in labels and labels[edge] != oriented_value:
            raise ValueError(f'Inconsistent label at edge {edge}')
        labels[edge] = oriented_value

    def value(a, b):
        edge = tuple(sorted((a, b)))
        return labels[edge] if a < b else inverse(labels[edge])

    for a, b, permutation in [(0, 1, identity), (1, 2, identity), (2, 0, s),
                               (0, 3, identity), (3, 4, identity), (4, 0, t)]:
        assign(a, b, permutation)
    for relator in relators:
        upper = relator['upper_vertices']
        bottom = relator['graph_path']
        apex = relator['disk_apex']
        prefix = identity
        for index in range(len(upper)):
            following = (index + 1) % len(upper)
            h = value(bottom[index], bottom[following])
            assign(upper[index], bottom[index], identity)
            assign(upper[index], upper[following], h)
            assign(upper[index], bottom[following], h)
            assign(apex, upper[index], prefix)
            prefix = compose(prefix, h)
        if prefix != identity:
            raise ValueError('Relator has nontrivial holonomy')
    edges = {face for face in faces if len(face) == 2}
    if set(labels) != edges:
        raise ValueError('Edge labels do not cover the complete actual complex')
    triangles = sorted(face for face in faces if len(face) == 3)
    for a, b, c in triangles:
        if compose(compose(value(a, b), value(b, c)), value(c, a)) != identity:
            raise ValueError(f'Non-flat triangle {(a, b, c)}')
    s_holonomy = compose(compose(value(0, 1), value(1, 2)), value(2, 0))
    t_holonomy = compose(compose(value(0, 3), value(3, 4)), value(4, 0))
    return {
        'edge_labels': [{'edge': edge, 'permutation': permutation}
                        for edge, permutation in sorted(labels.items())],
        'edge_orientation': 'smaller vertex to larger vertex; reverse has inverse label',
        'all_triangles_flat': True,
        'triangles_checked': len(triangles),
        's_loop_holonomy': s_holonomy,
        't_loop_holonomy': t_holonomy,
        'nontrivial_loop': t_holonomy != identity,
        'meaning': 'Nontrivial homomorphism pi1 of the actual generated K to A5; independent of the mapping-cylinder identification.',
    }


def build():
    # Graph G: the two three-edge loops 0-1-2-0 and 0-3-4-0.
    labels = {0: 'o', 1: 's1', 2: 's2', 3: 't1', 4: 't2'}
    graph_edges = [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)]
    facets = [tuple(sorted(edge)) for edge in graph_edges]
    letter_paths = {
        's': [0, 1, 2, 0], 'S': [0, 2, 1, 0],
        't': [0, 3, 4, 0], 'T': [0, 4, 3, 0],
    }
    relators = ['sssTSTS', 'tttttTSTS']
    relator_records = []
    next_vertex = 5
    for relator_index, word in enumerate(relators, 1):
        bottom_path = [0]
        for letter in word:
            bottom_path.extend(letter_paths[letter][1:])
        if bottom_path[-1] != bottom_path[0]:
            raise ValueError('Relator is not a closed graph path')
        bottom_path.pop()
        length = len(bottom_path)
        upper = list(range(next_vertex, next_vertex + length))
        next_vertex += length
        apex = next_vertex
        next_vertex += 1
        labels[apex] = f'd{relator_index}'
        for index, vertex in enumerate(upper):
            labels[vertex] = f'q{relator_index}_{index}'
        for index in range(length):
            following = (index + 1) % length
            a, b = upper[index], upper[following]
            f_a, f_b = bottom_path[index], bottom_path[following]
            if f_a == f_b:
                raise ValueError('Collapsed graph edge')
            # Triangulated mapping-cylinder strip and a disk over its top.
            facets.extend([
                tuple(sorted((a, b, f_b))),
                tuple(sorted((a, f_a, f_b))),
                tuple(sorted((apex, a, b))),
            ])
        relator_records.append({
            'word': word, 'graph_path': bottom_path,
            'upper_vertices': upper, 'disk_apex': apex,
        })
    faces = all_faces(facets)
    maximal_faces = sorted(face for face in faces
                           if not any(set(face) < set(other) for other in faces))
    return labels, faces, maximal_faces, relator_records, next_vertex


def integral_homology_certificate(faces):
    vertices = sorted(face[0] for face in faces if len(face) == 1)
    edges = sorted(face for face in faces if len(face) == 2)
    triangles = sorted(face for face in faces if len(face) == 3)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    d1 = sp.zeros(len(vertices), len(edges))
    d2 = sp.zeros(len(edges), len(triangles))
    for index, (a, b) in enumerate(edges):
        d1[vertex_index[a], index] = -1
        d1[vertex_index[b], index] = 1
    for index, (a, b, c) in enumerate(triangles):
        d2[edge_index[(b, c)], index] = 1
        d2[edge_index[(a, c)], index] = -1
        d2[edge_index[(a, b)], index] = 1
    if d1 * d2 != sp.zeros(len(vertices), len(triangles)):
        raise ValueError('Boundary does not square to zero')
    parent = {vertex: vertex for vertex in vertices}

    def representative(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    tree = []
    non_tree = []
    for edge_index_value, (a, b) in enumerate(edges):
        ra, rb = representative(a), representative(b)
        if ra == rb:
            non_tree.append(edge_index_value)
        else:
            parent[ra] = rb
            tree.append(edge_index_value)
    components = len({representative(vertex) for vertex in vertices})
    # Fundamental graph cycles have their non-tree coordinate equal to one.
    # Thus restrictions of boundaries to non-tree edges are their integral
    # coordinates in a Z-basis of ker(d1).
    cycle_boundary = d2.extract(non_tree, list(range(len(triangles))))
    if cycle_boundary.rows != cycle_boundary.cols:
        raise ValueError('Expected square cycle boundary matrix')
    determinant = int(cycle_boundary.det(method='domain-ge'))
    return {
        'f_vector': [len(vertices), len(edges), len(triangles)],
        'connected_components': components,
        'boundary_squared_zero': True,
        'spanning_tree_edge_count': len(tree),
        'cycle_lattice_rank': len(non_tree),
        'cycle_boundary_matrix_shape': list(cycle_boundary.shape),
        'cycle_boundary_determinant': determinant,
        'integral_reduced_homology_zero': components == 1 and abs(determinant) == 1,
        'interpretation': 'Unimodularity proves H1=H2=0 integrally; no torsion is missed.',
    }


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
    out.mkdir(parents=True, exist_ok=True)
    labels, faces, facets, relators, new_vertex = build()
    homology = integral_homology_certificate(faces)
    north, south = new_vertex, new_vertex + 1
    u = faces | {(north,)} | {tuple(sorted(face + (north,))) for face in faces}
    v = faces | {(south,)} | {tuple(sorted(face + (south,))) for face in faces}
    x = u | v
    lower_u = all(all(tuple(small) in u for n in range(1, len(face) + 1)
                      for small in combinations(face, n)) for face in u)
    lower_v = all(all(tuple(small) in v for n in range(1, len(face) + 1)
                      for small in combinations(face, n)) for face in v)
    s = (5, 2, 1, 4, 3)  # (1 5 3)
    t = (2, 3, 4, 5, 1)  # (1 2 3 4 5)
    connection = flat_connection(faces, relators, s, t)
    (out / 'reverse_excision_flat_connection.json').write_text(
        json.dumps(connection, indent=2) + '\n')
    identity = (1, 2, 3, 4, 5)
    st = compose(s, t)
    group = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in (s, t):
            candidate = compose(current, generator)
            if candidate not in group:
                group.add(candidate)
                frontier.append(candidate)
    data = {
        'description': 'Finite simplicial presentation complex K; suspension face-poset counterexample.',
        'vertex_labels': labels, 'relators': relators, 'K_facets': facets,
        'K_faces': sorted(faces), 'north_vertex': north, 'south_vertex': south,
        'U_faces': sorted(u), 'V_faces': sorted(v), 'X_faces': sorted(x),
        'poset_order': 'face inclusion',
    }
    content = json.dumps(data, sort_keys=True, separators=(',', ':')) + '\n'
    (out / 'reverse_excision_complex.json').write_text(content)
    summary = {
        'K_homology': homology,
        'presentation_boundary_matrix': [[1, -2], [-2, 3]],
        'presentation_boundary_determinant': -1,
        'permutation_control': {
            's': s, 't': t, 's_after_t': st,
            's_cubed': power(s, 3), 't_to_fifth': power(t, 5),
            'st_squared': power(st, 2),
            'relations_hold': power(s, 3) == power(t, 5) == power(st, 2) == identity,
            't_is_nonidentity': t != identity,
            'generated_group_order': len(group),
        },
        'actual_K_fundamental_group_control': {
            key: value for key, value in connection.items() if key != 'edge_labels'
        },
        'poset_sizes': {'intersection': len(faces), 'U': len(u), 'V': len(v), 'X': len(x)},
        'suspension_f_vector': dict(sorted(Counter(len(face) - 1 for face in x).items())),
        'U_lower_ideal': lower_u,
        'V_lower_ideal': lower_v,
        'intersection_exactly_K_faces': u & v == faces,
        'union_exactly_X': u | v == x,
        'certificate_sha256': hashlib.sha256(content.encode()).hexdigest(),
        'limitation': 'This certificate proves finite combinatorics and homology. Contractibility of the suspension additionally uses van Kampen and Hurewicz/Whitehead in the written proof.',
    }
    (out / 'reverse_excision_check.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
