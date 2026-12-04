"""Independent finite checks for unit 018; no writer certificate is imported.

Construct circle maps from signed edge walks, and doubled polygon flags from
their incidence sets. These finite checks supplement the separately read
topological proofs; they are not proofs of the general extension theorem.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


def circle(p):
    flags = [(e, k) for e in range(p) for k in (0, 1)]
    s0 = {(e, k): (e, 1-k) for e, k in flags}
    s1 = {(e, k): ((e-1) % p, 1) if k == 0 else ((e+1) % p, 0)
          for e, k in flags}
    return flags, (s0, s1)


def walk(p, q, signs):
    assert len(signs) == p and sum(signs) % q == 0
    src, ss = circle(p)
    dst, tt = circle(q)
    vertex = 0
    phi = {}
    for e, sign in enumerate(signs):
        edge = vertex if sign == 1 else (vertex-1) % q
        first = 0 if sign == 1 else 1
        phi[e, 0] = edge, first
        phi[e, 1] = edge, 1-first
        vertex = (vertex+sign) % q
    assert vertex == 0
    assert all(phi[ss[0][f]] == tt[0][phi[f]] for f in src)
    bad = [f for f in src if phi[ss[1][f]] != tt[1][phi[f]]]
    turns = [i for i in range(p) if signs[i-1] != signs[i]]
    assert len(bad) == 2*len(turns)
    assert (not bad) == (len(set(signs)) == 1)
    return {"degree": sum(signs)//q, "top_defects": len(bad),
            "turn_vertices": turns,
            "target_flag_fibres": sorted(Counter(phi.values()).values())}


def doubled(p):
    flags = [(e, k, f) for e in range(p) for k in (0, 1) for f in (0, 1)]
    perm = [
        {(e,k,f): (e,1-k,f) for e,k,f in flags},
        {(e,k,f): ((e-1)%p,1,f) if k == 0 else ((e+1)%p,0,f)
         for e,k,f in flags},
        {(e,k,f): (e,k,1-f) for e,k,f in flags},
    ]
    for a in perm:
        assert all(a[a[x]] == x and a[x] != x for x in flags)
    assert all(perm[0][perm[2][x]] == perm[2][perm[0][x]] for x in flags)
    return flags, perm


def orbit(start, permutations):
    reached = {start}
    todo = [start]
    while todo:
        x = todo.pop()
        for a in permutations:
            y = a[x]
            if y not in reached:
                reached.add(y)
                todo.append(y)
    return reached


report = {"status": "PASS", "scope": "Independent finite and rational certificates"}
report["specified_fold"] = walk(6, 3, (1,1,1,-1,-1,-1))
assert report["specified_fold"]["turn_vertices"] == [0,3]
assert report["specified_fold"]["top_defects"] == 4
assert report["specified_fold"]["degree"] == 0
assert report["specified_fold"]["target_flag_fibres"] == [2]*6
walk_count = 0
for q in range(3, 6):
    for p in range(3, 10):
        for signs in product((-1, 1), repeat=p):
            if sum(signs) % q == 0:
                walk(p, q, signs)
                walk_count += 1
report["all_closed_walks"] = {"source_edges": [3,9], "target_edges": [3,5],
                              "number_checked": walk_count}

polygon_count = 0
for q in range(3, 8):
    dst, tp = doubled(q)
    for degree in range(1, 5):
        p = degree*q
        src, sp = doubled(p)
        phi = {x: (x[0]%q,x[1],x[2]) for x in src}
        assert all(phi[sp[i][x]] == tp[i][phi[x]] for i in range(3) for x in src)
        for f in (0, 1):
            P = orbit((0,0,f), sp[:2])
            P1 = orbit((0,0,f), tp[:2])
            assert len(P) == 2*p and len(P1) == 2*q
            fibres = Counter(phi[x] for x in P)
            assert set(fibres) == P1 and set(fibres.values()) == {degree}
            assert (len(P) == len(P1)) == (degree == 1)
        polygon_count += 1
report["doubled_polygon_reductions"] = polygon_count

# A genuine degree-two morphism may forget components while remaining
# bijective on each normalized-cell orbit. This checks that the condition
# used in the theorem is not global injectivity of the flag function.
base, perm = doubled(3)
disjoint = [(copy, x) for copy in (0,1) for x in base]
lifted = [{(copy,x):(copy,a[x]) for copy,x in disjoint} for a in perm]
forget = {x:x[1] for x in disjoint}
for x in disjoint:
    P = orbit(x, lifted[:2])
    assert len({forget[y] for y in P}) == len(P) == 6
assert set(Counter(forget.values()).values()) == {2}
report["two_component_cover"] = {"source_flags":24,"target_flags":12,
                                  "top_orbit_size":6,"global_fibre_size":2}

# Independent exact one-dimensional boundary-fixed homeomorphism:
# slopes 1/2 and 3/2, extended oddly from [0,1] to [-1,1].
def a(x):
    if x < 0:
        return -a(-x)
    return x/2 if x <= Q(1,2) else (3*x-1)/2


def ainv(y):
    if y < 0:
        return -ainv(-y)
    return 2*y if y <= Q(1,4) else (2*y+1)/3


def alex(x,t,fn):
    return x if t == 0 or abs(x) >= t else t*fn(x/t)


points = [Q(k,24) for k in range(-24,25)]
times = [Q(k,20) for k in range(21)]
for x,t in product(points,times):
    y = alex(x,t,a)
    assert alex(y,t,ainv) == x
    assert abs(y-x) <= 2*t
    assert alex(x,Q(1),a) == a(x)
    assert alex(x,Q(0),a) == x
    assert alex(Q(1),t,a) == 1 and alex(Q(-1),t,a) == -1
report["relative_Alexander_rational_checks"] = len(points)*len(times)

out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
