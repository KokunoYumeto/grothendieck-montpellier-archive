#!/usr/bin/env python3
"""Reproduce the exposed KS reconstruction receipt without copying originals."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent


def digest(path):
    p = WORK / path
    data = p.read_bytes()
    return {"path": path, "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data), "lines": len(data.decode().splitlines())}


fetch = json.loads((WORK / "tmp_sources/ch03_openai_proof_fetch_receipt.json").read_text())
sources = []
for row in fetch["sources"]:
    if "ch03_openai_ks_" in row["path"]:
        entry = dict(row)
        p = WORK / row["path"]
        entry["lines"] = len(p.read_text().splitlines())
        entry["opened_scope"] = "entire displayed TeX source; body read after limited formal first freeze"
        entry["ownership"] = "same project / OpenAI internal-model manuscript; not other-author known-result credit"
        entry["source_retained_outside_deliverable"] = True
        sources.append(entry)

files = [
    "TOME_II_B/chapters/03_conditional_kuga_satake.tex",
    "TOME_II_B/records/derivations/ch03_tail_formal_statements_first.md",
    "TOME_II_B/records/research/CH03_MORETTI_TAIL_FIRST_SAVE.json",
    "TOME_II_B/records/CH03_KS_CLASSICAL_PRIMARY_RECEIPTS.json",
    "TOME_II_B/records/CH03_KS_EXACT_CONTROLS.json",
    "TOME_II_B/code/ch03_ks_exact_controls.py",
    "TOME_II_B/records/derivations/ch03_fresh_surface_c_first_attempt.md",
    "TOME_II_B/records/derivations/ch03_conditional_ks_bivariant_source_comparison.md",
    "TOME_II_B/records/derivations/ch03_conditional_ks_exposed_comparison.md",
    "TOME_II_B/records/CH03_KS_HYPOTHESIS_REVIEW.md",
    "TOME_II_B/records/CH03_KS_RESULT_COVERAGE.tsv",
    "TOME_II_B/code/ch03_ks_coverage_proposal.py",
]
payload = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "actor": "/root/proof_structure",
    "actor_exposed_model": "GPT-6 Astra Pro; no separately exposed numerical reasoning-effort setting",
    "status": "complete exposed reconstruction at explicitly conditional scope; parent owns admission",
    "earlier_limited_first_save": {
        "at_utc": "2026-12-05T18:14:26.685253+00:00",
        "sha256": "213ebb49727f6e83eae5b71b47e52f1308d270d50fab1fafa9ba79feb3894cbf",
        "scope": "formal T=V and conditional all-component consequences only; not a full independent KS proof",
        "receipt_utc": "2026-12-05T18:18:08.154464+00:00"
    },
    "full_reconstruction_before_parent_rendering_repair": {
        "reported_utc": "2026-12-05 19:02:08 UTC",
        "lines": 1115,
        "sha256": "44a2eae9da1226cbb263546e0a1f2ccce28452779dbfedc984563074a420da8b",
        "scope": "all generic, specialization and special-datum proof blocks already complete"
    },
    "later_edits": [
        "Parent identified literal commas after i in theta factors; replaced by TeX thin spaces.",
        "Added a separate normalized Poincare c1(P)^2/2 degree-adjustment proof after reading the fresh frozen C attempt; no retroactive independence claim.",
        "Consolidated Huybrechts key is CH03-HuybrechtsK3Lectures2016."
    ],
    "exposure": [
        "Own-project source proof bodies were read in full after the limited formal first save. Exact read timestamps are not manufactured from download timestamps.",
        "The full 1115-line reconstruction was saved before opening the fresh C attempt and the sibling's completed source comparison.",
        "The fresh C attempt and sibling comparison were then read on the exposed review track; the fresh worker's remaining C-1..C-5 gates are not silently promoted here.",
        "Classical primary openings and their proof-reading limits are separately recorded, source by source.",
        "No original fetched paper or source body is copied into the deliverable."
    ],
    "control_run_note": "Initial execution exposed a SymPy Integer-versus-Python bit_count type error; integer coercion repaired it. Final exact run has 29 positive checks and 9 negative controls, all passing. It is not a geometry certificate.",
    "source_files": sources,
    "files": [digest(p) for p in files],
    "no_master_mutation": True,
}
target = ROOT / "records/CH03_KS_EXPOSED_RECONSTRUCTION_RECEIPT.json"
target.write_text(json.dumps(payload, indent=2) + "\n")
print(target.relative_to(ROOT))
print(payload["files"][0]["sha256"])
