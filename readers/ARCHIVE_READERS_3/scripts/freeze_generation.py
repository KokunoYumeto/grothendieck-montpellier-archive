#!/usr/bin/env python3
"""Regenerate all canonical book tables and confirm frozen TeX inputs are unchanged."""
import csv
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    with (ROOT.parent / "source/records/BOOKS.tsv").open() as f:
        books = list(csv.DictReader(f, delimiter="\t"))
    files = sorted([ROOT / "style.tex"] + [p for p in ROOT.glob("AR*.tex")])
    before = {p.name: sha(p) for p in files}
    runs = []
    for book in books:
        cmd = [sys.executable, str(ROOT / "scripts/build.py"), "--generate", "--book", book["book"]]
        r = subprocess.run(cmd, text=True, capture_output=True)
        runs.append({"book": book["book"], "exit_code": r.returncode, "stdout": r.stdout, "stderr": r.stderr})
        if r.returncode:
            break
    after = {p.name: sha(p) for p in files}
    changed = [name for name in before if before[name] != after[name]]
    result = {"date": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "files": len(files), "changed_files": changed,
              "runs": runs, "sha256": after,
              "passed": not changed and len(runs) == len(books) and all(r["exit_code"] == 0 for r in runs)}
    (ROOT / "validation/GENERATION_FREEZE.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in {"runs", "sha256"}}))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
