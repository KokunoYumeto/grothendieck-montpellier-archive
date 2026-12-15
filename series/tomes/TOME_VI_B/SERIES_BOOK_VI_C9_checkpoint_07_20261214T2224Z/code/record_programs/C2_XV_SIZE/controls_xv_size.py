"""Definition-level finite controls for the diagram lift and ideal examples.

Run python3 controls_xv_size.py. No external dependencies. Finite tests do
not purport to check the cardinal statements by enumeration.
"""
from itertools import product


def functions(m, n):
    return list(product(range(n), repeat=m))


def compose(g, f):
    return tuple(g[x] for x in f)


def diagram_counts():
    """Finite interval with a noninjective transition at both vertices."""
    q = (0, 0, 1)
    tested = missing_naturality = missing_transition = 0
    for x in functions(2, 2):
        # Lift along q to three generators. Deliberately choose distinct
        # lifts of 0 for different preimages.
        lift = lambda v, k: 2 if v else k % 2
        before = tuple(lift(x[i], i) for i in q)
        after = tuple(lift(x[i], i + 1) for i in range(2))
        assert compose(q, before) == compose(x, q)
        assert compose(q, after) == x
        for z in functions(2, 2):
            direct = {(h, k) for h, k in product(functions(2, 2), repeat=2)
                      if compose(z, h) == compose(k, x)}
            quotient = set()
            for h0, k0 in product(functions(3, 2), repeat=2):
                for h, k in product(functions(2, 2), repeat=2):
                    controlled = (h0 == compose(h, q) and k0 == compose(k, q))
                    natural = (compose(z, h0) == compose(k0, before)
                               and compose(z, h) == compose(k0, after))
                    if controlled and natural:
                        quotient.add((h, k))
                    if controlled and not natural:
                        missing_naturality += 1
                    if natural and not controlled:
                        missing_transition += 1
            tested += 1
            assert direct == quotient
    assert missing_naturality > 0 and missing_transition > 0
    return tested, missing_naturality, missing_transition


def kernels():
    """All 2 by 2 matrices over a product of three binary fields."""
    tests = 0
    for entries in product(range(8), repeat=4):
        a, b, c, d = entries
        kernel = {(v, w) for v, w in product(range(8), repeat=2)
                  if (a & v) == (b & w) and (c & v) == (d & w)}
        basis = [[0, 0], [0, 0]]
        for bit in (1, 2, 4):
            # Restrict solutions to one coordinate. In binary dimension
            # two the first two distinct nonzero vectors form a basis.
            local = sorted({(v & bit, w & bit) for v, w in kernel} - {(0, 0)})
            for i, (v, w) in enumerate(local[:2]):
                basis[i][0] |= v
                basis[i][1] |= w
        (e, f), (g, h) = basis
        generated = {((e & r) ^ (g & s), (f & r) ^ (h & s))
                     for r, s in product(range(8), repeat=2)}
        assert generated == kernel
        tests += 1
    return tests


def conormal():
    """Truncate binary polynomials on three variables after degree two.

    Coefficients are bits on the basis 1, x, y, z, xx, xy, xz, yy, yz, zz.
    I-squared is computed as a linear span of products, not assumed.
    """
    from itertools import combinations_with_replacement
    mon = [()] + [(i,) for i in range(3)] + list(combinations_with_replacement(range(3), 2))
    lookup = {m: i for i, m in enumerate(mon)}
    def mul(a, b):
        m = tuple(sorted(mon[a] + mon[b]))
        return 0 if len(m) > 2 else 1 << lookup[m]
    square = {0}
    for i, j in product(range(1, len(mon)), repeat=2):
        w = mul(i, j)
        square |= {v ^ w for v in square}
    ideal = range(0, 1 << len(mon), 2)
    quotients = {min(x ^ w for w in square) for x in ideal}
    assert len(quotients) == 8
    assert 1 << 3 not in {a ^ b ^ w for a in (0, 2) for b in (0, 4) for w in square}
    assert all((1 << i) in square for i in range(4, 10))
    return len(ideal), len(square), len(quotients)


if __name__ == '__main__':
    print('interval diagrams, spurious assignments deleting naturality or transitions', diagram_counts())
    print('coordinate-kernel matrices tested', kernels())
    print('binary polynomial ideal, square, conormal sizes', conormal())
    # Lifting an image need not lift the transition. A two-point set maps
    # identically to itself and then collapses to a point. At the middle
    # stage the chosen representative for the image is the first point.
    transition, chosen = (0, 1), (0, 0)
    collapse = (0, 0)
    assert transition != chosen and compose(collapse, transition) == compose(collapse, chosen)
    print('premature equality rejected, next-stage equality verified')
