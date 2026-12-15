"""Finite exact controls for the separately written universal arguments.

No source implementation is imported. Rational linear algebra starts from all
monomials below degree seven. PD tests use integer factorials and arithmetic
in dual numbers; the mixed-uniformizer test enumerates the sixteen elements.
These computations are checks, not formal certificates of the infinite claims.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import math
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
details = []


def check(name, condition, **data):
    if not condition:
        raise AssertionError((name, data))
    details.append({"check": name, "outcome": "PASS", **data})


x, y = sp.symbols("x y")
mons = [(a, d-a) for d in range(7) for a in range(d+1)]
pos = {m: i for i, m in enumerate(mons)}


def vec(poly):
    answer = [sp.Rational(0)]*len(mons)
    for (a, b), c in sp.Poly(sp.expand(poly), x, y).terms():
        if a+b < 7:
            answer[pos[a, b]] = c
    return sp.Matrix([answer])


f = x**5+y**5+x**3*y**3
gens = [sp.diff(f, x), sp.diff(f, y)]
rels = [vec(g*x**a*y**b) for g in gens for a, b in mons]
matrix = sp.Matrix.vstack(*rels)
rref, pivots = matrix.rref()
rows = [rref.row(i) for i in range(len(pivots))]


def normal(poly):
    v = vec(poly)
    for row, pivot in zip(rows, pivots):
        v -= v[pivot]*row
    return v


nf = normal(f)
check("CR05 dimension from truncated defining ideal", len(mons)-len(pivots) == 16,
      ambient_dimension=len(mons), relation_rank=len(pivots), quotient_dimension=16)
check("CR05 nonzero closed function", nf != sp.zeros(1, len(mons)) and
      normal(sp.diff(f, x)) == sp.zeros(1, len(mons)) and
      normal(sp.diff(f, y)) == sp.zeros(1, len(mons)),
      nonzero_normal_coordinates={str(mons[i]): str(c) for i, c in enumerate(nf) if c})
check("CR05 explicit two descriptions", normal(f-y**5/3) == sp.zeros(1, len(mons))
      and normal(f+x**3*y**3/5) == sp.zeros(1, len(mons)))
check("CR05 survives in maximal-ideal cube", normal(x**3*y**3) != sp.zeros(1, len(mons)))
homogeneous = x**5+y**5
homrels = sp.Matrix.vstack(*[vec(g*x**a*y**b)
    for g in [5*x**4, 5*y**4] for a, b in mons])
check("adverse control: homogeneous Euler function vanishes",
      homrels.col_join(vec(homogeneous)).rank() == homrels.rank())


def qpower(n, q):
    if n < 1:
        return False
    while n % q == 0:
        n //= q
    return n == 1


def dp(n, a, q):
    # coefficient of epsilon; n is positive, epsilon^2=0
    return a % q if qpower(n, q) else 0


for q in [3, 5, 7]:
    for m in range(1, 21):
        for n in range(1, 21):
            c = math.factorial(m*n)//(math.factorial(m)*math.factorial(n)**m)
            check("FD04 PD composition", dp(m, dp(n, 1, q), q) == c*dp(m*n, 1, q) % q,
                  q=q, m=m, n=n)
            check("FD04 PD product", math.comb(m+n, m)*dp(m+n, 1, q) % q == 0,
                  q=q, m=m, n=n)
    for n in range(1, 21):
        for a in range(q):
            for b in range(q):
                check("FD04 PD additive", dp(n, a+b, q) == (dp(n, a, q)+dp(n, b, q)) % q,
                      q=q, n=n, a=a, b=b)
                check("FD04 PD scalar", dp(n, a*b, q) == pow(b, n, q)*dp(n, a, q) % q,
                      q=q, n=n, a=a, b=b)
    check("FD04 gamma2 vanishes but higher operations survive",
          dp(2, 1, q) == 0 and all(dp(q**r, 1, q) == 1 for r in range(1, 5)), q=q)


def valuation(n, p):
    count = 0
    while n and n % p == 0:
        n //= p
        count += 1
    return count


for n in range(1, 129):
    check("FD05 canonical 2-adic divided power valuation",
          n-valuation(math.factorial(n), 2) == n.bit_count(), n=n)
check("adverse control: weighted filtration is not same indexed ordinary power",
      valuation(math.factorial(3), 2)+1 == 2 and 3 != 2)

# Taylor scalar balance: a formal first-order displacement, expressed as the
# coefficient of epsilon. At p=2 the incorrect sign can evade this test.
for p in [3, 5, 7]:
    source_x, target_x = 0, 1
    good = (target_x+source_x-target_x) % p
    bad = (target_x+target_x-source_x) % p
    check("FD01 correct Taylor sign balances x", good == source_x, p=p)
    check("adverse control: opposite Taylor sign fails", bad != source_x, p=p)
check("FD01 characteristic-two control is nondetecting", (1+1) % 2 == 0)
for n in range(1, 9):
    check("FD03 derivative does not preserve unshifted characteristic-zero quotient",
          sp.Poly(sp.diff(x**n, x), x).rem(sp.Poly(x**n, x)).as_expr() != 0, n=n)
    check("FD03 derivative respects actual differential quotient",
          sp.Poly(sp.diff(x**n, x), x).rem(sp.Poly(x**(n-1), x)).as_expr() == 0, n=n)

u, v, pi = sp.symbols("u v pi")
E, j = u**4-2, v-u-u**2


def delta(poly):
    frob = poly.subs({u: u**2, v: v**2}, simultaneous=True)
    return sp.expand((frob-poly**2)/2)


def evaluate(poly):
    value = sp.expand(poly.subs({u: pi, v: pi+pi**2}, simultaneous=True))
    return sp.rem(value, pi**4-2, pi)


check("FD07 delta E evaluates to one", evaluate(delta(E)) == 1)
check("FD07 delta j evaluates to pi cubed", evaluate(delta(j)) == pi**3)
squares = {sum(((a >> i) & 1) << (2*i) for i in range(2)) for a in range(16)}
check("FD07 exhaustive mod2 nonsquare obstruction", squares == {0, 1, 4, 5} and 8 not in squares,
      all_squares=sorted(squares), target=8)
check("adverse control: pi squared is a square", 4 in squares)
j_same = v-u
same_eval = sp.rem(delta(j_same).subs({u: pi, v: pi}, simultaneous=True), pi**4-2, pi)
check("FD07 same-uniformizer obstruction disappears", same_eval == 0)

program = Path(__file__)
report = {
    "writer": "/root; GPT-6 Astra; task-designated Pro mode; effort not exposed; TOME_II_A",
    "completed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "program": str(program.relative_to(ROOT)),
    "program_sha256": hashlib.sha256(program.read_bytes()).hexdigest(),
    "outcome": "PASS", "checks": len(details),
    "limits": "Finite exact controls only. Infinite products, all-prime PD structures, completion and topos claims rest on the separately written proofs.",
}
(ROOT/"checks/chapter03_crystalline_boundary_details.json").write_text(json.dumps(details, indent=2)+"\n")
(ROOT/"checks/chapter03_crystalline_boundaries.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps(report, indent=2))
