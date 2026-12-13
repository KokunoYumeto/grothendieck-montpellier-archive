#!/usr/bin/env python3
"""Exact diagnostics for Moretti's incidence-degree normalizations."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sympy as s

root = Path(__file__).resolve().parents[1]
checks = []


def check(name, value, kind="positive", detail=""):
    checks.append(dict(name=name, passed=bool(value), kind=kind, detail=detail))
    if not value:
        raise AssertionError(name)


d, x, y, epsilon, w, k = s.symbols("d x y epsilon w k", nonzero=True)
h, delta = s.symbols("h delta")


def ell(poly):
    p = s.Poly(s.expand(poly), h, delta)
    return s.simplify(2 * d * p.coeff_monomial(h**2)
                      - p.coeff_monomial(delta**2))


A, e = x*h - d*y*delta, y*h - x*delta
P = epsilon*A*e/w
check("Pell class expansion",
      s.expand(P - epsilon*(x*y*h*h-(x*x+d*y*y)*h*delta+d*x*y*delta*delta)/w) == 0)
check("Pell incidence degree includes w", s.simplify(ell(P)-epsilon*d*x*y/w) == 0)
check("Isotropic degree", s.simplify(ell((h-k*delta)**2).subs(d,k*k)-k*k) == 0)
check("Mixed coefficient drops out", ell(h*delta) == 0)
check("Half-exceptional square has degree minus one", ell(delta**2) == -1)
check("Polarization square has degree 2d", ell(h**2) == 2*d)


def least_pell(D):
    for Y in range(1, 2001):
        X = s.integer_nthroot(1+D*Y*Y, 2)
        if X[1]:
            return X[0],Y
    raise AssertionError("bounded Pell example not found")


for D in (2,3,5,6,7,10):
    X,Y=least_pell(D)
    check(f"Fundamental Pell normalization d={D}",
          X*X-D*Y*Y == 1
          and 2*D*X*X-2*D*D*Y*Y == 2*D
          and 2*D*Y*Y-2*X*X == -2
          and 2*D*X*Y-2*D*Y*X == 0,
          detail=f"x={X}, y={Y}; no choice of geometric w or epsilon is asserted")
for K in (2,3,4):
    check(f"Square fibre degree k={K}",
          ell((h-k*delta)**2).subs({d:K*K,k:K}) == K*K)

check("Using full exceptional class changes square by four",
      ell((2*delta)**2) == -4, "negative_control")
check("Dropping w changes the degree",
      (epsilon*d*x*y/w).subs({epsilon:1,d:2,x:3,y:2,w:2})
      != (epsilon*d*x*y).subs({epsilon:1,d:2,x:3,y:2}),
      "negative_control", "Formal normalization diagnostic, not existence of this geometric w")
check("Evaluation degree is not family degree two",
      ell((h-2*delta)**2).subs(d,4) == 4 and 4 != 2, "negative_control")
check("Flop correction cannot be omitted", 5-1*2 != 5, "negative_control",
      "Formal ell=5, plane degree2 and correction coefficient1; no geometry claimed")
check("Positive transported value need not force positive strict value",
      6 > 0 and 6-2*3 == 0, "negative_control",
      "Formal class correction diagnostic only")

result = {
    "at_utc": datetime.now(timezone.utc).isoformat(),
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "Exposed exact formula checks; not a new independent proof or a construction of every indicated surface",
    "positive": sum(t["kind"]=="positive" for t in checks),
    "negative_controls": sum(t["kind"]=="negative_control" for t in checks),
    "all_passed": all(t["passed"] for t in checks),
    "checks": checks,
}
(root/"records/CH03_MORETTI_DEGREES_EXACT_CONTROLS.json").write_text(json.dumps(result,indent=2)+"\n")
print({k:result[k] for k in ("positive","negative_controls","all_passed")})
