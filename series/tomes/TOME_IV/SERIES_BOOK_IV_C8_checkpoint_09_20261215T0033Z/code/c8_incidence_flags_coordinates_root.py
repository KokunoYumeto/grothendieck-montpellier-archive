#!/usr/bin/env python3
"""Exact control of C8 Originals396,397,399, written from root's fixed proof.
No matching author396--400 code or results were opened. Earlier391 controls'
result paragraph was visible after the root392--394 proof was fixed.
The full groups and the36-member Kneser catalogue are admitted earlier inputs;
the program reconstructs their actions independently from coordinates.
"""
from itertools import combinations, permutations, product
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import time


def utc():
    return datetime.now(timezone.utc).isoformat()


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def closure(gens, n):
    identity = tuple(range(n))
    found = {identity}
    todo = deque([identity])
    while todo:
        p = todo.popleft()
        for g in gens:
            h = compose(g, p)
            if h not in found:
                found.add(h)
                todo.append(h)
    return found


def graph(verts, adjacent):
    neighbors = [{j for j, y in enumerate(verts)
                  if i != j and adjacent(x, y)} for i, x in enumerate(verts)]
    triangles = [tuple(t) for t in combinations(range(len(verts)), 3)
                 if all(j in neighbors[i] for i, j in combinations(t, 2))]
    return dict(vertices=verts, index={v:i for i,v in enumerate(verts)},
                neighbors=neighbors, triangles=triangles)


def preserves(p, m):
    return all({p[j] for j in ns} == m["neighbors"][p[i]]
               for i, ns in enumerate(m["neighbors"]))


def canonical(t, m):
    n = len(m["vertices"])
    ns = m["neighbors"]
    p = list(range(n))
    for x in range(n):
        if x in t:
            continue
        projection = set(t) & ns[x]
        assert len(projection) == 1
        a = next(iter(projection))
        mate = ns[x] & ns[a]
        assert len(mate) == 1
        p[x] = next(iter(mate))
    p = tuple(p)
    assert compose(p, p) == tuple(range(n)) and preserves(p, m)
    return p


def image(subset, p):
    return tuple(sorted(p[i] for i in subset))


def all_grids(m):
    ns = m["neighbors"]
    n = len(ns)
    grids = set()
    squares = 0
    for c in combinations(range(n), 4):
        cs = set(c)
        if any(len(ns[x] & cs) != 2 for x in c):
            continue
        squares += 1
        a = c[0]
        b = min(ns[a] & cs)
        d = next(iter((ns[a] & cs)-{b}))
        e = next(iter(cs-{a,b,d}))
        cyc = (a,b,e,d)
        side_points = []
        for i in range(4):
            common = ns[cyc[i]] & ns[cyc[(i+1)%4]]
            assert len(common) == 1
            side_points.append(next(iter(common)))
        center = ns[side_points[0]] & ns[side_points[2]]
        assert len(center) == 1
        grid = tuple(sorted(cs | set(side_points) | center))
        assert len(grid) == 9
        gs = set(grid)
        assert all(len(ns[x] & gs) == 4 for x in grid)
        assert sum(set(t) <= gs for t in m["triangles"]) == 6
        grids.add(grid)
    return squares, grids


def make_models():
    models = []
    m = graph(tuple(range(3)), lambda x,y: True)
    m["group"] = set(permutations(range(3)))
    models.append(m)
    vv = tuple(product(range(3), repeat=2))
    m = graph(vv, lambda x,y: (x[0] == y[0]) != (x[1] == y[1]))
    gg = set()
    for p,q in product(permutations(range(3)), repeat=2):
        for swap in (False, True):
            gg.add(tuple(m["index"][(q[y],p[x]) if swap else (p[x],q[y])]
                         for x,y in vv))
    m["group"] = gg
    models.append(m)
    vv = tuple(combinations(range(1,7), 2))
    m = graph(vv, lambda x,y: not set(x)&set(y))
    m["group"] = {tuple(m["index"][tuple(sorted((p[i-1],p[j-1])))]
                       for i,j in vv) for p in permutations(range(1,7))}
    models.append(m)
    names = []
    vectors = []
    for i in range(1,7):
        names.append(("E",i))
        vectors.append((0,)+tuple(int(j==i) for j in range(1,7)))
    for i,j in combinations(range(1,7),2):
        names.append(("L",i,j))
        vectors.append((1,)+tuple(-int(k in (i,j)) for k in range(1,7)))
    for i in range(1,7):
        names.append(("Q",i))
        vectors.append((2,)+tuple(-int(j!=i) for j in range(1,7)))
    def dot(x,y):
        return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
    vi = {v:i for i,v in enumerate(vectors)}
    m = graph(tuple(names), lambda x,y: dot(vectors[names.index(x)],
                                           vectors[names.index(y)]) == 1)
    gens = []
    for k in range(1,6):
        pp = []
        for v in vectors:
            w = list(v)
            w[k],w[k+1] = w[k+1],w[k]
            pp.append(vi[tuple(w)])
        gens.append(tuple(pp))
    alpha = (1,-1,-1,-1,0,0,0)
    gens.append(tuple(vi[tuple(a+dot(v,alpha)*b for a,b in zip(v,alpha))]
                      for v in vectors))
    assert all(preserves(g,m) for g in gens)
    m["group"] = closure(gens,27)
    m["generators"] = gens
    models.append(m)
    return models


def coordinate_checks(m, q):
    ns,tri = m["neighbors"],m["triangles"]
    n = len(ns)
    expected_kernel = {1:1,2:1,4:2}[q]
    expected_image = {1:4,2:4,4:16}[q]
    expected_fibre = {1:1,2:2,4:1}[q]
    all_cases = []
    for a in range(n):
        incident = [t for t in tri if a in t]
        pairs = [tuple(x for x in t if x != a) for t in incident]
        r = len(pairs)
        assert r == q+1
        syms = [canonical(t,m) for t in incident]
        assert all(compose(p,z) == compose(z,p) for p,z in combinations(syms,2))
        yy = [y for y in range(n) if y != a and y not in ns[a]]
        assert len(yy) == 4*q
        coords = {}
        for y in yy:
            bits = []
            for pair in pairs:
                hit = set(pair) & ns[y]
                assert len(hit) == 1
                bits.append(pair.index(next(iter(hit))))
            coords[y] = tuple(bits)
        fibres = Counter(coords.values())
        assert len(fibres) == expected_image
        assert set(fibres.values()) == {expected_fibre}
        if r % 2:
            assert len({sum(v)%2 for v in fibres}) == 1
        identity = tuple(range(n))
        graph_kernel,coordinate_kernel = [],[]
        induced = set()
        for bits in product(range(2),repeat=r):
            p = identity
            for b,s in zip(bits,syms):
                if b:
                    p = compose(s,p)
            eta = sum(bits)%2
            uu = tuple(b^eta for b in bits)
            if p == identity:
                graph_kernel.append(bits)
            if not any(uu):
                coordinate_kernel.append(bits)
            for y in yy:
                assert coords[p[y]] == tuple(v^u for v,u in zip(coords[y],uu))
            induced.add(tuple(p[y] for y in yy))
        assert len(graph_kernel) == expected_kernel
        assert len(coordinate_kernel) == (1 if r%2==0 else 2)
        assert len(induced) == len(yy)
        assert len({p[0] for p in induced}) == len(yy)
        all_cases.append(dict(vertex=a, image=expected_image,
                              fibre=expected_fibre,
                              graph_kernel=graph_kernel,
                              coordinate_kernel=coordinate_kernel))
    return all_cases


def d4_check(m):
    ix = m["index"]
    base = (ix[("E",1)],ix[("L",1,2)],ix[("Q",2)])
    names = {}
    names[base[0]] = ("a",())
    names[base[1]] = ("b",())
    names[base[2]] = ("c",())
    jj = list(range(3,7))
    for k,j in enumerate(jj):
        v = tuple(2*int(i==k) for i in range(4))
        names[ix[("Q",j)]] = ("A",v)
        names[ix[("L",1,j)]] = ("A",tuple(-x for x in v))
        v = tuple(-1 if i==k else 1 for i in range(4))
        names[ix[("E",j)]] = ("C",v)
        names[ix[("L",2,j)]] = ("C",tuple(-x for x in v))
    names[ix[("E",2)]] = ("B",(1,1,1,1))
    names[ix[("Q",1)]] = ("B",(-1,-1,-1,-1))
    for i,j in combinations(jj,2):
        names[ix[("L",i,j)]] = ("B",tuple(1 if k in (i,j) else -1 for k in jj))
    assert len(set(names.values())) == 27
    reverse = {v:i for i,v in names.items()}
    S = ((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))
    def hh(v):
        w = tuple(sum(x*y for x,y in zip(row,v)) for row in S)
        assert all(x%2 == 0 for x in w)
        return tuple(x//2 for x in w)
    def rr(v):
        return (-v[0],)+v[1:]
    rp,sp = [],[]
    for i in range(27):
        typ,v = names[i]
        if typ in ("a","b","c"):
            rt = {"a":"a","b":"c","c":"b"}[typ]
            st = {"a":"b","b":"a","c":"c"}[typ]
            rp.append(reverse[(rt,())])
            sp.append(reverse[(st,())])
        else:
            rt = {"A":"A","B":"C","C":"B"}[typ]
            st = {"A":"B","B":"A","C":"C"}[typ]
            rp.append(reverse[(rt,rr(v))])
            w = hh(v)
            if typ in ("A","B"):
                w = tuple(-x for x in w)
            sp.append(reverse[(st,w)])
    rp,sp = tuple(rp),tuple(sp)
    identity = tuple(range(27))
    assert preserves(rp,m) and preserves(sp,m)
    assert compose(rp,rp) == compose(sp,sp) == identity
    sr = compose(sp,rp)
    assert compose(compose(sr,sr),sr) == identity
    signed = set()
    for p in permutations(range(4)):
        for signs in product((-1,1),repeat=4):
            if signs.count(-1)%2:
                continue
            pp = []
            for i in range(27):
                typ,v = names[i]
                if not v:
                    pp.append(i)
                    continue
                w = [0]*4
                for k in range(4):
                    w[p[k]] = signs[k]*v[k]
                pp.append(reverse[(typ,tuple(w))])
            signed.add(tuple(pp))
    pointwise = {p for p in m["group"] if all(p[i]==i for i in base)}
    setwise = {p for p in m["group"] if image(base,p) == tuple(sorted(base))}
    assert len(signed) == 192 and signed == pointwise
    triality = closure((rp,sp),27)
    assert len(triality) == 6 and signed & triality == {identity}
    combined = {compose(p,q) for p in signed for q in triality}
    assert len(combined) == 1152 and combined == setwise
    # Exact rational matrix identities independent of their permutation actions.
    H = [[Fraction(x,2) for x in row] for row in S]
    R = [[Fraction((-1 if i==0 else 1) if i==j else 0)
          for j in range(4)] for i in range(4)]
    def mul(A,B):
        return [[sum(A[i][k]*B[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    I = [[Fraction(int(i==j)) for j in range(4)] for i in range(4)]
    HR = mul(H,R)
    assert mul(H,H) == I and mul(mul(HR,HR),HR) == I
    return dict(pointwise_order=192,setwise_order=1152,split_subgroup_order=6,
                coordinate_map={str(i):names[i] for i in range(27)},
                split_generators=[rp,sp])


def main():
    start = utc()
    tick = time.monotonic()
    models = make_models()
    assert [len(m["group"]) for m in models] == [6,72,720,51840]
    image_counts = [[0]*4 for _ in range(4)]
    pointwise = [[None]*4 for _ in range(4)]
    setwise = [[None]*4 for _ in range(4)]
    records = []
    model_images = []
    for g,m in enumerate(models):
        squares,grids = all_grids(m)
        images = [set(m["triangles"]),grids,set(),{tuple(range(len(m["vertices"])))}]
        if g == 0:
            images[3] = set()
            images[0] = {tuple(range(3))}
        if g == 1:
            images[3] = set()
        if g == 2:
            images[2] = {tuple(range(15))}
            images[3] = set()
        if g == 3:
            ref = tuple(m["index"][("L",i,j)] for i,j in combinations(range(1,7),2))
            images[2] = {image(ref,p) for p in m["group"]}
            assert len(images[2]) == 36
        model_images.append(images)
        for b,ss in enumerate(images):
            image_counts[b][g] = len(ss)
            if not ss:
                continue
            ref = min(ss)
            orbit = {image(ref,p) for p in m["group"]}
            assert orbit == ss
            hs = [p for p in m["group"] if image(ref,p) == ref]
            ks = [p for p in hs if all(p[x] == x for x in ref)]
            setwise[b][g],pointwise[b][g] = len(hs),len(ks)
            assert len(m["group"]) == len(ss)*len(hs)
            assert len(hs) == len(models[b]["group"])*len(ks)
        records.append(dict(vertices=len(m["vertices"]),group=len(m["group"]),
                            triangles=len(m["triangles"]),squares=squares,grids=len(grids)))
    assert image_counts == [[1,6,15,45],[0,1,10,120],[0,0,1,36],[0,0,0,1]]
    embedding_counts = [[len(models[b]["group"])*v for v in row]
                        for b,row in enumerate(image_counts)]
    assert embedding_counts == [[6,36,90,270],[0,72,720,8640],
                                [0,0,720,25920],[0,0,0,51840]]
    assert pointwise == [[1,2,8,192],[None,1,1,6],[None,None,1,2],[None,None,None,1]]
    assert setwise == [[6,12,48,1152],[None,72,72,432],[None,None,720,1440],
                      [None,None,None,51840]]
    flags = {}
    for ambient in (2,3):
        m = models[ambient]
        if ambient == 2:
            idx = lambda i,j:m["index"][tuple(sorted((i,j)))]
        else:
            idx = lambda i,j:m["index"][("L",)+tuple(sorted((i,j)))]
        tt = tuple(sorted((idx(1,4),idx(2,5),idx(3,6))))
        xx = tuple(sorted(idx(i,j) for i in (1,2,3) for j in (4,5,6)))
        kk = tuple(sorted(idx(i,j) for i,j in combinations(range(1,7),2)))
        choices = [("triangle_grid", (tt,xx))]
        if ambient == 3:
            choices += [("triangle_kneser",(tt,kk)),("grid_kneser",(xx,kk)),
                        ("complete",(tt,xx,kk))]
        for name,sets in choices:
            hh = [p for p in m["group"] if all(image(s,p)==s for s in sets)]
            flags[f"{ambient}_{name}"] = len(hh)
    assert flags == {"2_triangle_grid":12,"3_triangle_grid":72,
                     "3_triangle_kneser":96,"3_grid_kneser":144,"3_complete":24}
    coord = {str(q):coordinate_checks(models[i],q)
             for i,q in ((1,1),(2,2),(3,4))}
    d4 = d4_check(models[3])
    full_hash = hashlib.sha256(b"".join(bytes(p) for p in sorted(models[3]["group"]))).hexdigest()
    result = dict(author="GPT-6 Astra (OpenAI), ChatGPT Pro mode; Tome IV / C8 / root",
                  started_at_utc=start,finished_at_utc=utc(),
                  elapsed_seconds=time.monotonic()-tick,
                  program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  all_assertions_passed=True,
                  graph_records=records,image_counts=image_counts,
                  embedding_counts=embedding_counts,pointwise_orders=pointwise,
                  setwise_orders=setwise,flag_stabilizer_orders=flags,
                  coordinate_checks=coord,d4_triality=d4,
                  generated_W_sorted_permutation_sha256=full_hash,
                  W_generators=models[3]["generators"],
                  scope="All four concrete models; every square and canonical grid; the admitted Kneser orbit; generated full groups and exact image/embedding stabilizers; five strict flag types; binary maps at every vertex; explicit D4 coordinate model and split S3 action.",
                  limitations="No classification of arbitrary finite or infinite quadrangles is inferred from this control; general proofs and earlier admitted catalogues remain necessary.")
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in
                     ("coordinate_checks","d4_triality","W_generators")},ensure_ascii=False))


if __name__ == "__main__":
    main()
