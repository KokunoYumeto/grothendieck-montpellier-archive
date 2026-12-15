"""Exact regular-to-natural S4 orbit map for the quotient-scope correction."""
from pathlib import Path
from itertools import permutations
from datetime import datetime, timezone
import hashlib
import json

R = Path(__file__).resolve().parents[1]
OUT = R / 'records/INCIDENCE_REGULAR_ACTION_CONTROL.json'
assert not OUT.exists()
G = set(permutations(range(4)))
identity = tuple(range(4))
def product(g, h):
    return tuple(g[h[i]] for i in range(4))
generators = []
for i in range(3):
    g = list(identity)
    g[i], g[i+1] = g[i+1], g[i]
    generators.append(tuple(g))
def subgroup(gens):
    result, todo = {identity}, [identity]
    while todo:
        h = todo.pop()
        for g in gens:
            z = product(g,h)
            if z not in result:
                result.add(z)
                todo.append(z)
    return result
parabolic = {m:subgroup([generators[i] for i in range(3) if m & (1 << i)])
             for m in range(8)}
assert parabolic[7] == G
for a in range(8):
    for b in range(8):
        assert parabolic[a] & parabolic[b] == parabolic[a & b]
s0,s1,s2 = generators
H = parabolic[4]
K = parabolic[5]
def orbit_partition(points, action):
    unused = set(points)
    result = []
    while unused:
        x = min(unused)
        orb = frozenset(action(h,x) for h in H)
        assert orb <= unused
        unused -= orb
        result.append(orb)
    return result
regular_orbits = orbit_partition(G,product)
natural_orbits = orbit_partition(range(4),lambda h,x:h[x])
assert set(natural_orbits) == {frozenset([0]),frozenset([1]),frozenset([2,3])}
q = lambda g:g[2]
assert {q(g) for g in G} == set(range(4))
assert all(q(product(s,g)) == s[q(g)] for s in generators for g in G)
image = {orb:frozenset(q(g) for g in orb) for orb in regular_orbits}
assert all(im in natural_orbits for im in image.values())
regular_section = [orb for orb in regular_orbits if orb <= K]
assert len(regular_section)==2
assert {image[orb] for orb in regular_section} == {frozenset([2,3])}
regular_action = {orb:frozenset(product(s0,g) for g in orb) for orb in regular_section}
assert all(regular_action[orb] != orb for orb in regular_section)
assert frozenset(s0[v] for v in [2,3]) == frozenset([2,3])
result = {
    'executed_at':datetime.now(timezone.utc).isoformat(),
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'group_order':len(G),'parabolic_intersections_checked':64,
    'regular_to_natural_map':'q(g)=g(3), with vertex labels 1,2,3,4.',
    'equivariance_equalities_checked':len(generators)*len(G),
    'natural_upper_orbits':[[i+1 for i in sorted(orb)] for orb in natural_orbits],
    'global_regular_upper_orbits':len(regular_orbits),
    'regular_section_size':len(regular_section),'natural_section_size':1,
    'restricted_map_fibre_size':2,'lower_generator_order_on_regular_section':2,
    'lower_generator_order_on_natural_section':1,
    'mathematical_scope':'The abstract string intersection property alone does not identify an arbitrary group action with the regular coset construction. The final clause of io:prop-quotients explicitly uses the regular action F=G.',
    'exposure':'Targeted countercheck after the full chapter and context read; no independent-reproof claim.'
}
OUT.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
