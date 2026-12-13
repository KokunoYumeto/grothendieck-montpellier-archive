#!/usr/bin/env python3
"""Append a content-reviewed scope batch, binding each decision to its exact witness."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import sys

B = Path(__file__).resolve().parents[1]
D = B / "records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05"
P = D / "STATEMENT_UNITS.tsv"

def main():
    supplied = json.loads(Path(sys.argv[1]).read_text())
    name = supplied["batch"]
    if not name.replace("_", "").isalnum():
        raise SystemExit("Unsafe batch name")
    target = D / f"UNIT_REVIEW_{name}.json"
    if target.exists():
        raise SystemExit("Append-only batch exists")
    with P.open() as f:
        units = {r["unit_id"]: r for r in csv.DictReader(f, delimiter="\t")}
    seen = set()
    reviews = []
    for r in supplied["reviews"]:
        uid = r["unit_id"]
        assert uid in units and uid not in seen
        seen.add(uid)
        u = units[uid]
        assert r["reason"].strip() and r["home"].strip()
        reviews.append({
            **r,
            "exact_statement_sha256": u["statement_sha256"],
            "first_source_id": u["first_source_id"],
            "first_occurrence": u["first_occurrence"],
            "retained_statement_characters_read": int(u["statement_characters"]),
            "isolation_method": u["isolation_method"],
            "inherited_witness_limit": u["witness_limit"],
            "mathematical_admission": False,
            "proof_read_claim": False,
        })
    result = {
        "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "actor": "/root/blind_surface_final",
        "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "reasoning_effort": "not separately exposed",
        "human_check": False,
        "purpose": "Documentary mathematical home and exact scope adjudication; no proof admission.",
        "input": {"path": str(P), "sha256": hashlib.sha256(P.read_bytes()).hexdigest()},
        "read_evidence": supplied["read_evidence"],
        "reviews": reviews,
        "masters_modified": False,
        "exact_duplicates": "All later occurrences may cite this review only after exact literal statement-hash equality; each occurrence retains its own source/version/ownership/history.",
    }
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"path": str(target), "sha256": hashlib.sha256(target.read_bytes()).hexdigest(), "units": len(reviews), "characters_read": sum(r["retained_statement_characters_read"] for r in reviews)}, indent=2))

if __name__ == "__main__":
    main()
