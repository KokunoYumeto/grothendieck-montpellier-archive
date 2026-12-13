#!/usr/bin/env python3
"""Initialize A's actual processing inventory without mathematical promotion."""
import collections
import csv
import datetime
import hashlib
import json
import pathlib

root = pathlib.Path(__file__).resolve().parents[1]
session = root.parent
ops = root / "records/C5_workers/a_inventory_ops"
proposal_dir = ops / "final_initial_inventory_proposal"
proposal = proposal_dir / "INITIAL_INVENTORY_PROPOSAL.tsv"
expected = "5555eca24d3891ead5ea0fcc61a98953da0d6bd857255ce361d83b2ae672db49"
assert hashlib.sha256(proposal.read_bytes()).hexdigest() == expected
state_path = session / "C5_SESSION_STATE.json"
state_bytes = state_path.read_bytes()
state = json.loads(state_bytes)
assert state["active_tome"] == "TOME_III_A"
assert state["tome_b_stop_closure_completed"]
assert state["active_chapter"] == "inventory"
target = root / "INVENTORY.tsv"
assert not target.exists()
with proposal.open() as handle:
    reader = csv.DictReader(handle, delimiter="\t")
    fields = reader.fieldnames
    rows = list(reader)
assert len(rows) == 10427
by_id = {row["row_id"]: row for row in rows}
assert len(by_id) == len(rows)
assert all(row["source"] in {"index", "volume", "paper", "idea", "literature"}
           for row in rows)
assert all(not row[k] for row in rows for k in
           ("statement", "status", "reason", "origin", "credited_to", "place"))

received_events = [json.loads(line) for line in
                   (ops / "initial_inventory_v1/INHERITED_CHECK_EVENTS.jsonl").read_text().splitlines()]
received_metadata = [json.loads(line) for line in
                     (ops / "initial_inventory_v1/INHERITED_CHECK_METADATA.jsonl").read_text().splitlines()]
event_map = collections.defaultdict(list)
metadata_map = collections.defaultdict(list)
linked_source_rows = set()
for event in received_events:
    row_id = event.get("linked_row_id")
    if row_id in by_id:
        event_map[row_id].append(event)
        linked_source_rows.add(event["source_record_number"])
additional = json.loads((ops / "paper_statement_supplement_v2/ADDITIONAL_INHERITED_EVENT_LINKS.json").read_text())
for link in additional:
    number = link["source_event_record"]
    event = received_events[number - 1]
    assert event["source_record_number"] == number
    assert event["original_event"]["check_id"] == link["check_id"]
    assert number not in linked_source_rows
    assert link["row_id"] in by_id
    event_map[link["row_id"]].append(event)
    linked_source_rows.add(number)
for metadata in received_metadata:
    if metadata["row_id"] in by_id:
        metadata_map[metadata["row_id"]].append(metadata)
for row in rows:
    key = row["row_id"]
    assert len(event_map[key]) == int(row["inherited_check_count"])
    row["printed_label"] = "not printed"
    # Keep received history distinct from fresh check events. Do not silently
    # turn an imported recorded check into a check performed in this run.
    row["checks"] = json.dumps({
        "inherited_recorded_events": [
            {"event": event["original_event"],
             "received_source": event["source_member"],
             "received_record_number": event["source_record_number"],
             "verification_in_this_run": False}
            for event in event_map[key]],
        "inherited_other_check_metadata": [
            {"fields": meta["inherited_fields"],
             "received_source": meta["source_member"],
             "received_record_number": meta["source_record_number"],
             "verification_in_this_run": False}
            for meta in metadata_map[key]],
        "this_run": []
    }, ensure_ascii=False, separators=(",", ":"))

with target.open("x", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
headers = {
    "CHECK_EVENTS.tsv": ["statement_id", "date", "who", "type", "outcome",
                         "scope", "record", "check_id"],
    "PROVENANCE.tsv": ["statement", "role", "names", "sources", "locators",
                       "new_and_whose", "read", "checked_by", "checked_at"],
    "LITERATURE.tsv": ["identifier", "authors", "title", "date", "where_used",
                      "how_used", "verification", "locator", "url"],
    "LIBRARY_LINKS.tsv": ["eid", "library_number", "tome", "label",
                         "theorem_number", "page"],
    "HIS_PASSAGES.tsv": ["id", "cote", "page_file", "first_line", "last_line",
                        "why", "commentary"],
    "READING_FLAGS.tsv": ["cote", "page_file", "line", "transcription_has",
                         "likely_reading", "why", "how_sure"],
    "QUOTE_REVIEW.tsv": ["passage_start", "decision", "why"],
}
for name, header in headers.items():
    with (root / name).open("x", newline="") as handle:
        csv.writer(handle, delimiter="\t", lineterminator="\n").writerow(header)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
state["active_chapter"] = "arithmetic_quotient"
state["tome_a_inventory_initialized_at_utc"] = now
state["tome_a_initial_processing_rows"] = len(rows)
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
census = {
    "at_utc": now,
    "identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
    "source_proposal_sha256": expected,
    "canonical_inventory_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
    "canonical_inventory_bytes": target.stat().st_size,
    "processing_rows": len(rows),
    "source_categories": dict(collections.Counter(row["source"] for row in rows)),
    "all_statuses_unassessed": True,
    "printed_rows": 0,
    "fresh_checks": 0,
    "inherited_event_rows": len(received_events),
    "inherited_event_rows_linked": len(linked_source_rows),
    "inherited_event_rows_not_yet_linked": len(received_events) - len(linked_source_rows),
    "mechanical_identity_rule": "Exact native identifiers, exact source-text identity where recorded; not a judgment of mathematical equivalence.",
    "numbered_theorem_count_claimed": False,
    "unresolved_crosswalk_namespace_records": 10,
    "global_human_provenance_phase_complete": False,
    "current_printed_tier_counts": {"a": 0, "b": 0, "c": 0, "d": 0},
    "state_before_sha256": hashlib.sha256(state_bytes).hexdigest(),
    "state_after_sha256": hashlib.sha256(state_path.read_bytes()).hexdigest(),
    "qualifying_progress_credit": 0,
    "root_mathematical_reading_of_all_source_rows_claimed": False,
}
receipt = root / "records/C5_initialization/CANONICAL_INVENTORY_INITIALIZED.json"
receipt.write_text(json.dumps(census, ensure_ascii=False, indent=2) + "\n")
with (root / "PROGRESS_LEDGER.md").open("a") as handle:
    handle.write(f"\n## {now}: actual initial inventory\n\n")
    handle.write(
        "The canonical inventory now contains 10,427 source-processing states. "
        "Every mathematical status is unassessed; 9,523 index EIDs, the other "
        "registered sources and all mechanically enumerated statement occurrences "
        "are represented. Ten unresolved version namespaces are retained as source "
        "records, not counted as distinct theorems. Recorded inherited checks are "
        "carried explicitly and separated from this run's empty check list. "
        "Initialization and metadata reconciliation count as zero movement. "
        "Work proceeds in the arithmetic quotient chapter; the first mathematical "
        "piece has a frozen fresh congruence derivation and awaits integration.\n")
with (root / "OPEN_DECISIONS.md").open("a") as handle:
    handle.write(f"\n## {now}: source-processing states and history\n\n")
    handle.write(
        "The initial inventory distinguishes a source occurrence from a proved "
        "or printed result. Blank mathematical assessment fields remain pending; "
        "they are not an open-problem verdict. The inherited event bodies and "
        "other recorded check fields are preserved in checks with explicit "
        "verification_in_this_run=false. Exact unresolved identifiers are kept "
        "until a mathematical or version comparison settles them. No status is "
        "promoted by inventory construction.\n")
print(json.dumps(census, ensure_ascii=False, indent=2))
