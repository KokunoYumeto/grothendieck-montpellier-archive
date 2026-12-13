"""Adopt the exact, incomplete source-evidenced A plan without deciding rows."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil

A=Path(__file__).resolve().parents[1]
P=A/"records/C5_workers/a_inventory_ops/tome_plan_proposal"
def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
assert sha(A/"INVENTORY.tsv")=="b2120e8efab930ae3e963dc1bac373dab26dca5983a986260b037f16de3c931e"
assert sha(P/"TOME_PLAN.md")=="a7b46d379076b3678b9fa664c7aa5fffbb835f2b4dcba0cca3aa66abf15d8fc7"
assert not (A/"TOME_PLAN_ROWS").exists() and not (A/"TOME_PLAN.md").exists()
with (A/"INVENTORY.tsv").open(newline="") as f: inventory=list(csv.DictReader(f,delimiter="\t"))
ids={r["row_id"] for r in inventory}
listed=set()
for q in sorted((P/"TOME_PLAN_ROWS").glob("*.tsv")):
    with q.open(newline="") as f: rows=list(csv.DictReader(f,delimiter="\t"))
    assert all(r["row_id"] in ids for r in rows)
    listed.update(r["row_id"] for r in rows)
assert listed==ids
shutil.copytree(P/"TOME_PLAN_ROWS",A/"TOME_PLAN_ROWS")
for name in ["ROUTING_EVIDENCE.tsv","MULTIPLE_FAMILY_CANDIDATES.json","UNMATCHED_LITERAL_ROUTING_INPUTS.json"]:
    shutil.copyfile(P/name,A/("PLAN_"+name))
text=(P/"TOME_PLAN.md").read_text()
text=text.replace("# Tome III.A — proposed mathematical plan","# Tome III.A — working mathematical plan",1)
text=text.replace("**Proposal only.**","**Adopted as an incomplete working plan.**",1)
for name in ["ROUTING_EVIDENCE.tsv","MULTIPLE_FAMILY_CANDIDATES.json","UNMATCHED_LITERAL_ROUTING_INPUTS.json"]:
    text=text.replace(name,"PLAN_"+name)
now=datetime.now(timezone.utc).isoformat()
text+="\n\n## Root adoption\n\nActually adopted at "+now+". Root read the complete proposal. The complete row-ID union was verified mechanically against the canonical inventory. This adoption selects a working plan, including the explicitly unassigned states; it makes no mathematical judgment, admission or progress claim. The received routing proposal and its exact evidence remain preserved. The mathematical title of the tome remains that fixed by the active prompt.\n"
(A/"TOME_PLAN.md").write_text(text)
assert sha(A/"INVENTORY.tsv")=="b2120e8efab930ae3e963dc1bac373dab26dca5983a986260b037f16de3c931e"
record={"at_utc":now,"identity":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root",
        "complete_plan_read":True,"row_union_verified":len(ids),"mathematical_statuses_changed":0,
        "unassigned_rows_not_judged":8760,"qualifying_progress_credit":0,
        "plan_sha256":sha(A/"TOME_PLAN.md"),
        "copied_source_map_hashes":{str(p.relative_to(A)):sha(p) for p in (A/"TOME_PLAN_ROWS").glob("*.tsv")},
        "prewrite_failure":"The first tool orchestration was rejected by the JavaScript parser before execution because embedded backticks terminated its source literal. No patch or canonical mutation ran in that attempt; this corrected program was actually executed."}
q=A/"records/C5_initialization/WORKING_PLAN_ADOPTED.json"
with q.open("x") as f:json.dump(record,f,indent=2);f.write("\n")
print(json.dumps({k:record[k] for k in ["at_utc","row_union_verified","mathematical_statuses_changed","unassigned_rows_not_judged","plan_sha256"]},indent=2))
