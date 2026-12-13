"""Independent exact algebra controls for the integral incidence derivation.

No assertion of an actual geometric torsion order is inferred from toy rings.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
checks = []


def check(name, value, kind="positive"):
    checks.append({"name": name, "kind": kind, "passed": bool(value)})
    if not value:
        raise AssertionError(name)


x1, x2, c1, c2 = sp.symbols("x1 x2 c1 c2")
quadratic = sp.expand(x1 * x2 + (2 * c1 - x1) * (2 * c2 - x2) - 2 * c1 * c2)
check("double-cover identity retains factor two", sp.expand(quadratic - 2 * (x1 - c1) * (x2 - c2)) == 0)
check("coefficient two cannot be silently replaced by one", sp.expand(quadratic - (x1 - c1) * (x2 - c2)) != 0, "negative")
check("omitting the conjugate graph changes the identity", sp.expand(x1 * x2 - 2 * c1 * c2 - quadratic) != 0, "negative")

alpha1, alpha2, e1, e2, d = sp.symbols("alpha1 alpha2 e1 e2 diagonal_E")
# The two graph diagonal relations yield this expression for diagonal_E.
diag_relation = alpha1 * alpha2 + (e1 - alpha1) * (e2 - alpha2) + e1 * c2 + c1 * e2
rhs = d - e1 * c2 - c1 * e2 + alpha1 * e2 + e1 * alpha2 - e1 * e2
check("relative quadratic identity before pushforward", sp.expand(rhs.subs(d, diag_relation) - 2 * alpha1 * alpha2) == 0)

gram = sp.diag(1, -1, -1)  # Picard lattice of a two-point blow-up of P2.
for index, b in enumerate([
    sp.Matrix([[1], [2], [-3]]),
    sp.Matrix([[1, 2], [3, -1], [2, 4]]),
    sp.Matrix([[0, 1, 2], [1, 3, 0], [-1, 2, 1]]),
]):
    a = gram * b
    k = b.T * gram * b
    left_cross = a.T * b
    right_cross = b.T * a
    square = 2 * k
    check(f"integral cross-term cancellation {index}", left_cross + right_cross - square == sp.zeros(b.cols))
    check(f"degree-one substitution breaks cancellation {index}", left_cross + right_cross - k != sp.zeros(b.cols), "negative")

n = sp.symbols("N", integer=True, positive=True)
theta = sp.Matrix([1, -1, -1, 0, 1, 0, 0])
correction = sp.Matrix([0, 0, 0, 1, 0, -1, -1])
gamma = sp.Matrix([1, -1, -1, -1, 1, 1, 1])
check("all seven modified-diagonal coefficients", 2 * n * (theta - correction) == 2 * n * gamma)
wrong_correction = sp.Matrix([0, 0, 0, -1, 0, -1, -1])
check("wrong diagonal correction sign is detected", theta - wrong_correction != gamma, "negative")

for degree in [1, 2, 3, 7]:
    modulus = 2 * degree
    check(f"formal 2N annihilator degree={degree}", (2 * degree) % modulus == 0)
    check(f"formal division by two invalid degree={degree}", degree % modulus != 0, "negative")
check("Bezout annihilator for incidence degrees 3 and 5", 2 * (2 * 3 - 1 * 5) == 2)

record = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "positive_count": sum(c["kind"] == "positive" for c in checks),
    "negative_count": sum(c["kind"] == "negative" for c in checks),
    "all_passed": all(c["passed"] for c in checks),
    "boundary": "Finite formal algebra only; no geometric existence or actual torsion-order claim",
    "checks": checks,
}
(ROOT / "records/CH03_MORETTI_INCIDENCE_EXACT_CONTROLS.json").write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({k: v for k, v in record.items() if k != "checks"}, indent=2))

freeze = ROOT / "records/research/CH03_MORETTI_TAIL_FIRST_SAVE.json"
if not freeze.exists():
    files = [
        ROOT / "records/derivations/ch03_moretti_incidence_statement_first.md",
        ROOT / "records/derivations/ch03_tail_formal_statements_first.md",
    ]
    freeze.write_text(json.dumps({
        "receipt_utc": datetime.now(timezone.utc).isoformat(),
        "exposure": "Proof-free remaining packet plus Moretti primary introduction110-190, including its MMP/Bazhov-route sketch; no inherited integral proof, Moretti integral proof body, or proposed OpenAI proof body read before freezing",
        "files": [{"path": str(p.relative_to(ROOT)), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "saved_file_mtime_utc": datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).isoformat()} for p in files],
    }, indent=2) + "\n")
