#!/usr/bin/env python3
"""Apply the already root-reviewed 35-row delta only after the final signal."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument("--root-visual-pass-confirmed", action="store_true", required=True)
args=p.parse_args()
D=Path(__file__).resolve().parents[1]
R=D/"records"
def load(name):
    return [json.loads(x) for x in (R/name).read_text().splitlines() if x]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

chapter_sha=sha(D/"chapters/02_divided_powers_transport.tex")
assert chapter_sha=="55f552483c5494e093c7e7402f42041fa882cbee655fc83ef2c1994fe00a309a"
delta=load("INVENTORY_CHAPTER01_SUCCESSOR_DELTA_PROPOSED.jsonl")
assert len(delta)==35 and len({r["source_id"] for r in delta})==35
assert all(r["chapter_sha256"]==chapter_sha for r in delta)
accepted=load("INVENTORY_CHAPTER01_ACCEPTED_DECISIONS.jsonl")
mapping={r["source_id"]:r for r in accepted}
prior=[]
for row in delta:
    if row["source_id"] in mapping:
        prior.append(mapping[row["source_id"]])
    row["review_state"]="APPROVED by root:35 successor identities, statuses and component credits individually reviewed; both final PDF visual/build gates passed"
    row["approval"]="Root reviewed the compact35-row delta and approved its mathematical identities, statuses and exact credits; expressly authorized application after the reader PDF visual-pass signal."
    row["set"]["current_run_status"]="Current exact successor statement, separate referee, build and both PDF visual passes accepted; root row approval recorded"
    row["set"]["routing_status"]="exact successor statement/components accepted"
    checks=json.loads(row["set"]["checks"])
    checks["chapter01_successor_scope_review"]["approval"]=row["approval"]
    checks["chapter01_successor_scope_review"]["gates"]={
        "chapter_sha256":chapter_sha,
        "separate_referee_record":"records/CHAPTER01_REFEREE_SUCCESSOR.md",
        "separate_referee_sha256":sha(R/"CHAPTER01_REFEREE_SUCCESSOR.md"),
        "main_pdf_sha256":sha(D/"TOME.pdf"),
        "reader_pdf_sha256":sha(D/"TOME_WITH_HIS_TEXT.pdf"),
        "visual_evidence":"Root/reader visual-pass communications and their own retained visual records; inventory author did not perform or fabricate those executions",
        "reader_visual_record":"records/CHAPTER01_SUCCESSOR_READER_VISUAL.json",
        "reader_visual_sha256":sha(R/"CHAPTER01_SUCCESSOR_READER_VISUAL.json"),
        "aux_receipt":"records/INVENTORY_CHAPTER01_AUX_LINK_RECEIPT.json"}
    row["set"]["checks"]=json.dumps(checks,ensure_ascii=False,sort_keys=True)
    mapping[row["source_id"]]=row
(R/"INVENTORY_CHAPTER01_ACCEPTED_DECISIONS.jsonl").write_text("".join(json.dumps(r,ensure_ascii=False,sort_keys=True)+"\n" for r in mapping.values()))
receipt={"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
         "approval":delta[0]["approval"], "applied_rows":35,"new_source_decision_keys":35-len(prior),
         "updated_existing_decision_keys":len(prior),"total_accepted_chapter01_decision_keys":len(mapping),
         "chapter_sha256":chapter_sha,"main_pdf_sha256":sha(D/"TOME.pdf"),"reader_pdf_sha256":sha(D/"TOME_WITH_HIS_TEXT.pdf"),
         "proposal_file":"records/INVENTORY_CHAPTER01_SUCCESSOR_DELTA_PROPOSED.jsonl",
         "proposal_sha256":sha(R/"INVENTORY_CHAPTER01_SUCCESSOR_DELTA_PROPOSED.jsonl"),
         "prior_decisions_preserved":prior,
         "historical_boundary":"All source statements, versions and historical check objects remain unchanged. The retained checks include earlier current derivations even when reclassified known,cited."}
(R/"INVENTORY_CHAPTER01_SUCCESSOR_APPROVAL_RECEIPT.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:v for k,v in receipt.items() if k!='prior_decisions_preserved'},indent=2))
