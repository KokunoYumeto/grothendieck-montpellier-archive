#!/usr/bin/env python3
"""Definition-based diagnostics for native 101.46; no arithmetic-image claim."""

from itertools import product


def primitive_residue(p):
    return next(
        g for g in range(2, p)
        if len({pow(g, k, p) for k in range(p - 1)}) == p - 1
    )


def f2_remainder(a, b):
    assert b
    while a and a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def f2_gcd(a, b):
    while b:
        a, b = b, f2_remainder(a, b)
    return a


def f2_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit in pivots:
                row ^= pivots[bit]
            else:
                pivots[bit] = row
                break
    return len(pivots)


def cyclic_shift(v, k):
    n = len(v)
    return [v[(i - k) % n] for i in range(n)]


def add_scaled(a, b, coefficient):
    return [x + coefficient * y for x, y in zip(a, b)]


def actual_operator_case(p):
    h = (p - 1) // 2
    g = primitive_residue(p)
    n = 2 * h
    powers = [pow(g, k, p) for k in range(n)]
    discrete_log = {a: k for k, a in enumerate(powers)}

    # Independent construction of Phi*: sum of actual inverse residues.
    reflex = [0] * n
    for a in range(1, h + 1):
        reflex[discrete_log[pow(a, -1, p)]] += 1

    phi = [int(pow(g, -k, p) <= h) for k in range(n)]
    assert reflex == phi
    assert all(phi[k + h] == 1 - phi[k] for k in range(h))
    q = [phi[k] - phi[k - 1] for k in range(h)]
    q_full = q + [0] * h
    left = add_scaled(cyclic_shift(reflex, 1), reflex, -1)
    right = add_scaled(cyclic_shift(q_full, h), q_full, -1)
    assert left == right
    assert sum(q) in (-1, 1)
    assert sum(q) == 2 * phi[h - 1] - 1
    assert any(left), "The sign-adverse check needs a nonzero operator."
    assert left != [-a for a in right]

    # Compute Q on the actual anti-invariant basis e_j-e_(j+h).
    columns = []
    for j in range(h):
        v = [0] * n
        v[j], v[j + h] = 1, -1
        answer = [0] * n
        for k, coefficient in enumerate(q):
            answer = add_scaled(answer, cyclic_shift(v, k), coefficient)
        assert answer[h:] == [-a for a in answer[:h]]
        columns.append(answer[:h])
        shifted = cyclic_shift(v, 1)
        expected = [0] * n
        if j + 1 < h:
            expected[j + 1], expected[j + 1 + h] = 1, -1
        else:
            expected[0], expected[h] = -1, 1
        assert shifted == expected

    rows = [
        sum((columns[j][i] & 1) << j for j in range(h))
        for i in range(h)
    ]
    rank = f2_rank(rows)
    q_binary = sum((a & 1) << k for k, a in enumerate(q))
    divisor = f2_gcd(q_binary, (1 << h) | 1)
    assert rank == h - (divisor.bit_length() - 1)
    odd_h = h
    while odd_h % 2 == 0:
        odd_h //= 2
    assert (divisor == 1) == (f2_gcd(q_binary, (1 << odd_h) | 1) == 1)
    if p in (3, 5, 17):
        assert divisor == 1
    if p == 163:
        assert g == 2 and sum(q) == -1
        assert divisor == 0b111 and rank == 79
    print(
        f"PASS actual p={p}, g={g}: integral identity; augmentation={sum(q)}; "
        f"signed rank mod2={rank}/{h}; gcd bits={bin(divisor)}"
    )


class QuadraticRing:
    """(Z/8)[t]/(t^2+b*t+c), with conjugation t -> -b-t."""

    def __init__(self, b, c):
        self.b, self.c = b, c
        self.one = (1, 0)
        self.principal = {
            ((1 + 2 * a) % 8, (2 * d) % 8)
            for a, d in product(range(4), repeat=2)
        }

    def multiply(self, u, v):
        a, d = u
        e, f = v
        return (
            (a * e - self.c * d * f) % 8,
            (a * f + d * e - self.b * d * f) % 8,
        )

    def conjugate(self, u):
        a, d = u
        return ((a - self.b * d) % 8, -d % 8)

    def inverse(self, u):
        candidates = [v for v in self.principal if self.multiply(u, v) == self.one]
        assert len(candidates) == 1
        return candidates[0]

    def norm(self, u):
        return self.multiply(u, self.conjugate(u))

    def coboundaries(self):
        return {
            self.multiply(self.conjugate(u), self.inverse(u))
            for u in self.principal
        }

    def norm_one(self):
        return {u for u in self.principal if self.norm(u) == self.one}


def finite_factor_controls():
    # t^2+t+1 is irreducible and separable modulo 2: the p=3 factor.
    unramified = QuadraticRing(1, 1)
    image = unramified.coboundaries()
    kernel = unramified.norm_one()
    assert image == kernel and len(kernel) == 4
    assert (7, 0) in image
    witness = (1, 2)
    assert unramified.conjugate(witness) == tuple(-a % 8 for a in witness)
    assert unramified.multiply(
        unramified.conjugate(witness), unramified.inverse(witness)
    ) == (7, 0)
    print(
        "PASS unramified quadratic modulo8: all 16 principal units; "
        "norm-one=coboundaries has size4; -1 has the explicit principal preimage 1+2t"
    )

    principal = (1, 3, 5, 7)
    pairs = set(product(principal, repeat=2))
    image = {
        (b * pow(a, -1, 8) % 8, a * pow(b, -1, 8) % 8)
        for a, b in pairs
    }
    kernel = {(a, b) for a, b in pairs if a * b % 8 == 1}
    assert image == kernel and len(kernel) == 4
    print("PASS exchanged pair modulo8: all 16 principal pairs; norm-one=coboundaries has size4")

    # In the ramified order Z_2[i], Hilbert--90 need not normalize to 1+2O.
    ramified = QuadraticRing(0, 1)
    image = ramified.coboundaries()
    kernel = ramified.norm_one()
    assert image <= kernel
    assert (7, 0) in kernel and (7, 0) not in image
    print(
        "PASS adverse ramified quadratic modulo8: "
        f"norm-one size={len(kernel)}, coboundary size={len(image)}; "
        "-1 is not a principal-unit coboundary"
    )


def main():
    print("Native101.46: exact finite diagnostics, not a proof of an arithmetic image.")
    for p in (3, 5, 17, 163):
        actual_operator_case(p)
    finite_factor_controls()
    print("PASS adverse sign: replacing (c-1)Q by (1-c)Q fails in every selected actual case.")
    print("PASS adverse augmentation: actual p=163 has Q(1)=-1 but a nonunit signed operator.")
    print("ALL CONTROLS PASS. General integral and continuity assertions are proved in the source-aware note.")


if __name__ == "__main__":
    main()
