#!/usr/bin/env python3
"""Reconcile completed human-readable audits with the exact 41 input files.

This verifies file identity and recorded reading coverage, not theorem truth,
Lean compilation, or completeness of the consequences to be written in a tome.
"""
from pathlib import Path
import csv
import hashlib
import json
import collections
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--source", type=Path, default=Path("inputs/alpoge/PACK_20261208/statements_only"))
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
records = root / "records"
files = {p.name: p for p in args.source.glob("*.lean")}
if len(files) != 41:
    raise SystemExit(f"Expected 41 input files, found {len(files)}")
audits = collections.defaultdict(list)
groups = {}
for path in sorted(records.glob("ALPOGE_SEMANTIC_*.tsv")):
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    names = set()
    for row in rows:
        name = Path(row["file"]).name
        if name not in files:
            raise SystemExit(f"Unknown source in {path.name}: {name}")
        data = files[name].read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        stated = row.get("sha256") or row.get("source_sha256")
        if stated != digest:
            raise SystemExit(f"Hash mismatch in {path.name}: {name}")
        read_status = row.get("read_full") or row.get("full_semantic_read") or row.get("read_all_lines")
        if not read_status:
            raise SystemExit(f"Missing reading scope in {path.name}: {name}")
        if row.get("lines") and int(row["lines"]) != len(data.splitlines()):
            raise SystemExit(f"Line count mismatch in {path.name}: {name}")
        if row.get("line_count") and int(row["line_count"]) != len(data.splitlines()):
            raise SystemExit(f"Line count mismatch in {path.name}: {name}")
        audits[name].append((path.name, row))
        names.add(name)
    groups[path.name] = len(names)
missing = sorted(set(files) - set(audits))
if missing:
    raise SystemExit("Unread files: " + ", ".join(missing))

out = []
for name in sorted(files):
    data = files[name].read_bytes()
    entries = audits[name]
    group_names = sorted({item[0] for item in entries})
    if len(group_names) != 1:
        raise SystemExit(f"Overlapping primary reading groups: {name}: {group_names}")
    scope = []
    pitfalls = []
    routes = []
    for _, row in entries:
        scope.append(row.get("exact_scope") or row.get("scope") or row.get("statement_scope") or "")
        pitfalls.append(row.get("scope_pitfalls") or row.get("overreach_to_avoid") or row.get("excluded_inferences") or "")
        routes.append(row.get("tome_A_landing") or row.get("valid_Tome_A_use") or row.get("tome_a_application") or row.get("tome_a_use_or_deduction") or "")
    out.append(dict(file=name, sha256=hashlib.sha256(data).hexdigest(),
        lines=len(data.splitlines()), full_semantic_read="yes, as recorded by named worker",
        primary_reading_record=group_names[0], detailed_note=group_names[0].replace(".tsv", ".md"),
        scope=" | ".join(dict.fromkeys(filter(None, scope))),
        tome_a_landings=" | ".join(dict.fromkeys(filter(None, routes))),
        scope_limits=" | ".join(dict.fromkeys(filter(None, pitfalls))),
        theorem_input="accepted external theorem; L. Alpöge and an anonymous collaborator, 7 Dec 2026",
        proof_replay="not performed; statement file has no supplied proof term",
        tome_integration="not complete"))
with (records / "ALPOGE_41_READINGS.tsv").open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(out[0]), delimiter="\t")
    writer.writeheader(); writer.writerows(out)
summary = {"input_files": len(files), "covered_files": len(out),
    "total_source_lines": sum(item["lines"] for item in out), "groups": groups,
    "missing_files": missing, "hash_checks": "all match",
    "check_scope": "file identity and reading-record reconciliation only",
    "Lean_replay": False, "all_consequences_integrated": False}
(records / "ALPOGE_41_READINGS.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
