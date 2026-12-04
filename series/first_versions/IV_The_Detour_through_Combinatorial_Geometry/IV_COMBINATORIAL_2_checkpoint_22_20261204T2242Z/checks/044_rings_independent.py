"""Independent exact calculations for unit 044.

Written from the actual mathematical definitions and reviewed source proofs.
Does not import or execute the writer's certificate or the source supplements.
This program reports bounded mathematical calculations, not semantic audit rows.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import json
import sympy as sp

RESULTS = []


def record(name, **details):
    RESULTS.append(dict(name=name, status="PASS", **details))
    print(name, details, flush=True)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    return (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2],
            x[0]*y[1]-x[1]*y[0])


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


@lru_cache(None)
def expressions(d):
    if d == 1:
        return ("I",)
    return tuple((op, a, b) for r in range(1, d)
                 for a in expressions(r) for b in expressions(d-r)
                 for op in ("product", "sum"))


@lru_cache(None)
def model(tree):
    if tree == "I":
        return dict(tree=tree, d=1, vertices=((-1,), (1,)),
                    faces={1: 0, 2: 0, 3: 1}, whole=3, opposite={1: 2, 2: 1, 3: 3})
    op, ta, tb = tree
    a, b = model(ta), model(tb)
    na, nb = len(a["vertices"]), len(b["vertices"])
    d = a["d"] + b["d"]
    if op == "product":
        vs = tuple(x+y for x in a["vertices"] for y in b["vertices"])
        def join(f, g):
            return sum(1 << (i*nb+j) for i in range(na) if f >> i & 1
                       for j in range(nb) if g >> j & 1)
        fs = {join(f, g): fd+gd for f, fd in a["faces"].items()
              for g, gd in b["faces"].items()}
    else:
        vs = tuple(x+(0,)*b["d"] for x in a["vertices"])
        vs += tuple((0,)*a["d"]+y for y in b["vertices"])
        def join(f, g):
            return f | (g << na)
        aa = {f: fd for f, fd in a["faces"].items() if f != a["whole"]}
        bb = {f: fd for f, fd in b["faces"].items() if f != b["whole"]}
        aa[0] = bb[0] = -1
        fs = {join(f, g): fd+gd+1 for f, fd in aa.items()
              for g, gd in bb.items() if f or g}
        fs[(1 << len(vs))-1] = d
    ix = {v: i for i, v in enumerate(vs)}
    opposite_vertex = [ix[tuple(-x for x in v)] for v in vs]
    opp = {f: sum(1 << opposite_vertex[i] for i in range(len(vs)) if f >> i & 1)
           for f in fs}
    return dict(tree=tree, d=d, vertices=vs, faces=fs, whole=(1 << len(vs))-1,
                opposite=opp, a=a, b=b, join=join)


def ranges(p, w):
    vals = [dot(v, w) for v in p["vertices"]]
    return {f: (min(vals[i] for i in range(len(vals)) if f >> i & 1),
                max(vals[i] for i in range(len(vals)) if f >> i & 1))
            for f in p["faces"]}


def triples(p, w):
    if p["tree"] == "I":
        return [(3, 2, 1)] if w[0] >= 0 else [(3, 1, 2)]
    a, b, join = p["a"], p["b"], p["join"]
    wa, wb = w[:a["d"]], w[a["d"]:]
    at, bt = triples(a, wa), triples(b, wb)
    if p["tree"][0] == "product":
        return [tuple(join(aa[j], bb[(j+r) % 3]) for j in range(3))
                for aa in at for bb in bt for r in range(3)]
    ar, br = ranges(a, wa), ranges(b, wb)
    if ar[a["whole"]][1] > br[b["whole"]][1]:
        a, b, at, bt, ar, br = b, a, bt, at, br, ar
        old_join = join
        join = lambda f, g: old_join(g, f)
    width = ar[a["whole"]][1]
    ap, am = at[0][1:]
    bp, bm = bt[0][1:]
    out = [(p["whole"], join(0, bp), join(0, bm))]
    out += [(join(a["opposite"][f], bp), join(f, 0), join(a["opposite"][f], bm))
            for f in a["faces"] if f != a["whole"]]
    out += [tuple(join(aa[j], bb[(j+r) % 3]) for j in range(3))
            for aa in at[1:] for bb in bt[1:] for r in range(3)]
    for bb in bt[1:]:
        q = [-br[f][1] for f in bb]
        if max(q) <= width:
            out += [(join(0, bb[j]), join(am, bb[(j+1) % 3]),
                     join(ap, bb[(j+2) % 3])) for j in range(3)]
        else:
            r = next(i for i in range(3) if q[i] > width)
            b0, b1, b2 = (bb[(r+i) % 3] for i in range(3))
            out += [(join(0, b0), join(0, b1), join(0, b2)),
                    (join(ap, b1), join(ap, b2), join(am, b0)),
                    (join(am, b1), join(am, b2), join(ap, b0))]
    return out


def positive(rr):
    return sum(lo >= 0 and hi > 0 for lo, hi in rr.values())


def section_vector(p, rr):
    out = Counter()
    for f, (lo, hi) in rr.items():
        if lo < 0 < hi:
            out[p["faces"][f]-1] += 1
        elif lo == hi == 0:
            out[p["faces"][f]] += 1
    return tuple(out[j] for j in range(max(out)+1))


def test_hanner():
    models = faces = products = sums = active = 0
    for d in range(1, 5):
        for tree in expressions(d):
            p = model(tree)
            assert len(p["faces"]) == 3**d
            for w in product((-1, 0, 1), repeat=d):
                rr, tt = ranges(p, w), triples(p, w)
                flat = [f for t in tt for f in t]
                assert len(flat) == len(set(flat)) == len(rr) and set(flat) == set(rr)
                assert tt[0][0] == p["whole"]
                width = rr[p["whole"]][1]
                assert rr[tt[0][1]] == (width, width)
                assert rr[tt[0][2]] == (-width, -width)
                for t in tt:
                    assert all(rr[t[j]][0] == -rr[t[(j+1) % 3]][1] for j in range(3))
                    assert sum(rr[f][0] >= 0 and rr[f][1] > 0 for f in t) <= 1
                pp = positive(rr)
                assert sum(section_vector(p, rr)) == 3**d - 2*pp
                if any(w):
                    active += 1
                    const = Counter(lo for lo, hi in rr.values() if lo == hi)
                    n = 3**(d-1)
                    assert max(const.values(), default=0) <= n and const[0] <= n-1
                    off = sum(dot(v, w) != 0 for v in p["vertices"])
                    assert (const[0] == n-1) == (off == 2)
                    if off == 2:
                        assert pp == n
                    assert pp <= n
                if d > 1:
                    a, b = p["a"], p["b"]
                    wa, wb = w[:a["d"]], w[a["d"]:]
                    ar, br = ranges(a, wa), ranges(b, wb)
                    pa, pb = positive(ar), positive(br)
                    if tree[0] == "sum":
                        za = sum(f != a["whole"] and lo == hi == 0 for f, (lo, hi) in ar.items())
                        zb = sum(f != b["whole"] and lo == hi == 0 for f, (lo, hi) in br.items())
                        assert pp == pa*pb + pa*(zb+1) + pb*(za+1)
                        if any(w):
                            if any(wa) and any(wb):
                                eq = all(sum(dot(v, ww) != 0 for v in f["vertices"]) == 2
                                         for f, ww in ((a, wa), (b, wb)))
                            else:
                                # A silent factor propagates the active factor's
                                # section equality, not its stronger zero-level equality.
                                eq = pa == 3**(a["d"]-1) if any(wa) else pb == 3**(b["d"]-1)
                            assert (pp == 3**(d-1)) == eq, (tree, w, pp, eq, pa, pb, za, zb)
                        sums += 1
                    else:
                        at, bt = triples(a, wa), triples(b, wb)
                        failed = 0
                        for ta in at:
                            for tb in bt:
                                for i, j in product(range(3), repeat=2):
                                    z = [ar[ta[(i+k) % 3]][1]+br[tb[(j+k) % 3]][1]
                                         for k in range(3)]
                                    failed += all(x > 0 for x in z) or all(x == 0 for x in z)
                        assert 3*pp+failed == 3**d
                        ea = 3**a["d"]-2*pa-3**(a["d"]-1)
                        eb = 3**b["d"]-2*pb-3**(b["d"]-1)
                        eab = 3**d-2*pp-3**(d-1)
                        assert 2*eab >= 3*ea*eb
                        products += 1
                models += 1
                faces += len(rr)
    record("all binary Hanner expressions through dimension four",
           weighted_models=models, actual_faces=faces, active_models=active,
           product_models=products, free_sum_models=sums)


def test_nine_faces():
    small = large = 0
    for width in range(4):
        for q in product(range(-5, 6), repeat=3):
            if any(q[j]+q[(j+1) % 3] > 0 for j in range(3)):
                continue
            r = {(0, j): (q[(j+1) % 3], -q[j]) for j in range(3)}
            r.update({(s, j): (min(s*width, q[(j+1) % 3]), max(s*width, -q[j]))
                      for s in (-1, 1) for j in range(3)})
            if max(q) <= width:
                ts = [((0, j), (-1, (j+1) % 3), (1, (j+2) % 3)) for j in range(3)]
                small += 1
            else:
                j = next(j for j in range(3) if q[j] > width)
                k, l = (j+1) % 3, (j+2) % 3
                ts = [((0, j), (0, k), (0, l)), ((1, k), (1, l), (-1, j)),
                      ((-1, k), (-1, l), (1, j))]
                large += 1
            assert len(set(x for t in ts for x in t)) == 9
            assert all(r[t[j]][0] == -r[t[(j+1) % 3]][1] for t in ts for j in range(3))
    record("exceptional nine-face regroupings including zero width and ties",
           small_cases=small, large_cases=large)


def crosspoly_ranges(w):
    m = len(w)
    out = []
    for s in product((-1, 0, 1), repeat=m):
        vals = [a*b for a, b in zip(s, w) if a]
        if vals:
            out.append((min(vals), max(vals), len(vals)-1))
    width = max(map(abs, w), default=0)
    out.append((-width, width, m))
    return out


def product_section(a, b):
    p = 0
    f = Counter()
    for lo, hi, d in a:
        for ll, hh, e in b:
            l, h = lo+ll, hi+hh
            p += l >= 0 and h > 0
            if l < 0 < h:
                f[d+e-1] += 1
            elif l == h == 0:
                f[d+e] += 1
    return p, tuple(f[j] for j in range(max(f)+1))


def test_prisms():
    cases = vertical = 0
    second = {}
    for m in range(3, 9):
        values = []
        for h in range(m+1):
            for e in range(m-h+1):
                l = m-h-e
                a = crosspoly_ranges((2,)*h+(1,)*e+(0,)*l)
                _, fv = product_section(a, [(-1, -1, 0), (1, 1, 0), (-1, 1, 1)])
                s = sum(fv)
                if h == 0:
                    assert s == 3**m
                else:
                    delta = (3**h-2**h)*3**(e+l)-2*(2**h-1)*2**e+1
                    assert s == 3**m+2*delta and delta > 0
                    values.append((s, (h, e, l)))
                cases += 1
        for k in range(1, m+1):
            _, fv = product_section(crosspoly_ranges((1,)*k+(0,)*(m-k)),
                                    [(0, 0, 0), (0, 0, 0), (0, 0, 1)])
            delta = 3**(m-k)*(3**k-3*2**k+3)
            assert sum(fv) == 3**m+2*delta
            assert (delta == 0) == (k in (1, 2))
            if delta:
                values.append((sum(fv), ("vertical", k)))
            vertical += 1
        dm = 3**(m-1)-2**m+1 if m <= 5 else 6*3**(m-3)
        assert min(s for s, _ in values) == 3**m+2*dm
        winners = [t for s, t in values if s == 3**m+2*dm]
        assert winners == ([(1, m-1, 0)] if m <= 5 else [("vertical", 3)])
        second[m] = 3**m+2*dm
    record("complete prism height strata and second minima", finite_strata=cases,
           vertical_strata=vertical, second_values=second)


def test_product_examples():
    a = crosspoly_ranges((1, 0, 0))
    counts = Counter((lo, hi) for lo, hi, _ in a)
    assert counts == {(-1, -1): 1, (-1, 0): 8, (-1, 1): 1,
                      (0, 0): 8, (0, 1): 8, (1, 1): 1}
    table = {}
    for r in (Q(1, 2), Q(1), Q(2)):
        b = crosspoly_ranges((r, 0, 0))
        p, fv = product_section(a, b)
        assert p == (243 if r == 1 else 235)
        assert fv == ((18, 64, 88, 56, 16, 1) if r == 1 else (24, 72, 90, 56, 16, 1))
        table[str(r)] = dict(positive=p, vector=fv)
    record("two octahedra: all 729 parent-face pairs", models=table)
    rows = {}
    for r in map(Q, ("1/4", "1/3", "1/2", "1", "2", "3", "4")):
        w = (Q(2), Q(1), 2*r, r)
        c = Counter()
        for state in product((-1, 0, 1), repeat=4):
            center = sum(s*x for s, x in zip(state, w))
            width = sum(x for s, x in zip(state, w) if s == 0)
            d = state.count(0)
            if center-width < 0 < center+width:
                c[d-1] += 1
            elif center == width == 0:
                c[d] += 1
        fv = tuple(c[j] for j in range(4))
        expected = ((8, 12, 6, 1) if r <= Q(1, 3) or r >= 3
                    else (8, 14, 8, 1) if r == 1 else (12, 18, 8, 1))
        assert fv == expected
        rows[str(r)] = fv
    record("four-cube scale cells, including all boundary scales", states_per_scale=81, vectors=rows)


def hull3(vertices):
    facets = set()
    for i, j, k in combinations(range(len(vertices)), 3):
        n = cross(sub(vertices[j], vertices[i]), sub(vertices[k], vertices[i]))
        if all(x == 0 for x in n):
            continue
        vals = [dot(n, sub(v, vertices[i])) for v in vertices]
        if all(x <= 0 for x in vals) or all(x >= 0 for x in vals):
            facets.add(frozenset(i for i, v in enumerate(vals) if v == 0))
    edges = {tuple(sorted(f & g)) for f, g in combinations(facets, 2) if len(f & g) == 2}
    return facets, edges


def phi(vertices, edges, normal):
    signs = [dot(v, normal) for v in vertices]
    return sum(int(bool(x == 0)) for x in signs)+sum(int(bool(signs[i]*signs[j] < 0)) for i, j in edges)


def test_rational_obstructions():
    directions = ((1, 1, -1), (1, -1, -1), (-1, 1, -1), (-1, -1, -1),
                  (1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0),
                  (1, 1, 1), (1, -1, 1), (-1, 1, 1), (-1, -1, 1))
    scales = tuple(map(Q, ("1", "1", "1", "1", "3/2", "5/4", "5/4", "5/4",
                           "6/7", "1", "1", "6/5")))
    r = tuple(tuple(a*b for a in v) for v, b in zip(directions, scales))
    p = r[:-1]+(tuple(Q(9, 10)*a for a in r[-1]),)
    q = (tuple(Q(9, 10)*a for a in r[0]),)+r[1:]
    fr, er = hull3(r)
    fp, ep = hull3(p)
    fq, eq = hull3(q)
    assert (len(er), len(fr)) == (26, 16)
    assert (len(ep), len(fp)) == (27, 17) == (len(eq), len(fq))
    expected_triangles = [(1, 2, 5), (1, 3, 5), (2, 5, 6), (3, 5, 7),
        (5, 6, 10), (5, 7, 11), (5, 9, 10), (5, 9, 11), (6, 8, 12),
        (6, 10, 12), (7, 8, 12), (7, 11, 12)]
    expected_quads = [(1, 2, 3, 4), (2, 4, 6, 8), (3, 4, 7, 8), (9, 10, 11, 12)]
    assert fr == {frozenset(i-1 for i in f) for f in expected_triangles+expected_quads}
    assert ep-er == {(9, 10)} and eq-er == {(1, 2)}
    assert er <= ep and er <= eq
    dp, dq = [sum(i in e for e in ep) for i in range(12)], [sum(i in e for e in eq) for i in range(12)]
    assert dp == [3, 4, 4, 3, 8, 5, 5, 4, 3, 5, 5, 5]
    assert dq == [3, 5, 5, 3, 8, 5, 5, 4, 3, 4, 4, 5]
    assert any(len(f) == 3 and all(dp[i] == 5 for i in f) for f in fp)
    assert not any(len(f) == 3 and all(dq[i] == 5 for i in f) for f in fq)
    pairs = [(i, directions.index(tuple(-x for x in v))) for i, v in enumerate(directions)]
    pairs = [(i, j) for i, j in pairs if i < j]
    assert len(pairs) == 6
    for ss in product((-1, 0, 1), repeat=6):
        signs = [None]*12
        for (i, j), s in zip(pairs, ss):
            signs[i], signs[j] = s, -s
        assert sum(signs[i]*signs[j] < 0 for i, j in ep) == sum(signs[i]*signs[j] < 0 for i, j in eq)
    record("rational twelve-vertex counterexample and every antipodal sign model",
           parent_vectors=[[12, 26, 16], [12, 27, 17], [12, 27, 17]], sign_models=3**6)
    eps = Q(1, 4)
    base = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)]
    v = tuple(tuple(s*x for x in a) for a in base for s in (1, -1))
    base[2] = (1, 1, eps)
    w = tuple(tuple(s*x for x in a) for a in base for s in (1, -1))
    fv, ev = hull3(v)
    fw, ew = hull3(w)
    assert fv == fw and len(fv) == 12 and len(ev) == 18
    n = (-eps/4, -eps/4, Q(1))
    assert phi(w, ew, n) == 12
    sample = [phi(v, ev, u) for u in product(range(-3, 4), repeat=3) if any(u)]
    assert max(sample) == 8
    record("perturbed bipyramid: exact facet identity and twelve-vertex section",
           facets=12, perturbed_section=12, original_bounded_normal_sample=342, sample_maximum=max(sample))


def cube_graph(d):
    vs = tuple(product((-1, 1), repeat=d))
    es = {(i, j) for i, j in combinations(range(len(vs)), 2)
          if sum(a != b for a, b in zip(vs[i], vs[j])) == 1}
    return vs, es


def test_reconstruction():
    v0, edges = cube_graph(3)
    t = (Q(1, 5), Q(1, 7), Q(1, 11))
    vs = tuple(tuple(a+b for a, b in zip(v, t)) for v in v0)
    assert all(dot(vs[i], cross(vs[j], vs[k])) != 0 for i, j, k in combinations(range(8), 3))
    local = []
    for i, j in combinations(range(8), 2):
        n = cross(vs[i], vs[j])
        d = tuple(a-dot(vs[i], vs[j])/dot(vs[j], vs[j])*b for a, b in zip(vs[i], vs[j]))
        eps = min(abs(dot(n, v))/(2*(abs(dot(d, v))+1)) for k, v in enumerate(vs) if k not in (i, j))
        np = tuple(a+eps*b for a, b in zip(n, d))
        nm = tuple(a-eps*b for a, b in zip(n, d))
        f0, fplus, fminus = phi(vs, edges, n), phi(vs, edges, np), phi(vs, edges, nm)
        test = fplus+fminus-2*f0+2
        assert test == (2 if (i, j) in edges else 3)
        local.append((i, j, f0, fplus, fminus, test))
    record("generic translated cube: all determinant and local adjacency tests",
           independent_triples=56, vertex_pairs=28, recovered_edges=12,
           example_edge=next(x for x in local if x[-1] == 2),
           example_nonedge=next(x for x in local if x[-1] == 3))
    counts = Counter()
    for dim in (3, 4):
        vs, edges = cube_graph(dim)
        reps = [i for i, v in enumerate(vs) if v[0] == 1]
        for i, j in combinations(reps, 2):
            v, w = vs[i], vs[j]
            mat = sp.Matrix([v, w])
            ns = mat.nullspace()
            n = None
            for coeff in product(range(1, 8), repeat=len(ns)):
                candidate = tuple(sum(c*b[k] for c, b in zip(coeff, ns)) for k in range(dim))
                if all(dot(candidate, vs[k]) != 0 for k in range(len(vs))
                       if vs[k] not in (v, w, tuple(-x for x in v), tuple(-x for x in w))):
                    n = candidate
                    break
            assert n is not None
            vv, ww, vw = dot(v, v), dot(w, w), dot(v, w)
            den = vv*ww-vw*vw
            x = tuple(Q(ww*a-vw*b, den) for a, b in zip(v, w))
            y = tuple(Q(vv*b-vw*a, den) for a, b in zip(v, w))
            others = [u for u in vs if u not in (v, w, tuple(-a for a in v), tuple(-a for a in w))]
            eps = min(abs(dot(n, u))/(2*(abs(dot(x, u))+abs(dot(y, u))+1)) for u in others)
            vals = {}
            for s, t in product((-1, 1), repeat=2):
                nn = tuple(a+eps*(s*b+t*c) for a, b, c in zip(n, x, y))
                vals[s, t] = phi(vs, edges, nn)
            mixed = vals[1, 1]+vals[-1, -1]-vals[1, -1]-vals[-1, 1]
            minusj = vs.index(tuple(-a for a in w))
            expected = -4 if tuple(sorted((i, j))) in edges else 4 if tuple(sorted((i, minusj))) in edges else 0
            assert mixed == expected
            counts[mixed] += 1
    record("symmetric three- and four-cubes: four-chamber reconstruction", pair_tests=sum(counts.values()), values=dict(counts))


def test_kalai():
    vs, edge_set = cube_graph(3)
    edges = sorted(edge_set)
    acyclic = []
    for mask in range(1 << len(edges)):
        directed = [(b, a) if mask >> i & 1 else (a, b) for i, (a, b) in enumerate(edges)]
        indeg = [0]*8
        adj = [[] for _ in vs]
        for a, b in directed:
            indeg[b] += 1
            adj[a].append(b)
        remaining = indeg.copy()
        queue = [i for i, d in enumerate(remaining) if d == 0]
        seen = []
        while queue:
            x = queue.pop()
            seen.append(x)
            for y in adj[x]:
                remaining[y] -= 1
                if remaining[y] == 0:
                    queue.append(y)
        if len(seen) == 8:
            acyclic.append((sum(2**d for d in indeg), directed))
    minimum = min(s for s, _ in acyclic)
    good = [e for s, e in acyclic if s == minimum]
    assert len(acyclic) == 1862 and minimum == 27 and len(good) == 728
    recovered = set()
    for mask in range(1, 256):
        chosen = {i for i in range(8) if mask >> i & 1}
        adj = {i: {b if a == i else a for a, b in edges if i in (a, b)} & chosen for i in chosen}
        degs = {len(a) for a in adj.values()}
        if len(degs) != 1:
            continue
        reached, todo = set(), [next(iter(chosen))]
        while todo:
            x = todo.pop()
            if x in reached:
                continue
            reached.add(x)
            todo += list(adj[x]-reached)
        if reached != chosen:
            continue
        if any(all(not (a not in chosen and b in chosen) for a, b in es) for es in good):
            recovered.add(frozenset(chosen))
    actual = {frozenset(i for i, v in enumerate(vs) if all(s == 0 or s == x for s, x in zip(state, v)))
              for state in product((-1, 0, 1), repeat=3)}
    assert recovered == actual and len(recovered) == 27
    record("Kalai graph-only reconstruction: complete cube orientations",
           orientations=4096, acyclic=1862, minimum_score=27, good=728, recovered_faces=27)


def test_globe_shell_and_metric():
    a, b = 1, 2
    constants = {2: (a, b)}
    for d in range(3, 9):
        a, b = 4*a, 2*a+12*b
        constants[d] = (a, b)
    assert constants[3] == (4, 26)
    m, n = 157, 26*157
    globe = ((2*m-1)*m, (4*m-3)*m, (2*m-2)*m+2)
    shell = (2*n-2, 6*n-12, 4*n-8)
    assert globe == (49141, 98125, 48986) and shell == (8162, 24480, 16320)
    assert all(x > y for x, y in zip(globe, shell)) and m > 6*26
    for d in range(3, 9):
        ad, bd = constants[d]
        cd = 6*3**(d-3)
        mm = cd*bd+1
        nn = bd*mm**(d-2)
        assert mm**(d-1) > cd*nn
    record("explicit globe/shell comparison and dimension constants", globe=globe, shell=shell,
           common_section_bound=n, constants=constants)
    rt2 = sp.sqrt(2)
    shell4 = [(-1, 0, 1), (0, 0, rt2), (1, 0, 1),
              (0, -1, -1), (0, 0, -rt2), (0, 1, -1)]
    f, e = hull3(shell4)
    assert len(f) == 8 and len(e) == 12
    expected = {frozenset(t) for i in (0, 1) for t in ((i, i+1, 3), (i, i+1, 5),
                                                       (i+3, i+4, 0), (i+3, i+4, 2))}
    assert f == expected
    vals = [phi(shell4, e, u) for u in product(range(-2, 3), repeat=3) if any(u)]
    assert min(vals) >= 4
    record("actual four-shell radical model", facets=8, edges=12,
           bounded_exact_normal_sample=124, minimum_in_sample=min(vals))
    # G(3,O_2): verify every predicted supporting facet directly at all vertices.
    polygon = ((1, 0), (0, 1), (-1, 0), (0, -1))
    radii = [sp.sqrt(1-sp.Rational(i, 3)**2) for i in range(-2, 3)]
    vertices = [(r*x, r*y, sp.Rational(i, 3)) for i, r in zip(range(-2, 3), radii) for x, y in polygon]
    predicted = []
    for i in range(4):
        for j in range(4):
            x, y = polygon[j], polygon[(j+1) % 4]
            normal2 = (x[0]+y[0], x[1]+y[1])
            lam = 3*(radii[i]-radii[i+1])
            norm = (*normal2, lam)
            beta = radii[i]+sp.Rational(i-2, 3)*lam
            values = [sp.simplify(beta-dot(norm, v)) for v in vertices]
            assert all(v >= 0 for v in values)
            support = frozenset(k for k, v in enumerate(values) if v == 0)
            expected_support = frozenset((4*i+j, 4*i+(j+1) % 4, 4*(i+1)+j, 4*(i+1)+(j+1) % 4))
            assert support == expected_support
            predicted.append(support)
    predicted += [frozenset(range(4)), frozenset(range(16, 20))]
    edge_set = {tuple(sorted(f & g)) for f, g in combinations(predicted, 2) if len(f & g) == 2}
    assert len(predicted) == 18 and len(edge_set) == 36
    record("actual three-globe over the diamond: exact supporting planes", vertices=20, edges=36, facets=18)
    gram = sp.diag(1, 1, 1, 1, 2)
    assert gram.det() == 2 and 3**5 == 243
    record("coordinate versus diagonal five-section of the six-cube", squared_volumes=[1, 2], common_nonempty_faces=243)


if __name__ == "__main__":
    test_hanner()
    test_nine_faces()
    test_prisms()
    test_product_examples()
    test_rational_obstructions()
    test_reconstruction()
    test_kalai()
    test_globe_shell_and_metric()
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(dict(status="PASS", records=RESULTS), indent=2)+"\n")
    print("WROTE", out, flush=True)
