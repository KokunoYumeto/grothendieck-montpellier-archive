#!/usr/bin/env python3
"""Finite controls for the infinite-level puncture theorem.

Two independent closed-set enumeration methods are compared exactly:
lectic NextClosure and intersections of all orthogonal neighborhoods.
The finite deleted square is a deliberately failing density control;
it is never used to approximate the theorem's infinite order.
"""
from datetime import datetime, timezone
from itertools import product


def require(test, label):
    if not test:
        raise AssertionError(label)


def quotient_data(points):
    le = lambda a, b: all(x <= y for x, y in zip(a, b))
    pairs = [(a, b) for a in points for b in points if a != b and le(a, b)]
    neighbors = [sum(1 << j for j, (c, d) in enumerate(pairs)
                     if le(b, c) or le(d, a)) for a, b in pairs]
    return pairs, neighbors


def polarity(neighbors):
    full = (1 << len(neighbors)) - 1
    def polar(value):
        result = full
        while value:
            low = value & -value
            result &= neighbors[low.bit_length() - 1]
            value -= low
        return result
    return polar, lambda a: polar(polar(a))


def lectic(neighbors):
    _, closure = polarity(neighbors)
    a = closure(0)
    result = []
    while True:
        result.append(a)
        for i in range(len(neighbors)-1, -1, -1):
            if not a & (1 << i):
                lower = (1 << i)-1
                b = closure((a & lower) | (1 << i))
                if (b & lower) == (a & lower):
                    a = b
                    break
        else:
            return result


def intersection_enumeration(neighbors):
    # Polars are precisely intersections of neighborhoods; every polar is
    # double-polar closed, and every closed set is itself a polar.
    family = {(1 << len(neighbors))-1}
    for row in neighbors:
        family |= {old & row for old in tuple(family)}
    return family


def describe(value, pairs):
    return [pairs[i] for i in range(len(pairs)) if value & (1 << i)]


def inspect(points, label):
    pairs, neighbors = quotient_data(points)
    n = len(pairs)
    full = (1 << n)-1
    for i, row in enumerate(neighbors):
        require(not row & (1 << i), (label, 'irreflexive', i))
        for j in range(n):
            require(bool(row & (1 << j)) == bool(neighbors[j] & (1 << i)),
                    (label, 'symmetric', i, j))
    polar, closure = polarity(neighbors)
    a_list = lectic(neighbors)
    b_set = intersection_enumeration(neighbors)
    require(len(a_list) == len(set(a_list)), (label, 'no lectic repetitions'))
    require(set(a_list) == b_set, (label, 'independent enumeration equality'))
    ordered = sorted(b_set, key=lambda a: (a.bit_count(), a))
    for a in ordered:
        require(closure(a) == a, (label, 'closed', a))
        require(polar(a) in b_set and polar(polar(a)) == a,
                (label, 'involution', a))
        require((a & polar(a)) == 0 and closure(a | polar(a)) == full,
                (label, 'ortholattice complement', a))
    failures = []
    comparable = 0
    for a in ordered:
        pa = polar(a)
        for b in ordered:
            if a & ~b:
                continue
            comparable += 1
            residue = b & pa
            result = closure(a | residue)
            if result != b:
                failures.append((a, b, residue, result))
    print(label)
    print('  points:', len(points), 'proper quotients:', n,
          'closed sets:', len(ordered), 'comparable pairs:', comparable)
    print('  both exact enumeration methods agree; all complement identities pass')
    print('  orthomodular failures:', len(failures))
    if failures:
        a, b, residue, result = min(failures,
                                   key=lambda w: (w[1].bit_count(), w[0].bit_count(), w))
        print('  witness A =', describe(a, pairs))
        print('  witness B =', describe(b, pairs))
        print('  B intersect A-perp =', describe(residue, pairs))
        print('  closure(A union residue) =', describe(result, pairs))
        print('  B differs from the computed closure exactly.')
    return pairs, neighbors, failures


def main():
    print('UNBOUNDED PUNCTURE FAMILY: EXACT FINITE CONTROLS')
    print('UTC:', datetime.now(timezone.utc).isoformat())
    complete = list(product((-1, 0, 1), repeat=2))
    removed = [p for p in complete if p != (0, 0)]
    pairs, neighbors, good = inspect(complete, 'Complete finite square')
    _, _, bad = inspect(removed, 'Finite punctured square: failed replacement')
    require(not good, 'known complete-lattice recovery')
    require(bool(bad), 'negative orthomodularity control must fail')
    a, b = (0, 0), (0, 1)
    le = lambda x, y: all(u <= v for u, v in zip(x, y))
    between = [x for x in removed if x != a and x != b and le(a, x) and le(x, b)]
    require(between == [], 'finite incident interval is empty')
    q = pairs.index((a, b))
    full = (1 << len(pairs))-1
    require(neighbors[q] != full, 'polar of missing quotient differs from empty-family polar')
    require(not neighbors[q] & (1 << q), 'quotient itself separates the polar tests')
    print('Finite density failure: retained (a,b) is empty for a=(0,0), b=(0,1).')
    print('Its empty representing family has full polar, whereas [a,b] is not orthogonal to itself.')
    print('The infinite theorem instead uses the retained sequence (0,1/k), k>1, with infimum (0,0).')
    print('PASS: complete-square recovery and required failed replacement are both certified.')
    print('Scope: finite controls only; endpoint infima, arbitrary S, the two unbounded ends')
    print('and the full-support maps are proved by the printed infinite-order argument.')


if __name__ == '__main__':
    main()
