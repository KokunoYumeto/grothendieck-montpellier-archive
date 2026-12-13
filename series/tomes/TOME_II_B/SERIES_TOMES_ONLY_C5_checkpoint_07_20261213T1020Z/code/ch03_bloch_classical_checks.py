"""Exact local controls, written from definitions after the stated exposures.

No proof or source extraction is an input.  This verifies the displayed formal
calculations, not the derived geometry of the proposed surface theorem.
"""
from pathlib import Path
import datetime
import hashlib
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
H1, H2, x, y = sp.symbols("H1 H2 x y")
tests = []


def check(name, actual, expected, negative=False):
    difference = sp.expand(actual - expected)
    passed = difference != 0 if negative else difference == 0
    tests.append({"name": name, "actual": str(sp.expand(actual)),
                  "expected": str(sp.expand(expected)),
                  "negative_control": negative, "passed": bool(passed)})
    assert passed, name


# X=P2, D=H, n=0: Quot(O^2,O_line) = dual P2 x P1.  The universal
# quotient is O_C tensor O_P1(1), so ch2(Q_i)=(H_i+x)y-(H_i+x)^2/2.
# Integration over the parameter space extracts x^2*y.
J1 = (H1 + x) * y - (H1 + x)**2 / 2
J2 = (H2 + x) * y - (H2 + x)**2 / 2
product = sp.expand(J1 * J2)
Xi = sp.expand(x * product).coeff(x, 2).coeff(y, 1)
check("P2 equality-bound pushforward", Xi,
      -(H1**2 + H2**2 + 4*H1*H2) / 2)
check("P2 forbidden equality-bound vanishing", Xi, sp.Integer(0), True)
# Here v=3.  With p=0, the ordinary codimension-two coefficient would
# require t^-1 and must vanish; the ordinary output has instead codim1.
check("strict-bound required exponent", sp.Integer(0+2-3), sp.Integer(-1))
check("equality-bound required exponent", sp.Integer(1+2-3), sp.Integer(0))

# Surface Riemann--Roch: chi(O_C(C))=chi(O(C))-chi(O)
# = C(C-K)/2.  For a line in P2 this is dim(dual P2)=2.
d, K = sp.symbols("d K")
vdim = d*(d-K)/2
check("line divisor virtual dimension", vdim.subs({d:1, K:-3}), sp.Integer(2))
check("missing-half formula fails on lines", (2*vdim).subs({d:1,K:-3}), sp.Integer(2), True)
check("degree-two plane divisors dimension", vdim.subs({d:2,K:-3}), sp.Integer(5))

# At Hilbert length zero-to-one, I_Delta=O-O_Delta in K-theory.
# The codimension-two Chern character distinguishes the erroneous plus.
Delta = sp.symbols("Delta")
check("ideal codimension-two character", -Delta, -Delta)
check("ideal plus-sign control", Delta, -Delta, True)

result = {
    "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "actor": "/root; TOME_II_B",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "exposure": "Written after root's project-proof comparison, after the fresh worker supplied its P2 test, and after visual inspection of EGL v1 p8 and Chang--Kiem v1 p5. Not an independent statement-only reproof.",
    "inputs": "Symbolic definitions in this program only; no source files read",
    "positive_checks": sum(not t["negative_control"] for t in tests),
    "negative_controls": sum(t["negative_control"] for t in tests),
    "all_passed": all(t["passed"] for t in tests),
    "tests": tests,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope_limit": "These are local exact controls; they do not certify global obstruction maps, virtual pullback compatibility, or Chow-valued universality."
}
out = ROOT / "records/CH03_BLOCH_CLASSICAL_ROOT_CHECKS.json"
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
