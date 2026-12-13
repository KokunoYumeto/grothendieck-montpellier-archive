"""Exact arithmetic and negative scope controls; no Quot coefficient invention."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
checks = []
rows = []
for k in range(1, 6):
    d, p = (4, 0) if k == 1 else (3, k - 2)
    row = {"k": k, "d": d, "p": p, "v": 2 * d, "p_plus_2": p + 2, "difference": 2 * d - p - 2}
    rows.append(row)
    checks.append({"name": f"strict inequality k={k}", "kind": "positive", "passed": row["difference"] > 0})
checks.append({"name": "same recipe fails strict inequality at k=6", "kind": "negative", "passed": 2 * 3 == (6 - 2) + 2})
checks.append({"name": "separate k=9 stated arithmetic", "kind": "positive", "passed": 7 + 2 - 13 == -4})
x, y = sp.symbols("x y")
hodge = sp.Poly(sp.expand((1 + x) * (1 + y) * (1 + x * y)), x, y)
checks.append({"name": "E times P1 has pg=0 but q=1", "kind": "negative", "passed": hodge.coeff_monomial(x**2) == 0 and hodge.coeff_monomial(x) == 1})
assert all(c["passed"] for c in checks)
record = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "range_table": rows,
    "checks": checks,
    "all_passed": True,
    "unresolved": "The coefficient-extraction formula is not in the original statement packet; six per weight order and c_mid=12 are not checked by this program.",
}
(ROOT / "records/CH03_TAIL_FORMAL_EXACT_CONTROLS.json").write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps(record, indent=2))
