"""Review the current inventory against the historical and materialized states."""
import csv, datetime, hashlib, json, shutil
from pathlib import Path
base = Path(__file__).resolve().parents[1]
records = base / "records"
now = datetime.datetime.now(datetime.timezone.utc)
due = datetime.datetime.fromisoformat("2026-12-10T08:46:00+00:00")
if now < due:
    raise SystemExit("The scheduled review has not begun.")
def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
old = {x["row_id"]:x for x in rows(records/"PROGRESS_REVIEW_05_ROW_STATES.tsv")}
previous = json.loads((records/"PROGRESS_REVIEW_04_RECONSTRUCTED.json").read_text())
prior = set(previous["original_status_movements"])
current = rows(base / "INVENTORY.tsv")
indices = [x for x in current if x["source"]=="index"]
original = [x for x in current if x["source"] in ("index","idea")]
changed = [x for x in original if x["status"]!=old[x["row_id"]]["status"]]
restored = [x for x in changed if x["source_id"] in prior]
assert {x["source_id"] for x in restored} == prior
moves = [x for x in changed if x["source_id"] not in prior]
assert {x["row_id"] for x in moves}=={"B-00233","B-00239","B-00241"}
assert all(x["status"]=="known, cited" and not old[x["row_id"]]["status"] for x in moves)
decided = [x for x in indices if x["status"] and not x["status"].startswith("open")]
opened = [x for x in original if x["status"].startswith("open")]
pending = [x for x in original if not x["status"]]
assert (len(current),len(indices),len(decided),len(opened),len(pending))==(4838,4623,100,1,4597)
snap = records/"PROGRESS_REVIEW_06_ROW_STATES.tsv"
target = records/"PROGRESS_REVIEW_06.json"
assert not snap.exists() and not target.exists()
shutil.copy2(base/"INVENTORY.tsv",snap)
assert digest(snap)==digest(base/"INVENTORY.tsv")
result = {
    "review_number":6, "at_utc":now.isoformat(), "scheduled_at_utc":due.isoformat(),
    "active_tome":"TOME_VI_B", "checked_by":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root",
    "previous_review":5, "historical_original_decisions_before":97,
    "qualifying_changes":[{k:x[k] for k in ("row_id","source_id","status","place","reason")} for x in moves],
    "prior_status_changes_restored_not_counted":[x["source_id"] for x in restored],
    "movement":True,"consecutive_no_movement":0,
    "whole_chapters_newly_admitted":0,"strictly_smaller_main_question_gates":0,
    "excluded":"Reconstruction, three Moore statements, proof comparisons, metadata, source access, partial II.6 proof and production reviews.",
    "original_decisions":len(decided),"original_open":len(opened),
    "open_rows":[{k:x[k] for k in ("row_id","source_id","status","reason")} for x in opened],
    "indexed_awaiting_decision":sum(not x["status"] for x in indices),
    "idea_awaiting_decision":sum(not x["status"] for x in original if x["source"]=="idea"),
    "all_current_rows":len(current),"row_state_snapshot":"records/"+snap.name,"snapshot_sha256":digest(snap),
    "main_gate_record":"records/recovery_20261210/MAIN_QUESTION_GATES_AT_RECOVERY.md",
    "main_gate_update":"The primary nullification existence witness is still missing. The class on the free total category is not determined. The new Moore retractions exclude a candidate family but do not replace these gates.",
    "next_review_scheduled_at_utc":"2026-12-10T09:46:00+00:00",
    "decision":"Continue Tome B. Three exact original decisions reset the streak to zero."}
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
with (base/"PROGRESS_LEDGER.md").open("a") as f:
    f.write("\n## Formal review 06 — "+now.isoformat()+"\n\n")
    f.write("Three exact indexed answers changed from undecided to known, cited: II.1 (B-00233), II.2 (B-00239), and II.4 (B-00241). Against the historical review 05 baseline this moves 97 original decisions to 100, with one open row. The ten recovered earlier decisions are counted once only. No whole chapter and no strictly smaller main-question gate are claimed. The Moore retractions and all production work are excluded from movement. The consecutive no-movement count is now zero. Continue Tome B; next review scheduled at 09:46 UTC.\n\n")
    f.write("The full 4,838-row snapshot is records/PROGRESS_REVIEW_06_ROW_STATES.tsv. Of 4,623 index entries, 4,522 remain undecided; all 75 draft ideas await adjudication. The open row is E:DER_LOCALIZERS:B1 at its recorded proper-class obstruction. The exact primary existence test and the free-fibre injectivity test remain those in records/recovery_20261210/MAIN_QUESTION_GATES_AT_RECOVERY.md; see also records/PROGRESS_REVIEW_06.json.\n")
print(json.dumps(result,ensure_ascii=False,indent=2))
