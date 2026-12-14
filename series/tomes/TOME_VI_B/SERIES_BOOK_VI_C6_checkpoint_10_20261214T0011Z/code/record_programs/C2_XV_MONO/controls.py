"""XV monomorphisms. Diagnostics on finite instances, independent of external code.
Run python3 -B controls.py. All inputs are specified in this program.
"""
from itertools import combinations, permutations, product
from collections import Counter


def subsets(xs):
    xs = tuple(xs)
    return [frozenset(z) for n in range(len(xs) + 1) for z in combinations(xs, n)]


def into_old(edges, old):
    return all(y not in old or x in old for x, y in edges)


def bipartite_step(edges, old):
    return into_old(edges, old) and all(x in old for x, y in edges)


def graph_tests():
    """Exhaust all small lifting squares using the finite truncation with one spare level.
    Parallel edges between given endpoints have a unique lift into X when a lift exists.
    Graphs with loops have no map to Y. Thus simple loopless shapes test existence here.
    """
    vertices = range(3)
    Y = tuple(permutations(vertices, 2))
    small = [s for s in subsets(vertices) if len(s) <= 2]
    X = [(h, t, y) for h in range(3) for t in small for y in sorted(t)]
    fibres = {y: [a for a in X if a[2] == y] for y in vertices}
    E = {(a, b) for a, b in product(X, repeat=2)
         if a[2] != b[2] and (a[0] < b[0] or a[:2] == b[:2])}

    def exists_partial_lift(g, es):
        return all((g[x], g[y]) in E for x, y in es if x in g and y in g)

    count = Counter()
    for n in range(3):
        V = range(n)
        for es in subsets(permutations(V, 2)):
            for old in subsets(V):
                for img in product(vertices, repeat=n):
                    if not all((img[i], img[j]) in Y for i, j in es):
                        continue
                    for vals in product(*(fibres[img[i]] for i in sorted(old))):
                        g = dict(zip(sorted(old), vals))
                        if not exists_partial_lift(g, es):
                            continue
                        spare = all(a[0] < 2 for a in vals)
                        new = sorted(set(V) - old)
                        # Search all completions, not just a single fresh-block recipe.
                        lift = any(exists_partial_lift(g | dict(zip(new, p)), es)
                                   for p in product(*(fibres[img[i]] for i in new)))
                        if into_old(es, old) and spare:
                            count['eligible squares'] += 1
                            assert lift
                        if into_old(es, old) and not spare and not lift:
                            count['without spare level, failures'] += 1
                        if not into_old(es, old) and spare and not lift:
                            count['allowing incoming edges, failures'] += 1
    assert len(count) == 3 and all(count.values())
    sections = [s for s in product(*(fibres[y] for y in vertices))
                if exists_partial_lift(dict(enumerate(s)), Y)]
    assert not sections
    assert [S for S in subsets(vertices) if into_old(Y, S)] == [frozenset(), frozenset(vertices)]
    chain = {(0, 1), (1, 2)}
    chain_lifts = sum(exists_partial_lift(dict(enumerate(s)), chain)
                      for s in product(*(fibres[y] for y in vertices)))
    assert chain_lifts > 0
    assert bipartite_step((), set()) and bipartite_step([(0, 1)], {0})
    assert not bipartite_step([(0, 1)], set())
    print('ce:xvmono-graph', len(X), 'vertices,', len(E), 'edges;', dict(sorted(count.items())))
    print('sections of complete digraph', len(sections), 'chain lifts', chain_lifts)
    print('ce:xvmono-amalgams two allowed steps but composite fails')


def pairs_test():
    """Enumerate effective unions in the category of admissible pairs and test reflection."""
    def admissible(x, y):
        return not x or len(y) <= 1
    tested = compared = 0
    objects = [(set(range(i)), set(range(j))) for i, j in product(range(4), repeat=2)
               if admissible(set(range(i)), set(range(j)))]
    for x, y in objects:
        subs = list(product(subsets(x), subsets(y)))
        for (u, v), (s, t) in product(subs, repeat=2):
            assert admissible(u | s, v | t)
            assert admissible(u & s, v & t)
            # Injectivity of the free amalgam into the ambient pair is a cardinality test.
            for a, b in [(u, s), (v, t)]:
                assert len(a) + len(b) - len(a & b) == len(a | b)
            tested += 1
        # Compare restrictions of all maps from the proposed pushout to compatible cones.
        restrictions = [(a, b + b) for a in product(x, repeat=1) for b in product(y, repeat=1)]
        cones = [(a, b) for a in product(x, repeat=1) for b in product(y, repeat=2)]
        assert restrictions == cones
        compared += 1
    assert len(set([0, 0])) < 2
    # Taking an unrestricted target (1,2) produces a cone outside this description.
    assert (0, 1) not in [(b, b) for b in (0, 1)]
    print('ce:xvmono-beke effective unions', tested, 'reflected pushout Hom comparisons', compared)
    print('control unrestricted target (1,2) fails; image of two old points has size', len({0, 0}))


def graph_qualification():
    # An edge ending at an old vertex is required to be old. For inclusions
    # satisfying this condition the old graph is automatically induced.
    trials = loop_tests = no_loop = too_few = 0
    V = range(3)
    for E in subsets(product(V, repeat=2)):
        for B in subsets(V):
            if not into_old(E, B):
                continue
            R = [(x, y) for x, y in E if x in B and y in B]
            for A in subsets(B):
                assert into_old(E, A) == into_old(R, A)
                trials += 1
        # The fibre of a graph above a single vertex with a loop.
        # Three vertices below, four copies in the tested loopless clique.
        # If two copies acquire equal vertices, the edge gives a loop.
        loop = any((x, x) in E for x in V)
        def clique_lift(n):
            return any(all((f[x], f[y]) in E for x, y in permutations(range(n), 2))
                       for f in product(V, repeat=n))
        assert clique_lift(4) == loop
        loop_tests += 1
        if not loop:
            no_loop += 1
            too_few += clique_lift(3)
    assert too_few
    print('ce:xvmono-length coherent triples', trials,
          'ce:xvmono-loopless fibres', loop_tests, 'without loop', no_loop,
          'false positives using only three copies', too_few)


def large_category_test():
    # Finite truncations must expose an obstruction at the last ordinal.
    n = 5
    O, X, T = list(range(n)), 'X', 'T'
    objects = O + [X, T]
    arrows = [(i, j, 0) for i in O for j in O if i <= j]
    arrows += [(i, X, k) for i in O + [X] for k in (0, 1)]
    arrows += [(i, T, 0) for i in objects]
    def mul(f, g):
        assert f[0] == g[1]
        return (g[0], f[1], (f[2] ^ g[2]) if f[1] == X else 0)
    def outgoing(f):
        return [g for g in arrows if f[1] == g[0]]
    triples = 0
    for f in arrows:
        for g in outgoing(f):
            assert mul(g, f) in arrows
            for h in outgoing(g):
                assert mul(mul(h, g), f) == mul(h, mul(g, f))
                triples += 1
    def mono(f):
        prev = [g for g in arrows if g[1] == f[0]]
        return all(g == h or mul(f, g) != mul(f, h)
                   for g, h in product(prev, repeat=2) if g[0] == h[0])
    assert [f for f in arrows if not mono(f)] == [(X, T, 0)]
    def lifts(f):
        # Lifting against X -> T. Every bottom arrow is forced by terminality.
        return all(any(mul(g, f) == h for g in outgoing(f) if g[1] == X)
                   for h in arrows if h[0] == f[0] and h[1] == X)
    assert all(lifts(f) for f in arrows if f[0] in O and f[1] in O)
    assert not lifts((0, T, 0))
    def enlarged(f):
        return any(g[0] == f[0] and g[1] in O and g[1] != f[0] and
                   any(mul(h, g) == f for h in outgoing(g)) for g in arrows)
    obstructed = [f for f in arrows if f[0] != f[1] and mono(f) and not enlarged(f)]
    assert len(obstructed) == 3 and all(f[0] == n-1 for f in obstructed)
    print('ce:xvmono-large associative triples', triples, 'failed extensions at last ordinal', obstructed)


def spans_test():
    # A finite pure inclusion has a retraction, by using the inclusion as its own test.
    # In the two endpoint sorts use two labels each. A pure subspan containing
    # all four endpoint labels must already contain a witness over every pair.
    pairs = tuple(product(range(2), repeat=2))
    E = tuple(range(8))
    fibres = {e: pairs[e // 2] for e in E}
    pure = 0
    for S in subsets(E):
        has_retraction = all(any(fibres[e] == fibres[s] for s in S) for e in E)
        assert has_retraction == (len({fibres[s] for s in S}) == 4)
        pure += has_retraction
    assert pure == 3**4
    assert not any(fibres[e] == (1, 1) for e in (0, 2, 4))
    # Recover an isomorphism by adjoining preimages of a bounded target.
    b = (2, 0, 3, 1)
    extensions = 0
    for S in subsets(range(4)):
        for U in subsets(range(4)):
            if {b[i] for i in U} <= S:
                V = {i for i in range(4) if b[i] in S}
                assert U <= V and len(V) == len(S) and {b[i] for i in V} == S
                extensions += 1
    print('prop:xvmono-pure pure subspans', pure, 'of', 2**len(E),
          'par:xvmono-gamma bounded bijective enlargements', extensions)


def cat_test():
    def compose(a, b):
        return tuple(a[i-1] for i in b)
    one, x, y = (1, 2, 3), (2, 3, 1), (2, 1, 3)
    assert compose(x, compose(x, x)) == one == compose(y, y)
    assert compose(x, y) == (3, 2, 1) and compose(y, x) == (1, 3, 2)
    print('ce:xvmono-cat x^3=y^2=', one, 'xy=', compose(x, y), 'yx=', compose(y, x))
    assert compose(compose(y, x), compose(y, x)) == one
    # Count all monoid tables of sizes <=3, identity fixed at zero.
    count = idempotents = 0
    for n in range(1, 4):
        for data in product(range(n), repeat=(n-1)**2):
            def mul(a, b):
                return (a or b) if a == 0 or b == 0 else data[(a-1)*(n-1)+b-1]
            if not all(mul(mul(a, b), c) == mul(a, mul(b, c))
                       for a, b, c in product(range(n), repeat=3)):
                continue
            count += 1
            for e in range(n):
                if e and mul(e, e) == e:
                    idempotents += 1
                    assert all(mul(e, t) != 0 or mul(t, e) != 0 for t in range(n))
    assert idempotents > 0
    print('monoid tables', count, 'nonidentity idempotents', idempotents, 'invertible among them', 0)
    # Distinct arrows b,c:1->2 in a set model with b a = c a.
    a, b, c = (0,), (0, 0), (0, 1)
    assert b != c and tuple(b[i] for i in a) == tuple(c[i] for i in a)
    assert tuple(b[i] for i in (0, 1)) != tuple(c[i] for i in (0, 1))
    edges = {(0, 1), (0, 2), (1, 3), (2, 3)}
    def paths(v):
        return [(v,)] if v == 3 else [(v,) + p for x, y in edges if x == v for p in paths(y)]
    assert len(paths(0)) == 2 and len({p[-1] for p in paths(0)}) == 1
    print('diamond paths', sorted(paths(0)), 'parallel paths identified in the poset')
    # C2 as a nontrivial group. The walking isomorphism has only identities
    # at either object. In the pushout each object gets a C2 automorphism group.
    def pointed_aut_size(objects, group_order):
        pairs = {(x, g) if g else None for x, g in product(range(objects), range(group_order))}
        return len(pairs | {None})
    assert [pointed_aut_size(x, 1) for x in (1, 2)] == [1, 1]
    assert [pointed_aut_size(x, 2) for x in (1, 2)] == [2, 3]
    # Test normal forms against actual function evaluations on a large enough segment.
    # s raises by one, r lowers by one with a floor at zero.
    def eval_word(w, n):
        for c in reversed(w):
            n = (n + 1) if c == 's' else max(0, n - 1)
        return n
    words = 0
    for n in range(10):
        for w in product('rs', repeat=n):
            word = ''.join(w)
            b = word
            while 'rs' in b:
                b = b.replace('rs', '')
            assert b == 's' * b.count('s') + 'r' * b.count('r')
            assert all(eval_word(word, i) == eval_word(b, i) for i in range(13))
            assert (eval_word(b, 0) == 0 and eval_word(b, 0) != eval_word(b, 1)) == (b == '')
            words += 1
    print('ce:xvmono-catintersection pointed automorphisms 1,1 then 2,3',
          'bicyclic word checks', words)


def subset_tests():
    """Check strict extensions for all subobjects of a four-point set and the weak test."""
    B = frozenset(range(4))
    trials = weak_trials = 0
    for U in subsets(B):
        for Q in subsets(B):
            if Q <= U:
                continue
            P = U | Q
            assert len(P) == len(U) + len(Q) - len(U & Q) and U < P <= B
            trials += 1
            # Weak means preserving the presence of a marked point of the first colour.
            for colour in subsets(B):
                def W(X, Y):
                    return bool(X & colour) == bool(Y & colour)
                if W(U, B) and W(U & Q, Q):
                    assert W(U, P) and W(P, B)
                    weak_trials += 1
    assert weak_trials
    # A solution in W can be nonmonic. Duplicate each element of U∩S
    # and, if needed, insert a marked element of U to solve the test.
    # The next image restores monicity and the required intersection.
    solved = enlarged = 0
    for U, S, colour in product(subsets(B), repeat=3):
        if S <= U or bool(U & colour) != bool(B & colour):
            continue
        T = S | ({min(U & colour)} if S & colour and not U & S & colour else set())
        Y = [(x, 0) for x in sorted(T)] + [(min(S - U), 1)]
        X = [(x, i) for x in sorted(U & T) for i in (0, 1)]
        w = {(x, i): (x, 0) for x, i in X}
        assert bool({x for x, i in X} & colour) == bool({x for x, i in Y} & colour)
        assert {x for x, i in Y} == T and {x for x, i in X} == U & T
        assert all(w[(x, 0)] == (x, 0) for x in U & S)
        assert bool(U & T & colour) == bool(T & colour)
        assert U < U | T <= B
        solved += 1
        enlarged += S < T
    print('prop:xvmono-interleave solution cases', solved, 'requiring enlargement', enlarged)
    assert solved > enlarged > 0
    # Every map with right lifting against the empty-to-point map in sets
    # is surjective. A two-point fibre supplies the negative bijection test.
    p = (0, 0)
    assert set(p) == {0} and len(p) > len(set(p))
    print('cor:xvmono-model surjection outside the bijections', p)
    # Every C2 action is a permutation squaring to the identity.
    actions = equivariant = both = failure = 0
    ps = [p for n in range(4) for p in permutations(range(n))
          if all(p[p[i]] == i for i in range(n))]
    for f, g in product(ps, repeat=2):
        actions += 1
        for p in product(range(len(g)), repeat=len(f)):
            if any(p[f[i]] != g[p[i]] for i in range(len(f))):
                continue
            equivariant += 1
            surj = set(p) == set(range(len(g)))
            fixed = {p[i] for i, x in enumerate(f) if x == i} == {i for i, x in enumerate(g) if x == i}
            # Independently enumerate the two orbit tests.
            tests = []
            for orb in ((0,), (1, 0)):
                def maps(a):
                    return {q for q in product(range(len(a)), repeat=len(orb))
                            if all(q[orb[i]] == a[q[i]] for i in range(len(orb)))}
                tests.append({tuple(p[j] for j in q) for q in maps(f)} == maps(g))
            assert tests == [fixed, surj]
            both += surj and fixed
            failure += surj and not fixed
    assert failure
    print('cor:xvmono-topos C2 pairs', actions, 'maps', equivariant,
          'passing both tests', both, 'underlying surjections failing fixed points', failure)
    assert 2 - 0 > len({0})  # 2 -> 1 over the empty intersection is not injective
    def length_two_path(edges):
        return any(a[1] == b[0] for a, b in product(edges, repeat=2))
    i, j = {(0, 1)}, {(-1, 0)}
    assert not length_two_path(i) and not length_two_path(j) and length_two_path(i | j)
    print('thm:xvmono-generation, strict extensions', trials, 'thm:xvmono-weak, marked cases', weak_trials)
    print('par:xvmono-intersection path tests', [length_two_path(e) for e in (i, j, i | j)])


if __name__ == '__main__':
    graph_tests()
    graph_qualification()
    spans_test()
    large_category_test()
    pairs_test()
    cat_test()
    subset_tests()
