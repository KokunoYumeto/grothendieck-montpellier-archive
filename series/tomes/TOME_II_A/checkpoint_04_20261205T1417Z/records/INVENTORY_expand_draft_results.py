#!/usr/bin/env python3
"""Cover every distinct draft result-ledger statement, including inline claims.

Exact-text equality is only a documentary equivalence.  Changed versions are
retained independently until their mathematical relation has been judged.
"""
import collections
import csv
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "deliverables/records"
csv.field_size_limit(10**9)
spec = importlib.util.spec_from_file_location("inventory_builder", ROOT / "deliverables/code/build_inventory.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def sig(text):
    return hashlib.sha256(builder.normalized_statement(text).encode()).hexdigest()


def jl(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]


def save(path, rows):
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for r in rows))


def main():
    physical = jl(OUT / "INVENTORY_DRAFT_RESULTS.jsonl")
    additional = jl(OUT / "INVENTORY_ADDITIONAL_ROWS.jsonl")
    # Regeneration keeps the hand-targeted C-TR IDs and all finding IDs stable.
    additional = [x for x in additional if not x.get("source_id", "").startswith("DRAFT_RESULT:") or x["source_id"].startswith("DRAFT_RESULT:C-TR:")]
    with (ROOT / "deliverables/INVENTORY.tsv").open(newline="") as h:
        existing = list(csv.DictReader(h, delimiter="\t"))
    existing = [x for x in existing if not x.get("source_id", "").startswith("DRAFT_RESULT:") or x["source_id"].startswith("DRAFT_RESULT:C-TR:")]
    statement_matches = collections.defaultdict(list)
    for row in existing:
        for field in ["statement", "recovered_statement"]:
            if row.get(field):
                statement_matches[sig(row[field])].append(row)
    by_id = collections.defaultdict(dict)
    groups = collections.defaultdict(list)
    for occurrence in sorted(physical, key=lambda x: (len(Path(x["source"]).parts), x["source"], x["line"])):
        record = occurrence["record"]
        assert record.get("id") and record.get("statement"), occurrence
        hh = sig(record["statement"])
        groups[(record["id"], hh)].append(occurrence)
        by_id[record["id"]].setdefault(hh, occurrence)
    history = jl(OUT / "INVENTORY_CHECK_PROVENANCE.jsonl")
    events = collections.defaultdict(list)
    for ev in history:
        sid = ev.get("event", {}).get("statement_id")
        if sid:
            events[sid].append(ev["history_event_id"])
    coverage = []
    added = 0
    matched = 0
    for (result_id, hh), occurrences in groups.items():
        first = occurrences[0]
        record = first["record"]
        source_loc = first["source"] + ":" + str(first["line"])
        matches = statement_matches.get(hh, [])
        if matches:
            target = matches[0]
            relation = "Exact statement text after whitespace/comment/TeX-environment normalization; source context still retained in the ledger occurrence."
            matched += 1
        else:
            first_version = next(iter(by_id[result_id])) == hh
            sid = "DRAFT_RESULT:" + result_id + ("" if first_version else "@" + hh[:12])
            stable = "TA-F" + hashlib.sha256(sid.encode()).hexdigest()[:12]
            distinct_statuses = list(dict.fromkeys(x["record"].get("status", "") for x in occurrences))
            source_labels = " ; ".join(dict.fromkeys(x["record"].get("theorem", "") for x in occurrences))
            history_candidates = sorted(set(events.get(result_id, [])))
            target = {
                "row_id": stable, "source": "paper", "source_id": sid, "kind": "claim",
                "statement": record["statement"],
                "place": record.get("section", "") + "; prior draft placement only",
                "printed_label": "not printed", "status": "Current tome placement and statement-version comparison pending; source record retained",
                "checks": builder.compact({"historical_event_candidates": history_candidates,
                                          "historical_event_registry": "records/INVENTORY_CHECK_PROVENANCE.jsonl",
                                          "source_ledger_statuses": distinct_statuses,
                                          "current_run": "Exact-text coverage and version reconciliation only; no mathematical check asserted"}),
                "credited_to": "Source ledger credit: " + record.get("paper", "") + "; " + record.get("identifier", ""),
                "reason": (f"The {result_id} ledger statement at {source_loc} has no exact statement-text match among earlier inventory rows. "
                           f"It appears in {len(occurrences)} physical record(s); the ID has {len(by_id[result_id])} distinct statement version(s). "
                           "These occurrence and version relations do not establish mathematical equivalence or a present validity status."),
                "source_recorded_status": " ; ".join(distinct_statuses),
                "current_run_status": "awaiting result-ledger statement comparison/writing/check",
                "source_location": source_loc,
                "proof_location": "Prior ledger theorem/label locator: " + source_labels,
                "source_run": first["source"].split("/")[1], "source_labels": source_labels,
                "source_sha256": hh, "chapter_key": "unrouted", "routing_status": "prior draft section only",
                "routing_reason": "Source result ID " + result_id + " and prior section " + record.get("section", "") + "; item-specific route remains to be judged."
            }
            additional.append(target)
            statement_matches[hh].append(target)
            added += 1
            relation = "Distinct complete ledger statement retained; no semantic duplicate or source-status judgment made."
        for occurrence in occurrences:
            coverage.append({"source_location": occurrence["source"] + ":" + str(occurrence["line"]),
                             "result_id": result_id, "statement_sha256": hh,
                             "inventory_source_id": target["source_id"], "inventory_row_id": target["row_id"],
                             "representative_source_location": source_loc, "distinct_statement_versions_for_id": len(by_id[result_id]),
                             "relation": relation, "source_recorded_status": occurrence["record"].get("status", "")})
    assert len(coverage) == len(physical) == 3978
    assert len({r["source_id"] for r in additional}) == len(additional)
    save(OUT / "INVENTORY_ADDITIONAL_ROWS.jsonl", additional)
    with (OUT / "INVENTORY_DRAFT_RESULT_MAP.tsv").open("w", encoding="utf-8", newline="") as h:
        writer = csv.DictWriter(h, fieldnames=list(coverage[0]), delimiter="\t")
        writer.writeheader(); writer.writerows(coverage)
    counts = {"physical_rows": len(physical), "distinct_result_ids": len(by_id), "distinct_id_statement_groups": len(groups),
              "multiple_version_ids": sum(len(v) > 1 for v in by_id.values()), "new_distinct_ledger_statement_rows": added,
              "exactly_matched_existing_statement_groups": matched, "additional_rows_total": len(additional),
              "mathematical_truth_or_equivalence_checks": 0}
    (OUT / "INVENTORY_DRAFT_RESULT_COUNTS.json").write_text(json.dumps(counts, indent=2) + "\n")
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
