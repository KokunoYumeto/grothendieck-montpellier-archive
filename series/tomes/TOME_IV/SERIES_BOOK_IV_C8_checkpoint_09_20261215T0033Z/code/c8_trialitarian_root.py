#!/usr/bin/env python3
"""Independent finite control for C8 Originals 385--389.

Written from root_independent_384_389.tex. No author control or result was
opened. Exact finite verification supplements, and does not replace, the
arbitrary-set proofs. Every candidate graph is checked from its edge set.
"""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import time


def utc():
    return datetime.now(timezone.utc).isoformat()


def relations(xs, delta):
    return {(a, b): {(d[a], d[b]) for d in delta}
            for a in range(3) for b in range(3) if a != b}


def data_conditions(xs, delta):
    r = relations(xs, delta)
    ci = all(len(r[a, b]) == len(delta) for a, b in combinations(range(3), 2))
    ce = all((s ^ 1, t) not in pairs for pairs in r.values() for s, t in pairs)
    ck = all(d in delta for d in product(*xs)
             if all((d[a], d[b]) in r[a, b] for a, b in combinations(range(3), 2)))
    cv = all(sum((s, t) in r[a, b] for s in (2 * i, 2 * i + 1)) == 1
             for a in range(3) for b in range(3) if a != b
             for i in range(len(xs[a]) // 2) for t in xs[b])
    return dict(I=ci, E=ce, K=ck, V=cv)


def graph(xs, delta):
    base = tuple((-1, a) for a in range(3))
    verts = base + tuple((a, s) for a in range(3) for s in xs[a])
    edges = {frozenset(e) for e in combinations(base, 2)}
    for a in range(3):
        for s in xs[a]:
            edges.add(frozenset((base[a], (a, s))))
            edges.add(frozenset(((a, s), (a, s ^ 1))))
    r = relations(xs, delta)
    for a, b in combinations(range(3), 2):
        for s, t in r[a, b]:
            edges.add(frozenset(((a, s), (b, t))))
    triangles = [frozenset(t) for t in combinations(verts, 3)
                 if all(frozenset(e) in edges for e in combinations(t, 2))]
    edge_triangles = Counter(frozenset(e) for t in triangles
                             for e in combinations(t, 2))
    u1 = all(edge_triangles[e] == 1 for e in edges)
    u2 = all(sum(frozenset((v, x)) in edges for x in t) == 1
             for t in triangles for v in verts if v not in t)
    degrees = Counter(sum(frozenset((v, w)) in edges for w in verts if w != v)
                      for v in verts)
    return dict(vertices=len(verts), edges=len(edges), triangles=len(triangles),
                U1=u1, U2=u2, degrees=dict(sorted(degrees.items())),
                max_triangles_on_edge=max(edge_triangles.values(), default=0))


def lift_control(c, bits):
    # Gamma is the addition-table net; Z is Gamma x C2.
    # q0(i,j,e)=(i,e), q1=(j,e+u_ij), q2=(i+j,e+v_ij).
    u, v = bits[:c*c], bits[c*c:]
    gamma = tuple(product(range(c), repeat=2))
    zset = tuple(product(gamma, range(2)))

    def q(z, a):
        (i, j), e = z
        n = i*c+j
        return (2*i+e, 2*j+(e ^ u[n]), 2*((i+j) % c)+(e ^ v[n]))[a]

    xs = tuple(tuple(range(2*c)) for _ in range(3))
    delta = {tuple(q(z, a) for a in range(3)) for z in zset}
    assert len(delta) == 2*c*c
    cond = data_conditions(xs, delta)
    assert cond["I"] and cond["E"] and cond["V"]
    # Check the canonical pullback maps and every transition cocycle.
    maps = [{z: (z[0], q(z, a)) for z in zset} for a in range(3)]
    inv = [{y: z for z, y in m.items()} for m in maps]
    assert all(len(k) == len(zset) for k in inv)
    for z in zset:
        for a, b, d in product(range(3), repeat=3):
            y = maps[a][z]
            via_b = maps[b][inv[a][y]]
            via_d = maps[d][inv[b][via_b]]
            direct = maps[d][inv[a][y]]
            assert via_d == direct
    g = graph(xs, delta)
    assert (g["U1"] and g["U2"]) == cond["K"]
    if cond["K"]:
        assert g["vertices"] == 3+6*c
        assert g["triangles"] == (1+c)*(1+2*c)
        assert g["edges"] == 3*g["triangles"]
        assert g["degrees"] == {2+2*c: 3+6*c}
    return cond, g


def main():
    started = utc()
    tick = time.monotonic()
    results = {}
    xs = (tuple(range(2)),)*3
    d = {(0, 0, 0), (1, 0, 1)}
    cond, g = data_conditions(xs, d), graph(xs, d)
    assert cond == dict(I=True, E=False, K=True, V=False)
    assert not g["U1"]
    results["I_and_K_without_E"] = dict(conditions=cond, graph=g,
                                       delta=sorted(d))
    xs = (tuple(range(4)),)*3
    d = {(0, 0, 2), (0, 2, 0), (2, 0, 0)}
    cond, g = data_conditions(xs, d), graph(xs, d)
    assert cond == dict(I=True, E=True, K=False, V=False)
    assert not g["U1"]
    results["I_and_E_without_K"] = dict(conditions=cond, graph=g,
                                       delta=sorted(d))
    results["windmills"] = []
    for m in (0, 1, 2, 4):
        xs = (tuple(range(2*m)), (), ())
        cond, g = data_conditions(xs, set()), graph(xs, set())
        assert all(cond.values()) and g["U1"] and g["U2"]
        assert (g["vertices"], g["edges"], g["triangles"]) == (3+2*m, 3*(m+1), m+1)
        results["windmills"].append(dict(extra_triangles=m, graph=g))
    results["small_lifted_diagrams"] = []
    for c in (1, 2):
        total, passing, failing = 0, 0, 0
        first_pass = first_fail = None
        for bits in product(range(2), repeat=2*c*c):
            cond, g = lift_control(c, bits)
            total += 1
            if cond["K"]:
                passing += 1
                if first_pass is None:
                    first_pass = dict(bits=bits, graph=g)
            else:
                failing += 1
                if first_fail is None:
                    first_fail = dict(bits=bits, graph=g)
        assert passing > 0
        if c == 2:
            assert failing > 0
        results["small_lifted_diagrams"].append(
            dict(quotient_order=c, tested=total, satisfying_K=passing,
                 violating_K=failing, first_pass=first_pass, first_fail=first_fail))
    result = {
        "author": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; Tome IV / C8 / root",
        "started_at_utc": started, "finished_at_utc": utc(),
        "elapsed_seconds": time.monotonic()-tick,
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "all_assertions_passed": True,
        "scope": "Explicit missing-hypothesis counterexamples; finite windmills; all phase lifts of the cyclic quotient nets of orders1 and2, including direct graph axioms, cardinalities, pullback bijections and all transition cocycles.",
        "limitations": "No enumeration of arbitrary graphs, no classification for other orders, no infinite-set conclusion from this program.",
        "results": results
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
