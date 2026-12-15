"""Supplementary controls on the mechanisms in Chapter 39, results 11–18.

Run python3 -B controls_late.py with assertions enabled. No file input.
All tests are finite. Directed limit stages are addressed by proofs in
ATTEMPT.md and GATES_R.md.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def arrows(n, m):
    return tuple(product(range(m), repeat=n))


def compose(g, f):
    return tuple(g[i] for i in f)


class Components:
    def __init__(self, nodes):
        self.d = {u: u for u in nodes}

    def leader(self, u):
        while self.d[u] != u:
            u = self.d[u]
        return u

    def identify(self, u, v):
        self.d[self.leader(u)] = self.leader(v)

    def classes(self):
        return {self.leader(u) for u in self.d}


def filtered_total():
    # Base category has one object and arrows 1, e. Composition is
    # multiplication with 0 = e. It is filtered with no terminal object.
    # The base functor sends e to an arbitrary idempotent t on an n-set.
    counts = Counter()
    for n in range(1, 4):
        unit = tuple(range(n))
        for t in arrows(n, n):
            if compose(t, t) != t:
                continue
            counts['base actions'] += 1
            source = [f for k in range(1, n+1) for f in arrows(k, n)]
            # f represents the unique index and the map f into its value.
            obj = [(f, x) for f in source for x in range(len(f))]
            # Flattening without the transport arrows would result in
            # the vertical quotient only.
            vertical = Components(obj)
            total = Components(obj)
            comma = Components(product(source, (0, 1)))
            H = {}
            for f, g in product(source, repeat=2):
                H[f, g] = []
                for a, h in product((0, 1), arrows(len(f), len(g))):
                    if compose(g, h) != (f if a else compose(t, f)):
                        continue
                    H[f, g].append((a, h))
                    counts['arrows'] += 1
                    for x, y in enumerate(h):
                        total.identify((f, x), (g, y))
                        if a:
                            vertical.identify((f, x), (g, y))
                    for b in (0, 1):
                        comma.identify((f, b), (g, a*b))
            # Every object maps to the identity map (common bound).
            # No object is terminal, as there are two arrows to unit
            # and no other candidate has singleton incoming Hom sets.
            assert all(H[f, unit] for f in source)
            assert all(any(len(H[f, g]) != 1 for f in source) for g in source)
            assert len(comma.classes()) == 1
            for (f, g), hom in H.items():
                for (a, h), (b, k) in combinations(hom, 2):
                    assert any(a*c == b*c and compose(u, h) == compose(u, k)
                               for c, u in H[g, unit])
                    counts['distinct unordered parallel pairs'] += 1
                    if a != b:
                        counts['pairs needing a nonidentity base arrow'] += 1
            # Test the canonical comparison itself, including injectivity.
            graph = {(total.leader((f, x)), t[f[x]]) for f, x in obj}
            assert len(graph) == len(total.classes()) == len(set(t))
            assert {v for _, v in graph} == set(t)
            assert len(vertical.classes()) == n
            if n > len(set(t)):
                counts['incorrect colimits if transport is omitted'] += 1
    return counts


def covers():
    # For every surjection of positive sets through size five, mark the
    # empty domain over the whole target. Find its smallest cover by a
    # surjective subarrow by exhaustively trying all domain subsets.
    counts = Counter()
    for n in range(1, 6):
        for m in range(1, n+1):
            U = [set(c) for k in range(n+1) for c in combinations(range(n), k)]
            for f in arrows(n, m):
                if len(set(f)) < m:
                    continue
                counts['surjections'] += 1
                good = [len(u) for u in U if {f[i] for i in u} == set(range(m))]
                assert min(good) == m
                for k in range(n+1):
                    assert any(s <= k for s in good) == (k >= m)
                    counts['obstructions' if k < m else 'surjective covers'] += 1
    return counts


def last_name():
    # Finite equation test at an assumed fresh-name stage. The predecessor
    # cocone fixes q and two old p's together. There is an unrelated free
    # point z as well. Compare the correct formal adjunction with marking
    # the old q instead.
    counts = Counter()
    for n in range(1, 5):
        for q, a, b, last in product(range(n), repeat=4):
            cones = set(arrows(1, n)) if q == a == b else set()
            lifts = [f for f in arrows(3, n)
                     if f[0] == q == a == b and f[1] == last]
            images = [(f[2],) for f in lifts]
            assert len(images) == len(set(images)) and set(images) == cones
            wrong = [f for f in arrows(2, n) if f[0] == q == a == b == last]
            if len(wrong) != len(cones):
                counts['rejected early identifications'] += 1
            counts['target interpretations'] += 1
    return counts


def ordinary_element():
    # For a pointed finite set, enumerate splittings of all pointed
    # idempotents and compute the sequential quotient by relations.
    counts = Counter()
    for n in range(2, 7):
        for f in arrows(n, n):
            if f[0] != 0 or compose(f, f) != f:
                continue
            counts['pointed idempotents on nontrivial sets'] += 1
            eq = Components(range(n))
            for x, y in enumerate(f):
                eq.identify(x, y)
            assert len(eq.classes()) == len(set(f))
            assert all((eq.leader(x) == eq.leader(y)) == (f[x] == f[y])
                       for x, y in product(range(n), repeat=2))
            lost = len(eq.classes()) == 1
            assert lost == all(y == 0 for y in f)
            if lost:
                counts['collapses to the pointed singleton'] += 1
    return counts


if __name__ == '__main__':
    for check in (filtered_total, covers, last_name, ordinary_element):
        print(check.__name__)
        for name, count in check().items():
            print(name, count)
