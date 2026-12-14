#!/usr/bin/env python3
"""Source-aware algebra controls for native fifth-CM field statements.

The code reads no project proof or other worker output. It verifies exact
polynomial and finite-field/group identities. Actual Galois realizations,
torsion-field inclusions, and CM comparison are mathematical inputs proved
or checked separately; enumerating a normalizer does not certify its image.
"""
from fractions import Fraction
from itertools import product
from collections import deque


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return tuple(a)


def padd(a, b):
    return trim((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                for i in range(max(len(a), len(b))))


def pneg(a):
    return tuple(-x for x in a)


def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return trim(c)


class Rat:
    def __init__(self, num, den=(1,)):
        self.num = (num,) if isinstance(num, int) else trim(num)
        self.den = trim(den)

    def __add__(self, other):
        other = other if isinstance(other, Rat) else Rat(other)
        return Rat(padd(pmul(self.num, other.den), pmul(other.num, self.den)),
                   pmul(self.den, other.den))

    __radd__ = __add__

    def __neg__(self):
        return Rat(pneg(self.num), self.den)

    def __sub__(self, other):
        return self + -(other if isinstance(other, Rat) else Rat(other))

    def __rsub__(self, other):
        return Rat(other) + -self

    def __mul__(self, other):
        other = other if isinstance(other, Rat) else Rat(other)
        return Rat(pmul(self.num, other.num), pmul(self.den, other.den))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = other if isinstance(other, Rat) else Rat(other)
        return Rat(pmul(self.num, other.den), pmul(self.den, other.num))

    def __pow__(self, n):
        ans = Rat(1)
        for _ in range(n):
            ans = ans * self
        return ans

    def equal(self, other):
        other = other if isinstance(other, Rat) else Rat(other)
        return pmul(self.num, other.den) == pmul(other.num, self.den)


def vp(n, p):
    n, out = abs(n), 0
    while n and n % p == 0:
        n //= p
        out += 1
    return out


def semimul(x, y, modulus):
    a, b = x
    c, d = y
    return (a + pow(5, b, modulus)*c) % modulus, (b+d) % 2


def semiinv(x, modulus):
    a, b = x
    return (-pow(5, b, modulus)*a) % modulus, b


def closure(gens, mul, identity):
    out, queue = {identity}, deque([identity])
    while queue:
        x = queue.popleft()
        for g in gens:
            y = mul(x, g)
            if y not in out:
                out.add(y)
                queue.append(y)
    return out


def order(x, mul, identity):
    y, n = identity, 0
    while True:
        y, n = mul(y, x), n+1
        if y == identity:
            return n
        check(n < 1000, "finite order bound")


def digits(a):
    return tuple((a // (3**i)) % 3 for i in range(4))


def enc(a):
    return sum((x % 3) * 3**i for i, x in enumerate(a))


def fadd(a, b):
    return enc([x+y for x, y in zip(digits(a), digits(b))])


def fneg(a):
    return enc([-x for x in digits(a)])


def fmul_raw(a, b):
    c = [0] * 7
    for i, x in enumerate(digits(a)):
        for j, y in enumerate(digits(b)):
            c[i+j] += x*y
    for d in range(6, 3, -1):
        z = c[d] % 3
        for k in range(4):
            c[d-4+k] -= z
    return enc(c[:4])


MUL = [[fmul_raw(a, b) for b in range(81)] for a in range(81)]


def fmul(a, b):
    return MUL[a][b]


def fpow(a, n):
    out = 1
    while n:
        if n & 1:
            out = fmul(out, a)
        a = fmul(a, a)
        n >>= 1
    return out


def ftrace(a):
    value = 0
    for j in range(4):
        value = fadd(value, fpow(a, 3**j))
    check(value in (0, 1, 2), "field trace lands in F3")
    return value


def pair(delta, u, v):
    return ftrace(fmul(delta, fmul(u, fpow(v, 9))))


def smul(x, y):
    a, j = x
    b, k = y
    return fmul(a, fpow(b, 3**j)), (j+k) % 4


def sinv(x):
    a, j = x
    return fpow(fpow(a, 79), 3**((-j) % 4)), (-j) % 4


def spow(x, n):
    out = (1, 0)
    for _ in range(n):
        out = smul(out, x)
    return out


def similitude(delta, x):
    a, j = x
    coefficient = fpow(fmul(delta, fpow(a, 10)), 3**((-j) % 4))
    return fmul(coefficient, fpow(delta, 79))


def main():
    x = Rat((0, 1))
    f = x**3 + 1
    x2 = (x**4 - 8*x)/(4*f)
    check(x2.equal(9*x**4/(4*f) - 2*x), "tangent x2 formula")
    d = x2-x
    check(d.equal(-3*x*(x**3+4)/(4*f)), "exceptional denominators")
    x3 = (-4*f-3*x**2*d)**2/(4*f*d**2)-x2-x
    expected = (x**9-96*x**6+48*x**3+64)/(9*x**2*(x**3+4)**2)
    check(x3.equal(expected), "addition-derived x3 formula")
    v = x
    psi = 9*v*(v-8)*(v+4)**2-4*(v+1)*(v**3-96*v**2+48*v+64)
    check(psi.equal(5*v**4+380*v**3-240*v**2-1600*v-256), "division polynomial")
    vals = [vp(n, 5) for n in (5, 380, -240, -1600, -256)]
    check(vals == [1, 1, 1, 2, 0], "exact coefficient valuations")
    term_vals = [Fraction(a)+b*Fraction(1, 12) for a, b in zip(vals, (0, 3, 6, 9, 12))]
    check(term_vals[0] == term_vals[-1] == 1 and min(term_vals[1:-1]) > 1, "Newton balance")
    check(-Fraction(1, 12)+Fraction(1, 8) == Fraction(1, 24), "point-parameter valuation")
    print("PASS: exact tangent/addition identities and fifth-division polynomial; valuations force parameter denominator 24.")

    for modulus, expected_derived in ((24, 6), (8, 2)):
        g = set(product(range(modulus), range(2)))
        mul = lambda a, b: semimul(a, b, modulus)
        check(pow(5, 2, modulus) == 1, "action has order dividing two")
        check(closure(((1, 0), (0, 1)), mul, (0, 0)) == g, "actual presentation generators")
        comms = {mul(mul(mul(a, b), semiinv(a, modulus)), semiinv(b, modulus)) for a in g for b in g}
        derived = closure(comms, mul, (0, 0))
        check(len(derived) == expected_derived, "derived subgroup order")
        print(f"PASS: C{modulus} semidirect_5 C2 has order {len(g)} and derived subgroup order {len(derived)}.")
    q = lambda x0: (x0[0] % 8, x0[1])
    g48 = set(product(range(24), range(2)))
    check(all(q(semimul(a, b, 24)) == semimul(q(a), q(b), 8) for a in g48 for b in g48),
          "order-three scalar quotient map")
    check({a for a in g48 if q(a) == (0, 0)} == {(0, 0), (8, 0), (16, 0)}, "exact order-three kernel")
    g16 = set(product(range(8), range(2)))
    determinant = lambda a: (a[0]+2*a[1]) % 4
    check(all(determinant(semimul(a, b, 8)) == (determinant(a)+determinant(b)) % 4
              for a in g16 for b in g16), "determinant character")
    det_kernel = {a for a in g16 if determinant(a) == 0}
    check(det_kernel == {(0, 0), (4, 0), (2, 1), (6, 1)}, "determinant kernel")
    check(closure(((2, 1),), lambda a, b: semimul(a, b, 8), (0, 0)) == det_kernel, "cyclic C4 kernel")
    print("PASS: quotient by scalar C3 is order16; determinant kernel is exactly <r^2 c> = C4.")

    check(all(fpow(a, 80) == 1 for a in range(1, 81)), "Phi5 quotient is F81")
    check(order(3, fmul, 1) == 5, "chosen CM generator has order five")
    deltas = [d0 for d0 in range(1, 81) if fpow(d0, 9) == fneg(d0)]
    check(len(deltas) == 8 and all(fpow(d0, 8) == 2 for d0 in deltas), "polarization delta sign")
    basis = (1, 3, 9, 27)
    checked_lifts = 0
    for delta in deltas:
        check(all(pair(delta, u, u) == 0 for u in range(81)), "alternating trace form")
        check(all(any(pair(delta, u, v0) for v0 in basis) for u in range(1, 81)), "nondegenerate trace form")
        for a in range(1, 81):
            mu = similitude(delta, (a, 1))
            if mu not in (1, 2):
                continue
            check(fpow(a, 10) == fmul(mu, fpow(delta, 2)), "semilinear coefficient equation")
            check(spow((a, 1), 4) == (2, 0), "every Frobenius-three similitude has fourth power -I")
            check(all(pair(delta, fmul(a, fpow(u, 3)), fmul(a, fpow(v0, 3)))
                      == mu*pair(delta, u, v0) % 3 for u in basis for v0 in basis),
                  "direct Gram-form check")
            checked_lifts += 1
    check(checked_lifts == 160, "all delta/lift cases")
    print("PASS: all 8 polarization forms and 160 Frobenius-three lifts satisfy S^4 = -I.")

    delta = deltas[0]
    normalizer = {(a, j) for a in range(1, 81) for j in range(4) if similitude(delta, (a, j)) in (1, 2)}
    check(len(normalizer) == 80, "full similitude-normalizer order")
    check(all(smul(a, b) in normalizer for a in normalizer for b in normalizer), "normalizer closure")
    u = next((a, 0) for a in range(1, 81) if order(a, fmul, 1) == 4)
    s = next(a for a in normalizer if a[1] == 1 and similitude(delta, a) == 1)
    c = smul(sinv(spow(s, 2)), u)
    group = closure((s, u), smul, (1, 0))
    check(len(group) == 16 and order(s, smul, (1, 0)) == 8, "order-sixteen subgroup")
    check(spow(c, 2) == (1, 0), "c squared")
    check(smul(smul(c, s), sinv(c)) == spow(s, 5), "c r c^-1 = r^5")
    mu_kernel = {a for a in group if similitude(delta, a) == 1}
    cm_kernel = {a for a in group if a[1] == 0}
    check(mu_kernel == closure((s,), smul, (1, 0)) and len(mu_kernel) == 8, "actual-form multiplier kernel")
    check(cm_kernel == closure((u,), smul, (1, 0)) and len(cm_kernel) == 4, "CM-field kernel")
    print("PASS: finite symplectic realization has presentation C8 semidirect_5 C2, multiplier kernel C8, CM kernel C4.")
    print("SCOPE: the enumerated ambient normalizer has order80; this program does NOT assert that the actual J5[3] image is all80.")

    planes = ({0, 1, 4, 5}, {0, 1, 2, 3}, {0, 2, 4, 6})
    check(planes[0] & planes[1] == {0, 1}, "pair34 quadratic")
    check(planes[1] & planes[2] == {0, 2}, "pair45 quadratic")
    check(planes[0] & planes[2] == {0, 4}, "pair35 quadratic")
    check(set.intersection(*planes) == {0}, "triple intersection")
    check({a ^ b ^ c0 for a in (0, 1) for b in (0, 2) for c0 in (0, 4)} == set(range(8)), "three independent characters")
    print("PASS: finite dual-space control of all three pairwise fields, trivial triple intersection and C2^3 independence.")
    check(similitude(delta, (1, 1)) not in (1, 2), "bare Frobenius fails the polarization")
    print("ADVERSE 01: bare Frobenius-three has fourth power +I but is not a similitude of the actual alternating CM form.")
    scalar_norm_one = {a for a in range(1, 81) if fpow(a, 10) == 1}
    check(len(scalar_norm_one) == 10 and all(order(a, fmul, 1) % 4 != 0 for a in scalar_norm_one), "norm-one is too small")
    print("ADVERSE 02: imposing norm one over K5 would leave order10 and lose the required scalar C4; full cyclotomic similitudes are necessary.")
    check(len({a ^ b for a in (0, 1) for b in (0, 2)}) == 4 and 3 == 1 ^ 2, "distinct quadratics can be dependent")
    print("ADVERSE 03: three distinct quadratic characters 1,2,3 in F2^2 are dependent; source independence needs C0 outside L4.")
    print("ADVERSE 04: abstract isomorphic C2 quotients do not identify fields; the actual common-abelian-closure inclusion is required.")
    print("ALL CHECKS PASS. Actual arithmetic and human specialization inputs are not proved by finite enumeration.")


if __name__ == "__main__":
    main()
