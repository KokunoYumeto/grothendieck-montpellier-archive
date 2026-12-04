"""Exact finite certificates for unit 085, constructed from the definitions.

No semantic reading or audit decisions are produced by this program.  Finite
enumeration checks the displayed examples and identities; it does not replace
the arbitrary-ring or all-n arguments in the chapter.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json

records = []


def record(name, **data):
    records.append(dict(name=name, outcome="PASS", **data))


class Ring:
    def __init__(self, n, kind="cyclic"):
        self.n, self.kind = n, kind
        self.name = f"Z/{n}" if kind == "cyclic" else kind
        self.elements = range(n)
        self.zero, self.one = 0, 1

    def add(self, a, b):
        return (a + b) % self.n if self.kind == "cyclic" else a ^ b

    def neg(self, a):
        return -a % self.n if self.kind == "cyclic" else a

    def mul(self, a, b):
        if self.kind == "cyclic":
            return a * b % self.n
        # a = a0 + a1*t.  t²=t+1 in F4; t²=0 in dual numbers.
        c0 = (a & 1) * (b & 1)
        c1 = ((a >> 1) * (b & 1)) ^ ((a & 1) * (b >> 1))
        c2 = (a >> 1) * (b >> 1)
        if self.kind == "F4":
            c0 ^= c2
            c1 ^= c2
        return c0 ^ (c1 << 1)

    def unit(self, a):
        return any(self.mul(a, b) == 1 for b in self.elements)

    def inv(self, a):
        return next(b for b in self.elements if self.mul(a, b) == 1)

    def scalar(self, a, v):
        return tuple(self.mul(a, x) for x in v)

    def vsum(self, a, b):
        return tuple(self.add(x, y) for x, y in zip(a, b))

    def det(self, a, b):
        return self.add(self.mul(a[0], b[1]), self.neg(self.mul(a[1], b[0])))

    def can(self, v):
        return min(v, self.scalar(self.neg(1), v))

    def scalar_class(self, a):
        return min(a, self.neg(a))


def model(r):
    vectors = list(product(r.elements, repeat=2))
    bases = [(x, y) for x in vectors for y in vectors if r.unit(r.det(x, y))]
    primitive = {x for x, y in bases}
    vertices = sorted({r.can(x) for x in primitive})
    edges = {}
    for x, y in combinations(vertices, 2):
        d = r.det(x, y)
        if r.unit(d):
            edges[frozenset((x, y))] = r.scalar_class(d)
    faces = set()
    for x, y in bases:
        z = r.scalar(r.neg(1), r.vsum(x, y))
        f = frozenset((r.can(x), r.can(y), r.can(z)))
        assert len(f) == 3
        faces.add(f)
    mono = set()
    cliques = 0
    for xyz in combinations(vertices, 3):
        ds = [edges.get(frozenset(e)) for e in combinations(xyz, 2)]
        if None not in ds:
            cliques += 1
            if len(set(ds)) == 1:
                mono.add(frozenset(xyz))
    assert mono == faces
    cofaces = Counter(e for f in faces for e in map(frozenset, combinations(f, 2)))
    char_two = r.add(1, 1) == 0
    assert set(cofaces.values()) == {1 if char_two else 2}
    lifts = Counter((r.can(x), r.can(y)) for x, y in bases)
    assert set(lifts.values()) == {1 if char_two else 4}
    assert 6 * len(faces) == len(bases) // (1 if char_two else 2)
    assert 3 * len(faces) == (1 if char_two else 2) * len(edges)
    types = sorted(set(edges.values()))
    ftypes = Counter(next(iter({edges[e] for e in map(frozenset, combinations(f, 2))})) for f in faces)
    units = [a for a in r.elements if r.unit(a)]
    for u in units:
        for x, y in combinations(vertices, 2):
            d = r.det(x, y)
            assert r.det(r.scalar(u, x), r.scalar(u, y)) == r.mul(r.mul(u, u), d)
            assert r.det(x, r.scalar(u, y)) == r.mul(u, d)
        for e, d in edges.items():
            x, y = tuple(e)
            assert r.scalar_class(r.det(r.scalar(u, x), r.scalar(r.inv(u), y))) == d
    record("arbitrary-ring finite model", ring=r.name, vertices=len(vertices), bases=len(bases),
           edges=len(edges), faces=len(faces), untyped_cliques=cliques, types=types,
           faces_by_type=dict(ftypes), cofaces=1 if char_two else 2,
           ordered_basis_lifts=1 if char_two else 4)
    return dict(r=r, vertices=vertices, edges=edges, faces=faces, types=types, bases=bases)


models = {n: model(Ring(n)) for n in [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]}
for kind in ["F4", "F2[epsilon]/epsilon^2"]:
    model(Ring(4, kind))

# All-gauge maps and the two distinct scalar actions, including the stabilizers.
for n in [5, 7, 8, 10, 12]:
    m = models[n]
    r, vertices, edges, types = m["r"], m["vertices"], m["edges"], m["types"]
    U = sorted({r.scalar_class(u) for u in r.elements if r.unit(u)})
    root = {e for e, d in edges.items() if d == 1}
    root_arcs = {(a, b) for e in root for a, b in [tuple(e), tuple(reversed(tuple(e)))]}
    ordinary, endpoint = {}, {}
    for u in U:
        T = {x: r.can(r.scalar(u, x)) for x in vertices}
        ordinary[u] = frozenset(frozenset(T[x] for x in e) for e in root)
        arcs = {(x, T[y]) for x, y in root_arcs}
        assert all(x != y and (y, x) in arcs for x, y in arcs)
        endpoint[u] = frozenset(frozenset(a) for a in arcs)
        assert endpoint[u] == {e for e, d in edges.items() if d == u}
        assert ordinary[u] == {e for e, d in edges.items() if d == r.scalar_class(r.mul(u, u))}
    ordinary_kernel = [u for u in U if ordinary[u] == root]
    endpoint_kernel = [u for u in U if endpoint[u] == root]
    assert endpoint_kernel == [1]
    record("ordinary versus endpoint transport", modulus=n, unit_sign_classes=U,
           ordinary_orbit=len(set(ordinary.values())), ordinary_stabilizer=ordinary_kernel,
           endpoint_orbit=len(set(endpoint.values())), endpoint_stabilizer=endpoint_kernel)

# The six projective vertices and their two face packets.
r = Ring(5)
lines = [(1, 0)] + [(t, 1) for t in range(5)]
line_names = ["infinity"] + [str(t) for t in range(5)]
chi = lambda a: 1 if a % 5 in (1, 4) else -1
packets = {1: set(), -1: set()}
for xyz in combinations(range(6), 3):
    a, b, c = [lines[i] for i in xyz]
    d = r.det(a, b) * r.det(b, c) * r.det(c, a) % 5
    packets[chi(d)].add(frozenset(xyz))
assert len(packets[1]) == len(packets[-1]) == 10
v = lambda i: 1 + i % 5
claimed_plus = {frozenset((0, v(i), v(i + 1))) for i in range(5)} | {
    frozenset((v(i), v(i + 1), v(i + 3))) for i in range(5)}
claimed_minus = {frozenset((0, v(i), v(i + 2))) for i in range(5)} | {
    frozenset((v(i), v(i + 1), v(i + 2))) for i in range(5)}
assert packets[1] == claimed_plus and packets[-1] == claimed_minus


def line_index(x):
    return next(i for i, y in enumerate(lines) if r.det(x, y) == 0)


upstairs = models[5]
for sign, mu in [(1, 1), (-1, 2)]:
    fs = [f for f in upstairs["faces"] if r.scalar_class(r.det(*tuple(f)[:2])) == mu]
    quotient = Counter(frozenset(line_index(x) for x in f) for f in fs)
    assert set(quotient) == packets[sign] and set(quotient.values()) == {2}
    ec = Counter(e for f in packets[sign] for e in map(frozenset, combinations(f, 2)))
    assert len(ec) == 15 and set(ec.values()) == {2}
    for x in range(6):
        link = [f - {x} for f in packets[sign] if x in f]
        deg = Counter(y for e in link for y in e)
        assert len(link) == 5 and set(deg.values()) == {2}
    assert 6 - len(ec) + len(packets[sign]) == 1
face_auts, family_auts = [], []
for p in permutations(range(6)):
    images = {frozenset(p[x] for x in f) for f in packets[1]}
    if images == packets[1]:
        face_auts.append(p)
    if images in (packets[1], packets[-1]):
        family_auts.append(p)
pgl, psl = set(), set()
for x, y in upstairs["bases"]:
    perm = tuple(line_index((r.add(r.mul(x[0], a), r.mul(y[0], b)),
                            r.add(r.mul(x[1], a), r.mul(y[1], b)))) for a, b in lines)
    pgl.add(perm)
    if chi(r.det(x, y)) == 1:
        psl.add(perm)
assert psl == set(face_auts) and pgl == set(family_auts)
assert len(face_auts) == 60 and len(family_auts) == 120
record("two hemiicosahedral face packets", vertices=line_names,
       positive_faces=sorted([sorted(line_names[x] for x in f) for f in packets[1]]),
       negative_faces=sorted([sorted(line_names[x] for x in f) for f in packets[-1]]),
       face_packet_automorphisms=len(face_auts), family_automorphisms=len(family_auts),
       graph_automorphisms=720, upstairs_faces_per_quotient_face=2)

# Equal stars and the failure to distinguish primitive scalars by orbit size.
m = models[4]
N = lambda x: {next(iter(e - {x})) for e in m["edges"] if x in e}
assert N((1, 0)) == N((1, 2)) and len(N((1, 0))) == 4
record("octahedral equal stars", first=[1, 0], second=[1, 2], neighbours=sorted(N((1, 0))))
for n in [6, 10]:
    r = Ring(n)
    U = {r.scalar_class(u) for u in r.elements if r.unit(u)}
    orbits = {tuple(sorted({r.scalar_class(r.mul(u, a)) for u in U})) for a in r.elements}
    assert tuple(sorted(U)) in orbits
    assert any(len(o) == len(U) and o != tuple(sorted(U)) for o in orbits)
    record("full-size scalar orbits do not identify units", modulus=n, unit_orbit=sorted(U), orbits=sorted(orbits))

# Reduction on the entire family at 12 -> 4, separately for each gauge.
src, dst = models[12], models[4]
reduce_v = lambda x: dst["r"].can(tuple(t % 4 for t in x))
vf = Counter(reduce_v(x) for x in src["vertices"])
assert set(vf) == set(dst["vertices"]) and set(vf.values()) == {8}
for mu in src["types"]:
    ef = Counter(frozenset(reduce_v(x) for x in e) for e, t in src["edges"].items() if t == mu)
    fs = [f for f in src["faces"] if src["r"].scalar_class(src["r"].det(*tuple(f)[:2])) == mu]
    ff = Counter(frozenset(reduce_v(x) for x in f) for f in fs)
    assert set(ef) == set(dst["edges"]) and set(ef.values()) == {24}
    assert set(ff) == dst["faces"] and set(ff.values()) == {24}
record("entire-family reduction 12 to 4", source_gauges=src["types"], target_gauges=dst["types"],
       component_degree=24, whole_family_degree=48, vertex_fibre_per_component=8, vertex_ramification=3)

# Local affine stars and balanced diagonal conjugation, checked without fields.
for n in [4, 5, 7, 8, 10, 12]:
    r = Ring(n)
    for lam in r.elements:
        if not r.unit(lam):
            continue
        for x, y in models[n]["bases"]:
            if r.det(x, y) != 1:
                continue
            xp = r.scalar(r.inv(lam), x)
            yp = r.scalar(lam, y)
            assert r.det(xp, yp) == 1
            assert r.scalar(lam, r.vsum(y, x)) == r.vsum(yp, r.scalar(r.mul(lam, lam), xp))
        for a in r.elements:
            # diag(lam^-1,lam) U(a) diag(lam,lam^-1).
            upper = r.mul(r.mul(r.inv(lam), a), r.inv(lam))
            lower = r.mul(r.mul(lam, a), lam)
            assert upper == r.mul(r.mul(r.inv(lam), r.inv(lam)), a)
            assert lower == r.mul(r.mul(lam, lam), a)
record("affine successor and balanced conjugation", moduli=[4, 5, 7, 8, 10, 12])


def arcs(edges):
    return {(a, b) for e in edges for a, b in (tuple(e), tuple(reversed(tuple(e))))}


def cycle(n, offset=0):
    return {frozenset((offset + i, offset + (i + 1) % n)) for i in range(n)}


def folded(edges, lam):
    aa = {(a, lam[b]) for a, b in arcs(edges)}
    assert all(a != b and (b, a) in aa for a, b in aa)
    return {frozenset(e) for e in aa}


C6 = cycle(6)
half_turn = [(i + 3) % 6 for i in range(6)]
two_triangles = folded(C6, half_turn)
assert two_triangles == {frozenset(e) for parity in [0, 1] for e in combinations(range(parity, 6, 2), 2)}
# The pinned connected pair: add vertex 6 at opposite vertices 0 and 3.
pin_source = C6 | {frozenset((0, 6)), frozenset((3, 6))}
pin_target = two_triangles | {frozenset((0, 6)), frozenset((3, 6))}
assert folded(pin_source, half_turn + [6]) == pin_target
assert not any(all(frozenset(e) in pin_source for e in combinations(t, 2)) for t in combinations(range(7), 3))
assert sum(all(frozenset(e) in pin_target for e in combinations(t, 2)) for t in combinations(range(7), 3)) == 2
record("one-endpoint graph transport need not be an isomorphism", C6_edges=6,
       fold_components=2, pinned_vertices=7, pinned_edges=8, source_triangles=0, target_triangles=2)


def claw_graph(n, companion=False):
    N = 6 * n
    es = cycle(N) if not companion else cycle(3 * n) | cycle(3 * n, 3 * n)
    for i in range(n):
        centre = N + 4 * i
        for j in range(3):
            leaf = centre + j + 1
            es.add(frozenset((centre, leaf)))
            es.add(frozenset((leaf, i + j * n)))
            es.add(frozenset((leaf, i + j * n + 3 * n)))
    return es


def short_cycles(edges, length):
    adj = defaultdict(set)
    for a, b in map(tuple, edges):
        adj[a].add(b)
        adj[b].add(a)
    found = set()
    for start in adj:
        def walk(path):
            if len(path) == length:
                if start in adj[path[-1]]:
                    found.add(min(tuple(path), (start,) + tuple(reversed(path[1:]))))
                return
            for z in adj[path[-1]]:
                if z > start and z not in path:
                    walk(path + [z])
        walk([start])
    return found


for n in range(1, 9):
    G, H = claw_graph(n), claw_graph(n, True)
    assert len(G) == len(H) == 15 * n
    degrees = Counter(x for e in G for x in e)
    assert len(degrees) == 10 * n and set(degrees.values()) == {3}
    sixG, sixH = short_cycles(G, 6), short_cycles(H, 6)
    if n >= 3:
        centres = {6 * n + 4 * i for i in range(n)}
        assert set(range(10 * n)) - {x for c in sixG for x in c} == centres
        assert set(range(10 * n)) - {x for c in sixH for x in c} == centres
    if n == 1:
        assert len(short_cycles(G, 3)) == 0 and len(short_cycles(H, 3)) == 2
    if n == 2:
        assert {sum(x in c for c in sixG) for x in range(12)} == {5}
        assert {sum(x in c for c in sixH) for x in range(20)} == {6}
    if n % 2:
        alpha = list(range(10 * n)); beta = alpha.copy()
        for m in range(6 * n):
            p = m % (3 * n)
            alpha[m] = m if p % 2 == 0 else (m + 3 * n) % (6 * n)
            beta[m] = (m + 3 * n) % (6 * n) if p % 2 == 0 else m
        assert len(set(alpha)) == len(set(beta)) == 10 * n
        assert {(alpha[a], beta[b]) for a, b in arcs(H)} == arcs(G)
    else:
        color = {m: m % 2 for m in range(6 * n)}
        for i in range(n):
            color[6 * n + 4 * i] = i % 2
            for j in range(3):color[6 * n + 4 * i + j + 1] = 1 - i % 2
        assert all(color[a] != color[b] for a, b in map(tuple, G | H))
    record("current claw-graph example", parameter=n, vertices=10*n, edges=15*n,
           six_cycles=[len(sixG), len(sixH)], explicit_TF_pair_verified=bool(n % 2),
           even_bipartition_verified=not bool(n % 2))

# The row stabilizer lies in the full graph group, so its intersection
# with the centralizer is central.  Exhaust every graph through four vertices.
graph_count = 0
for n in range(1, 5):
    pairs = list(combinations(range(n), 2))
    perms = list(permutations(range(n)))
    comp = lambda p, q: tuple(p[q[i]] for i in range(n))
    for mask in range(1 << len(pairs)):
        es = {frozenset(e) for i, e in enumerate(pairs) if mask & (1 << i)}
        aa = arcs(es)
        aut = {p for p in perms if {frozenset(p[x] for x in e) for e in es} == es}
        centralizer = {p for p in perms if all(comp(p, g) == comp(g, p) for g in aut)}
        rows = {p for p in centralizer if {(x, p[y]) for x, y in aa} == aa}
        ordinary = centralizer & aut
        assert rows <= ordinary
        assert all(comp(a, b) == comp(b, a) for a in rows for b in centralizer)
        orbit = {frozenset((x, p[y]) for x, y in aa) for p in centralizer}
        assert len(orbit) * len(rows) == len(centralizer)
        graph_count += 1
record("row stabilizer and full relation torsor", exhaustive_graphs=graph_count,
       maximum_vertices=4, centrality_verified=True)

out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'unit':'085','record_count':len(records),'records':records}, indent=2)+'\n')
print(json.dumps({'records':len(records),'outcome':'PASS','output':str(out)}))
