#!/usr/bin/env python3
"""Definition-based finite controls for the fresh cubic tame derivation.

Only the statement interfaces are represented.  This program neither
implements nor independently proves the integral beta construction, the
arithmetic Anderson theorem, or the actual compact product G = N H.
"""

from itertools import product


class CubicAlgebra:
    """F_ell[u]/(u^2+u+1), with elements represented by (a,b)=a+b*u."""

    def __init__(self, ell):
        self.ell = ell
        self.one = (1, 0)
        self.omega = (0, 1)
        self.omega2 = (ell - 1, ell - 1)
        self.roots = (self.one, self.omega, self.omega2)
        self.chi = 1 if ell % 3 == 1 else -1
        self.q = ell - self.chi
        self.n = self.q // 3

    def mul(self, x, y):
        a, b = x
        c, d = y
        p = self.ell
        return ((a * c - b * d) % p, (a * d + b * c - b * d) % p)

    def power(self, x, exponent):
        if exponent < 0:
            return self.power(self.inverse(x), -exponent)
        out = self.one
        while exponent:
            if exponent & 1:
                out = self.mul(out, x)
            x = self.mul(x, x)
            exponent >>= 1
        return out

    def involution(self, x):
        a, b = x
        return ((a - b) % self.ell, -b % self.ell)

    def norm(self, x):
        a, b = x
        return (a * a - a * b + b * b) % self.ell

    def inverse(self, x):
        norm = self.norm(x)
        if not norm:
            raise ValueError("Nonunit")
        scalar = pow(norm, -1, self.ell)
        a, b = self.involution(x)
        return (scalar * a % self.ell, scalar * b % self.ell)

    def torus(self):
        return [
            x for x in product(range(self.ell), repeat=2)
            if self.norm(x) == 1
        ]

    def exponent(self, t, root=None):
        root = self.omega if root is None else root
        value = self.power(t, self.n)
        candidates = [i for i in range(3) if self.power(root, i) == value]
        if len(candidates) != 1:
            raise ValueError("Power is not a unique power of the reference root")
        return candidates[0]

    def beta(self, t, r, s):
        r %= 3
        s %= 3
        if (r, s) == (1, 1):
            return t
        if (r, s) == (2, 2):
            return self.inverse(t)
        return self.one

    def reduced_E(self, t):
        """Numerator over j; denominator has each ell-th root reduced to 1."""
        numerator = self.one
        denominator = self.one
        for j in range(self.ell):
            numerator = self.mul(numerator, self.beta(t, 1, j))
            denominator = self.mul(denominator, self.beta(t, 0, 1))
        return self.mul(numerator, self.inverse(denominator))


COUNTS = {
    "torus_elements": 0,
    "beta_cocycle_triples": 0,
    "character_pairs": 0,
    "root_changes": 0,
    "semilinear_actions": 0,
    "reduced_multiplication_cases": 0,
    "arithmetic_constraint_cases": 0,
    "extension_factorizations": 0,
    "extension_cocycle_pairs": 0,
    "rejected_adverse_cases": 0,
}


def check_prime(ell):
    a = CubicAlgebra(ell)
    torus = a.torus()
    assert len(torus) == a.q
    assert {t for t in torus if a.power(t, 3) == a.one} == set(a.roots)
    assert sum(j % 3 == 1 for j in range(ell)) == a.n
    fibres = [0, 0, 0]
    for t in torus:
        COUNTS["torus_elements"] += 1
        c = a.exponent(t)
        fibres[c] += 1
        assert a.power(t, a.q) == a.one
        assert a.mul(t, a.involution(t)) == a.one
        for r, s in product(range(3), repeat=2):
            beta = a.beta(t, r, s)
            assert beta == a.beta(t, s, r)
            assert a.mul(beta, a.beta(t, -r, -s)) == a.one
            if not r or not s:
                assert beta == a.one
        for r, s, u in product(range(3), repeat=3):
            left = a.mul(a.beta(t, r, s), a.beta(t, r + s, u))
            right = a.mul(a.beta(t, r, s + u), a.beta(t, s, u))
            assert left == right
            COUNTS["beta_cocycle_triples"] += 1
        assert a.exponent(a.inverse(t), a.omega2) == c
        COUNTS["root_changes"] += 1
        for action in (1, -1):
            transformed = t if action == 1 else a.inverse(t)
            assert a.exponent(transformed) == action * c % 3
            COUNTS["semilinear_actions"] += 1
        reduced = a.reduced_E(t)
        assert reduced == a.power(t, a.n)
        COUNTS["reduced_multiplication_cases"] += 1
        for rho in range(3):
            if reduced == a.power(a.omega, -ell * rho):
                assert c == -ell * rho % 3
                COUNTS["arithmetic_constraint_cases"] += 1
        for u in torus:
            assert a.exponent(a.mul(t, u)) == (c + a.exponent(u)) % 3
            COUNTS["character_pairs"] += 1
    assert fibres == [a.n] * 3
    kind = "split" if a.chi == 1 else "inert"
    print(
        f"PASS ell={ell:2d} {kind:5s}: |T|={a.q:2d}, "
        f"n={a.n:2d}, cubic-character fibres={fibres}, "
        f"numerator count={a.n}, reduced denominator=1"
    )


def group_mul(g, h):
    u, v, s = g
    x, y, t = h
    return ((u + s * x) % 3, (v + s * y) % 3, s * t)


def check_extension():
    # G = F_3^2 semidirect {+1,-1}; N = F_3^2; H = F_3 x {+1,-1}.
    # lambda=s, rho_ell=u, c|N=-ell*u+v, xi|N=v, with ell=7.
    elements = list(product(range(3), range(3), (1, -1)))
    ell = 7
    xi = lambda g: g[1]
    for g in elements:
        u, v, s = g
        for k in range(3):
            n = ((u - k) % 3, v, 1)
            h = (k, 0, s)
            assert group_mul(n, h) == g
            c_n = (-ell * n[0] + n[1]) % 3
            assert (c_n + ell * n[0]) % 3 == xi(g)
            assert xi(h) == 0
            COUNTS["extension_factorizations"] += 1
        for h in elements:
            gh = group_mul(g, h)
            assert xi(gh) == (xi(g) + g[2] * xi(h)) % 3
            assert gh[0] == (g[0] + g[2] * h[0]) % 3
            COUNTS["extension_cocycle_pairs"] += 1
    print(
        "PASS finite extension: |G|=18, |N|=9, |H|=6, |N intersect H|=3; "
        "all 54 factorizations and 324 crossed-law pairs checked"
    )


def reject_adverse(label, witness):
    COUNTS["rejected_adverse_cases"] += 1
    print(f"REJECTED adverse case: {label}; {witness}")


def check_adverse_cases():
    a = CubicAlgebra(5)
    t = next(t for t in a.torus() if a.exponent(t) == 1)
    rho = 1
    assert a.reduced_E(t) == a.power(a.omega, -a.ell * rho)
    assert a.exponent(t) != a.ell * rho % 3
    reject_adverse(
        "positive arithmetic sign",
        f"ell=5, rho=1, t={t}: c=1 while +ell*rho=2",
    )
    one_sided = a.exponent(a.inverse(t))
    assert one_sided != a.exponent(t)
    assert a.exponent(a.inverse(t), a.omega2) == a.exponent(t)
    reject_adverse(
        "invert t while retaining the reference root",
        f"ell=5: one-sided exponent={one_sided}, actual root-change exponent=1",
    )
    assert a.exponent(a.inverse(t)) == 2 != a.exponent(t)
    reject_adverse(
        "omit the cyclotomic action under conjugation",
        "lambda=-1 sends c=1 to c=2 with the reference root held fixed",
    )
    split = CubicAlgebra(7)
    outside = (2, 0)
    powered = split.power(outside, split.n)
    assert split.norm(outside) == 4 != 1
    assert split.power(powered, 3) == split.one
    assert powered not in split.roots
    try:
        split.exponent(outside)
    except ValueError:
        pass
    else:
        raise AssertionError("Norm-one omission was not detected")
    reject_adverse(
        "omit the norm-one condition in the split algebra",
        f"ell=7: t={outside}, t^n={powered} is a cube root outside T[3]",
    )
    t7 = split.omega
    correct = split.reduced_E(t7)
    mistranscribed = split.power(t7, 7)
    assert correct == split.power(split.omega, -7)
    assert correct != mistranscribed
    reject_adverse(
        "initial mistranscribed Anderson quotient",
        f"ell=7, rho=1, t=omega: corrected E={correct}, erroneous E={mistranscribed}",
    )
    wrong_count = (a.ell - 1) // 3
    assert wrong_count != a.n
    assert a.power(a.omega, wrong_count) != a.reduced_E(a.omega)
    reject_adverse(
        "use the split numerator count at an inert prime",
        f"ell=5: wrong count={wrong_count}, actual count={a.n}",
    )
    identity = (0, 0, 1)
    n = (2, 0, 1)
    h = (1, 0, 1)
    assert group_mul(n, h) == identity
    xi_bad = lambda g: (g[0] + g[1]) % 3
    assert xi_bad(identity) == 0 != xi_bad(n)
    reject_adverse(
        "descend a character nonzero on N intersect H",
        "the identity factorizations 1*1 and (2,0,1)*(1,0,1) yield 0 and 2",
    )
    g1 = (0, 0, -1)
    g2 = (0, 1, 1)
    actual = group_mul(g1, g2)[1]
    additive = (g1[1] + g2[1]) % 3
    assert actual == 2 != additive
    reject_adverse(
        "replace the crossed law by an ordinary additive law on G",
        f"lambda(g1)=-1: actual xi(g1*g2)={actual}, untwisted sum={additive}",
    )


def main():
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 43)
    print("C6 cubic tame fresh controls -- definition-based finite models")
    print("Scope: no target proof or inherited record is read by this program.")
    print("Scope: accepted integral arithmetic and topology inputs are not re-proved.")
    for ell in primes:
        check_prime(ell)
    check_extension()
    check_adverse_cases()
    print("COUNTS")
    for label, count in COUNTS.items():
        print(f"  {label}={count}")
    print("PASS: all controls and all adverse-case rejection assertions succeeded.")


if __name__ == "__main__":
    main()
