"""Review the current inventory against the historical and materialized states."""
import csv, datetime, hashlib, json, shutil
from pathlib import Path
base = Path(__file__).resolve().parents[1]
records = base / "records"
now = datetime.datetime.now(datetime.timezone.utc)
due = datetime.datetime.fromisoformat("2026-12-10T09:46:00+00:00")
if now < due:
    raise SystemExit("The scheduled review has not begun.")
def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
old = {x["row_id"]:x for x in rows(records/"PROGRESS_REVIEW_06_ROW_STATES.tsv")}
before=json.loads((records/'PROGRESS_REVIEW_06.json').read_text())
assert digest(records/'PROGRESS_REVIEW_06_ROW_STATES.tsv')==before['snapshot_sha256']
receipts=[json.loads((records/k/'ADMISSION_RECEIPT.json').read_text()) for k in ['total_action_chapter','strict_answer']]
expected={e:t for receipt in receipts for e,t in receipt['original_changes'].items()}
current = rows(base / "INVENTORY.tsv")
indices = [x for x in current if x["source"]=="index"]
original = [x for x in current if x["source"] in ("index","idea")]
changed = [x for x in original if x["status"]!=old[x["row_id"]]["status"]]
moves=changed
assert len(expected)==30 and set(expected)=={x['source_id'] for x in moves}
assert all(not old[x['row_id']]['status'] and x['status']==expected[x['source_id']]['status'] for x in moves)
decided = [x for x in indices if x["status"] and not x["status"].startswith("open")]
opened = [x for x in original if x["status"].startswith("open")]
pending = [x for x in original if not x["status"]]
assert (len(current),len(indices),len(decided),len(opened),len(pending))==(4863,4623,130,1,4567)
snap = records/"PROGRESS_REVIEW_07_ROW_STATES.tsv"
target = records/"PROGRESS_REVIEW_07.json"
assert not snap.exists() and not target.exists()
shutil.copy2(base/"INVENTORY.tsv",snap)
assert digest(snap)==digest(base/"INVENTORY.tsv")
result = {
    "review_number":7, "at_utc":now.isoformat(), "scheduled_at_utc":due.isoformat(),
    "active_tome":"TOME_VI_B", "checked_by":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root",
    "previous_review":6, "historical_original_decisions_before":100,
    "qualifying_changes":[{k:x[k] for k in ("row_id","source_id","status","place","reason")} for x in moves],
    "movement":True,"consecutive_no_movement":0,
    "whole_chapters_newly_admitted":0,"strictly_smaller_main_question_gates":1,
    "main_question_result":"The strict representation question has a negative answer at the ordinary weak equivalences. Theorem 4.28 applies on the full weakly fibred target. Theorem 4.26 forces period one in the two-connected free total, removing the free-class obstruction of review 06. This is a resolved gate, not a further inventory decision.",
    "excluded":"Unadmitted drafts, duplicate entries, proof comparisons, finite certificates, links and builds do not enter the count.",
    "original_decisions":len(decided),"original_open":len(opened),
    "open_rows":[{k:x[k] for k in ("row_id","source_id","status","reason")} for x in opened],
    "indexed_awaiting_decision":sum(not x["status"] for x in indices),
    "idea_awaiting_decision":sum(not x["status"] for x in original if x["source"]=="idea"),
    "all_current_rows":len(current),"row_state_snapshot":"records/"+snap.name,"snapshot_sha256":digest(snap),
    "main_gate_record":"records/MAIN_QUESTION_GATES_REVIEW_07.md",
    "next_review_scheduled_at_utc":"2026-12-10T10:46:00+00:00",
    "decision":"Continue Tome B. Thirty original decisions; zero consecutive reviews without movement."}
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
with (base/"PROGRESS_LEDGER.md").open("a") as f:
 f.write("\n## Formal review 07 — "+now.isoformat()+"\n\n")
 f.write("The full comparison to the immutable row states of review 06 finds 30 original decisions, 25 from the action and exactness chapter and five from the strict bifibration question. There are 130 original decisions, one open row and 4,492 undecided index entries; 75 ideas remain undecided. Total 4,567 awaiting decision. All 4,863 row states and the thirty specific changes are recorded in records/PROGRESS_REVIEW_07_ROW_STATES.tsv and records/PROGRESS_REVIEW_07.json. No chapter admitted as a whole. The one open row and the exact main question gates are in records/MAIN_QUESTION_GATES_REVIEW_07.md. The full weakly fibred presentation question is answered in the negative, not merely reduced to a finite search. The free secondary class has period one. These results are not counted twice as additional original decisions. No movement is attributed to the production passes. Consecutive reviews without movement: zero. Continue Tome B. Next formal review at approximately 10:46 UTC.\n")
print(now.isoformat(),len(moves),len(pending),digest(snap))

