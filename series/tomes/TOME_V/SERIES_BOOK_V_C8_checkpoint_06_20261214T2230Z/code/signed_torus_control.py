"""Order, incidence-sign and link checks for a torus with a formal top cell."""
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
import json


def parity(sequence):
    inversions = sum(sequence[i] > sequence[j]
                     for i in range(len(sequence)) for j in range(i+1, len(sequence)))
    return -1 if inversions % 2 else 1


def rank_f2(columns):
    basis = {}
    for column in columns:
        while column:
            pivot = column.bit_length()-1
            if pivot in basis:
                column ^= basis[pivot]
            else:
                basis[pivot] = column
                break
    return len(basis)


def connected(nodes, adjacent):
    nodes = set(nodes)
    if not nodes:
        return False
    seen = {next(iter(nodes))}
    todo = list(seen)
    while todo:
        x = todo.pop()
        new = {y for y in nodes-seen if adjacent(x, y)}
        seen.update(new)
        todo.extend(new)
    return seen == nodes


def inspect(triangle_orientations, name):
    triangles = sorted(triangle_orientations)
    assert all(len(t) == 3 and tuple(sorted(t)) == t for t in triangles)
    assert all(c in (-1, 1) for c in triangle_orientations.values())
    faces = sorted({face for t in triangles for k in (1, 2, 3)
                    for face in combinations(t, k)}, key=lambda f: (len(f), f))
    vertices = [f for f in faces if len(f) == 1]
    edges = [f for f in faces if len(f) == 2]
    top = ('TOP',)
    elements = faces+[top]
    dimension = {f: len(f)-1 for f in faces} | {top: 3}

    def le(a, b):
        return a == b or b == top or (a != top and set(a) <= set(b))

    def sign(a, b):
        assert le(a, b) and dimension[b] == dimension[a]+1
        if b == top:
            return triangle_orientations[a]
        omitted = next(i for i, v in enumerate(b) if v not in a)
        return (-1)**omitted

    edge_incidence = {}
    for e in edges:
        incident = [t for t in triangles if le(e, t)]
        assert len(incident) == 2
        assert sum(sign(e, t)*triangle_orientations[t] for t in incident) == 0
        assert sum(sign(v, e) for v in vertices if le(v, e)) == 0
        edge_incidence[str(e)] = incident
    diamonds = []
    for a in elements:
        for b in elements:
            if le(a, b) and dimension[b]-dimension[a] == 2:
                mids = [z for z in elements if z not in (a, b) and le(a, z) and le(z, b)]
                assert len(mids) == 2
                products = [sign(a, z)*sign(z, b) for z in mids]
                assert products[0] == -products[1]
                diamonds.append([str(a), str(b)])
    boundaries = {}
    for x in elements:
        lower = [y for y in elements if y != x and le(y, x)]
        if dimension[x] >= 2:
            boundaries[str(x)] = connected(lower, lambda a, b: le(a, b) or le(b, a))
            assert boundaries[str(x)]
    links = {}
    for x in elements:
        nodes = [y for y in elements if y != x and (le(y, x) or le(x, y))]
        links[str(x)] = connected(nodes, lambda a, b: le(a, b) or le(b, a))
        assert links[str(x)]

    v_index = {v[0]: i for i, v in enumerate(vertices)}
    e_index = {e: i for i, e in enumerate(edges)}
    d1 = [sum(1 << v_index[v] for v in e) for e in edges]
    d2 = [sum(1 << e_index[e] for e in combinations(t, 2)) for t in triangles]
    for column in d2:
        image = 0
        for j in range(len(edges)):
            if column >> j & 1:
                image ^= d1[j]
        assert image == 0
    r1, r2 = rank_f2(d1), rank_f2(d2)
    betti = [len(vertices)-r1, len(edges)-r1-r2, len(triangles)-r2]
    chain_counts = [len(faces),
                    sum(a != b and le(a, b) for a in faces for b in faces),
                    sum(len(a) == 1 and len(b) == 2 and le(a, b) and le(b, c)
                        for a in vertices for b in edges for c in triangles)]
    chi = len(vertices)-len(edges)+len(triangles)
    assert chain_counts[0]-chain_counts[1]+chain_counts[2] == chi
    assert betti[0]-betti[1]+betti[2] == chi
    return {'name': name, 'face_counts_by_dimension': [len(vertices), len(edges), len(triangles), 1],
            'total_nonempty_cells': len(elements), 'signed_diamonds_checked': len(diamonds),
            'positive_dimensional_boundaries_checked': len(boundaries),
            'connected_global_vertex_links': len(links), 'top_boundary_euler': chi,
            'top_boundary_betti_F2': betti, 'boundary_ranks_F2': [r1, r2],
            'top_boundary_order_complex_face_counts': chain_counts,
            'oriented_triangles': [[list(t), triangle_orientations[t]] for t in triangles],
            'every_edge_has_two_oppositely_incident_triangles': True,
            'every_signed_diamond_cancels': True,
            'all_stated_connectivity_tests_pass': True}


def main():
    started = datetime.now(timezone.utc).isoformat()
    vid = lambda i, j: 3*(i % 3)+(j % 3)
    torus = {}
    for i in range(3):
        for j in range(3):
            for oriented in [(vid(i, j), vid(i+1, j), vid(i+1, j+1)),
                             (vid(i, j), vid(i+1, j+1), vid(i, j+1))]:
                face = tuple(sorted(oriented))
                assert face not in torus
                torus[face] = parity(oriented)
    sphere = {tuple(v for v in range(4) if v != omitted): (-1)**omitted
              for omitted in range(4)}
    negative, positive = inspect(torus, 'torus_with_formal_top'), inspect(sphere, 'closed_tetrahedron')
    assert negative['face_counts_by_dimension'] == [9, 27, 18, 1]
    assert negative['top_boundary_betti_F2'] == [1, 2, 1]
    assert negative['top_boundary_euler'] != 2
    assert positive['top_boundary_betti_F2'] == [1, 0, 1]
    assert positive['top_boundary_euler'] == 2
    result = {'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6; /root',
              'started_utc': started, 'completed_utc': datetime.now(timezone.utc).isoformat(),
              'scope': 'Root construction from the literal C06 statement; no inherited target proof or other candidate read.',
              'negative_control': negative, 'positive_control': positive,
              'all_assertions_passed': True}
    Path(__file__).with_name('signed_torus_control_results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: {x: v for x, v in val.items() if x != 'oriented_triangles'}
                      for k, val in [('negative_control', negative), ('positive_control', positive)]}, indent=2))


if __name__ == '__main__':
    main()
