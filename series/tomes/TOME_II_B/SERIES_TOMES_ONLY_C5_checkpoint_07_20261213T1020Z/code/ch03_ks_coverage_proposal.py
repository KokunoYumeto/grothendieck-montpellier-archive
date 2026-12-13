#!/usr/bin/env python3
"""Reproduce the four KS occurrence proposals; never modifies master tables."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = [
    ["CH03-F057", "CH03-TAIL-19", "def:ch03-prescribed-kuga-satake-target",
     "definition reconstructed; proposed, not master-admitted",
     "Full rational even/odd Clifford data; rational invertible odd multiplier; stipulated duality/isogeny/normalization",
     "No motive retraction"],
    ["CH03-F057", "CH03-TAIL-20", "conditional:ch03-kuga-satake-recovery",
     "complete exposed proof at conditional scope; parent admission pending",
     "Actual-cycle/cover equivalence, generic full target, all rational quadratic data",
     "Existence premise remains; fresh independent reconstruction chronology separate"],
    ["CH03-F058", "CH03-TAIL-21", "conditional:ch03-kuga-satake-specialization",
     "complete exposed proof at conditional scope; parent admission pending",
     "Full flat class, proper Hilbert specialization with lengths, Picard jumps and every standard datum",
     "Very-general full-chart existence premise remains; mere density insufficient"],
    ["CH03-F059", "CH03-TAIL-22", "conditional:ch03-kuga-satake-all-degrees",
     "complete formal conditional consequence; parent admission pending",
     "Primitive ample degree/component chosen for each projective K3",
     "Requires premise in all needed components/degrees"],
]
common = [
    "chapters/03_conditional_kuga_satake.tex",
    "records/derivations/ch03_conditional_ks_exposed_comparison.md",
    "records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json",
    "records/CH03_KS_EXPOSED_RECONSTRUCTION_RECEIPT.json",
    "records/CH03_KS_EXACT_CONTROLS.json",
    "records/CH03_KS_HYPOTHESIS_REVIEW.md",
]
target = root / "records/CH03_KS_RESULT_COVERAGE.tsv"
with target.open("w", newline="") as stream:
    writer = csv.writer(stream, delimiter="\t")
    writer.writerow(["family_id", "packet_id", "tex_label", "proposed_status",
                     "scope", "remaining_gate", "proof", "comparison",
                     "primary_receipt", "exposure_receipt", "controls",
                     "hypothesis_review"])
    writer.writerows(row + common for row in rows)
print("Saved four exact KS occurrence proposals; no master writes.")
