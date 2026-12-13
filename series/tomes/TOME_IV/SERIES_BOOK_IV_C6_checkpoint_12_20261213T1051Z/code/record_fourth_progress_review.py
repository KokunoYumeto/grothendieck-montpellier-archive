"""Record the fourth scheduled mathematical progress review, exactly once."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json

R = Path(__file__).resolve().parents[1]
O = R / "records/progress"
NOW = datetime.now(timezone.utc)
assert NOW >= datetime(2026, 12, 11, 4, 19, 3, tzinfo=timezone.utc)
DEST = O / "REVIEW_04.json"
assert not DEST.exists(), "The review and its evidence are immutable."

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

previous_path = O / "REVIEW_03.json"
previous = json.loads(previous_path.read_text())
gate_path = O / "CURRENT_ROW_GATES.tsv"
assert sha(gate_path) == previous["current_row_gates_sha256"]
old_gates = {row["row_id"]: row for row in read(gate_path)}
archived = O / "ROW_GATES_REVIEW_03.tsv"
assert not archived.exists()
inventory = read(R / "INVENTORY.tsv")
assert set(old_gates) == {row["row_id"] for row in inventory}
changes = [
    {"row_id": row["row_id"], "before": old_gates[row["row_id"]]["status"],
     "after": row["status"], "current_gate": row["reason"]}
    for row in inventory if row["status"] != old_gates[row["row_id"]]["status"]
]
admissions = []
for path in sorted((R / "records").glob("*_ADMISSION_RECEIPT.json")):
    item = json.loads(path.read_text())
    if "admitted_at" in item:
        admissions.append({
            "receipt": str(path.relative_to(R)),
            "admitted_at": item["admitted_at"], "rows_changed": item["rows_changed"],
            "sha256": sha(path),
        })
new_admissions = [
    item for item in admissions
    if datetime.fromisoformat(previous["at"]) < datetime.fromisoformat(item["admitted_at"]) <= NOW
]
events = read(R / "CHECK_EVENTS.tsv")
assert len(events) >= previous["check_event_count"]
states = Counter(row["status"] for row in inventory)
movement = bool(changes or new_admissions)
assert movement, "This review is based on actual admissions/decisions; inspect exact undecided proof events before recording an empty interval."
archived.write_bytes(gate_path.read_bytes())
with gate_path.open("w", newline="") as stream:
    writer = csv.DictWriter(
        stream, fieldnames=["row_id", "source_id", "status", "printed_label", "current_gate"],
        delimiter="\t",
    )
    writer.writeheader()
    for row in inventory:
        writer.writerow(
            {key: row[key] for key in ["row_id", "source_id", "status", "printed_label"]}
            | {"current_gate": row["reason"]}
        )
record = {
    "review": 4, "at": NOW.isoformat(), "epoch": previous["epoch"],
    "previous_review_sha256": sha(previous_path), "rule": "Telegram005: movement is an exact entry decision, an integrated chapter or section, an actual undecided-entry proof check recorded in CHECK_EVENTS, or a proved reduction of a main question to a strictly smaller gate. Metadata, source reading, gate answers, abstracts, builds and receipts alone do not count.",
    "states": dict(states), "row_decisions_since_previous_review": len(changes),
    "row_changes": changes, "new_admissions": new_admissions, "all_admissions": admissions,
    "check_event_count": len(events),
    "new_event_count_reported_without_automatic_movement_credit": len(events) - previous["check_event_count"],
    "actual_undecided_entry_proof_checks": [],
    "scope_of_movement_credit": "Only the exact changed row statuses and complete chapter admissions listed here. Preparation, source reading, source records, builds and saves receive no movement credit.",
    "mathematical_movement": True, "consecutive_reviews_without_movement": 0,
    "decision": "continue", "next_review_due": "2026-12-11T05:19:03+00:00",
    "current_row_gates_sha256": sha(gate_path),
    "inventory_sha256": sha(R / "INVENTORY.tsv"),
    "check_events_sha256": sha(R / "CHECK_EVENTS.tsv"),
}
DEST.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
body = (
    f"\n\n## Fourth formal progress review, {NOW.isoformat()}\n\n"
    f"Since the previous review, {len(changes)} inventory rows have changed mathematical status "
    f"and {len(new_admissions)} complete chapter admissions have been recorded. "
    "These exact decisions and admissions count as mathematical movement under message 005. "
    f"The current states are {json.dumps(dict(states))}. Consecutive reviews without movement: zero. "
    "Work continues; the next formal review is due at 05:19:03 UTC.\n\n"
    f"The {len(events) - previous['check_event_count']} additional check events are reported separately. "
    "Their count alone receives no movement credit, and this review does not claim extra "
    "undecided-entry proof events. Source searches and their records, annotations, comparison "
    "administration, builds and checkpoint packaging receive no movement credit. "
    "REVIEW_04.json binds each changed row and admission; ROW_GATES_REVIEW_03.tsv preserves "
    "the preceding exact gate register, and CURRENT_ROW_GATES.tsv records all current rows. "
    "Unadmitted working packets retain their existing authoritative inventory statuses.\n"
)
ledger = R / "PROGRESS_LEDGER.md"
ledger.write_text(ledger.read_text().rstrip() + body + "\n")
print(json.dumps({key: value for key, value in record.items() if key != "row_changes"}, indent=2))
