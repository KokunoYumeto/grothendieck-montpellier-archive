"""Exact controls from definitions; GPT-6 Astra, ChatGPT Pro mode, C8/root.

Written after the root's fixed analytic derivation and before reading the
matching worker proof. Finite samples complement the general analytic proofs.
"""
from itertools import product, permutations
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import math


def stamp():
    return datetime.now(timezone.utc).isoformat()


started = stamp()
report = {"started_at_utc": started, "checks": {}}

# The covering square on one partition, using literal finite fibres.
T = {(a, i, b) for a, i, b in product(range(3), repeat=3) if a != b}
D = {(a, i) for a, i in product(range(3), repeat=2)}
C = {(a, b) for a, b in product(range(3), repeat=2) if a != b}
pullback = {(d, c) for d in D for c in C if d[0] == c[0]}
images = {((a, i), (a, b)) for a, i, b in T}
assert images == pullback and len(T) == 18
assert set(Counter((a, i) for a, i, b in T).values()) == {2}
assert set(Counter((a, b) for a, i, b in T).values()) == {3}
assert set(Counter(a for a, b in C).values()) == {2}
assert set(Counter(a for a, i in D).values()) == {3}
report["checks"]["covering_square"] = {
    "one_partition": [len(T), len(D), len(C), 3, 1],
    "forty_partitions": [40 * x for x in (18, 9, 6, 3, 1)],
    "cartesian": True,
}

# Incidence is computed directly. A sign o=+1/-1 denotes a 3-cycle.
X = range(3)
E = range(2)
phi = lambda a, b: 1 if a == b else -1
V = list(product(X, E))
A = list(product(X, E))
flags = {(v, e) for v in V for e in A
         if e[0] == (v[0] + phi(v[1], e[1])) % 3}
assert len(flags) == 12
ends = {e: {v for v, f in flags if f == e} for e in A}
assert set(map(len, ends.values())) == {2}
edges = {frozenset(z) for z in ends.values()}
assert edges == {frozenset((u, v)) for u in V for v in V
                 if u[0] != v[0] and u[1] != v[1]}
frame_coordinates = {(x, a, o) for x in X for a in E for o in (-1, 1)}


def edge_of(x, a, o):
    b = next(b for b in E if phi(a, b) == o)
    return ((x + o) % 3, b)


assert {((x, a), edge_of(x, a, o))
        for x, a, o in frame_coordinates} == flags
second_pullback = {(e, (x, o)) for e in A for x in X for o in (-1, 1)
                   if e[0] == (x + o) % 3}
assert {(edge_of(x, a, o), (x, o))
        for x, a, o in frame_coordinates} == second_pullback
assert len(second_pullback) == 12
# Required negative control: the untwisted same-X map never gives incidence.
untwisted = {((x, a), (x, b)) for x in X for a in E for b in E}
assert not (untwisted & flags)

compatible = []
for u in permutations(X):
    for f, g in product(permutations(E), repeat=2):
        moved = {((u[v[0]], f[v[1]]), (u[e[0]], g[e[1]]))
                 for v, e in flags}
        if moved == flags:
            compatible.append((u, f, g))
assert len(compatible) == 12
report["checks"]["symmetric_hexagon"] = {
    "vertices": 6, "edges": 6, "flags": 12,
    "compatible_automorphisms": len(compatible),
    "twisted_second_pullback": True,
    "untwisted_incidence_negative_control": "all 12 candidates fail",
}

# The general odd/twice-odd formula is sampled without importing a graph package.
odd_checked = []
for n in range(3, 18, 2):
    m = (n - 1) // 2
    dist = lambda i, j: min((i-j) % n, (j-i) % n)
    for i in range(n):
        opposite = [j for j in range(n)
                    if dist(i, j) == dist(i, (j+1) % n) == m]
        assert opposite == [(i+m) % n]
        assert (i + 2*m + 1) % n == i
    odd_checked.append(n)
twice_odd = []
for m in range(3, 18, 2):
    n = 2*m
    map_v = lambda i: (i % m, i % 2)
    assert len({map_v(i) for i in range(n)}) == n
    for i, j in product(range(n), repeat=2):
        cycle_adj = (i-j) % n in (1, n-1)
        a, b = map_v(i), map_v(j)
        product_adj = (a[0]-b[0]) % m in (1, m-1) and a[1] != b[1]
        assert cycle_adj == product_adj
    twice_odd.append(n)
report["checks"]["odd_duality"] = odd_checked
report["checks"]["twice_odd_adjacency_product"] = twice_odd


def subgroup_control(n):
    G = frozenset(product(range(n), range(2)))
    one = (0, 0)

    def mul(x, y):
        return ((x[0] + (-1 if x[1] else 1)*y[0]) % n,
                (x[1] + y[1]) % 2)

    def inv(x):
        return ((x[0] if x[1] else -x[0]) % n, x[1])

    def close(gens):
        found = {one}
        pending = [one]
        while pending:
            x = pending.pop()
            for g in gens:
                z = mul(x, g)
                if z not in found:
                    found.add(z)
                    pending.append(z)
        return frozenset(found)

    # Discover every subgroup by adjoining elements, independently of divisors.
    known = {frozenset({one})}
    pending = list(known)
    while pending:
        H = pending.pop()
        for g in G - H:
            K = close(tuple(H) + (g,))
            if K not in known:
                known.add(K)
                pending.append(K)

    def conjugate(H, x):
        return frozenset(mul(mul(x, h), inv(x)) for h in H)

    conjugacy_classes = {frozenset(conjugate(H, x) for x in G) for H in known}
    divisors = [d for d in range(1, n+1) if n % d == 0]
    predicted = set()
    normalizers = []
    for d in divisors:
        R = close(((d % n, 0),))
        assert len(R) == n//d
        predicted.add(R)
        assert {x for x in G if conjugate(R, x) == R} == set(G)
        for a in range(d):
            H = close(((d % n, 0), (a, 1)))
            predicted.add(H)
            assert len(H) == 2*n//d
            g = math.gcd(d, 2)
            N = frozenset(x for x in G if conjugate(H, x) == H)
            expected_N = close((((d//g) % n, 0), (a % (d//g), 1)))
            assert N == expected_N
            assert len(N)//len(H) == g
            normalizers.append({"d": d, "a": a, "normalizer_order": len(N)})
    assert known == predicted
    assert len(known) == len(divisors) + sum(divisors)
    assert len(conjugacy_classes) == len(divisors) + sum(math.gcd(d, 2) for d in divisors)

    # Test the chosen non-opposite composition convention on every coset action.
    for K in known:
        N = [x for x in G if conjugate(K, x) == K]
        cosets = {frozenset(mul(x, k) for k in K) for x in G}

        def fn(coset, x):
            return frozenset(mul(mul(next(iter(coset)), inv(x)), k) for k in K)

        for x, y in product(N, repeat=2):
            for coset in cosets:
                assert fn(fn(coset, y), x) == fn(coset, mul(x, y))
    by_index = Counter(2*n//len(H) for H in known)
    return {
        "order": 2*n, "subgroups": len(known),
        "conjugacy_classes": len(conjugacy_classes),
        "actual_subgroups_by_index": dict(sorted(by_index.items())),
        "normalizer_checks": len(normalizers),
        "coset_composition": "f_x after f_y equals f_xy",
    }


report["checks"]["dihedral"] = {str(n): subgroup_control(n) for n in (3, 4, 5, 6)}
assert report["checks"]["dihedral"]["4"]["actual_subgroups_by_index"][4] == 5
assert report["checks"]["dihedral"]["6"]["actual_subgroups_by_index"][4] == 1
assert report["checks"]["dihedral"]["6"]["actual_subgroups_by_index"][6] == 7
report["finished_at_utc"] = stamp()
report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
report["result"] = "all assertions passed"
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
