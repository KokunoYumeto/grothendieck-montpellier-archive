#!/usr/bin/env python3
"""Locate historical statement/proof pointers without claiming proof verification.

Exact MANIFEST origin matches are distinguished from basename-only candidates.
Embedded proofs are noted by identity and length, not copied or accepted.
"""
import argparse
import collections
import csv
import json
import pathlib
import re

csv.field_size_limit(10**9)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=pathlib.Path)
parser.add_argument("output", type=pathlib.Path)
args = parser.parse_args()
source = args.source.resolve()
output = args.output.resolve()


def tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def jsonl(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]


entries = tsv(source / "index/ENTRIES_TOME.tsv")
manifest = tsv(source / "MANIFEST.tsv")
origins = collections.defaultdict(list)
for row in manifest:
    origins[row["origin"]].append(row["path"])
basenames = collections.defaultdict(list)
for path in source.rglob("*"):
    if path.is_file():
        basenames[path.name].append(path.relative_to(source).as_posix())
units = {row["id"]: row for row in jsonl(source / "index/LIBRARY_UNITS.jsonl")}
integration = collections.defaultdict(list)
for index, row in enumerate(jsonl(source / "index/STACKS_INTEGRATION.jsonl"), 1):
    if row.get("eid"):
        integration[row["eid"]].append((index, row))


def resolve(pointer):
    if not pointer:
        return "no pointer", []
    raw_path = re.sub(r":\d+(?:-\d+)?$", "", pointer)
    if raw_path in origins:
        return "exact MANIFEST origin", origins[raw_path]
    if (source / raw_path).is_file():
        return "exact local path", [raw_path]
    candidates = basenames.get(pathlib.PurePosixPath(raw_path).name, [])
    if candidates:
        return "basename candidates only; not resolved", candidates
    return "no local path match; other representations may exist", []


rows = []
counts = collections.Counter()
for entry in entries:
    eid = entry["eid"]
    statement_resolution, statement_paths = resolve(entry["statement_at"])
    proof_resolution, proof_paths = resolve(entry["proof_at"])
    unit = units.get(eid, {})
    embedded = [f"index/STACKS_INTEGRATION.jsonl:{n} [{row['id']}]"
                for n, row in integration[eid] if row.get("proof")]
    if unit.get("proof"):
        embedded.insert(0, "index/LIBRARY_UNITS.jsonl[id=" + eid + "]")
    if entry["kind"] in {"theorem", "lemma", "proposition", "corollary", "counterexample", "construction", "computation"}:
        counts["result_proof_pointer: " + proof_resolution] += 1
        if not embedded:
            counts["result_without_library_or_explicit_eid_integration_proof"] += 1
    rows.append({"eid": eid, "kind": entry["kind"], "statement_pointer": entry["statement_at"],
                 "statement_resolution": statement_resolution, "statement_paths": json.dumps(statement_paths),
                 "proof_pointer": entry["proof_at"], "proof_resolution": proof_resolution,
                 "proof_paths": json.dumps(proof_paths), "embedded_proof_locations": json.dumps(embedded),
                 "scope": "path and identity reconnaissance only; no proof checked"})
output.parent.mkdir(parents=True, exist_ok=True)
with output.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
summary = {"index_rows": len(rows), "counts": dict(counts),
           "interpretation": "Missing historical paths and empty proof fields are not findings of mathematical gaps. "
                             "Current papers, differently assigned integration rows, or external sources may contain the proof."}
output.with_suffix(".json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
