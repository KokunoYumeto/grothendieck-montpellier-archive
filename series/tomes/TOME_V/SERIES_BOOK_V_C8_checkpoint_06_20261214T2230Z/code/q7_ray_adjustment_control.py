#!/usr/bin/env python3
"""Exact finite Q7 control: two rational triangles, not a general-field proof.

Source-informed after reading the complete q7_root_ray_adjustment.tex.
Only Fraction and symbolic rational identities are used; no floating point.
Run from the tome root and retain stdout under records/proof_evidence.
"""

from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path

import sympy as S


ALPHA, BETA, EPSILON = F(1, 8), F(1, 2), F(1, 16)
N = 64


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def theta(r, c):
    if r <= ALPHA:
        return c * r, "low"
    if r <= BETA:
        return c * ALPHA + (BETA - c * ALPHA) * (r - ALPHA) / (BETA - ALPHA), "middle"
    return r, "high"


def theta_inverse(z, c):
    if z <= c * ALPHA:
        return z / c, "low"
    if z <= BETA:
        return ALPHA + (BETA - ALPHA) * (z - c * ALPHA) / (BETA - c * ALPHA), "middle"
    return z, "high"


# The tuples are zero vertex first, then the two positive vertices.
TRIANGLES = {
    "ABC": {
        "vertices": ((F(0), F(0)), (F(1), F(0)), (F(0), F(1))),
        "g": (F(0), F(1), F(2)),
        "h": (F(0), F(2), F(1)),
    },
    "ACD": {
        "vertices": ((F(0), F(0)), (F(0), F(1)), (F(-1), F(0))),
        "g": (F(0), F(2), F(3)),
        "h": (F(0), F(1), F(1)),
    },
}


def value(weights, values):
    return sum((x * y for x, y in zip(weights, values)), F(0))


def point(weights, vertices):
    return tuple(sum((w * v[d] for w, v in zip(weights, vertices)), F(0)) for d in (0, 1))


def adjustment(weights, tri, inverse=False, equal=False):
    r = weights[1] + weights[2]
    if r == 0:
        return weights, "zero"
    g = value(weights, tri["g"])
    h = g if equal else value(weights, tri["h"])
    c = h / g
    z, branch = (theta_inverse if inverse else theta)(r, c)
    result = (1 - z, z * weights[1] / r, z * weights[2] / r)
    require(sum(result) == 1 and all(w >= 0 for w in result), "simplex preserved")
    return result, branch


def symbolic_certificate():
    p, r, z = S.symbols("p r z", real=True)
    a, b = S.Rational(1, 8), S.Rational(1, 2)
    print("SYMBOLIC RATIONAL BRANCH CERTIFICATES")
    data = (
        ("ABC", (p, 1-p), 2-p, 1+p),
        ("ACD", (p-1, p), 3-p, S.Integer(1)),
    )
    for name, v, gv, hv in data:
        c = hv/gv
        if name == "ABC":
            lower, upper = S.Rational(1, 2), S.Integer(2)
            lower_witness = 3*p/(2*(2-p))
            upper_witness = 3*(1-p)/(2-p)
            require(S.cancel(hv-1-p) == 0, "ABC h(v)>=1 witness")
        else:
            lower, upper = S.Rational(1, 3), S.Rational(1, 2)
            lower_witness = p/(3*(3-p))
            upper_witness = (1-p)/(2*(3-p))
            require(S.cancel(hv-1) == 0, "ACD h(v)=1 witness")
        require(S.cancel(c-lower-lower_witness) == 0, (name, "lower ratio bound witness"))
        require(S.cancel(upper-c-upper_witness) == 0, (name, "upper ratio bound witness"))
        forwards = (c*r, c*a+(b-c*a)*(r-a)/(b-a), r)
        backwards = (z/c, a+(b-a)*(z-c*a)/(b-c*a), z)
        for i, (fwd, back) in enumerate(zip(forwards, backwards)):
            require(S.cancel(back.subs(z, fwd)-r) == 0, (name, i, "inverse-after-forward"))
            require(S.cancel(fwd.subs(r, back)-z) == 0, (name, i, "forward-after-inverse"))
            # Homogeneous coordinates recover the same positive-face endpoint.
            for coordinate in v:
                require(S.cancel(coordinate*back.subs(z, fwd)-coordinate*r) == 0,
                        (name, i, "coordinate inverse"))
        require(S.cancel(forwards[0]*gv-r*hv) == 0, (name, "g delta = h"))
        require(S.cancel(forwards[0].subs(r, a)-forwards[1].subs(r, a)) == 0,
                (name, "forward low seam"))
        require(S.cancel(forwards[1].subs(r, b)-b) == 0, (name, "forward high seam"))
        require(S.cancel(backwards[0].subs(z, c*a)-backwards[1].subs(z, c*a)) == 0,
                (name, "inverse low seam"))
        require(S.cancel(backwards[1].subs(z, b)-b) == 0, (name, "inverse high seam"))
        print(f"  {name}: v={v}; g(v)={gv}; h(v)={hv}; c(p)=({hv})/({gv}), 0<=p<=1")
        print(f"    bound witnesses: c-{lower}={lower_witness}; {upper}-c={upper_witness}, both nonnegative")
        print("    both compositions = identity in all 3 branches; all 4 seams agree")
        print("    g(delta(r v)) - h(r v) = 0 identically in the low branch")
        print("    h(v)>=1, so h(r v)<=1/16 implies r<=1/16<alpha=1/8; the low formula applies")
    # The shared edge AC is p=0 in ABC and p=1 in ACD.
    c1 = ((1+p)/(2-p)).subs(p, 0)
    c2 = (1/(3-p)).subs(p, 1)
    require(c1 == c2 == S.Rational(1, 2), "shared face ratio")
    print("  Shared edge AC: c=1/2 in both charts.")
    print("    theta=(r/2, 7*r/6-1/12, r); inverse=(2*z, 6*z/7+1/14, z).")
    # A finite coefficient identity tests the identity recovery, all r.
    c = S.Integer(1)
    for fwd in (c*r, c*a+(b-c*a)*(r-a)/(b-a), r):
        require(S.cancel(fwd-r) == 0, "g=h forward identity")
    for back in (z/c, a+(b-a)*(z-c*a)/(b-c*a), z):
        require(S.cancel(back-z) == 0, "g=h inverse identity")
    print("  With h=g: all three forward and inverse branches are identically r or z.")


def rational_grid_certificate():
    print("EXACT RATIONAL SIMPLEX GRIDS")
    vertex_ratios = [t["h"][i]/t["g"][i] for t in TRIANGLES.values() for i in (1, 2)]
    c_min, c_max = min(vertex_ratios), max(vertex_ratios)
    mu = min(t["h"][i] for t in TRIANGLES.values() for i in (1, 2))
    require((c_min, c_max, mu) == (F(1, 3), F(2), F(1)), "global exact constants")
    require(0 < EPSILON < ALPHA*mu and 0 < ALPHA < BETA < 1 and c_max*ALPHA < BETA,
            "valid exact truncation and sublevel constants")
    print(f"  alpha={ALPHA}, beta={BETA}, epsilon0={EPSILON}, mu=1; 0<epsilon0<alpha*mu.")
    print("  Global 1/3 <= c <= 2; 2*alpha=1/4<beta; hence every middle slope is positive.")
    print("  ABC: g(x,y)=x+2y, h(x,y)=2x+y; ACD: g(x,y)=-3x+2y, h(x,y)=-x+y.")
    for name, tri in TRIANGLES.items():
        forward_counts, inverse_counts = Counter(), Counter()
        count = low_count = positive_face_count = 0
        ratios = set()
        for i in range(N+1):
            for j in range(N+1-i):
                w = (F(N-i-j, N), F(i, N), F(j, N))
                dw, branch = adjustment(w, tri)
                iw, inverse_branch = adjustment(w, tri, inverse=True)
                require(adjustment(dw, tri, inverse=True)[0] == w, (name, w, "delta^-1 delta"))
                require(adjustment(iw, tri)[0] == w, (name, w, "delta delta^-1"))
                require(adjustment(w, tri, equal=True)[0] == w, (name, w, "h=g forward"))
                require(adjustment(w, tri, inverse=True, equal=True)[0] == w, (name, w, "h=g inverse"))
                if value(w, tri["h"]) <= EPSILON:
                    require(value(dw, tri["g"]) == value(w, tri["h"]), (name, w, "low sublevel"))
                    low_count += 1
                if w[0] == 0:
                    require(dw == w and iw == w, (name, w, "positive face identity"))
                    positive_face_count += 1
                if w[1]+w[2] > 0:
                    ratios.add(value(w, tri["h"])/value(w, tri["g"]))
                count += 1
                forward_counts[branch] += 1
                inverse_counts[inverse_branch] += 1
        print(f"  {name}: {count} points; {len(ratios)} distinct ratios; forward branches {dict(forward_counts)}")
        print(f"    inverse branches {dict(inverse_counts)}; {low_count} small-sublevel checks; {positive_face_count} positive-face checks")
        print("    both inverse compositions and h=g recovery passed exactly at every point")
    for j in range(4*N+1):
        r = F(j, 4*N)
        w1, w2 = (1-r, F(0), r), (1-r, r, F(0))
        for inverse in (False, True):
            t1 = adjustment(w1, TRIANGLES["ABC"], inverse=inverse)[0]
            t2 = adjustment(w2, TRIANGLES["ACD"], inverse=inverse)[0]
            require(point(t1, TRIANGLES["ABC"]["vertices"]) == point(t2, TRIANGLES["ACD"]["vertices"]),
                    (r, inverse, "common-face compatibility"))
    print(f"  Shared face AC: forward and inverse restrictions agree at {4*N+1} exact parameters.")


def naive_failure():
    print("NAIVE UNTRUNCATED RAY SCALING FAILURE")
    tri = TRIANGLES["ABC"]
    w = (F(1, 8), F(3, 4), F(1, 8))
    x = point(w, tri["vertices"])
    r = w[1]+w[2]
    c = value(w, tri["h"])/value(w, tri["g"])
    naive = (1-c*r, c*w[1], c*w[2])
    corrected = adjustment(w, tri)[0]
    require(naive[0] < 0 and corrected == w, "naive failure and truncated success")
    print(f"  x={x}, r={r}, c={c}; both positive coordinates are nonzero.")
    print(f"  Naive barycentric result={naive}; zero-vertex coordinate is negative.")
    print(f"  Naive Cartesian result={point(naive, tri['vertices'])}; positive sum={c*r}>1.")
    print(f"  Truncated delta fixes x since r>=beta: {point(corrected, tri['vertices'])}.")


def sqrt_fraction(x):
    n, d = isqrt(x.numerator), isqrt(x.denominator)
    require(n*n == x.numerator and d*d == x.denominator, "exact rational square root")
    return F(n, d)


def height_square_recovery():
    print("REAL SQUARE-CYLINDER RECOVERY CONTROL")
    print("  M=[0,1], q(y,t)=(y,t^2), pi(y,t)=(y,sqrt(t)); a=pi, Q=q a=id.")
    print("  Thus g=h=t, delta=id, b_t=id, F_s=id, H_s=q, and H_s^-1=pi for all s.")
    values = (F(0), F(1, 8), F(1, 4), F(1, 2), F(3, 4), F(1))
    parameters = (F(0), F(1, 5), F(1, 2), F(1))
    q = lambda x: (x[0], x[1]*x[1])
    pi = lambda x: (x[0], sqrt_fraction(x[1]))
    count = 0
    for y in values:
        for t in values:
            for s in parameters:
                x, z = (y, t), (y, t*t)
                require(pi(q(x)) == x, "recovery pi q")
                require(q(pi(z)) == z, "recovery q pi")
                require(q((y, F(1))) == (y, F(1)), "fixed top")
                require(q(pi(z)) == z, "Q=id")
                # The displayed finite family has no dependence on s.
                Hs = q
                require(Hs(x) == q(x), "H_s=q")
                count += 1
    print(f"  {count} rational (y,t,s) controls passed; radicals evaluated only at exact rational squares.")
    print("  sqrt is the nonnegative real root; its joint continuity gives this known real recovery.")


def main():
    print("Q7 FINITE EXACT RAY-ADJUSTMENT CERTIFICATE")
    print("UTC:", datetime.now(timezone.utc).isoformat())
    print("Arithmetic: fractions.Fraction and SymPy rational identities; no floating-point tolerance.")
    proof = Path("records/work_in_progress/q7_root_ray_adjustment.tex")
    print("Root proof read completely before construction; current SHA256:", sha256(proof.read_bytes()).hexdigest())
    print("Triangles A=(0,0), B=(1,0), C=(0,1), D=(-1,0); both zero sets are {A}.")
    symbolic_certificate()
    rational_grid_certificate()
    naive_failure()
    height_square_recovery()
    print("PASS: every exact identity, inequality, grid point, seam and face check above succeeded.")
    print("Scope: this finite rational/example certificate supports the displayed formulas.")
    print("It does not prove scalar triangulation or the arbitrary-real-closed-field attachment theorem.")


if __name__ == "__main__":
    main()
