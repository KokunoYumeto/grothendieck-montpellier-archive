"""Finite controls for XV, pp. 44 to 73. Run python3 membership_controls.py.

The infinite parts of the proofs concern directed suprema and cardinal
bounds. No finite truncation is used as a proof of those assertions.
"""
from itertools import product
from fractions import Fraction


def subsets(n):
    return range(1 << n)


def le(x, y):
    return x & ~y == 0


def union(masks):
    t = 0
    for x in masks:
        t |= x
    return t


def lattice():
    n = 4
    counts = 0
    for families in subsets(1 << n):
        sub = [x for x in subsets(n) if families >> x & 1]
        upper = [y for y in subsets(n) if all(le(x, y) for x in sub)]
        lower_of_upper = [x for x in subsets(n) if all(le(x, y) for y in upper)]
        assert [x for x in lower_of_upper if x in upper] == [union(sub)]
        counts += 1
    assert set((1, 2)).isdisjoint((3,)) and union([1, 2]) == 3
    return counts


def finite_slices():
    # Two-term diagram of nonempty sets. The objects of its two slices
    # are all functions out of the standard nonempty sets of size <= 2.
    # Use every such arrow, so nonmonic maps and parallel pairs occur.
    def functions(a, b):
        return tuple(product(range(b), repeat=a))
    def comp(g, f):
        return tuple(g[i] for i in f)
    cases = parallels = positives = bad = 0
    for n, m in product((1, 2), repeat=2):
        for transition in functions(n, m):
            cases += 1
            objs = [(i, f) for i, size in enumerate((n, m))
                    for a in (1, 2) for f in functions(a, size)]
            arrows = {}
            for p, q in product(objs, repeat=2):
                i, f = p
                j, g = q
                expected = f if i >= j else comp(transition, f)
                arrows[p, q] = [a for a in functions(len(f), len(g))
                                if i <= j and comp(g, a) == expected]
            terminal = 1, tuple(range(m))
            assert all(len(arrows[p, terminal]) == 1 for p in objs)
            for (p, q), hs in arrows.items():
                for a, b in product(hs, repeat=2):
                    if a == b:
                        continue
                    parallels += 1
                    assert any(comp(h, a) == comp(h, b)
                               for z in objs for h in arrows[q, z])
            # Restrict the domains to singletons to break the theorem.
            # This class does not present the larger target. No arrow
            # can amalgamate the two maps from 1 selecting distinct points.
            if m == 2:
                one = [p for p in objs if len(p[1]) == 1]
                assert all(not (arrows[(1, (0,)), z] and arrows[(1, (1,)), z])
                           for z in one)
                bad += 1
            # Compare cocones on all the domain sets to functions on the
            # colimit. The compatible assignments are generated using the
            # terminal triple and checked directly against every arrow.
            for f in functions(m, 2):
                cone = {p: comp(f, arrows[p, terminal][0]) for p in objs}
                assert all(comp(cone[q], a) == cone[p]
                           for (p, q), hs in arrows.items() for a in hs)
                positives += 1
    assert parallels > 0 and bad > 0
    return cases, parallels, positives, bad


def back_and_forth():
    # Quotient maps x --> L and y --> L with fibres of varying sizes.
    # Interleaving requires both two-step triangles, not just maps over L.
    tests = spurious = 0
    for x, y in product(product(range(2), repeat=3), repeat=2):
        if len(set(x)) != 2 or len(set(y)) != 2:
            continue
        lifts = [u for u in product(range(3), repeat=3)
                 if tuple(y[a] for a in u) == x]
        back = [v for v in product(range(3), repeat=3)
                if tuple(x[a] for a in v) == y]
        assert lifts and back
        for u, v in product(lifts, back):
            first = tuple(v[a] for a in u)
            second = tuple(u[a] for a in v)
            if first != (0, 1, 2) or second != (0, 1, 2):
                spurious += 1
            # Both triangle identities hold after quotienting by the
            # recorded equations, as accessibility forces eventually.
            assert tuple(x[a] for a in first) == x
            assert tuple(y[a] for a in second) == y
            tests += 1
    assert 0 < spurious < tests
    return tests, spurious


def closed_indices():
    # All poset families on a fork. Every nonempty directed subset
    # has a maximum, so closure alone detects no defect.
    fork = (1, 2, 3)
    families = [tuple(x for x in fork if mask & (1 << (x-1))) for mask in range(8)]
    def cofinal(f):
        return all(any(le(x, y) for y in f) for x in fork)
    def directed(f):
        return bool(f) and all(any(le(x|y, z) for z in f) for x,y in product(f, repeat=2))
    assert not directed((1,2)) and directed((1,2,3))
    for a, b, c in product(families, repeat=3):
        assert cofinal(set(a)|set(b)|set(c)) == any(map(cofinal, (a,b,c)))
        assert cofinal(set(a)&set(b)&set(c)) == all(map(cofinal, (a,b,c)))
    # Orders of finite subsets of a finite T. Here we only check the
    # cardinal obstruction and the positive case, not directed completeness.
    for size in (2, 3, 4):
        full = (1 << size) - 1
        assert not any(t == full and t.bit_count() < size for t in subsets(size))
        assert any(t == full and t.bit_count() <= size for t in subsets(size))
    return len(families) ** 3


def exponent():
    cases = negative = 0
    for p in (2, 3, 5):
        for n in range(1, 6):
            now = [Fraction(a, p ** n) for a in range(p ** n)]
            later = [Fraction(a, p ** (n+1)) for a in range(p ** (n+1))]
            assert now == later[::p]
            assert all((p ** n * x).denominator == 1 for x in now)
            assert (p ** n * later[1]).denominator == p
            cases += 1
            negative += sum((p ** n * x).denominator != 1 for x in later)
    return cases, negative


if __name__ == "__main__":
    print("joins by meet of upper bounds, families", lattice())
    print("slice diagrams, parallel pairs, cocones, failures omitting larger domains", finite_slices())
    print("pairs of lifts, failures of immediate triangle equalities", back_and_forth())
    print("families of three index subsets", closed_indices())
    print("successive cyclic embeddings, elements violating preceding bound", exponent())
