"""Finite definition controls for the protected fifth-CM reconstruction.

These checks do not establish a Galois image or a torsion-field inclusion.
Those arithmetic assertions are proved in the accompanying mathematical note.
No external algebra packages or target-source proof are used.
"""
import json


def coeffs(a):
    out = []
    for _ in range(4):
        out.append(a % 3)
        a //= 3
    return out


def encode(a):
    return sum((value % 3) * 3**i for i, value in enumerate(a))


def mul(a, b):
    """F_3[z]/(z^4+z^3+z^2+z+1), in the coefficient basis."""
    aa, bb = coeffs(a), coeffs(b)
    result = [0] * 7
    for i in range(4):
        for j in range(4):
            result[i + j] += aa[i] * bb[j]
    for i in range(6, 3, -1):
        c = result[i] % 3
        for j in range(4):
            result[i - 4 + j] -= c
    return encode(result[:4])


def power(a, n):
    result = 1
    while n:
        if n & 1:
            result = mul(result, a)
        a = mul(a, a)
        n //= 2
    return result


def field_order(a):
    current = 1
    for n in range(1, 81):
        current = mul(current, a)
        if current == 1:
            return n
    raise AssertionError('nonzero element has no multiplicative order')


def metacyclic(n, action, outer=2):
    assert pow(action, outer, n) == 1
    elements = [(i, j) for i in range(n) for j in range(outer)]

    def product(x, y):
        return ((x[0] + pow(action, x[1], n) * y[0]) % n,
                (x[1] + y[1]) % outer)

    def inverse(x):
        return ((-pow(action, -x[1], n) * x[0]) % n,
                -x[1] % outer)

    def commutator(x, y):
        return product(product(product(x, y), inverse(x)), inverse(y))

    def order(x):
        current = (0, 0)
        for k in range(1, len(elements) + 1):
            current = product(current, x)
            if current == (0, 0):
                return k
        raise AssertionError('element order failed')

    return elements, product, inverse, commutator, order


def rank_mod_two(rows):
    rows = [row[:] for row in rows]
    pivot = 0
    for col in range(len(rows[0])):
        found = next((i for i in range(pivot, len(rows)) if rows[i][col]), None)
        if found is None:
            continue
        rows[pivot], rows[found] = rows[found], rows[pivot]
        for i in range(len(rows)):
            if i != pivot and rows[i][col]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def main():
    units = list(range(1, 81))
    assert all(power(a, 80) == 1 for a in units)
    generator = next(a for a in units if field_order(a) == 80)
    zeta = 3
    assert field_order(zeta) == 5
    assert power(zeta, 9) == power(zeta, 4)
    scalars = [a for a in units if power(a, 20) == 1]
    assert len(scalars) == 20
    assert {power(a, 10) for a in scalars} == {1, 2}
    four = [a for a in scalars if power(a, 4) == 1]
    assert len(four) == 4
    assert all(power(a, 3) == power(a, field_order(a) - 1) for a in four)
    allowed_orders = []
    for d in [1, 2, 4, 5, 10, 20]:
        subgroup = [power(generator, (80 // d) * j) for j in range(d)]
        assert len(set(subgroup)) == d
        if {power(a, 10) for a in subgroup} == {1, 2}:
            allowed_orders.append(d)
    assert allowed_orders == [4, 20]

    D, _, _, comm_D, _ = metacyclic(24, 5)
    D_comm = {comm_D(x, y) for x in D for y in D}
    assert D_comm == {(4 * j, 0) for j in range(6)}
    assert all((i + 2 * j) % 4 == 0 for i, j in [(0, 0), (8, 0), (16, 0)])

    M, product_M, _, comm_M, order_M = metacyclic(8, 5)
    M_comm = {comm_M(x, y) for x in M for y in M}
    assert M_comm == {(0, 0), (4, 0)}
    cyclotomic_kernel = {x for x in M if (x[0] + 2 * x[1]) % 4 == 0}
    current = (0, 0)
    cyclic_kernel = set()
    for _ in range(4):
        cyclic_kernel.add(current)
        current = product_M(current, (2, 1))
    assert current == (0, 0)
    assert cyclotomic_kernel == cyclic_kernel
    assert order_M((2, 1)) == 4
    for x in M:
        for y in M:
            bit = (x[0] * y[1] + y[0] * x[1]) % 2
            assert comm_M(x, y) == (4 * bit, 0)

    def three_signs(x, y):
        a, b, d = x
        aa, bb, dd = y
        return [(a * bb + aa * b) % 2,
                (a * dd + aa * d) % 2,
                (d * (aa + bb) + dd * (a + b)) % 2]

    A, B, C = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    table = [three_signs(A, B), three_signs(A, C), three_signs(B, C)]
    assert table == [[1, 0, 0], [0, 1, 1], [0, 0, 1]]
    assert rank_mod_two(table) == 3

    # Adverse case: without the polarization norm condition, first remove the
    # odd subgroup from all F_81^x scalars.  The remaining scalar group is C_16,
    # not C_4, and its semilinear commutators do not have the required order two.
    bad, _, _, bad_comm, _ = metacyclic(16, 3, outer=4)
    bad_values = {bad_comm(x, y) for x in bad for y in bad}
    assert bad_values == {(2 * j, 0) for j in range(8)}
    assert bad_comm((0, 1), (2, 0)) != (0, 0)

    # Pairwise distinct quadratic characters need not be jointly independent.
    bad_table = [[1, 0, 1], [0, 1, 1]]
    assert rank_mod_two(bad_table) == 2

    print(json.dumps({
        'status': 'PASS',
        'scope': 'Finite field and group definitions only; no arithmetic existence certified.',
        'field': {
            'nonzero_elements_checked': len(units),
            'primitive_generator_in_coefficient_encoding': generator,
            'polarized_scalar_count': len(scalars),
            'surjective_multiplier_subgroup_orders': allowed_orders,
            'two_primary_scalar_order': len(four),
        },
        'elliptic_groups': {
            'D35_order': len(D), 'D35_commutator_values': len(D_comm),
            'M35_order': len(M), 'M35_commutator_values': len(M_comm),
            'K5_kernel_is_cyclic_of_order': len(cyclic_kernel),
            'M35_commutator_pairs_checked': len(M)**2,
        },
        'independence': {'commutator_sign_table': table, 'rank': 3},
        'adverse_cases': {
            'unpolarized_semilinear_two_quotient_order': len(bad),
            'unpolarized_derived_order': len(bad_values),
            'unpolarized_derived_subgroup_is_not_central': True,
            'pairwise_distinct_character_triple_can_have_rank_two': True,
        },
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
