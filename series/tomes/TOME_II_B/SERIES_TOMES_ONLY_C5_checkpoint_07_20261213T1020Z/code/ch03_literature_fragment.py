#!/usr/bin/env python3
"""Rebuild the Chapter 3 known-input proposal from preserved reading receipts."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
a = json.loads((root / "records/CH03_AB_PRIMARY_RECEIPTS.json").read_text())
c = json.loads((root / "records/CH03_QUOTIENT_ALBANESE_PRIMARY_RECEIPTS.json").read_text())
rows = []
for s in a["sources"]:
    rows.append({
        "source_id": s["id"], "statement": s["scope"],
        "locator": s["exact_used_locator"], "citation": s["bibliography"],
        "version": s.get("version", ""),
        "primary_receipt": "records/CH03_AB_PRIMARY_RECEIPTS.json; records/CH03_AB_PREFERRED_LATEX_ADDENDUM.json",
        "reading_scope": s["proof_status"],
        "application": "Theorem A covariant lifting / super FFT-SFT, hence Theorem B",
        "status": "known, exact opened scope", "boundary": s.get("warning", "")})
for s in c["sources"]:
    rows.append({
        "source_id": s["id"], "statement": s["used_scope"],
        "locator": s["locators"], "citation": s["citation"],
        "version": "see exact receipt",
        "primary_receipt": "records/CH03_QUOTIENT_ALBANESE_PRIMARY_RECEIPTS.json",
        "reading_scope": s["actual_reading"],
        "application": "Theorem C quotient-Albanese",
        "status": "known, exact opened scope" if "COMPARISON" not in s["id"] else "scope comparison only",
        "boundary": s.get("boundary", "")})
columns = ["source_id", "statement", "locator", "citation", "version", "primary_receipt",
           "reading_scope", "application", "status", "boundary"]
destination = root / "records/CH03_LITERATURE_PROPOSED.tsv"
with destination.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=columns, delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
print(json.dumps({"rows": len(rows), "path": str(destination)}))
