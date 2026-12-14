"""Finite algebra tests for the two F.14 arguments. Python 3.10+.

All input data are below. The finite directed graph model suppresses degrees
and tests only the coefficient recursion. The pending-variable examples are
homogeneous in BP degrees. No calculation in this file verifies the external
spectral inputs or infers a theorem from a finite sample.
"""
from itertools import product
from collections import defaultdict


def delayed():
    # Truncated polynomial ring on n variables. Monomials below exponent d+1
    # survive. At resolution i impose (x1,...,xi)^d. Test a length-d product.
    for d, n, p in ((1, 5, 2), (2, 4, 3), (3, 4, 2)):
        words = [a for a in product(range(d+1), repeat=n) if sum(a) == d]
        tested = early = 0
        for j in range(n+1):
            for l in range(j+1, n+1):
                relevant = [a for a in words if not any(a[l:])]
                for i in range(j, n+1):
                    zero = all(sum(a[:i]) >= d for a in relevant)
                    assert zero == (i >= l)
                    tested += 1
                    early += not zero
        # An element of k^n is observed by its finite prefixes. Distinct
        # sequences are separated at the first differing coordinate. Replacing
        # all stages by the penultimate one leaves p coincident answers.
        seq = list(product(range(p), repeat=n))
        full = {tuple(w[:i] for i in range(1, n+1)) for w in seq}
        short = {tuple(w[:i] for i in range(1, n)) for w in seq}
        assert len(full) == p**n == p*len(short)
        # Finite supports approximate the all-ones element to arbitrary finite
        # precision, but no fixed shorter support extends all the tests.
        for bound in range(n):
            assert (1,)*bound+(0,)*(n-bound) != (1,)*n
        print('delayed', d, 'tests', tested, 'negative early stages', early,
              'prefixes', len(full), 'with last test omitted', len(short))


def action(matrix, w):
    # Encode a vector as two low bits. A matrix is a pair of columns.
    return (matrix[0] if w & 1 else 0) ^ (matrix[1] if w & 2 else 0)


def graph_tests():
    # A stationary pair (A_0,A_1), where exponent one is top, has only
    # three possible nonzero vectors in dimension two over the field of two.
    mats = list(product(range(4), repeat=2))
    good = bad = words = cancelled = 0
    for A in product(mats, repeat=2):
        vectors = set(range(4))
        successors = {}
        for v in vectors:
            w, seen, target = v, set(), set()
            while w not in seen:
                seen.add(w)
                target.add(action(A[0], w))
                w = action(A[1], w)
            successors[v] = target
        level = {0}
        while True:
            nxt = {v for v in vectors if successors[v] <= level}
            assert level <= nxt
            assert all((x ^ y) in nxt for x in nxt for y in nxt)
            assert all(action(A[1], v) in nxt and action(A[0], v) in level for v in nxt)
            if nxt == level:
                break
            level = nxt
        # Independent reachability by graph closure. A bad path has a cycle
        # containing the edge for exponent zero and avoiding vector zero.
        reachable = {(v, action(a, v)) for v in range(1, 4) for a in A
                     if action(a, v)}
        reachable |= {(v, v) for v in range(1, 4)}
        for u in range(1, 4):
            reachable |= {(a, b) for a in range(1, 4) for b in range(1, 4)
                          if (a, u) in reachable and (u, b) in reachable}
        unstable = {v for v in range(1, 4) for w in range(1, 4)
                    if (v, w) in reachable and (action(A[0], w), w) in reachable}
        assert level == vectors - unstable
        if unstable:
            bad += 1
        else:
            good += 1
        # Expand instead by individual matrix entries, including cancellations.
        for v in range(1, 4):
            stage = {((), j) for j in range(2) if v & (1 << j)}
            for length in range(1, 6):
                terms = set()
                for prefix, col in stage:
                    for e, matrix in enumerate(A):
                        for row in range(2):
                            if matrix[col] & (1 << row):
                                m = (prefix+(e,), row)
                                cancelled += m in terms
                                terms ^= {m}
                stage = terms
                for path in product(range(2), repeat=length):
                    w = v
                    for e in path:
                        w = action(A[e], w)
                    assert w == sum(1 << j for j in range(2) if (path, j) in stage)
                    words += 1
                    if w and 0 in path:
                        r = path.index(0)
                        shifted = {(a[:r]+(1,)+a[r+1:], j)
                                   for a, j in stage if not a[r]}
                        out = path[:r]+(1,)+path[r+1:]
                        assert w == sum(1 << j for j in range(2) if (out, j) in shifted)
    assert good and bad and cancelled
    print('matrix pairs', good+bad, 'all paths eventually top', good,
          'admit bad path', bad, 'coefficient words', words, 'cancellations', cancelled)
    assert action((3, 3), action((3, 3), 1)) == 0  # entry paths alone lie


def pending():
    # R_i has v_1,...,v_i truncated at fourth powers. At steps 2..5
    # use the polynomial v_i + v_1 v_{i-1}^2. At step 6 use v_6.
    # Compare transitions consuming labels at last use. Variables outside
    # the finite window are arbitrary scalars and need no simulation.
    n = 6
    z = (0,)*n
    def unit(i):
        return tuple(int(j == i) for j in range(1,n+1))
    def plus(x,y):
        return tuple(a+b for a,b in zip(x,y))
    def weight(x):
        return sum(2*(2**i-1)*a for i,a in enumerate(x, 1))
    polys = {i: [unit(i)] for i in range(1,n+1)}
    for i in range(2,n):
        q = plus(unit(1), plus(unit(i-1), unit(i-1)))
        assert weight(q) == weight(unit(i))
        polys[i].append(q)
    last = {j:max(i for i,P in polys.items() for a in P if a[j-1])
            for j in range(1,n+1)}
    def split(label, step):
        active = tuple(a if last[i] <= step else 0 for i,a in enumerate(label,1))
        return active, tuple(a-b for a,b in zip(label,active))
    def evolve(data, i, delayed):
        out = set()
        for scalar, label in data:
            for term in polys[i]:
                new = plus(label, term)
                if max(new) >= 4:
                    continue
                coeff, rem = split(new,i) if delayed else (new,z)
                coeff = plus(scalar, coeff)
                if any(a >= 4 and (last[j] if delayed else j) <= i
                       for j,a in enumerate(coeff,1)):
                    continue
                out ^= {(coeff,rem)}
        return out
    def evaluate(data, i):
        out = set()
        for c,m in data:
            v = plus(c,m)
            if max(v[:i],default=0) < 4:
                out ^= {(v,z)}
        return out
    comparisons = nonzero = 0
    for j in range(1,5):
        for head in product(range(4), repeat=j):
            v = head+(0,)*(n-j)
            a,b = split(v,j)
            left, right = {(a,b)}, {(v,z)}
            # Both lift the same element, but equality at this stage would
            # assume premature removal of labels.
            assert evaluate(left,j) == right
            nonzero += left != right
            ordinary = right
            for i in range(j+1,n+1):
                left = evolve(left,i,True)
                right = evolve(right,i,True)
                ordinary = evolve(ordinary,i,False)
                assert evaluate(left,i) == evaluate(right,i) == ordinary
                if i >= max(last[t] for t in range(1,j+1)):
                    assert left == right
                comparisons += 1
    assert nonzero
    print('last uses',list(last.values()),'comparison squares',comparisons,
          'unequal lifts before consumption',nonzero)


def monomials():
    # Truncate at exponent three. In the lag-one examples each new multiplier
    # uses just the preceding variable. A finite prefix ignores the last gap.
    for lag_power in (1,2,3):
        total = [0]*40
        for j in range(1,40):
            total[j-1] += lag_power
        assert total[:-1] == [lag_power]*39
        rooms = sum(x+1 < 3 for x in total[:-1])
        zero = any(x >= 3 for x in total)
        assert (rooms,zero) == {1:(39,False),2:(0,False),3:(0,True)}[lag_power]
        print('lag power',lag_power,'further single multiplications',rooms,
              'prefix zero',zero)
    for p in (2,3,5,7):
        slack = [p**i-1-(p-1)*p**(i-1) for i in range(1,15)]
        assert slack[0] == 0 and min(slack[1:]) >= 1
    print('Putzstuck scalar exponents, four primes and fourteen stages passed')


if __name__ == '__main__':
    delayed()
    graph_tests()
    pending()
    monomials()
