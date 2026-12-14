"""Finite controls for Chapter 40, comparison reader blind37.

Run with Python 3 and assertions enabled. All data are generated here.
"""
from itertools import combinations, product
from math import factorial


def subsets(xs):
    xs = tuple(xs)
    for k in range(len(xs) + 1):
        for x in combinations(xs, k):
            yield frozenset(x)


def graph(v, e):
    h = frozenset(v), frozenset(e)
    assert all({a, b} <= h[0] for a, b, *_ in h[1])
    return h


def subgraphs(B):
    for xs in subsets(B[0]):
        for edge_set in subsets(e for e in B[1] if set(e[:2]) <= xs):
            yield graph(xs, edge_set)


def pi_zero(X):
    blocks = {frozenset([i]) for i in X[0]}
    for a, b, *_ in X[1]:
        meeting = {z for z in blocks if a in z or b in z}
        blocks = (blocks - meeting) | {frozenset().union(*meeting)}
    return blocks


def weak(X, Y):
    assert X[0] <= Y[0] and X[1] <= Y[1]
    # Each target component contains exactly one source component.
    return all(sum(bool(z & x) for x in pi_zero(X)) == 1 for z in pi_zero(Y))


def meet(X, Y):
    return graph(X[0] & Y[0], X[1] & Y[1])


def join(X, Y):
    return graph(X[0] | Y[0], X[1] | Y[1])


def extension():
    # W consists of bijections on undirected connected components.
    B = graph(range(4), combinations(range(4), 2))
    count = good = escape = invalid_restriction = invalid_step = 0
    for U, S in product(list(subgraphs(B)), repeat=2):
        if not weak(U, B):
            continue
        count += 1
        P = join(U, S)
        q = meet(U, S)
        # Surjectivity and injectivity of the comparison of union with pushout.
        for k in range(2):
            assert len(P[k]) == len(U[k]) + len(S[k]) - len(q[k])
        if weak(q, S):
            assert weak(U, P) and weak(P, B)
            good += 1
            escape += (U != P)
        else:
            invalid_restriction += 1
            invalid_step += (not weak(U, P) or not weak(P, B))
    assert 0 < invalid_step < invalid_restriction
    print('40.12, four vertices, nested tests', count, 'weak restrictions', good,
          'strict expansions', escape, 'bad restrictions', invalid_restriction,
          'failed steps without restriction test', invalid_step)


def interleave():
    # U is a path [0..m] with a loop at zero. B also has a vertex -1 and
    # an edge from -1 to every vertex of U. S0 is the one-vertex graph {-1}.
    # An arrow w_i duplicates the loop in its source. Its target S_(i+1)
    # includes the path 0..i and one extra vertex of U whenever possible.
    failures = nonmonic = 0
    for m in range(1, 13):
        def path(i):
            return graph(range(i+1), [(0, 0, 'x')] + [(u, u+1) for u in range(i)])
        U = path(m)
        B = join(U, graph(range(-1, m+1), [(-1, u) for u in range(m+1)]))
        S = graph([-1], [])
        assert weak(U, B)
        stage = []
        for i in range(m+1):
            V = path(i)
            D = join(V, graph([0], [(0, 0, 'y')]))
            j = min(i+1, m)
            T = join(V, graph(range(-1, j+1), [(-1, u) for u in range(j+1)]))
            # The two squares factor the actual transition, including both sorts.
            alpha = meet(U, S)
            assert all(alpha[k] <= V[k] and S[k] <= T[k] for k in range(2))
            def image(e):
                return (0, 0, 'x') if e == (0, 0, 'y') else e
            assert {image(e) for e in D[1]} == V[1] <= meet(U,T)[1]
            assert D[0] == V[0] <= meet(U,T)[0]
            assert all(image(e) == e for e in alpha[1])
            assert len(D[1]) > len(V[1]) and len(pi_zero(D)) == len(pi_zero(T)) == 1
            nonmonic += 1
            # The image need not supply the entire next intersection.
            assert weak(meet(U,T), T) == (i == m)
            failures += i < m
            S = T
            stage.append((D,T))
        assert S == B
        # All maps in the solution diagram project the extra loop to the old one.
        # The infinite constant tail with this idempotent splits onto U -> B.
        for (D,T), (E,R) in product(stage, repeat=2):
            if T[1] <= R[1]:
                assert all(image(e) in E[1] and image(image(e)) == image(e) for e in D[1])
                assert T[0] <= R[0]
        assert {image(e) for e in D[1]} == U[1] and D[0] == U[0]
    print('40.13, twelve chains, nonmonic solutions', nonmonic,
          'nonweak next intersections', failures, 'longest initial run', m)


def classification():
    # Every arrow is monic in the finite lattice; all maps factor as id then self.
    # Compare the pushout test with the two lifting tests and factorization.
    O = tuple(subsets(range(2)))
    arrows = {(a,b) for a,b in product(O, repeat=2) if a <= b}
    diagonal = {(a,a) for a in O}
    def lifts(i,p):
        return not (i[0] <= p[0] and i[1] <= p[1]) or i[1] <= p[0]
    def right(C):
        return {p for p in arrows if all(lifts(i,p) for i in C)}
    def left(F):
        return {i for i in arrows if all(lifts(i,p) for p in F)}
    tf = right(arrows)
    assert tf == diagonal
    tot = stable = bad = 0
    for extra in subsets(arrows-diagonal):
        W = diagonal | extra
        if any(sum(e in W for e in ((a,b),(b,c),(a,c))) == 2
               for a,b,c in product(O,repeat=3) if a <= b <= c):
            continue
        tot += 1
        F = right(W)
        assert tf == F & W
        ok = W == left(F) and all(
            any((a,b) in W and (b,c) in F for b in O)
            for a,c in arrows)
        po = all((c,b|c) in W for a,b in W for c in O if a <= c)
        assert ok == po
        stable += ok
        bad += not ok
    assert bad and stable
    print('40.14, diamond classes with two out of three', tot,
          'both pushout stability and factorization', stable, 'neither', bad)


def categorical():
    # Teixeira's two distinct one-sided equations on an opposite pair of arrows.
    # Count compatible cocones valued at each pair of finite sets in a skeleton.
    terms = left = right = both = 0
    for m,n in product(range(5), repeat=2):
        local = 0
        for f,g in product(product(range(n), repeat=m), product(range(m), repeat=n)):
            terms += 1
            a = all(g[f[i]] == i for i in range(m))
            b = all(f[g[i]] == i for i in range(n))
            left += a and not b
            right += b and not a
            if a and b:
                assert m == n and tuple(f.index(i) for i in range(n)) == g
                local += 1
                both += 1
        assert local == (factorial(m) if m == n else 0)
    assert left and right
    print('40.15, opposite arrows on sets through four elements', terms,
          'first equation alone', left, 'second alone', right, 'both', both)

    # The pointed pair functor identifies all diagonal pairs.
    def pointed(n):
        return {None} | {(i,j) for i,j in product(range(n),repeat=2) if i != j}
    def action(f,a):
        if a is None or f[a[0]] == f[a[1]]:
            return None
        return (f[a[0]],f[a[1]])
    tested = nontrivial = 0
    for i,j in product(range(6), repeat=2):
        for f in product(range(j),repeat=i):
            tested += 1
            passes = len({action(f,t) for t in pointed(i)}) == len(pointed(i)) == len(pointed(j))
            bijective = i == j and len(set(f)) == j
            assert passes == (bijective or (i == 0 and j == 1))
            nontrivial += passes and not bijective
    assert [len(pointed(i)) for i in (0,1,2)] == [1,1,3]
    print('40.15, ordered-pair test on all functions through five elements',
          tested, 'nonbijective passes', nontrivial)

if __name__ == '__main__':
    extension()
    interleave()
    classification()
    categorical()
