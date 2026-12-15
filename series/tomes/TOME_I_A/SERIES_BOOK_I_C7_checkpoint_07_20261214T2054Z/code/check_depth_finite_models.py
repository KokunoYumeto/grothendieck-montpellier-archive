#!/usr/bin/env python3
"""Finite controls for the depth review; not a proof for all N or all pairs."""
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

BASE = Path('SERIES_BOOK_I/TOME_I_A')
FACETS = [tuple(map(int, s)) for s in
          ['123', '124', '135', '146', '156', '236', '245', '256', '345', '346']]


def faces(facets):
    return {tuple(c) for f in facets for n in range(1, len(f) + 1)
            for c in itertools.combinations(sorted(f), n)}


def f_vector(facets):
    all_faces = faces(facets)
    return [sum(len(s) == n for s in all_faces)
            for n in range(1, max(map(len, all_faces)) + 1)]


def boundary_presentation(triangles, tree):
    # For a connected graph, projection of its integral cycle lattice to
    # non-tree edge coordinates is an isomorphism. Thus these columns present H1.
    edges = sorted({e for t in triangles for e in itertools.combinations(t, 2)})
    non_tree = [e for e in edges if e not in tree]
    matrix = sp.zeros(len(non_tree), len(triangles))
    for j, triangle in enumerate(triangles):
        for i in range(3):
            edge = triangle[:i] + triangle[i + 1:]
            if edge in non_tree:
                matrix[non_tree.index(edge), j] += (-1) ** i
    diagonal = smith_normal_form(matrix, domain=sp.ZZ)
    invariant_factors = [abs(int(diagonal[i, i]))
                         for i in range(min(diagonal.shape)) if diagonal[i, i]]
    return {
        'non_tree_edges': non_tree,
        'matrix': [[int(value) for value in row] for row in matrix.tolist()],
        'rank': matrix.rank(),
        'invariant_factors': invariant_factors,
        'H1_free_rank': len(non_tree) - matrix.rank(),
        'H1_torsion_factors': [d for d in invariant_factors if d > 1],
        'H2_free_rank': len(triangles) - matrix.rank(),
    }


edges = sorted({e for t in FACETS for e in itertools.combinations(t, 2)})
incidences = {''.join(map(str, e)): sum(set(e) <= set(t) for t in FACETS)
              for e in edges}
assert len(edges) == 15 and set(incidences.values()) == {2}
vertex_links = {}
for vertex in range(1, 7):
    link_edges = [tuple(x for x in t if x != vertex) for t in FACETS if vertex in t]
    link_vertices = {x for e in link_edges for x in e}
    adjacency = {x: {y for e in link_edges if x in e for y in e if y != x}
                 for x in link_vertices}
    seen, pending = set(), [next(iter(link_vertices))]
    while pending:
        x = pending.pop()
        if x not in seen:
            seen.add(x)
            pending.extend(adjacency[x] - seen)
    assert all(len(v) == 2 for v in adjacency.values()) and seen == link_vertices
    vertex_links[str(vertex)] = {'edges': link_edges, 'connected_cycle': True}
rp2 = boundary_presentation(FACETS, {(1, v) for v in range(2, 7)})
assert rp2['invariant_factors'] == [1] * 9 + [2]
assert rp2['H1_free_rank'] == 0 and rp2['H2_free_rank'] == 0
suspension = [tuple(sorted(t + (a,))) for t in FACETS for a in [7, 8]]
cone = [t + (9,) for t in suspension]
assert f_vector(cone)[0] == 9 and len(f_vector(cone)) == 5
disk = boundary_presentation([(1, 2, 3)], {(1, 2), (1, 3)})
assert disk['H1_torsion_factors'] == [] and disk['H1_free_rank'] == 0
assert disk['H2_free_rank'] == 0

# In the consecutive-difference basis of the reduced homology of three points,
# cyclic permutation has this integral matrix.
T = sp.Matrix([[0, -1], [1, -1]])
assert T ** 3 == sp.eye(2)
monodromy = []
for m in [3, 4, 5]:
    tensor = T
    for _ in range(m - 1):
        tensor = sp.kronecker_product(tensor, T)
    h = -tensor
    identity = sp.eye(2 ** m)
    assert h ** 3 == -identity
    assert (identity - h) * (identity + h + h ** 2) == 2 * identity
    a = (2 ** m + 2 * (-1) ** m) // 3
    diagonal = smith_normal_form(identity - h, domain=sp.ZZ)
    invariants = [abs(int(diagonal[i, i])) for i in range(2 ** m)]
    assert invariants.count(2) == a and all(d in [1, 2] for d in invariants)
    assert (identity - h).det() == 2 ** a
    monodromy.append({'N': m + 1, 'rank': 2 ** m, 'a_N': a,
                      'det_1_minus_h': int((identity - h).det()),
                      'smith_invariants': invariants,
                      'h_cubed_is_minus_identity': True,
                      'integral_exponent_two_identity': True})
    if m == 3:
        wrong_sign = tensor
        control_det = int((identity - wrong_sign).det())
        assert control_det == 0

result = {
    'recorded_at': datetime.now(timezone.utc).isoformat(),
    'worker': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources',
    'scope': 'Exact finite integer controls only; unrestricted proof is in the mathematical review',
    'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'rp2': {'facets': FACETS, 'f_vector': f_vector(FACETS),
            'edge_incidence': incidences, 'vertex_links': vertex_links,
            'homology_presentation': rp2},
    'suspension_f_vector': f_vector(suspension),
    'cone_f_vector': f_vector(cone),
    'cone_dimension': 4, 'cone_vertices': 9,
    'disk_control': disk,
    'monodromy': monodromy,
    'wrong_two_point_rotation_control': {
        'N': 4, 'det_1_minus_h': control_det,
        'purpose': 'Changing the minus sign destroys the finite cokernel conclusion'},
    'status': 'All specified finite checks and both negative controls passed',
}
(BASE / 'records/DEPTH_FINITE_MODEL_CHECKS.json').write_text(
    json.dumps(result, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({k: result[k] for k in ['status', 'cone_dimension', 'cone_vertices']}))
print(json.dumps({'monodromy': [{k: r[k] for k in ['N', 'rank', 'a_N', 'det_1_minus_h']}
                               for r in monodromy]}))
