"""Independent finite reconstruction for unit017; no writer program imported.

Construct colored faces directly from chamber labels and missing-color moves.
Compute integral H1 via a spanning-forest cycle lattice and Smith normal form.
This checks the printed finite examples, not the general topological theorem.
"""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form


def orbits(points, moves):
    left = set(points)
    answer = []
    while left:
        root = min(left)
        seen = {root}
        todo = [root]
        while todo:
            x = todo.pop()
            for f in moves:
                y = f[x]
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        assert seen <= set(points)
        left -= seen
        answer.append(frozenset(seen))
    return answer


def quotient(points, moves, retain):
    blocks = orbits(points, moves)
    lookup = {x: i for i, block in enumerate(blocks) for x in block}
    actions = []
    for f in retain:
        action = {}
        for i, block in enumerate(blocks):
            images = {lookup[f[x]] for x in block}
            assert len(images) == 1
            action[i] = images.pop()
        actions.append(action)
    return blocks, lookup, actions


def faces(points, moves):
    n = len(moves)
    data = []
    for size in range(1, n + 1):
        for colors in combinations(range(n), size):
            blocks = orbits(points, [moves[j] for j in range(n) if j not in colors])
            data.extend((frozenset(colors), block) for block in blocks)
    return data


def subdivision(face_data):
    def lt(a, b):
        ca, oa = face_data[a]
        cb, ob = face_data[b]
        return ca < cb and ob <= oa
    chains = {(i,) for i in range(len(face_data))}
    level = set(chains)
    while level:
        level = {chain + (j,) for chain in level
                 for j in range(len(face_data)) if lt(chain[-1], j)}
        chains |= level
    return {frozenset(c) for c in chains}


def integral_homology_2(complex_):
    vertices = sorted(next(iter(c)) for c in complex_ if len(c) == 1)
    edges = sorted(tuple(sorted(c)) for c in complex_ if len(c) == 2)
    triangles = sorted(tuple(sorted(c)) for c in complex_ if len(c) == 3)
    parents = {x: x for x in vertices}
    def root(x):
        while x != parents[x]:
            x = parents[x]
        return x
    chords = []
    for k, (u, v) in enumerate(edges):
        a, b = root(u), root(v)
        if a == b:
            chords.append(k)
        else:
            parents[a] = b
    components = len({root(v) for v in vertices})
    index = {e: i for i, e in enumerate(edges)}
    boundary = S.zeros(len(edges), len(triangles))
    for j, (a, b, c) in enumerate(triangles):
        for edge, sign in [((b, c), 1), ((a, c), -1), ((a, b), 1)]:
            boundary[index[edge], j] = sign
    d1 = S.zeros(len(vertices), len(edges))
    vi = {v: i for i, v in enumerate(vertices)}
    for j, (a, b) in enumerate(edges):
        d1[vi[b], j] = 1
        d1[vi[a], j] = -1
    assert d1 * boundary == S.zeros(len(vertices), len(triangles))
    # Restriction to non-tree edges identifies the integral cycle lattice
    # with Z^(number of chords), since the fundamental cycles are a Z-basis.
    relations = boundary[chords, :] if chords else S.zeros(0, len(triangles))
    smith = smith_normal_form(relations, domain=S.ZZ)
    diagonal = [abs(int(smith[i, i])) for i in range(min(smith.shape)) if smith[i, i]]
    return {"H0_rank": components, "H1_rank": len(chords) - len(diagonal),
            "H1_torsion": [x for x in diagonal if x != 1],
            "H2_rank": len(triangles) - len(diagonal)}


def link(complex_, vertex):
    return {face - {vertex} for face in complex_ if vertex in face and len(face) > 1}


def graph_cycle(complex_):
    vertices = {next(iter(x)) for x in complex_ if len(x) == 1}
    edges = [x for x in complex_ if len(x) == 2]
    degree = Counter(v for edge in edges for v in edge)
    assert set(degree) == vertices and all(degree[v] == 2 for v in vertices)
    adj = {v: set() for v in vertices}
    for edge in edges:
        a, b = tuple(edge)
        adj[a].add(b); adj[b].add(a)
    seen = set()
    stack = [next(iter(vertices))]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v); stack.extend(adj[v] - seen)
    assert seen == vertices
    return len(vertices)


def cascade_check(points, moves):
    n = len(moves) - 1
    levels = []
    for i in range(n + 1):
        blocks, lookup, actions = quotient(points, moves[i + 1:], moves[:i])
        levels.append((blocks, lookup, actions))
    rows = []
    lower_boundaries = []
    for i in range(1, n + 1):
        blocks, lookup, actions = levels[i]
        for oi, orbit in enumerate(orbits(range(len(blocks)), actions)):
            lower_boundaries.append({"i": i, "orbit": oi, "flags": len(orbit),
                "chamber_faces": dict(Counter(len(c) - 1 for c, b in faces(orbit, actions)))})
            for j in range(i):
                dom, inv, internal = quotient(orbit, actions[j + 1:], actions[:j])
                target_lookup = levels[j][1]
                target_actions = levels[j][2]
                projection = {}
                for d, members in enumerate(dom):
                    images = {target_lookup[x] for q in members for x in blocks[q]}
                    assert len(images) == 1
                    projection[d] = images.pop()
                for u in orbits(range(len(dom)), internal):
                    image = {projection[x] for x in u}
                    target_orbit = next(o for o in orbits(range(len(levels[j][0])), target_actions)
                                        if projection[next(iter(u))] in o)
                    assert image == target_orbit
                    rows.append({"i": i, "j": j, "source_size": len(u),
                                 "target_size": len(image), "bijective": len(u) == len(image)})
    return {"sizes": [len(x[0]) for x in levels], "restrictions": rows,
            "boundaries": lower_boundaries}


def model(points, moves):
    for f in moves:
        assert all(f[x] != x and f[f[x]] == x for x in points)
    for i, f in enumerate(moves):
        for j, g in enumerate(moves):
            if abs(i-j) >= 2:
                assert all(f[g[x]] == g[f[x]] for x in points)
    fc = faces(points, moves)
    sd = subdivision(fc)
    result = {"chamber_f_vector": [sum(len(c) == k for c,b in fc)
                                   for k in range(1,len(moves)+1)],
              "subdivision_f_vector": [sum(len(c) == k for c in sd)
                                       for k in range(1,len(moves)+1)],
              "homology": integral_homology_2(sd), "cascade": cascade_check(points,moves)}
    if len(moves) == 3:
        result["subdivision_vertex_link_cycles"] = dict(Counter(graph_cycle(link(sd,v))
                                                              for v in range(len(fc))))
        for edge in [x for x in sd if len(x) == 2]:
            assert sum(edge < t for t in sd if len(t) == 3) == 2
    return result


two = list(range(2))
swap = {0:1,1:0}
circle = model(two,[swap,swap])
bad = model(two,[swap,swap,swap])
tetra_flags = sorted((v,e,f) for f in range(1,16) if f.bit_count() == 3
                     for e in range(1,16) if e.bit_count() == 2 and e & f == e
                     for v in range(4) if e & (1<<v))
moves=[]
for rank in range(3):
    action={}
    for i,flag in enumerate(tetra_flags):
        choices=[j for j,g in enumerate(tetra_flags)
                 if all(g[k] == flag[k] for k in range(3) if k != rank) and j != i]
        assert len(choices)==1
        action[i]=choices[0]
    moves.append(action)
tetra=model(range(24),moves)
assert circle['chamber_f_vector']==[2,2]
assert circle['cascade']['sizes']==[1,2]
assert circle['homology']==dict(H0_rank=1,H1_rank=1,H1_torsion=[],H2_rank=0)
assert bad['chamber_f_vector']==[3,3,2]
assert bad['subdivision_f_vector']==[8,18,12]
assert bad['subdivision_vertex_link_cycles']=={4:6,6:2}
assert bad['cascade']['sizes']==[1,1,2]
assert [(r['i'],r['j'],r['source_size'],r['target_size'])
        for r in bad['cascade']['restrictions']]==[(1,0,1,1),(2,0,1,1),(2,1,2,1)]
assert bad['homology']==dict(H0_rank=1,H1_rank=0,H1_torsion=[],H2_rank=1)
assert tetra['chamber_f_vector']==[14,36,24]
assert tetra['subdivision_f_vector']==[74,216,144]
assert tetra['cascade']['sizes']==[4,12,24]
assert len(tetra['cascade']['restrictions'])==36
assert all(r['bijective'] for r in tetra['cascade']['restrictions'])
assert tetra['homology']==dict(H0_rank=1,H1_rank=0,H1_torsion=[],H2_rank=1)
assert Counter((r['i'],r['flags']) for r in tetra['cascade']['boundaries'])=={(1,2):6,(2,6):4}
# The original tetrahedron's vertex/edge/face barycentres have links6/4/6.
order_faces=sorted({part for flag in tetra_flags for part in (1<<flag[0],flag[1],flag[2])})
triangles={frozenset((1<<v,e,f)) for v,e,f in tetra_flags}
complex_={frozenset(s) for t in triangles for k in range(1,4) for s in combinations(t,k)}
for x in order_faces: assert graph_cycle(link(complex_,x))==({1:6,2:4,3:6}[x.bit_count()])
# Printed upper-interval shift on the triangle boundary.
triangle_faces=[1,2,4,3,5,6]
for v in [1,2,4]:
    upper=[x for x in triangle_faces if x != v and x & v == v]
    assert len(upper)==2 and all(x.bit_count()==2 for x in upper)

report={'status':'PASS','circle':circle,'two_dart':bad,'tetrahedron':tetra,
        'triangle_upper_interval':'two incomparable edges; dimension0=1-0-1',
        'scope':'Independent finite examples only; general theorem independently read in prose.'}
target=Path(__file__).with_suffix('.json')
target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':report['status'], 'tetra_residual_restrictions':36,
                  'two_dart_f_vector':bad['subdivision_f_vector'],
                  'tetra_f_vector':tetra['chamber_f_vector'],
                  'all_integral_homology_and_links':'PASS'}))
