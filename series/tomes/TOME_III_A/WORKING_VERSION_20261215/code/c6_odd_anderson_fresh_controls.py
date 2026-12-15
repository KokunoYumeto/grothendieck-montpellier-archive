#!/usr/bin/env python3
"""Bounded controls for the statement-led odd-Anderson reconstruction.

No word in this program is asserted to be a GT or gentle-group element.
The word cases test Fox identities for endomorphisms; the finite torus
tests isolate the passage from a crossed character to an ordinary sign.
The gamma calculation is the actual explicit formal construction.
Only the Python standard library is used.
"""
from fractions import Fraction
from math import gcd
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "records/work_in_progress/C6_odd_anderson_fresh_controls.json"
checks = []


def record(name, **details):
    checks.append(dict(name=name, passed=True, **details))


def red(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inv(word):
    return tuple(-a for a in word[::-1])


def mul(*words):
    return red(a for word in words for a in word)


def wpow(word, n):
    return mul(*([word if n >= 0 else inv(word)] * abs(n)))


def comm(a, b):
    return mul(a, b, inv(a), inv(b))


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, 0) + value
        if not out[key]:
            del out[key]
    return out


def pmul(a, b):
    out = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            out[(i+k, j+l)] = out.get((i+k, j+l), 0) + u*v
    return {key: value for key, value in out.items() if value}


def scale_arguments(poly, lam):
    return {(lam*i, lam*j): value for (i, j), value in poly.items()}


def fox(word, variable):
    """Abelianized left Fox derivative, in Z[X^+-1,Y^+-1]."""
    xexp = yexp = 0
    out = {}
    for letter in word:
        if letter > 0:
            if letter == variable:
                out = add(out, {(xexp, yexp): 1})
            xexp += letter == 1
            yexp += letter == 2
        else:
            xexp -= letter == -1
            yexp -= letter == -2
            if -letter == variable:
                out = add(out, {(xexp, yexp): -1})
    return out


ONE = {(0, 0): 1}
YM1 = {(0, 1): 1, (0, 0): -1}


def beta(word):
    return add(ONE, pmul(YM1, fox(word, 2)))


def substitute(word, ximage, yimage):
    images = {1: ximage, 2: yimage, -1: inv(ximage), -2: inv(yimage)}
    return mul(*(images[letter] for letter in word))


x, y = (1,), (2,)
c = comm(x, y)
words = [(), c, inv(c), comm(c, x), comm(c, y), mul(c, comm(c, mul(x, y)))]
fox_cases = 0
for lam in (-3, -1, 1, 3, 5):
    for f in words:
        ximage = wpow(x, lam)
        yimage = mul(inv(f), wpow(y, lam), f)
        # The full commutator multiplier, without division by X-1.
        lhs = fox(comm(ximage, yimage), 2)
        rhs = pmul({(lam, 0): 1, (0, 0): -1},
                   pmul(fox(wpow(y, lam), 2), beta(f)))
        assert lhs == rhs
        for h in words:
            ghword = mul(f, substitute(h, ximage, yimage))
            assert beta(ghword) == pmul(beta(f), scale_arguments(beta(h), lam))
            fox_cases += 1
record("Fox cocycle and full commutator multiplier", composition_cases=fox_cases,
       multiplier_cases=5*len(words), lambda_values=[-3, -1, 1, 3, 5],
       scope="finite word identities only; no GT membership asserted")


def fmul(u, v, p):
    a, b = u
    c0, d = v
    return ((a*c0-b*d) % p, (a*d+b*c0-b*d) % p)


def fpow(u, n, p):
    out = (1, 0)
    while n:
        if n & 1:
            out = fmul(out, u, p)
        u = fmul(u, u, p)
        n >>= 1
    return out


for p in (5, 17, 29):
    torus = [(a, b) for a in range(p) for b in range(p)
             if (a*a-a*b+b*b) % p == 1]
    assert len(torus) == p+1
    minus_one = (p-1, 0)
    signs = {u: fpow(u, (p+1)//2, p) for u in torus}
    assert set(signs.values()) == {(1, 0), minus_one}
    for u in torus:
        assert fmul(u, fpow(u, p, p), p) == (1, 0)
        assert signs[fpow(u, p, p)] == signs[u]
        for v in torus:
            for invert in (False, True):
                twisted_v = fpow(v, p, p) if invert else v
                assert signs[fmul(u, twisted_v, p)] == fmul(signs[u], signs[v], p)
    cube_root = (0, 1)
    assert fpow(cube_root, (p+1)//2, p) == (1, 0)
    record("Finite norm-one torus and untwisted sign", p=p, order=len(torus),
           semilinear_pairs=2*len(torus)**2)

p = 17
torus17 = [(a, b) for a in range(p) for b in range(p)
           if (a*a-a*b+b*b) % p == 1]
primitive = next(u for u in torus17
                 if fpow(u, 9, p) != (1, 0) and fpow(u, 6, p) != (1, 0))
assert fpow(primitive, p, p) != primitive
record("Negative control: crossed torus value need not be ordinary",
       value=list(primitive), frobenius_value=list(fpow(primitive, p, p)),
       scope="abstract finite semidirect product, not an asserted GT image")

for nu in torus17:
    assert fpow(nu, 4*9, 17) == (1, 0)
record("The (17,11) numerator disappears after the ninth power",
       exponent_of_cubic_beta=4, outer_exponent=9, torus_order=18)

ORBIT = {pow(2, j, 33) for j in range(10)}
assert len(ORBIT) == 10
assert ORBIT == {pow(17, j, 33) for j in range(10)}
assert pow(2, 5, 33) == 32
assert {(2*a) % 33 for a in ORBIT} == ORBIT
assert {(-a) % 33 for a in ORBIT} == ORBIT
assert {(17*a) % 33 for a in ORBIT} == ORBIT
record("The order-33 orbit", orbit=sorted(ORBIT), doubling_order=10,
       frobenius_order=10, fifth_doubling=-1)


def gamma(s):
    s = Fraction(s) % 1
    a, d = s.numerator, s.denominator
    ppart = 1
    while d % 17 == 0:
        d //= 17
        ppart *= 17
    if d != 33:
        return 1
    prime_to_17_numerator = (a * pow(ppart, -1, d)) % d
    return -1 if prime_to_17_numerator in ORBIT else 1


def bformal(s, t):
    return gamma(s)*gamma(t)*gamma(s+t)


def anderson(n, s):
    value = gamma(n*s)
    for j in range(n):
        value *= gamma(s+Fraction(j, n))*gamma(Fraction(j, n))
    return value


denominators = [1, 2, 3, 11, 33, 55, 66, 77, 99, 132, 165, 231,
                264, 363, 528, 1056, 561, 9537]
points = 0
for d in denominators:
    for a in range(d):
        s = Fraction(a, d)
        assert gamma(s)*gamma(-s) == 1
        assert gamma(17*s) == gamma(s)
        assert gamma(s)*gamma(s+Fraction(1, 2)) == gamma(2*s)
        points += 1
record("Gamma inversion, Frobenius, and duplication",
       denominators=denominators, rational_points=points)

grid = [Fraction(j, 33) for j in range(33)]
for s in grid:
    assert bformal(s, 0) == bformal(s, -s) == 1
    for t in grid:
        assert bformal(s, t) == bformal(t, s)
        assert bformal(s, t)*bformal(-s, -t) == 1
        for u in grid:
            assert bformal(s, t)*bformal(s+t, u) == bformal(t, u)*bformal(s, t+u)
record("Beta symmetry, boundaries, unitarity, associativity",
       boundary_points=33, pairs=33**2, triples=33**3)

dyadic_points = [Fraction(j, 66) for j in range(66)]
for r in range(7):
    for s in dyadic_points:
        assert anderson(2**r, s) == 1
record("Every tested dyadic multiplication expression", degrees=[2**r for r in range(7)],
       points_per_degree=66,
       scope="bounded check; the written induction proves every dyadic degree")

terms = [(11+3*j) % 33 for j in range(11)]
selected = [a for a in terms if a in ORBIT]
assert selected == [17, 29, 32, 2, 8]
assert anderson(11, Fraction(1, 3)) == -1
assert all(gamma(Fraction(j, 11)) == 1 for j in range(11))
assert gamma(Fraction(11, 3)) == 1
numerator = denominator = 1
for k in range(11):
    numerator *= bformal(Fraction(1, 3), Fraction(k, 3))
    denominator *= bformal(Fraction(k, 11), Fraction(1, 3))
assert numerator*denominator == -1
record("Eleventh gamma and beta expressions", angle="1/3", numerators_mod_33=terms,
       selected_numerators=selected, selected_count=5, gamma_expression=-1,
       beta_expression=-1)

# A singleton at 1/33 would give a sign but fails the required structure.
def bad_gamma(s):
    return -1 if Fraction(s) % 1 == Fraction(1, 33) else 1

assert bad_gamma(Fraction(1, 33))*bad_gamma(Fraction(1, 33)+Fraction(1, 2)) != bad_gamma(Fraction(2, 33))
assert bad_gamma(Fraction(17, 33)) != bad_gamma(Fraction(1, 33))
record("Negative control: arbitrary singleton support is inadmissible",
       duplication_fails=True, frobenius_fails=True)

report = dict(status="passed", check_groups=len(checks), checks=checks,
              limitations=["No finite computation proves existence of a GT element.",
                           "No formal gamma assignment is asserted to be a GT Alexander series.",
                           "Integral Fourier descent and the full gentle-domain proof are written arguments."])
OUT.write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps({"status": report["status"], "check_groups": len(checks), "output": str(OUT)}, indent=2))
