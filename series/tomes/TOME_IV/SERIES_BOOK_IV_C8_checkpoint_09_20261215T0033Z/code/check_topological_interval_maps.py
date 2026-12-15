"""Check the face-poset maps and dimension controls from the definitions.

The finite checks exercise the algebraic maps on every nonempty abstract
simplicial complex supported on four vertices. They do not replace Cannon's
double-suspension theorem or certify a particular homology-sphere triangulation.
"""
from pathlib import Path
from itertools import combinations
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / 'work_analysis/incidence_order'

def subsets(vertices):
    vertices = tuple(vertices)
    return {frozenset(c) for k in range(len(vertices) + 1)
            for c in combinations(vertices, k)}

faces = sorted(subsets(range(4)) - {frozenset()},
               key=lambda f: (len(f), tuple(sorted(f))))
proper = {f: subsets(f) - {frozenset(), f} for f in faces}
circle_vertices = (4, 5, 6)
circle = subsets(circle_vertices) - {frozenset(circle_vertices)}
circle_edges = sorted((f for f in circle if len(f) == 2), key=lambda f: tuple(sorted(f)))
families = 0
intervals = 0
ordered_pairs = 0
for bits in range(1, 1 << len(faces)):
    h = {f for i, f in enumerate(faces) if bits & (1 << i)}
    if any(not proper[f] <= h for f in h):
        continue
    families += 1
    join = {a | b for a in h | {frozenset()} for b in circle} - {frozenset()}
    for edge in circle_edges:
        interval = {f for f in join if edge < f}
        forward = {f: f - edge for f in interval}
        backward = {a: a | edge for a in h}
        assert set(forward.values()) == h
        assert set(backward.values()) == interval
        assert all(backward[forward[f]] == f for f in interval)
        assert all(forward[backward[a]] == a for a in h)
        for a in interval:
            for b in interval:
                assert (a <= b) == (forward[a] <= forward[b])
                ordered_pairs += 1
        intervals += 1

nonempty_circle = circle - {frozenset()}
vertex = frozenset({4})
upper = {f for f in nonempty_circle if vertex < f}
assert len(upper) == 2
assert all(not (a < b) for a in upper for b in upper)
assert not {f for f in nonempty_circle if f < vertex}
with_empty_minimum = nonempty_circle | {frozenset()}
bad_lower = {f for f in with_empty_minimum if f < vertex}
assert bad_lower == {frozenset()}

record = {
    'at': datetime.now(timezone.utc).isoformat(),
    'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
    'input': 'All nonempty downward-closed families of nonempty subsets of four vertices; triangular circle on three disjoint vertices.',
    'families': families,
    'interval_isomorphisms_checked': intervals,
    'ordered_pairs_checked': ordered_pairs,
    'circle_control': {
        'ambient_dimension': 1, 'vertex_rank': 0,
        'upper_elements': [sorted(f) for f in sorted(upper, key=lambda f: tuple(sorted(f)))],
        'upper_comparable_distinct_pairs': 0,
        'actual_upper_order_complex_dimension': 0,
        'source_dimension_formula_value': -1,
        'correct_PL_dimension_formula_value': 0,
    },
    'empty_face_negative_control': {
        'strict_lower_poset_at_vertex_after_adding_minimum_size': len(bad_lower),
        'realization': 'one point',
        'failure': 'Adding an empty-face minimum violates the strict-lower-sphere convention at every vertex.'
    },
    'scope': 'Finite verification of the exact face-removal/insertion order isomorphisms and the triangular-circle dimension control; no numerical test of the double-suspension theorem.',
    'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
target = OUT / 'TOPOLOGICAL_INTERVAL_MAP_CHECK.json'
target.write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
