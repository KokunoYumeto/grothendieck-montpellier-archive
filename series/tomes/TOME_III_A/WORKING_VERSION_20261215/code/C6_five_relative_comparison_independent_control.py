"""Exact definition controls for the protected order-five comparison.

These check the monic family's local normalization and the cyclotomic
identities joining its periodic lift and two quadratic-cover values.
They do not certify Galois path comparison or any accepted component.
"""
from fractions import Fraction
import json


def clean(a):
    return {k: v for k, v in a.items() if v}


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, Fraction(0)) + value
    return clean(out)


def scale(n, a):
    return clean({k: n * v for k, v in a.items()})


def mul(a, b):
    out = {}
    for (i, j), value in a.items():
        for (k, ell), other in b.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, Fraction(0)) + value * other
    return clean(out)


def monomial(i=0, j=0, c=1):
    return {(i, j): Fraction(c)} if c else {}


def power(a, n):
    out = monomial()
    for _ in range(n):
        out = mul(out, a)
    return out


def cyclo_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def cyclo_scale(n, a):
    return tuple(n * x for x in a)


def cyclo_mul(a, b):
    out = [0] * 7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    for i in range(6, 3, -1):
        c = out[i]
        for j in range(4):
            out[i - 4 + j] -= c
    return tuple(out[:4])


def cyclo_power(a, n):
    out = (1, 0, 0, 0)
    for _ in range(n):
        out = cyclo_mul(out, a)
    return out


def main():
    X, one = monomial(1), monomial()
    Q = one
    for j in (1, 2, 3):
        Q = mul(Q, add(X, monomial(0, j, -1)))
    assert {key: value for key, value in Q.items() if key[0] == 0} == monomial(0, 6, -1)
    F = mul(mul(X, add(X, monomial(0, 4, -1))), Q)
    # Substitute X=t^4 u; the first coordinate now denotes the u exponent.
    scaled = {(i, j + 4*i - 14): c for (i, j), c in F.items()}
    assert all(j >= 0 for _, j in scaled)
    expected = mul(X, add(X, scale(-1, one)))
    for j in (1, 2, 3):
        expected = mul(expected, add(monomial(1, j), scale(-1, one)))
    assert scaled == expected
    local_y_squared = mul(X, add(X, monomial(0, 4, -1)))
    center = add(X, monomial(0, 4, Fraction(-1, 2)))
    assert add(power(center, 2), scale(-1, local_y_squared)) == monomial(0, 8, Fraction(1, 4))

    z, c_one = (0, 1, 0, 0), (1, 0, 0, 0)
    assert cyclo_power(z, 5) == c_one
    s = cyclo_scale(-1, cyclo_power(z, 3))
    assert cyclo_power(s, 2) == z
    assert cyclo_power(s, 5) == cyclo_scale(-1, c_one)
    assert cyclo_power(s, 10) == c_one
    cover_value = cyclo_add(c_one, cyclo_scale(-1, cyclo_power(z, 4)))
    difference = cyclo_add(z, cyclo_scale(-1, c_one))
    assert cyclo_mul(cyclo_power(s, 2), cover_value) == difference
    # The unsigned periodic lift is not the endpoint of the positive
    # trivialization over v^10=u: its Y-factor is v^5=-1.
    assert cyclo_power(s, 5) != c_one

    print(json.dumps({
        'status': 'PASS',
        'local_unit_at_X_zero': '-t^6',
        'first_cluster_scaling': 'X=t^4*u, Y=t^7*v',
        'scaled_curve': 'v^2=u*(u-1)*(t*u-1)*(t^2*u-1)*(t^3*u-1)',
        'node_identity': '(X-t^4/2)^2-X*(X-t^4)=t^8/4',
        'cyclotomic_ring': 'Z[z]/(z^4+z^3+z^2+z+1)',
        'positive_tenth_root': 's=-z^3; s^2=z; s^5=-1',
        'quadratic_cover_match': 's^2*(1-z^-1)=z-1',
        'adverse_unsigned_periodic_lift_rejected': True,
        'scope': 'Exact polynomial identities only; actual arithmetic path and Tate statements are proved separately.'
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
