#!/usr/bin/env python3
"""Definition-based controls for the outline-informed eighth/two check.

This program reads no project proof, register, target text, or source file.
It checks finite matrices and integral class-two coordinate identities.
It does not prove the accepted signed action, CM comparison, division-field
identity, or a theorem about all profinite gentle automorphisms.
"""

from collections import deque
from fractions import Fraction


def ident(n):
    return (1 % n, 0, 0, 1 % n)


def mul(a, b, n):
    return ((a[0]*b[0]+a[1]*b[2]) % n,
            (a[0]*b[1]+a[1]*b[3]) % n,
            (a[2]*b[0]+a[3]*b[2]) % n,
            (a[2]*b[1]+a[3]*b[3]) % n)


def det(a, n):
    return (a[0]*a[3]-a[1]*a[2]) % n


def inv(a, n):
    d = pow(det(a, n), -1, n)
    return tuple((d*x) % n for x in (a[3], -a[1], -a[2], a[0]))


def power(a, k, n):
    if k < 0:
        return power(inv(a, n), -k, n)
    result = ident(n)
    while k:
        if k & 1:
            result = mul(result, a, n)
        a = mul(a, a, n)
        k >>= 1
    return result


def comm(a, b, n):
    return mul(mul(mul(a, b, n), inv(a, n), n), inv(b, n), n)


def centralizes(a, b, n):
    return mul(a, b, n) == mul(b, a, n)


def generators(n):
    u = (1, 1, 0, 1)
    l = (1, 0, -1 % n, 1)
    s = mul(mul(u, l, n), u, n)
    return u, l, s, power(u, 2, n), power(l, 2, n)


def generated(gens, n):
    steps = tuple(gens) + tuple(inv(g, n) for g in gens)
    seen = {ident(n)}
    pending = deque(seen)
    while pending:
        a = pending.popleft()
        for g in steps:
            b = mul(a, g, n)
            if b not in seen:
                seen.add(b)
                pending.append(b)
    return seen


def hmul(a, b):
    # (a,b,c) represents x^a y^b [x,y]^c, with [x,y]=xyx^-1y^-1.
    return a[0]+b[0], a[1]+b[1], a[2]+b[2]-a[1]*b[0]


def hinv(a):
    return -a[0], -a[1], -a[2]-a[0]*a[1]


def hcomm(a, b):
    return hmul(hmul(hmul(a, b), hinv(a)), hinv(b))


def swap(a):
    return a[1], a[0], -a[0]*a[1]-a[2]


def gaussian(a, b, n):
    return a % n, b % n, -b % n, a % n


def theta16(t):
    return gaussian(1+8*t*t, 4*t, 16)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    n = 16
    identity = ident(n)
    u, l, s, x, y = generators(n)
    c = comm(x, y, n)
    check(s == (0, 1, 15, 0), "signed S")
    check(mul(mul(s, x, n), inv(s, n), n) == y, "S swaps X and Y")
    check(c == (13, 8, 8, 5), "commutator matrix")
    check(power(c, 2, n) == gaussian(9, 0, n), "C squared")
    check(power(c, 4, n) == identity, "C fourth power")
    check(centralizes(c, x, n) and centralizes(c, y, n), "central C")

    q = generated((x, y), n)
    normal_forms = {
        mul(mul(power(x, a, n), power(y, b, n), n), power(c, d, n), n)
        for a in range(8) for b in range(8) for d in range(4)
    }
    check(len(q) == 256 and q == normal_forms, "full Q and normal forms")
    commutators = {comm(a, b, n) for a in q for b in q}
    expected_derived = {power(c, j, n) for j in range(4)}
    check(commutators == expected_derived, "derived subgroup")
    triple_commutators = {comm(a, b, n) for a in commutators for b in q}
    check(triple_commutators == {identity}, "gamma_3(Q)")
    print("PASS: Q=<U^2,L^2> modulo 16 has 256 elements; all 256 normal forms agree.")
    print("PASS: 65,536 pair commutators give <C> of order 4; 1,024 next commutators are I.")
    print("C=(13,8;8,5), C^2=9I, and C^4=I.")

    hx, hy = (1, 0, 0), (0, 1, 0)
    hz = hinv(hmul(hx, hy))
    hc = hcomm(hx, hy)
    check(hc == hcomm(hz, hx) == hcomm(hy, hz) == (0, 0, 1),
          "three determinant-one substitutions")
    for a in range(-32, 33):
        three = hmul(hmul((0, 0, a), (0, 0, a)), (0, 0, a))
        check(three == (0, 0, 3*a), "integral three-cycle coefficient")
    print("PASS: all three class-two substitutions have determinant +1; 65 integral coefficients give 3a.")

    for t in range(-128, 129):
        beta_coordinates = (-2*t, -2*t, -2*t*t)
        check(swap(beta_coordinates) == beta_coordinates, "integral beta symmetry")
        beta = mul(mul(power(x, -2*t, n), power(y, -2*t, n), n),
                   power(c, -2*t*t, n), n)
        expected_beta = gaussian(1+8*t*t, -4*t, n)
        check(beta == expected_beta, "beta formula")
        check(inv(beta, n) == theta16(t), "W formula")
        check(centralizes(beta, s, n), "signed beta centralization")
    print("PASS: 257 signed integral half-exponents satisfy beta symmetry and the explicit beta/W formulas.")

    commuting_upper = {
        b for b in range(n) if centralizes((1, b, 0, 1), l, n)
    }
    check(commuting_upper == {0}, "normalized intertwiner reduction")
    print("PASS: among all 16 normalized upper unipotents, only I commutes with L.")

    theta_image = {theta16(t) for t in range(4)}
    check(len(theta_image) == 4, "Theta_16 injective")
    for t in range(4):
        for v in range(4):
            check(mul(theta16(t), theta16(v), n) == theta16(t+v), "Theta_16 additive")
    check({t for t in range(4) if theta16(t) == identity} == {0}, "Theta_16 kernel")
    print("PASS: Theta_16: Z/4 -> SL_2(Z/16) is injective and additive in all 16 products.")
    print("Theta_16 values:", [theta16(t) for t in range(4)])

    norm16 = {
        gaussian(a, b, 16) for a in range(1, 16, 4) for b in range(0, 16, 4)
        if (a*a+b*b) % 16 == 1
    }
    norm32 = {
        gaussian(a, b, 32) for a in range(1, 32, 4) for b in range(0, 32, 4)
        if (a*a+b*b) % 32 == 1
    }
    projected32 = {tuple(v % 16 for v in a) for a in norm32}
    check(len(norm16) == 8 and len(norm32) == 16, "finite Gaussian norm counts")
    check(projected32 == theta_image, "one more norm level distinguishes the four classes")
    check(Fraction(-3, 5)**2+Fraction(4, 5)**2 == 1, "exact rational Cayley unit")
    cayley = gaussian(-3*pow(5, -1, 16), 4*pow(5, -1, 16), 16)
    check(cayley == theta16(1), "actual 2-adic norm-one generator class")
    print("PASS: 8 normalized norm solutions modulo 16 reduce to 4 liftable classes at level 32.")
    print("PASS: the exact norm-one unit (-3+4i)/5 realizes Theta_16(1).")

    adverse = []
    check((0, 0, 3) != (0, 0, 0) and 3 % 3 == 0, "integral torsion-free warning")
    adverse.append("Reducing 3a=0 modulo 3 prematurely admits a=1; integral torsion-freeness is necessary.")
    check(c != identity and swap(hc) != hc, "abelianization alone does not suffice")
    adverse.append("beta=[x,y] has zero abelianization but q16(beta)!=I; swap invariance is necessary.")
    check(all(2*v != -1 for v in range(-64, 65)), "odd diagonal coefficient")
    adverse.append("A diagonal exponent r=1 requires 2c=-1 and has no integral class-two symmetric lift.")
    _, _, _, x32, y32 = generators(32)
    noncentral32 = comm(x32, comm(x32, y32, 32), 32)
    check(noncentral32 == (17, 16, 0, 17) and noncentral32 != ident(32), "mod32 obstruction")
    adverse.append("q32([x,[x,y]])=(17,16;0,17), so the gamma_3 vanishing cannot be extended to modulus 32.")
    fake = gaussian(1, 4, 16)
    check(fake in norm16 and fake not in projected32, "false norm-one lift")
    adverse.append("I+4S has determinant 1 modulo 16 but has no normalized norm-one lift modulo 32.")
    _, _, s5, _, _ = generators(5)
    anti = (2, 0, 0, 3)
    check(det(anti, 5) == 1 and not centralizes(anti, s5, 5), "projective centralizer")
    check(mul(mul(anti, s5, 5), inv(anti, 5), 5) == tuple(-v % 5 for v in s5),
          "anticommutation")
    adverse.append("diag(2,3) modulo 5 sends S to -S; projective centralization does not replace signed centralization.")
    three_i = gaussian(3, 0, 16)
    check(centralizes(three_i, s, 16) and det(three_i, 16) == 9, "determinant requirement")
    adverse.append("3I centralizes S and is invertible modulo 16, but its determinant is 9; determinant one is necessary.")
    check(theta16(1) != identity, "nonzero frame half-exponent")
    adverse.append("The symmetric class-two beta with r=2 gives W=Theta_16(1)!=I; only D is uniformly I modulo 16.")
    minus_i = gaussian(-1, 0, 16)
    check(centralizes(minus_i, l, 16) and minus_i != identity, "intertwiner normalization")
    adverse.append("The scalar -I also intertwines the identity action; the normalized upper-unipotent condition is essential.")
    for index, text in enumerate(adverse, 1):
        print(f"ADVERSE {index:02d}: {text}")
    print("ALL CHECKS PASS. These are algebra controls; no deep arithmetic or profinite theorem is certified by enumeration.")


if __name__ == "__main__":
    main()
