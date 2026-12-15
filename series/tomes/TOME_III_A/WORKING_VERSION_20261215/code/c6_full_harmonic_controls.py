"""Exact local controls for the source-aware full harmonic comparison.

These are checks of displayed word transports, signs, and rational maps.
They do not construct GT elements or prove profinite/geometric theorems.
No inherited control is executed.  Run from any working directory.
"""

from __future__ import annotations

import json
import platform
from pathlib import Path

import sympy as sp


checks = []


def record(name, ok, detail, negative=False):
    checks.append({"name": name, "passed": bool(ok),
                   "negative_control": negative, "detail": detail})
    if not ok:
        raise AssertionError(name)


# Free words are tuples of nonzero signed generator indices.
def red(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def mul(*words):
    return red(a for word in words for a in word)


def inv(word):
    return tuple(-a for a in word[::-1])


def pw(word, n):
    if n < 0:
        return pw(inv(word), -n)
    return mul(*(word for _ in range(n)))


def subst(word, images):
    return mul(*(images[abs(a) - 1] if a > 0 else
                 inv(images[abs(a) - 1]) for a in word))


def compose(left, right):
    return tuple(subst(word, left) for word in right)


def comm(a, b):
    return mul(a, b, inv(a), inv(b))


# Exact Artin action on the free group F(a,b,c).  It checks braid words,
# and retains central braids that disappear in projective matrices.
identity = ((1,), (2,), (3,))
u = ((1, 2, -1), (1,), (3,))
ui = ((2,), (-2, 1, 2), (3,))
v = ((1,), (2, 3, -2), (2,))
vi = ((1,), (3,), (-3, 2, 3))
generators = {1: u, -1: ui, 2: v, -2: vi}


def braid(word):
    out = identity
    for letter in word:
        out = compose(out, generators[letter])
    return out


record("Artin inverse u", compose(u, ui) == identity,
       "Exact free reduction of all three generator images.")
record("Artin inverse v", compose(v, vi) == identity,
       "Exact free reduction of all three generator images.")
record("Artin braid relation", braid((1, 2, 1)) == braid((2, 1, 2)),
       "uvu=vuv in the chosen Artin action.")
r = (1, 2)
s = (1, 2, 1)
c = (1, 2, 1, 2, 1, 2)
record("signed central equality", braid(c) == braid((1, 2, 2, 1, 2, 2)),
       "(uv)^3=(uv^2)^2 before taking the modular quotient.")
record("conjugate cusp", braid(mul(r, (1, 1), inv(r))) == braid((2, 2)),
       "r u^2 r^{-1}=v^2.")
record("conjugate involution", braid(mul(r, s, inv(r))) == braid((1, 2, 2)),
       "r(uvu)r^{-1}=uv^2.")
record("missing central factor is visible", braid(pw(c, 2)) != identity,
       "At the allowed even coordinate rho=2, omitted c^{-rho} leaves "
       "a nonidentity braid of exponent 12, although its SL2 image is I.", True)


# Generic cocycle cancellation; this is an identity of free words and
# does not assert that these sample words are GT words.
x, y = (1,), (2,)
d1, d2 = comm(x, y), comm(pw(x, 2), y)
psi = (x, mul(inv(d1), y, d1))
for p, q in [(0, 0), (0, 2), (2, 0), (2, 4), (-2, 2)]:
    c1, c2 = mul(d1, pw(x, 2*p)), mul(d2, pw(x, 2*q))
    phi_c2 = mul(pw(x, -2*p), subst(c2, psi), pw(x, 2*p))
    actual = mul(c1, phi_c2)
    expected = mul(d1, subst(d2, psi), pw(x, 2*(p+q)))
    record(f"right Kummer-factor cancellation {p},{q}", actual == expected,
           "C_g Phi_g(C_h)=D_g Psi_g(D_h) x^{2(rho_g+rho_h)}.")
record("left Kummer-factor rejected", mul(d1, pw(x, 4)) != mul(pw(x, 4), d1),
       "Generic free words distinguish D x^{2rho} from x^{2rho} D.", True)


# The reflected-cycle reduction.  The ordinary cycle gives H=EF.
# Its reflected form X H^{-1} E Y E^{-1} Z H=1 reduces to the
# conjugacy F a F^{-1} b = E^{-1} ab E used in the proof.
a, b, e, f = (1,), (2,), (3,), (4,)
d = mul(a, b)
h = mul(e, f)
reflection = mul(a, inv(h), e, b, inv(e), inv(d), h)
normal = mul(a, inv(f), b, inv(e), inv(d), e, f)
record("reflected-cycle substitution", reflection == normal,
       "Substitution H=EF and Z=(ab)^{-1}; equality after free reduction.")
# Multiplying the reflected equality by F and rearranging gives the
# claimed conjugacy, modulo the single reflected relation.
transport = mul(f, a, inv(f), b, inv(e), inv(d), e)
record("reflected-cycle transport", transport == mul(f, reflection, inv(f)),
       "The asserted conjugacy relator is the conjugate of the reflected relator.")


# New exact symbolic checks of the supplied marked quartic construction.
A, B, xx, z = sp.symbols("A B x z")
Q = (xx**2 + A*xx + B)*(xx**2 - B)
X = 2*z + 2*xx**2 + A*xx
Y = 2*X*xx - A**2*xx/2 + A*X/2 - A*B
Delta = B*(A**2 - 4*B)
residual = sp.Poly(sp.expand(Y**2 - X**3 + Delta*X), z)
remainder = sp.rem(residual, sp.Poly(z**2-Q, z)).as_expr()
record("quartic to Weierstrass map", sp.expand(remainder) == 0,
       "Exact polynomial division by z^2-(x^2+Ax+B)(x^2-B).")
PX, PY = A**2/4, A*(8*B-A**2)/8
record("second infinity point", sp.expand(PY**2-PX**3+Delta*PX) == 0,
       "P=(A^2/4,A(8B-A^2)/8) belongs to the displayed cubic.")
hh = sp.symbols("h")
negative_branch = -sp.series(sp.sqrt(1+A*hh-A*B*hh**3-B**2*hh**4), hh, 0, 4).removeO()/hh**2
Xat = sp.expand(2*negative_branch+2/hh**2+A/hh)
Yat = sp.expand(2*Xat/hh-A**2/(2*hh)+A*Xat/2-A*B)
record("ordered infinity X limit", sp.limit(Xat, hh, 0) == PX,
       "The z/x^2=-1 branch approaches the stated finite point.")
record("ordered infinity Y limit", sp.simplify(sp.limit(Yat, hh, 0)-PY) == 0,
       "This checks the sign of the second marked infinity point.")
double_x = (3*xx**2+2*A*xx+B)**2/(4*xx*(xx**2+A*xx+B))-A-2*xx
record("halves of chosen two-torsion", sp.factor(double_x-(xx**2-B)**2/(4*xx*(xx**2+A*xx+B))) == 0,
       "The tangent-and-chord formula gives x(2P)=0 exactly at x(P)^2=B away from torsion poles.")
t = sp.symbols("t")
w = t**2/(16*(t-4))
record("orbifold coordinate", sp.factor(PX**2/Delta - w.subs(t,A**2/B)) == 0,
       "The quotient coordinate x^2 on the normalized j=1728 curve is t^2/[16(t-4)].")
record("orbifold critical points", sp.factor(sp.diff(w,t)-t*(t-8)/(16*(t-4)**2)) == 0,
       "Only 0 and 8 ramify; they lie above 0 and 1, respectively.")
record("orbifold branch values", w.subs(t,0) == 0 and w.subs(t,8) == 1,
       "The order-four and order-two target markings are distinguished.")
record("two simple cusps", sp.limit((t-4)*w,t,4) == 1 and sp.limit(w/t,t,sp.oo) == sp.Rational(1,16),
       "Both poles of the degree-two map are unramified.")
wrong_Y = 2*X*xx-A**2*xx/2+A*X/2+A*B
wrong_rem = sp.rem(sp.Poly(sp.expand(wrong_Y**2-X**3+Delta*X),z),sp.Poly(z**2-Q,z)).as_expr()
record("wrong quartic sign rejected", sp.expand(wrong_rem) != 0,
       "Replacing -AB in Y by +AB does not map the quartic to the claimed cubic.", True)


# Integral markings and Euclidean scalar calculation; no reduction at 2.
I = sp.I
J = sp.Matrix([[0,-1],[1,0]])
S = sp.Matrix([[0,1],[-1,0]])
T = sp.Matrix([[0,-1],[-1,0]])
record("fixed integral Gaussian marking", T.det() == -1 and T*J*T.inv() == S,
       "A single unimodular integral matrix intertwines the two rotations.")
record("opposite marking rejected", T*J*T.inv() != -S,
       "The displayed marking sends J to S, not -S.", True)
aa, bb, rr = sp.symbols("a b R")
c0 = 2*aa+(I-1)*bb
nu = 1-2*(I-1)*rr
origin_shift = (nu-1)*aa/(I-1)
record("Gaussian scalar elimination", sp.simplify((nu-1)*bb+2*origin_shift+2*rr*c0) == 0,
       "The two affine equations give nu=1-2(i-1)R.")
wrong_nu = 1+2*(I-1)*rr
wrong_origin = (wrong_nu-1)*aa/(I-1)
record("wrong scalar sign rejected", sp.simplify((wrong_nu-1)*bb+2*wrong_origin+2*rr*c0) != 0,
       "Changing the Fox scalar sign violates the affine conjugation equation.", True)
primitive = sp.Matrix([-1-I,1])
record("primitive Fox cycle", sp.simplify((sp.Matrix([[I-1,-2]])*primitive)[0]) == 0 and primitive[1] == 1,
       "The integral cycle has a unit coordinate, including over Z_2[i].")
record("nonprimitive Fox multiple", sp.simplify((I-1)*primitive-sp.Matrix([2,I-1])) == sp.zeros(2,1),
       "The often-used vector (2,i-1) is an (i-1)-multiple, not an integral basis at 2.")
record("rotation distinguished modulo four", all(any(int(a)%4 for a in (S**j-sp.eye(2))) for j in (1,2,3)),
       "No nontrivial diagonal mu_4 rotation can remain between two factors congruent to I modulo 4.")

result = {
    "scope": "Exact local word/sign and symbolic-map controls for a source-aware proof; no GT element construction, no finite replacement for a profinite/geometric argument.",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "checks": checks,
    "total": len(checks),
    "negative_controls": sum(c["negative_control"] for c in checks),
    "all_passed": all(c["passed"] for c in checks),
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"total": result["total"], "negative_controls": result["negative_controls"], "all_passed": result["all_passed"]}))
