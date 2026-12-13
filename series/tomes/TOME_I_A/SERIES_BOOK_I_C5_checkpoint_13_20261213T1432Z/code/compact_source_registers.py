#!/usr/bin/env python3
"""Remove source-text copies from the deliverable crosswalks, preserving receipts.

The source originals are in the separately supplied input archives. A temporary
analysis cache can be retained outside the deliverable root with --cache.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil

parser = argparse.ArgumentParser()
parser.add_argument("--cache", type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("inventory_registration", root / "code/initialize_inventory.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
receipts = []
for name in ["SOURCE_RECORDS.jsonl", "PAPER_STATEMENTS.jsonl"]:
    path = root / "records" / name
    old = path.read_bytes()
    rows = [json.loads(line) for line in old.splitlines() if line.strip()]
    compact = [module.reference_only(row) for row in rows]
    if args.cache:
        args.cache.mkdir(parents=True, exist_ok=True)
        target = args.cache / name
        if not target.exists():
            shutil.copyfile(path, target)
    module.write_jsonl(path, compact)
    receipts.append({"file": name, "rows": len(rows),
        "source_extraction_sha256": hashlib.sha256(old).hexdigest(),
        "reference_register_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "retained": "identity, locators, source hashes, historical-check links, crosswalk and workflow metadata",
        "removed": "verbatim source statements and raw prose; recover from the hashed input archives"})
(root / "records/SOURCE_REGISTER_COMPACTION.json").write_text(json.dumps(receipts, indent=2) + "\n")
print(json.dumps(receipts, indent=2))
