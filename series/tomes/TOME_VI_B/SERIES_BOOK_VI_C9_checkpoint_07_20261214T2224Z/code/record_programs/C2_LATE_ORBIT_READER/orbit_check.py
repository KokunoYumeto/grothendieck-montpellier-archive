"""Small finite tests for the orbit argument, using the standard library only.

Inputs are the finite groups and primes in main(). The script tests the finite
algebra and the degreewise groupoids. It does not compute a stable homotopy
category or verify the external results of Bousfield and Levy.
"""
from itertools import product
from collections import defaultdict


def cyclic(n):
    return [[(i + j) % n for j in range(n)] for i in range(n)]


def dihedral(n):
    # Pairs (i, b) act by x -> i + (-1)^b x on Z/n, in order with id first.
    elements = list(product(range(n), range(2)))
    return [[elements.index(((i + (-1)**b * j) % n, b ^ c))
             for j, c in elements] for i, b in elements]


def group_check(table):
    n = len(table)
    for x, y, z in product(range(n), repeat=3):
        assert table[table[x][y]][z] == table[x][table[y][z]]
    for x in range(n):
        assert table[0][x] == x == table[x][0]
        assert sorted(table[x]) == list(range(n))
        assert sorted(row[x] for row in table) == list(range(n))


def row_basis(rows, p):
    pivots = {}
    for row in rows:
        row = [x % p for x in row]
        for i in sorted(pivots):
            c = row[i]
            row = [(x - c*y) % p for x, y in zip(row, pivots[i])]
        if any(row):
            i = next(i for i, x in enumerate(row) if x)
            scale = pow(row[i], -1, p)
            pivots[i] = [(scale * x) % p for x in row]
    return list(pivots.values())


def translate_difference(v, h, table):
    result = [-x for x in v]
    for j, x in enumerate(v):
        result[table[h][j]] += x
    return result


def powers(table, p):
    group_check(table)
    n = len(table)
    basis = [[int(i == j) for i in range(n)] for j in range(n)]
    dimensions = [n]
    while True:
        basis = row_basis((translate_difference(v, h, table)
                           for v in basis for h in range(n)), p)
        dimensions.append(len(basis))
        if not basis or len(basis) == dimensions[-2]:
            return dimensions
        assert len(basis) < dimensions[-2]


def nerve(p, r):
    # A is the regular module for the cyclic group of order p.
    # A' is the kernel of the ordinary sum. Q is the trivial line.
    def rotate(u):
        return u[-1:] + u[:-1]

    def residue(u):
        return sum(u) % p

    def image(x):
        return tuple(map(residue, x))

    def action(x):
        return tuple(map(rotate, x))

    def endpoint(x, a):
        # Commutative squares for a string of r arrows and r+1 coordinates.
        return tuple(tuple((t + u - v) % p for t, u, v in zip(edge, b, c))
                     for edge, b, c in zip(x, a[1:], a))

    A = list(product(range(p), repeat=p))
    kernel = [v for v in A if not residue(v)]
    all_strings = list(product(A, repeat=r))
    changes = list(product(kernel, repeat=r+1))
    fibres = defaultdict(list)
    for x in all_strings:
        fibres[image(x)].append(x)
    # Essential surjectivity. Check every source-target pair for fullness
    # and faithfulness by recording all possible (target, first change).
    assert set(fibres) == set(product(range(p), repeat=r))
    checked = 0
    for x in all_strings:
        seen = set()
        assert image(action(x)) == image(x)
        for a in changes:
            y = endpoint(x, a)
            assert endpoint(action(x), action(a)) == action(y)
            assert action(a)[0] == rotate(a[0])
            assert image(x) == image(y)
            assert (y, a[0]) not in seen
            seen.add((y, a[0]))
            checked += 1
        assert seen == set(product(fibres[image(x)], kernel))
    # Negative test. A degreewise equivalence of underlying groupoids
    # need not induce essential surjectivity on strict fixed groupoids.
    fixed_classes = {image(x) for x in all_strings if action(x) == x}
    assert fixed_classes == {(0,)*r}
    assert len(fixed_classes) < p**r
    # Negative test. Forget the first change and full faithfulness fails.
    zero = ((0,)*p,)*r
    assert sum(endpoint(zero, a) == zero for a in changes) == len(kernel) > 1
    print(f'nerve p={p} r={r} objects={len(all_strings)} morphisms={checked} '
          f'target_classes={len(fibres)} strict_fixed_image={len(fixed_classes)} '
          f'automorphisms={len(kernel)}')


def transport(table):
    n = len(table)
    inv = [row.index(0) for row in table]
    # Probe the projection formula with Z the regular G-set, a faithful action.
    def transport_by_inverse(g, z):
        return table[inv[g]][z]

    def transport_forward(g, z):
        return table[g][z]

    bad = 0
    for h, g, z in product(range(n), repeat=3):
        hg, hz = table[h][g], table[h][z]
        assert transport_by_inverse(hg, hz) == transport_by_inverse(g, z)
        bad += transport_forward(hg, hz) != transport_forward(g, z)
    assert bad
    print(f'transport order={n} correct_failures=0 forward_failures={bad}')


def telescope():
    # Right differences in F_2[C_3] test the finite non-p-group witness.
    v = [1, 0, 0]
    seen = set()
    while tuple(v) not in seen:
        assert any(v)
        seen.add(tuple(v))
        v = [x % 2 for x in translate_difference(v, 1, cyclic(3))]
    # The same choice in F_3[C_3] must terminate.
    w = [1, 0, 0]
    for _ in range(3):
        w = [x % 3 for x in translate_difference(w, 1, cyclic(3))]
    assert not any(w)
    # For Z, choose the next translation larger than the current width.
    support = {0}
    for _ in range(12):
        step = 1 + max(support) - min(support)
        moved = {j + step for j in support}
        assert moved.isdisjoint(support)
        support ^= moved
    assert len(support) == 2**12
    print('shift C3 over F2 repeats without zero after', len(seen),
          'distinct vectors. C3 over F3 dies by 3. Z support at step 12 is', len(support))


def main():
    for name, table, p, expected in [
        ('C2', cyclic(2), 2, [2, 1, 0]),
        ('C3', cyclic(3), 3, [3, 2, 1, 0]),
        ('D8', dihedral(4), 2, [8, 7, 5, 3, 1, 0]),
        ('C3', cyclic(3), 2, [3, 2, 2]),
        ('S3', dihedral(3), 2, [6, 5, 4, 4]),
    ]:
        result = powers(table, p)
        print(f'{name} p={p} dimensions={result}')
        assert result == expected
    for p, r in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2)]:
        nerve(p, r)
    transport(cyclic(3))
    transport(dihedral(4))
    telescope()
    print('All expected positive and negative checks passed.')


if __name__ == '__main__':
    main()
