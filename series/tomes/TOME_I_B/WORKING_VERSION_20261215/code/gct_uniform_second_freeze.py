#!/usr/bin/env python3
"""Freeze this independent review's FINAL and actual diff; never modify INITIAL."""
from datetime import datetime, timezone
from pathlib import Path
import difflib
import hashlib
import json

root = Path(__file__).resolve().parents[1]
record = root / "records" / "independent"
initial = record / "GCT_UNIFORM_SECOND_INITIAL.md"
final = record / "GCT_UNIFORM_SECOND_FINAL.md"
exposures = record / "GCT_UNIFORM_SECOND_EXPOSURES.md"
expected_initial = "bd0c57064a1ec15ab959ff39345d82482a2d5ffb8a6506df150ac9fd16a3a7d9"
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
if digest(initial) != expected_initial:
    raise SystemExit("INITIAL hash mismatch; refusing to freeze.")
delta = record / "GCT_UNIFORM_SECOND_INITIAL_TO_FINAL.diff"
delta.write_text("".join(difflib.unified_diff(
    initial.read_text().splitlines(keepends=True),
    final.read_text().splitlines(keepends=True),
    fromfile=initial.name,
    tofile=final.name,
)))
artifacts = [initial, record / "GCT_UNIFORM_SECOND_INITIAL_SEAL.json",
             final, exposures, delta, Path(__file__).resolve()]
seal = {
    "frozen_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "model_credit": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
    "boundary": "FINAL frozen before target-proof release or inspection",
    "verdict": "Proved for all integers r >= 4; I = Ann(F), positivity, and x^4 isomorphism.",
    "external_dependency": "Goryunov–Mond (2005), section 3.1, equation (11): codimension-four Gulliksen–Negård exactness.",
    "initial_unchanged": True,
    "artifacts": [{"path": str(p.relative_to(root)), "sha256": digest(p), "bytes": p.stat().st_size}
                  for p in artifacts],
}
out = record / "GCT_UNIFORM_SECOND_FINAL_SEAL.json"
out.write_text(json.dumps(seal, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(seal, indent=2, ensure_ascii=False))

