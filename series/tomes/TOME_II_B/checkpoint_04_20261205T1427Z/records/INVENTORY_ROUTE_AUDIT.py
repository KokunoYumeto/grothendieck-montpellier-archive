#!/usr/bin/env python3
"""Route indexed results to supplied text; no mathematical equivalence claimed."""
import collections
import csv
import json
import pathlib
import re
import sys

csv.field_size_limit(10**9)
source = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


locators = rows(out / "records/INVENTORY_LOCATORS.tsv")
candidates = rows(out / "records/INVENTORY_STATEMENT_CANDIDATES.tsv")
units = {r["id"]: r for r in map(json.loads, (source / "index/LIBRARY_UNITS.jsonl").open())}
by_eid = collections.defaultdict(list)
by_label = collections.defaultdict(list)
for c in candidates:
    if c["canonical_paper"] != "yes":
        continue
    for eid in c["mapped_eids"].split(" ; "):
        if eid:
            by_eid[eid].append(c)
    if c["source_label"]:
        by_label[c["source_label"]].append(c)


def show(c):
    return c["source_file"] + ":" + c["source_line"] + "#" + c["source_label"]


result = []
for r in locators:
    eid = r["eid"]
    unit = units.get(eid, {})
    label = unit.get("label") or eid.split(":", 2)[-1].split("@", 1)[0]
    exact = sorted({show(c) for c in by_eid[eid]})
    label_candidates = sorted({show(c) for c in by_label.get(label, [])} - set(exact))
    terminal = eid
    seen = {terminal}
    while units.get(terminal, {}).get("same_as"):
        target = units[terminal]["same_as"]
        if target in seen:
            break
        terminal = target
        seen.add(terminal)
    terminal_proof = bool(units.get(terminal, {}).get("proof"))
    directly_routed = bool(r["proof_paths"]) or r["library_proof_available"] == "yes" or r["stacks_proof_available"] == "yes"
    route = "direct proof text locator or keyed proof object" if directly_routed else (
        "canonical statement route; exact proof placement still to inspect" if exact else (
        "inherited merge survivor has proof text; scope comparison still required" if terminal != eid and terminal_proof else (
        "label-only source candidates; no equivalence inferred" if label_candidates else
        "no documentary proof route found by these methods; source investigation remains pending")))
    result.append({"row_id": r["row_id"], "eid": eid, "kind": r["kind"],
                   "direct_proof_paths": r["proof_paths"],
                   "library_proof_available": r["library_proof_available"],
                   "stacks_proof_available": r["stacks_proof_available"],
                   "canonical_statement_routes": " ; ".join(exact),
                   "label_only_candidates": " ; ".join(label_candidates),
                   "inherited_terminal_survivor": terminal if terminal != eid else "",
                   "terminal_survivor_proof_available": "yes" if terminal != eid and terminal_proof else "no",
                   "routing_state": route,
                   "mathematical_status": "not adjudicated by this routing program"})

with (out / "records/INVENTORY_PROOF_ROUTES.tsv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(result[0]), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(result)
proved_kinds = {"theorem", "lemma", "proposition", "corollary", "counterexample", "construction", "computation"}
counts = collections.Counter(r["routing_state"] for r in result if r["kind"] in proved_kinds)
(out / "records/INVENTORY_PROOF_ROUTE_COUNTS.json").write_text(json.dumps(counts, indent=2) + "\n")
print(json.dumps(counts, indent=2))
