"""Review the current inventory against the historical and materialized states."""
import csv, datetime, hashlib, json, shutil
from pathlib import Path
base = Path(__file__).resolve().parents[1]
records = base / "records"
now = datetime.datetime.now(datetime.timezone.utc)
due = datetime.datetime.fromisoformat("2026-12-10T11:46:07+00:00")
if now < due:
    raise SystemExit("The scheduled review has not begun.")
def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
old = {x["row_id"]:x for x in rows(records/"PROGRESS_REVIEW_08_ROW_STATES.tsv")}
before=json.loads((records/'PROGRESS_REVIEW_08.json').read_text())
assert digest(records/'PROGRESS_REVIEW_08_ROW_STATES.tsv')==before['snapshot_sha256']
receipts=[json.loads((records/n).read_text()) for n in ['words/WORDS_RECEIPT.json','compact/COMPACT_RECEIPT.json']]
expected={e:t for receipt in receipts for e,t in receipt['original_changes'].items()}
current = rows(base / "INVENTORY.tsv")
indices = [x for x in current if x["source"]=="index"]
original = [x for x in current if x["source"] in ("index","idea")]
changed = [x for x in original if x["status"]!=old[x["row_id"]]["status"]]
moves=changed
assert len(expected)==48 and set(expected)=={x['source_id'] for x in moves}
assert all(not old[x['row_id']]['status'] and x['status']==expected[x['source_id']]['status'] for x in moves)
decided = [x for x in indices if x["status"] and not x["status"].startswith("open")]
opened = [x for x in original if x["status"].startswith("open")]
pending = [x for x in original if not x["status"]]
assert (len(current),len(indices),len(decided),len(opened),len(pending))==(4913,4623,197,1,4500)
snap = records/"PROGRESS_REVIEW_09_ROW_STATES.tsv"
target = records/"PROGRESS_REVIEW_09.json"
assert not snap.exists() and not target.exists()
shutil.copy2(base/"INVENTORY.tsv",snap)
assert digest(snap)==digest(base/"INVENTORY.tsv")
result = {
    "review_number":9, "at_utc":now.isoformat(), "scheduled_at_utc":due.isoformat(),
    "active_tome":"TOME_VI_B", "checked_by":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root",
    "previous_review":8, "historical_original_decisions_before":149,
    "qualifying_changes":[{k:x[k] for k in ("row_id","source_id","status","place","reason")} for x in moves],
    "movement":True,"consecutive_no_movement":0,
    "whole_chapters_newly_admitted":0,"strictly_smaller_main_question_gates":0,
    "main_question_result":"No additional strict reduction counted. The new admissions include the sharp six-arrow answer to D.6, the classification of finite representatives, the bounded completion threshold and the separate failures of conservativity, faithfulness and fullness. See the new individual decisions.",
    "excluded":"Unadmitted drafts, duplicate entries, proof comparisons, finite certificates, links and builds do not enter the count.",
    "original_decisions":len(decided),"original_open":len(opened),
    "open_rows":[{k:x[k] for k in ("row_id","source_id","status","reason")} for x in opened],
    "indexed_awaiting_decision":sum(not x["status"] for x in indices),
    "idea_awaiting_decision":sum(not x["status"] for x in original if x["source"]=="idea"),
    "all_current_rows":len(current),"row_state_snapshot":"records/"+snap.name,"snapshot_sha256":digest(snap),
    "main_gate_record":"records/MAIN_QUESTION_GATES_REVIEW_09.md",
    "next_review_scheduled_at_utc":"2026-12-10T12:46:07+00:00",
    "decision":"Continue Tome B. Forty-eight original decisions; zero consecutive reviews without movement."}
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
with (base/"PROGRESS_LEDGER.md").open("a") as f:
 f.write("\n## Formal review 09 — "+now.isoformat()+"\n\n")
 f.write("Against the immutable snapshot of review 08 we found forty-eight original decisions listed individually in records/PROGRESS_REVIEW_09.json. There are 197 decided index entries, one explicitly open and 4,425 still undecided, plus 75 ideas pending. All 4,913 rows are preserved in records/PROGRESS_REVIEW_09_ROW_STATES.tsv. The exact gates and one open entry are in records/MAIN_QUESTION_GATES_REVIEW_09.md. We count no whole chapter or smaller gate in addition. No movement for later drafts, code, tables, link repairs or production. Consecutive reviews without movement: zero. Continue Tome B. Next review about 12:46 UTC.\n")
print(now.isoformat(),len(moves),len(pending),digest(snap))



