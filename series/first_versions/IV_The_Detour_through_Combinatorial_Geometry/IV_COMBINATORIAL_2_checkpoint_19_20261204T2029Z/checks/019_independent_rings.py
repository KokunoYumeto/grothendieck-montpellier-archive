"""Independent integral certificate for the worked tetrahedral example.

Construct the ordinary barycentric complex directly from proper Boolean
subsets, independently of the writer's permutation-and-residue program.
The already audited 017 certificate separately verifies the 36 restrictions.
No numerical claim here certifies the general recognition theorems.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import hashlib
import json

import sympy as S
from sympy.matrices.normalforms import smith_normal_form


vertices = list(range(1, 15))
edges = [(a, b) for a, b in combinations(vertices, 2) if a & b == a]
triangles = [(a, b, c) for a, b, c in combinations(vertices, 3)
             if a & b == a and b & c == b]
assert [len(vertices), len(edges), len(triangles)] == [14, 36, 24]
d1 = S.zeros(14, 36)
d2 = S.zeros(36, 24)
vi = {v: i for i, v in enumerate(vertices)}
ei = {e: i for i, e in enumerate(edges)}
for j, (a, b) in enumerate(edges):
    d1[vi[b], j], d1[vi[a], j] = 1, -1
for j, (a, b, c) in enumerate(triangles):
    for edge, sign in [((b, c), 1), ((a, c), -1), ((a, b), 1)]:
        d2[ei[edge], j] = sign
assert d1 * d2 == S.zeros(14, 24)
diagonals = []
for matrix in [d1, d2]:
    smith = smith_normal_form(matrix, domain=S.ZZ)
    diagonals.append([abs(int(smith[i, i])) for i in range(min(smith.shape))
                      if smith[i, i]])
assert diagonals == [[1] * 13, [1] * 23]
link_lengths = {}
for v in vertices:
    le = {tuple(x for x in t if x != v) for t in triangles if v in t}
    lv = {x for e in le for x in e}
    degrees = Counter(x for e in le for x in e)
    assert set(degrees) == lv and all(d == 2 for d in degrees.values())
    reached = {min(lv)}
    while True:
        new = reached | {x for e in le if reached.intersection(e) for x in e}
        if new == reached:
            break
        reached = new
    assert reached == lv
    assert len(lv) == {1: 6, 2: 4, 3: 6}[v.bit_count()]
    link_lengths[v] = len(lv)
assert all(sum(set(e) < set(t) for t in triangles) == 2 for e in edges)

# Verify the accepted prior independent receipt rather than execute/import a
# program that writes another already audited unit's files.
old_path = Path(__file__).with_name('audit_017_normalized_cells.json')
old = json.loads(old_path.read_text())
tetra = old['tetrahedron']
assert old['status'] == 'PASS'
assert tetra['cascade']['sizes'] == [4, 12, 24]
assert len(tetra['cascade']['restrictions']) == 36
assert all(r['bijective'] for r in tetra['cascade']['restrictions'])
assert tetra['subdivision_f_vector'] == [74, 216, 144]
assert old['circle']['chamber_f_vector'] == [2, 2]
assert old['circle']['subdivision_f_vector'] == [4, 4]
assert old['circle']['homology']['H1_rank'] == 1

result = {
    'status': 'PASS',
    'construction': 'proper Boolean subsets of four vertices; strict chains',
    'f_vector': [14, 36, 24],
    'boundary_shapes': [list(d1.shape), list(d2.shape)],
    'nonzero_smith_entries': diagonals,
    'boundary_square': 'zero over Z',
    'links_by_original_face_size': {'1': {'count': 4, 'length': 6},
                                  '2': {'count': 6, 'length': 4},
                                  '3': {'count': 4, 'length': 6}},
    'H0_H1_H2': ['Z', '0', 'Z'],
    'integral_reason': 'im(d2) primitive in C1 by unit Smith entries; '
                       'ker(d1)/im(d2) has rank zero and embeds in C1/im(d2)',
    'reused_independent_017_receipt': str(old_path),
    'reused_receipt_sha256': hashlib.sha256(old_path.read_bytes()).hexdigest(),
    'reused_scope': '36 residual bijections, second subdivision, two-edge circle',
    'limitations': 'finite example only; all general topological proofs read separately',
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'smith_unit_counts': [13, 23],
                  'vertex_links': 14, 'reused_residual_checks': 36}))
