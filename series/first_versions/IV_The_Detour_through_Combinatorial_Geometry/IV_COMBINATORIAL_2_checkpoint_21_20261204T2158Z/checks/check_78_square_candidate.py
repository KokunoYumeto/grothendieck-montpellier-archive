"""Exact finite check of the bounded 78/044 bare-set question over F_2.

This concerns a tentative manuscript assertion, not REG-F.  Semantic
interpretation is in work/quadratic_square_stabilizer_candidate.md.
"""
from itertools import product
from pathlib import Path
import json

pts = list(product(range(2), repeat=2))
identity = tuple(range(4))

def compose(p, q):
    return tuple(p[q[i]] for i in range(4))

def subgroup(p):
    result = {identity}
    q = p
    while q != identity:
        result.add(q)
        q = compose(p, q)
    return frozenset(result)

affine = set()
for a,b,c,d in product(range(2), repeat=4):
    if (a*d-b*c) % 2 != 1:
        continue
    for e,f in pts:
        affine.add(tuple(pts.index(((a*x+b*y+e)%2,
                                   (c*x+d*y+f)%2)) for x,y in pts))
assert len(affine) == 24
cycles = {subgroup(p) for p in affine if len(subgroup(p)) == 4}
assert len(cycles) == 3
normalizer_sizes = []
for group in cycles:
    normalizer = []
    for p in affine:
        inv = tuple(p.index(i) for i in range(4))
        conjugated = frozenset(compose(compose(p,q),inv) for q in group)
        if conjugated == group:
            normalizer.append(p)
    assert len(normalizer) == 8
    normalizer_sizes.append(len(normalizer))
    generator = next(p for p in group if len(subgroup(p)) == 4)
    orbit = [0]
    for _ in range(3):
        orbit.append(generator[orbit[-1]])
    assert set(orbit) == set(range(4))
    edges = {frozenset((orbit[i],orbit[(i+1)%4])) for i in range(4)}
    assert len(edges) == 4
    # Every affine F_2-line through two distinct points has exactly those
    # two rational points, so the selected side incidence is faithful.
    for edge in edges:
        i,j = tuple(edge)
        x,y = pts[i],pts[j]
        line = {x, ((x[0]+(y[0]-x[0]))%2,
                    (x[1]+(y[1]-x[1]))%2)}
        assert line == {x,y}
u = tuple(pts.index(((1+y)%2,x)) for x,y in pts)
assert len(subgroup(u)) == 4
record = {
    "status":"PASS",
    "base_field":"F_2",
    "vertex_set":pts,
    "affine_automorphisms":len(affine),
    "regular_cyclic_subgroups_of_order_four":len(cycles),
    "normalizer_orders":normalizer_sizes,
    "specified_rotation":"u(x,y)=(1+y,x)",
    "rotation_order":len(subgroup(u)),
    "scope":"Counterexample to recovering chosen cyclic structure from the bare vertex set; not a counterexample to REG-F, whose object retains C."
}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
