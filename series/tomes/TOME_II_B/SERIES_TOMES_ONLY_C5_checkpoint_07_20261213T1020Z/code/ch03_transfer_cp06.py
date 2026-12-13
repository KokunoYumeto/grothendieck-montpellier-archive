#!/usr/bin/env python3
"""Copy this worker's CP06-stage records without changing frozen contents."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import shutil

base = Path(__file__).resolve().parents[2]
stage = base / "tmp_work_cp06/proof_structure"
deliverable = base / "TOME_II_B"
mapping = {
    "records/ch03_theorem_b_statement_first.md": "records/derivations/ch03_theorem_b_statement_first.md",
    "records/CH03_THEOREM_B_FIRST_SAVE.json": "records/research/CH03_THEOREM_B_FIRST_SAVE.json",
    "records/ch03_theorems_ab_comparison.md": "records/derivations/ch03_theorems_ab_comparison.md",
    "records/CH03_AB_PRIMARY_RECEIPTS.json": "records/CH03_AB_PRIMARY_RECEIPTS.json",
    "records/CH03_THEOREM_A_EXACT_CONTROLS.json": "records/CH03_THEOREM_A_EXACT_CONTROLS.json",
    "records/CH03_THEOREM_B_EXACT_CONTROLS.json": "records/CH03_THEOREM_B_EXACT_CONTROLS.json",
    "code/ch03_theorem_a_exact_controls.py": "code/ch03_theorem_a_exact_controls.py",
    "code/ch03_theorem_b_exact_controls.py": "code/ch03_theorem_b_exact_controls.py",
}
rows = []
for source_name, target_name in mapping.items():
    source, target = stage / source_name, deliverable / target_name
    contents = source.read_bytes()
    digest = sha256(contents).hexdigest()
    if target.exists() and target.read_bytes() != contents:
        raise RuntimeError(f"Refusing to overwrite differing file {target_name}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    assert sha256(target.read_bytes()).hexdigest() == digest
    rows.append({"stage": str(source.relative_to(base)),
                 "deliverable": target_name, "sha256": digest})
receipt = {
    "copied_utc": datetime.now(timezone.utc).isoformat(),
    "root_release": "CP06 saved 2026-12-05 16:29:59 UTC; write freeze lifted",
    "outside_originals_preserved": True,
    "first_save_receipts_unchanged": True,
    "interpretation": "First-save paths describe their historical stage locations; this map records final placement.",
    "files": rows,
}
out = deliverable / "records/research/CH03_CP06_TRANSFER_RECEIPT.json"
out.write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({"receipt": str(out), "copied_files": len(rows)}))
