"""Finite controls for the support, subobject and rank tests in XV.

Run with python3 support_controls.py. Every finite test below is a control
on a proof step, never a replacement for an infinite-cardinal argument.
"""
from itertools import product
from functools import lru_cache

# A mask records the two possible support elements. A full support has
# 0 distinguished. All other sets have no distinguished element.
FULL = 3
objects = [(mask, n) for mask in range(4) for n in range(3)
           if n or mask != FULL]


@lru_cache(None)
def maps(x, y):
    mask, n = x
    target, m = y
    if mask & ~target:
        return ()
    return tuple(f for f in product(range(m), repeat=n)
                 if mask != FULL or f[0] == 0)


def compose(g, f):
    return tuple(g[i] for i in f)


def span_colimit(x, y, f, g):
    """Compute x <- t -> y by a congruence on the formal generators."""
    s, a = x
    r, b = y
    full = (s | r) == FULL
    # Each side has its own generators. Reserve the final generator
    # for the distinguished point even when no term has one.
    reps = list(range(a + b + int(full)))
    def identify(i, j):
        u, v = reps[i], reps[j]
        reps[:] = [u if z == v else z for z in reps]
    for i, j in zip(f, g):
        identify(i, a + j)
    if s == FULL:
        identify(0, -1)
    if r == FULL:
        identify(a, -1)
    ordered = list(dict.fromkeys((reps[-1:] if full else []) + reps))
    legs = tuple(ordered.index(v) for v in reps)
    return (s | r, len(ordered)), legs[:a], legs[a:a + b]


def spans():
    tests = omitted = misses = 0
    for t, x, y in product(objects, repeat=3):
        for f, g in product(maps(t, x), maps(t, y)):
            z, u, v = span_colimit(x, y, f, g)
            fresh = z[0] == FULL and x[0] != FULL and y[0] != FULL
            if fresh:
                omitted += 1
                assert 0 not in u and 0 not in v
            for w in objects:
                cones = {(h, k) for h, k in product(maps(x, w), maps(y, w))
                         if compose(h, f) == compose(k, g)}
                arrows = [(compose(q, u), compose(q, v)) for q in maps(z, w)]
                assert len(arrows) == len(cones) and set(arrows) == cones
                if fresh and z[1] > 1 and len(maps((FULL, z[1] - 1), w)) != len(cones):
                    # Even choosing an old point to mark cannot give the
                    # correct Hom counts. With no old points it is impossible.
                    misses += 1
                tests += 1
    assert omitted > 0 and misses > 0
    return tests, omitted, misses


def naturality():
    p = FULL, 2
    transpose = (1, 0)
    tests = 0
    for a, b in product(objects, repeat=2):
        if FULL in (a[0], b[0]):
            continue
        for f, h in product(maps(a, b), maps(b, p)):
            assert compose(transpose, h) in maps(b, p)
            assert compose(compose(transpose, h), f) == compose(transpose, compose(h, f))
            tests += 1
    assert transpose not in maps(p, p)
    assert all(any(compose(g, h) != compose(transpose, h) for h in maps((0, 1), p))
               for g in maps(p, p))
    # Sequential colimit of an idempotent is its splitting. Among maps
    # to a target w, invariance under the idempotent detects the cocones.
    for w in objects:
        for e, expected in [((0, 0), (FULL, 1)), ((0, 1), p)]:
            invariant = [f for f in maps(p, w) if compose(f, e) == f]
            assert len(invariant) == len(maps(expected, w))
    return tests


def asymmetric():
    # Subobjects of the identity on a three-element set are pairs of
    # masks for domain and codomain, related by inclusion.
    def covers(source_bound):
        return [(a, b) for a, b in product(range(8), repeat=2)
                if a & ~b == 0 and a.bit_count() <= source_bound
                and b == 7 and b & ~a == 0]
    assert not covers(2) and covers(3) == [(7, 7)]
    return len(covers(2)), len(covers(3))


def name_equations():
    # Singleton terms name q and all old p_i by q. A target admitting
    # this assignment is free to give the last name another value.
    tests = rejects = 0
    for n in (1, 2, 3):
        for q, old, last in product(range(n), repeat=3):
            cones = [(q,)] if q == old else []
            lifts = [f for f in product(range(n), repeat=2)
                     if f[0] == q and f[0] == old and f[1] == last]
            collapsed = [f for f in product(range(n), repeat=1)
                         if f[0] == q and f[0] == old and f[0] == last]
            assert len(lifts) == len(cones)
            rejects += len(collapsed) != len(cones)
            tests += 1
    assert rejects > 0
    return tests, rejects


def subobjects():
    # J contains the empty set and the two singleton subsets of a pair.
    # All directed subfamilies have maxima in J. The union is the pair.
    j = (0, 1, 2)
    assert all(a.bit_count() <= 1 for a in j)
    assert not any(all(a & ~b == 0 for a in j) for b in j)
    z, _, _ = span_colimit((0, 1), (0, 1), (), ())
    assert z == (0, 2)
    # A chain of length 2 in Pos or Cat. The functors between such
    # chains are exactly the monotone functions.
    end = {f for f in product(range(2), repeat=2) if f[0] <= f[1]}
    assert {f for f in end if len(set(f)) == 2} == {(0, 1)}
    assert {f for f in end if compose(f, f) == f and f != (0, 1)} == {(0, 0), (1, 1)}
    return z[1], len(end)


if __name__ == "__main__":
    print("span-target comparisons, fresh spans, wrong-cardinality omissions", spans())
    print("naturality squares, no point-preserving endomorphism", naturality())
    print("surjective covers at source bounds 2 and 3", asymmetric())
    print("last-name target assignments, false collapses", name_equations())
    print("undirected colimit size, monotone endomorphism count", subobjects())
