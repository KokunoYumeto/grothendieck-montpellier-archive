#!/usr/bin/env python3
"""Exact finite diagnostics for native 101.92; no GT-image inference."""

from itertools import product


class QuotientRing:
    """(Z/8)[X]/f, with f monic and stored in ascending order."""

    def __init__(self, polynomial):
        assert polynomial[-1] == 1
        self.f = tuple(a % 8 for a in polynomial)
        self.n = len(polynomial) - 1
        self.zero = (0,) * self.n
        self.one = (1,) + (0,) * (self.n - 1)
        self.x = (0, 1) + (0,) * (self.n - 2)

    def add(self, u, v):
        return tuple((a + b) % 8 for a, b in zip(u, v))

    def negate(self, u):
        return tuple(-a % 8 for a in u)

    def multiply(self, u, v):
        out = [0] * (2 * self.n - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                out[i + j] += a * b
        for k in range(len(out) - 1, self.n - 1, -1):
            coefficient = out[k] % 8
            for j in range(self.n):
                out[k - self.n + j] -= coefficient * self.f[j]
        return tuple(a % 8 for a in out[:self.n])

    def power(self, u, exponent):
        answer = self.one
        while exponent:
            if exponent & 1:
                answer = self.multiply(answer, u)
            u = self.multiply(u, u)
            exponent //= 2
        return answer

    def inverse_principal(self, u):
        # u=1+n, n in 2O, so n^3=0 modulo eight.
        n = self.add(u, self.negate(self.one))
        answer = self.add(self.add(self.one, self.negate(n)), self.multiply(n, n))
        assert self.multiply(u, answer) == self.one
        return answer

    def principal_units(self):
        return [
            ((1 + 2 * a[0]) % 8,) + tuple(2 * b for b in a[1:])
            for a in product(range(4), repeat=self.n)
        ]

    def substitution(self, exponent):
        generator = self.power(self.x, exponent)
        columns = [self.one]
        for _ in range(1, self.n):
            columns.append(self.multiply(columns[-1], generator))

        def apply(u):
            return tuple(
                sum(u[j] * columns[j][i] for j in range(self.n)) % 8
                for i in range(self.n)
            )

        # A substitution must preserve the actual defining polynomial.
        value = self.zero
        for coefficient in reversed(self.f):
            value = self.multiply(value, generator)
            value = self.add(value, (coefficient,) + (0,) * (self.n - 1))
        assert value == self.zero
        return apply

    def evaluate(self, coefficients):
        value = self.zero
        for coefficient in reversed(coefficients):
            value = self.multiply(value, self.x)
            value = self.add(value, (coefficient % 8,) + (0,) * (self.n - 1))
        return value


def quadratic_a(t):
    assert t % 2
    return ((t * t - 1) // 8) % 2


def quadratic_b(t):
    assert t % 2
    return ((t - 1) // 2) % 2


def monic_remainder(dividend, divisor):
    out = list(dividend)
    d = len(divisor) - 1
    for k in range(len(out) - 1, d - 1, -1):
        coefficient = out[k] % 8
        for j in range(d + 1):
            out[k - d + j] -= coefficient * divisor[j]
    return tuple(a % 8 for a in out[:d])


def degree_three_factor_of_phi7():
    # Lift the irreducible mod-2 factor X^3+X+1 by exact divisibility.
    candidates = []
    for a, b, c in product(range(4), repeat=3):
        f = (1 + 2 * a, 1 + 2 * b, 2 * c, 1)
        if not any(monic_remainder((1,) * 7, f)):
            candidates.append(f)
    assert len(candidates) == 1
    return candidates[0]


def finite_delta_case(p, primitive):
    ring = QuotientRing((1,) * p)
    s = ring.substitution(primitive)
    c = ring.substitution(p - 1)
    units = ring.principal_units()

    def norm(u):
        return ring.multiply(u, c(u))

    def difference(u):
        return ring.multiply(s(u), ring.inverse_principal(u))

    torus = {u for u in units if norm(u) == ring.one}
    difference_image = {difference(u) for u in torus}
    assert difference_image <= torus
    classes = {}
    lifts = {}
    for t in (1, 3, 5, 7):
        rational = (t,) + (0,) * (ring.n - 1)
        lifts[t] = [u for u in units if norm(u) == rational]
        assert lifts[t]
        representative = difference(lifts[t][0])
        coset = {
            ring.multiply(representative, z) for z in difference_image
        }
        assert {difference(u) for u in lifts[t]} == coset
        classes[t] = coset
    assert set().union(*classes.values()) == torus
    assert sum(len(v) for v in classes.values()) == len(torus)
    assert classes[1] == difference_image
    assert len(torus) == 4 * len(difference_image)

    # Verify the quotient law and the two independent character tables.
    first = {t: min(classes[t]) for t in classes}
    for t, u in product(classes, repeat=2):
        product_value = ring.multiply(first[t], first[u])
        assert product_value in classes[t * u % 8]
        assert quadratic_a(t * u) == (quadratic_a(t) ^ quadratic_a(u))
        assert quadratic_b(t * u) == (quadratic_b(t) ^ quadratic_b(u))
    kernel_a = set().union(*(classes[t] for t in classes if quadratic_a(t) == 0))
    kernel_b = set().union(*(classes[t] for t in classes if quadratic_b(t) == 0))
    assert kernel_a & kernel_b == difference_image
    assert len(kernel_a) == len(kernel_b) == 2 * len(difference_image)
    print(
        f"PASS p={p} modulo8: |U|={len(units)}, |T|={len(torus)}, "
        f"|(s-1)T|={len(difference_image)}; four exact Delta classes"
    )

    if p == 3:
        # The accepted companion first-layer formula in residue degree one.
        for t, coset in classes.items():
            for z in coset:
                first_layer = tuple(
                    ((z[i] - ring.one[i]) // 2) % 2 for i in range(ring.n)
                )
                assert first_layer[1] == 0
                assert first_layer[0] == quadratic_b(t)
        print("PASS p=3: actual first-layer companion agrees with b on every Delta class")
    if p == 7:
        f = degree_three_factor_of_phi7()
        local = QuotientRing(f)
        sigma = local.substitution(2)

        def local_norm(u):
            answer = local.one
            for _ in range(3):
                answer = local.multiply(answer, u)
                u = sigma(u)
            assert all(a == 0 for a in answer[1:])
            return answer[0]

        for t, coset in classes.items():
            for z in coset:
                parameter = local.evaluate(z)
                n = local_norm(parameter)
                assert quadratic_a(n) == quadratic_a(t)
                assert quadratic_b(n) == quadratic_b(t)
        print(
            f"PASS p=7: paired-factor norm characters agree with (a,b); "
            f"exact unramified cubic factor coefficients={f}"
        )
    print(
        f"PASS adverse p={p}: killing either one character alone leaves "
        "two quotient classes, so it does not imply membership in (s-1)T"
    )


def actual_sign_orbits(p):
    residues = set(range(1, p))
    factors = []
    while residues:
        a = min(residues)
        orbit = set()
        b = a
        while b not in orbit:
            orbit.add(b)
            b = 2 * b % p
        factors.append(frozenset(orbit))
        residues -= orbit
    d = len(factors[0])
    assert all(len(factor) == d for factor in factors)
    m = len(factors)
    remaining = set(range(m))
    c_orbits = []
    while remaining:
        i = min(remaining)
        negative = frozenset(-a % p for a in factors[i])
        j = factors.index(negative)
        pair = frozenset((i, j))
        c_orbits.append(pair)
        remaining -= pair
    e = len(c_orbits)
    assert e == (m if d % 2 == 0 else m // 2)
    g = next(
        a for a in range(2, p)
        if len({pow(a, j, p) for j in range(p - 1)}) == p - 1
    )
    permutation = []
    for orbit in c_orbits:
        image_factors = frozenset(
            factors.index(frozenset(g * a % p for a in factors[i]))
            for i in orbit
        )
        permutation.append(c_orbits.index(image_factors))
    sign_vectors = list(product((0, 1), repeat=e))
    images = set()
    fixed = []
    for vector in sign_vectors:
        shifted = [0] * e
        for i, value in enumerate(vector):
            shifted[permutation[i]] = value
        images.add(tuple(a ^ b for a, b in zip(shifted, vector)))
        if tuple(shifted) == vector:
            fixed.append(vector)
    assert len(fixed) == 2 and len(images) == 2 ** (e - 1)
    assert images == {v for v in sign_vectors if sum(v) % 2 == 0}
    print(
        f"PASS actual sign orbits p={p}: d={d}, m={m}, e={e}; "
        f"sign group size={2**e}, difference image size={len(images)}"
    )


def main():
    print("Native101.92: exact finite definitions; no inference about an actual GT image.")
    finite_delta_case(3, 2)
    finite_delta_case(7, 3)
    for p in (3, 7, 17, 31):
        actual_sign_orbits(p)
    print("ALL CONTROLS PASS. Infinite ranks, continuity, and named pullbacks use the complete proof.")


if __name__ == "__main__":
    main()
