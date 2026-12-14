"""Finite consistency tests for recognition and for two selection arguments.

SERIES_BOOK_VI_C2, Tome B. GPT-6 Astra (OpenAI), ChatGPT Pro mode.
This same-model check gives neither independent certification nor human review.
Run with Python 3.10+ and assertions enabled. No inputs or network needed.
"""

from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Re-run without -O so that checks are enabled.")


def bits(mask):
    while mask:
        v = mask & -mask
        yield v
        mask ^= v


def submasks(mask):
    t = mask
    while True:
        yield t
        if not t:
            return
        t = (t - 1) & mask


class Thin:
    """The thin category on the given finite preorder, with arrow classes as masks."""

    def __init__(self, name, n, leq):
        self.name = name
        self.f = {(a, b): 1 << k for k, (a, b) in enumerate(
            (a, b) for a in range(n) for b in range(n) if leq(a, b))}
        self.all = sum(self.f.values())
        self.ids = sum(u for (a, b), u in self.f.items() if a == b)
        self.iso = sum(u for (a, b), u in self.f.items() if (b, a) in self.f)
        self.bad = {}
        self.ret = {}
        self.mult = []
        for (a, b), i in self.f.items():
            # A square i -> p is a <= x and b <= y. A filler is b <= x.
            self.bad[i] = sum(p for (x, y), p in self.f.items()
                              if leq(a, x) and leq(b, y) and not leq(b, x))
            # Both ways in a thin arrow category already give a retract.
            self.ret[i] = sum(p for (x, y), p in self.f.items()
                              if leq(a, x) and leq(x, a) and leq(b, y) and leq(y, b))
            for (x, y), p in self.f.items():
                if b == x:
                    self.mult.append((i, p, self.f[a, y]))

    def cls(self, *arrows):
        return sum(self.f[a] for a in set(arrows))

    @lru_cache(None)
    def retracts(self, u):
        r = 0
        for i in bits(u):
            r |= self.ret[i]
        return r

    @lru_cache(None)
    def compose(self, right, left):
        out = 0
        for i, p, k in self.mult:
            if i & left and p & right:
                out |= k
        return out

    @lru_cache(None)
    def cancel(self, w):
        return all(not (k & w) or bool(i & w) == bool(p & w) for i, p, k in self.mult)

    @lru_cache(None)
    def polar_r(self, u):
        r = self.all
        for i in bits(u):
            r &= ~self.bad[i]
        return r

    @lru_cache(None)
    def polar_l(self, v):
        return sum(i for i in bits(self.all) if not self.bad[i] & v)

    def pair(self, u, v):
        return not v & ~self.polar_r(u) and self.compose(v, u) == self.all

    def pairs(self):
        for u in submasks(self.all):
            for v in submasks(self.polar_r(u)):
                if self.pair(u, v):
                    assert self.retracts(u) == self.polar_l(v)
                    assert self.retracts(v) == self.polar_r(u)
                    yield u, v

    def test(self, c, tf, tc, f, w):
        assert self.pair(c, tf) and self.pair(tc, f)
        assert not tc & ~(c & w) and not tf & ~(f & w)
        rc, rtf, rtc, rf = map(self.retracts, (c, tf, tc, f))
        a = not (c & w) & ~rtc
        b = not (f & w) & ~rtf
        d = not w & ~self.compose(rtf, rtc)
        e = not w & ~self.compose(tf, tc)
        assert not e or d
        assert not d or (a and b)
        if self.cancel(w):
            assert a == b == d
            assert d == (not w & ~self.compose(tf, rtc))
            assert d == (not w & ~self.compose(rtf, tc))
            if tc == rtc or tf == rtf:
                assert d == e
            if e and not self.compose(w, w) & ~w:
                assert self.compose(tf, tc) == w
            if d and not (rtc | rtf) & ~w:
                assert rtc == rc & w and rtf == rf & w
            if d and c == rc and w == self.retracts(w):
                assert c & w == rtc
            if d and f == rf and w == self.retracts(w):
                assert f & w == rtf
        return a, b, d, e

    def exhaustive(self):
        pairs = list(self.pairs())
        good = bad = strict_gap = 0
        for (c, tf), (tc, f) in product(pairs, repeat=2):
            if tc & ~c or tf & ~f:
                continue
            for extra in submasks(self.all & ~(tc | tf)):
                w = tc | tf | extra
                a, b, d, e = self.test(c, tf, tc, f, w)
                if self.cancel(w):
                    good += 1
                    strict_gap += d and not e
                else:
                    bad += 1
        print(f"{self.name}  pairs={len(pairs)}  cancelling={good}  "
              f"noncancelling={bad}  retract-but-not-strict={strict_gap}")


def thin_tests():
    chain = Thin("chain-3", 3, lambda x, y: x <= y)
    grid = Thin("grid-2x2", 4, lambda x, y: x & y == x)
    grp = Thin("chaotic-2", 2, lambda x, y: True)
    dup = Thin("duplicated-top", 3, lambda x, y: bool(x) <= bool(y))
    for m in (chain, grid, grp, dup):
        m.exhaustive()

    yes = (True,) * 4
    c = grid.ids | grid.cls((0, 1), (2, 3))
    f = grid.ids | grid.cls((0, 2), (1, 3))
    w = c | f
    assert grid.cancel(w) and grid.test(c, f, c, f, w) == yes
    assert grid.compose(f, c) & ~w == grid.cls((0, 3))
    assert grp.test(grp.all, grp.ids, grp.ids, grp.all, grp.all) == (*yes[:3], False)
    tc = grp.ids | grp.cls((1, 0))
    tf = grp.ids | grp.cls((0, 1))
    assert grp.test(grp.all, tf, tc, grp.all, grp.all) == yes
    assert grp.retracts(tc) != tc and grp.retracts(tf) != tf

    double = Thin("duplicated-both", 4, lambda x, y: x // 2 <= y // 2)
    c = double.iso | double.cls((0, 2), (1, 2))
    f = double.iso | double.cls((0, 2), (0, 3))
    assert double.cancel(double.iso) and double.test(c, double.iso, double.iso, f, double.iso) == yes
    assert double.retracts(c) != c and double.retracts(f) != f

    # Dropping cancellation can break either implication.
    u, v, z = (chain.cls(k) for k in ((0, 1), (1, 2), (0, 2)))
    i = chain.ids
    assert not chain.cancel(i | u | z) and not chain.cancel(i | v | z)
    assert chain.test(chain.all, i, i | u, i | v, i | u | z) == (False, True, False, False)
    assert chain.test(i | u, i | v, i, chain.all, i | v | z) == (True, False, False, False)
    # Even the conjunction of the first two can fail to imply D without cancellation.
    m = Thin("chain-4", 4, lambda x, y: x <= y)
    tc = m.ids | m.cls((0, 1))
    tf = m.ids | m.cls((2, 3))
    c, f = tc | m.cls((0, 2), (1, 2)), tf | m.cls((1, 2), (1, 3))
    w = tc | tf | m.cls((0, 3))
    assert not m.cancel(w) and m.test(c, tf, tc, f, w) == (True, True, False, False)
    print("thin controls  both cancellation directions, joint failure, mixed composite, "
          "strict factorization and both retract obstructions verified")


def lattice_tests(m, join):
    # Finite lattices are filtered-cocomplete. A filtered image in the arrow
    # poset has a greatest member, so every W here is filtered-colimit closed.
    def stability(w):
        p = universal = 0
        for (a, b), i in m.f.items():
            if all(m.f[join(b, x), join(b, y)] & w
                   for (x, y), k in m.f.items() if k & w and (a, x) in m.f):
                p |= i
            if all(m.f[x, join(b, x)] & w for (u, x) in m.f if u == a):
                universal |= i
        return p, universal

    above = {i: sum(j for (x, y), j in m.f.items() if (a, x) in m.f and (b, y) in m.f)
             for (a, b), i in m.f.items()}

    def factors_through(i, w, jset):
        return all(any(above[j] & t for j in bits(above[s] & jset))
                   for s in bits(i) for t in bits(above[s] & w))

    if m.name == "diamond":
        i = m.cls((0, 1))
        w = m.ids | i
        p, universal = stability(w)
        changed = m.cls((2, 3))
        c = m.polar_l(m.polar_r(i))
        assert i & p and not i & universal
        assert i & c and changed & c and not changed & w
        assert m.cls((0, 2)) & m.polar_r(i) & ~w
        print("diamond  failed P-intersection equality and pushout closure before rI subset W")

    count_i = count_j = success = through = 0
    for opt in submasks(m.all & ~m.ids):
        w = m.ids | opt
        if not m.cancel(w) or m.compose(w, w) & ~w:
            continue
        p, universal = stability(w)
        for i in submasks(p):
            tf = m.polar_r(i)
            if tf & ~w:
                continue
            count_i += 1
            c = m.polar_l(tf)
            tc = c & w
            f = m.polar_r(tc)
            assert m.pair(c, tf) and not c & ~p and universal == p & w
            assert m.compose(tf, tc) == w and f & w == tf
            # Use all weak arrows as solutions and all left factors over them.
            smith = 0
            for j, q, t in m.mult:
                if j & c and q & tf and t & w:
                    assert j & tc
                    for s in bits(i):
                        assert not above[s] & t or above[s] & j
                    smith |= j
            assert factors_through(i, w, smith) and m.polar_l(m.polar_r(smith)) == tc
            for j in submasks(tc):
                count_j += 1
                rj = m.polar_r(j)
                lrj = m.polar_l(rj)
                assert m.pair(lrj, rj) and not lrj & ~tc
                assert (lrj == tc) == (rj == f) == (rj & w == tf) == (m.compose(tf, lrj) == w)
                success += lrj == tc
                if factors_through(i, w, j):
                    through += 1
                    assert lrj == tc
    assert count_i and through and success < count_j
    print(f"{m.name}  admissible-W-I={count_i}  proposed-J={count_j}  four-criteria-true={success}  "
          f"direct-square-factorizations={through}")


# A finite function is represented by (tuple of images, target cardinal).
@lru_cache(None)
def maps(n, m):
    return tuple(product(range(m), repeat=n))


def finite_arrows(bound):
    return [(f, m) for n, m in product(range(bound + 1), repeat=2) for f in maps(n, m)]


def comp(g, f):
    return tuple(g[x] for x in f)


def mono(arrow):
    f, m = arrow
    return len(set(f)) == len(f)


def epi(arrow):
    f, m = arrow
    return len(set(f)) == m


def even(arrow):
    f, m = arrow
    return (len(f) - m) % 2 == 0


@lru_cache(None)
def lifts(left, right):
    i, b = left
    p, y = right
    diagonal_boundaries = {(comp(h, i), comp(p, h)) for h in maps(b, len(p))}
    return all((u, v) in diagonal_boundaries
               for u in maps(len(i), len(p)) for v in maps(b, y)
               if comp(p, u) == comp(v, i))


def fact(arrow, parity):
    f, m = arrow
    p = f + tuple(sorted(set(range(m)) - set(f)))
    if (len(p) - parity) % 2:
        assert m > 0
        p += (0,)
    j = tuple(range(len(f)))
    assert comp(p, j) == f and mono((j, len(p))) and epi((p, m))
    return (j, len(p)), (p, m)


def parity_tests():
    tiny = finite_arrows(3)
    lifting_count = 0
    for i, p in product(tiny, repeat=2):
        if mono(i) and epi(p):
            assert lifts(i, p)
            lifting_count += 1

    arrows = finite_arrows(4)
    strict = max_mid = lret = rret = 0
    for arrow in arrows:
        f, m = arrow
        n = len(f)
        tc, right = fact(arrow, n)
        left, tf = fact(arrow, m)
        assert even(tc) and even(tf)
        max_mid = max(max_mid, tc[1], left[1])
        # For all possible middle cardinalities, parity only depends on the residue.
        assert even(arrow) == any((k-n) % 2 == (m-k) % 2 == 0 for k in (0, 1))
        assert even(arrow) == even(right) == even(left)
        strict += even(arrow)

        if mono(arrow):
            # Exhibit arrow as a retract of tc, with identity on its source.
            j, k = tc
            p, _ = right
            s = tuple(p.index(y) for y in range(m))
            assert comp(p, s) == tuple(range(m)) and comp(s, f) == j
            lret += 1
        if epi(arrow):
            # Exhibit arrow as a retract of tf, with identity on its target.
            j, k = left
            p, _ = tf
            r = tuple(range(n)) + tuple(f.index(y) for y in p[n:])
            assert comp(r, j) == tuple(range(n)) and comp(f, r) == p
            rret += 1
    assert 0 < strict < len(arrows)
    print(f"parity  endpoints<=4 maps={len(arrows)}  both-factorizations={len(arrows)}  "
          f"largest-middle={max_mid}  strict={strict}  parity-obstructions={len(arrows)-strict}")
    print(f"parity  explicit-left-retracts={lret}  explicit-right-retracts={rret}  "
          f"lifting-pairs-checked-through-size-3={lifting_count}")


EMPTY = ((), 1)
FOLD = ((0, 0), 1)
INCL = ((0,), 2)


def weak(a):
    return bool(a[0]) == bool(a[1])


def smith_tests():
    # I={empty -> 1}, W preserves emptiness. A single solution is a constant 2 -> 2.
    arrows = finite_arrows(3)
    w0 = ((0, 0), 2)
    j, p = fact(w0, 3)
    assert j == ((0, 1), 3) and p == ((0, 0, 1), 2)
    assert weak(w0) and mono(j) and weak(j) and epi(p)
    solution_count = 0
    for a in arrows:
        f, m = a
        assert lifts(EMPTY, a) == epi(a)
        assert not epi(a) or weak(a)
        assert (weak(a) and lifts(j, a)) == epi(a)
        if weak(a):
            for y in range(m):
                # EMPTY -> w0 selects 1. EMPTY -> j selects 2, over 1 under p.
                u, v = (0, 0), (f[0], y)
                assert comp(f, u) == comp(v, w0[0]) and v[1] == y
                assert comp(f, u) == comp(comp(v, p[0]), j[0]) and v[p[0][2]] == y
                solution_count += 1
    for i in arrows:
        assert all(lifts(i, a) for a in arrows if lifts(j, a)) == (mono(i) and weak(i))
    assert weak(INCL) and not epi(INCL)  # J empty gives a false positive.

    # Second model, same W, now I={empty -> 1, 2 -> 1}, J={1 -> 2, 2 -> 1}.
    # I detects bijections. Each of the two members of J is indispensable here.
    for a in arrows:
        assert (lifts(EMPTY, a) and lifts(FOLD, a)) == (mono(a) and epi(a))
        assert (weak(a) and lifts(INCL, a) and lifts(FOLD, a)) == (mono(a) and epi(a))
        assert all(lifts(a, p) for p in arrows if lifts(INCL, p) and lifts(FOLD, p)) == weak(a)
    assert weak(INCL) and lifts(FOLD, INCL) and not lifts(INCL, INCL)
    assert weak(FOLD) and lifts(INCL, FOLD) and not lifts(FOLD, FOLD)
    print(f"solutions  endpoints<=3 maps={len(arrows)}  squares-through-constant-then-injection={solution_count}  "
          "omitted-generator controls verified")


def witness_tests():
    # A diagram over subsets of {0,1,2}. A label is absent, simple or doubled
    # until its coordinate is included, and simple thereafter. All transition
    # maps preserve labels and identify resolved duplicates. I detects bijections,
    # J is empty, Q is the identity, W is isomorphisms in Set.
    n = 3
    stages = range(1 << n)
    rank = n + 1
    checked = upper_only_failures = witness_only_nondirected = 0
    for state in product((0, 1, 2), repeat=n):
        def fiber(d, x):
            return 1 if d & (1 << x) else state[x]

        def domain(d):
            return [(x, k) for x in range(n) for k in range(fiber(d, x))]

        def transition(d, e, a):
            assert d | e == e
            x, k = a
            return x, (0 if e & (1 << x) else k)

        def bij(d):
            return all(fiber(d, x) == 1 for x in range(n))

        def witnesses(d):
            # All EMPTY squares, one per target label.
            for x in range(n):
                e = d if fiber(d, x) else d | (1 << x)
                assert (x, 0) in domain(e)
                yield e
            # All FOLD squares, the ordered pairs over a common target label.
            for a, b in product(domain(d), repeat=2):
                if a[0] == b[0]:
                    e = d if a == b else d | (1 << a[0])
                    assert transition(d, e, a) == transition(d, e, b)
                    yield e

        choices = {d: set(witnesses(d)) for d in stages}
        assert bij(max(stages))
        for mask in range(1 << len(stages)):
            s = {d for d in stages if mask & (1 << d)}
            upper = 0 in s and all(a | b in s for a, b in product(s, repeat=2))
            witnessed = all(choices[a] <= s for a in s)
            directed = any(all(a | b == b for a in s) for b in s)
            if upper:
                # Closing only under upper bounds sometimes retains a nonweak colimit.
                assert directed
                upper_only_failures += not bij(max(s))
                if witnessed:
                    assert bij(max(s))
            if s and witnessed and not directed:
                witness_only_nondirected += 1
            # Closure of every seed, by choices of upper bounds and witnesses.
            for step in range(rank + 1):
                t = s | {0} | {a | b for a, b in product(s, repeat=2)}
                t |= {e for a in s for e in choices[a]}
                if t == s:
                    break
                s = t
            else:
                raise AssertionError("closure did not stabilize in the finite bound")
            assert 0 in s and all(a | b in s for a, b in product(s, repeat=2))
            assert all(choices[a] <= s for a in s) and bij(max(s))
            checked += 1
    assert upper_only_failures and witness_only_nondirected
    print(f"witness closure  state-seed tests={checked}  nonweak-upper-only={upper_only_failures}  "
          f"nondirected-witness-only={witness_only_nondirected}")


if __name__ == "__main__":
    thin_tests()
    lattice_tests(Thin("chain-3", 3, lambda x, y: x <= y), max)
    lattice_tests(Thin("diamond", 4, lambda x, y: x & y == x), lambda x, y: x | y)
    parity_tests()
    smith_tests()
    witness_tests()
    print("PASS  Finite controls only. Rank and arbitrary-colimit arguments require proof.")
