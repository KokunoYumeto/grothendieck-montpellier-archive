#!/usr/bin/env python3
"""Join four manually isolated source statements to existing finding identities."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

D=Path(__file__).resolve().parents[1]
R=D/"records"
S=D.parent/"source"
source=next(S.glob("draft/*/work/book/unit2/NEW_FINDINGS_UNIT2.md"))
unit=source.parent
relative=str(source.relative_to(S))
body=source.read_text().splitlines()
headings=[(i+1,line[3:]) for i,line in enumerate(body) if line.startswith("## ")]
assert len(headings)==4
inv={r["source_id"]:r for r in csv.DictReader((D/"INVENTORY.tsv").open(),delimiter="\t")}
packet=R/"INVENTORY_CHAPTER02_INLINE_STATEMENTS.md"
packet_text=packet.read_text()
packet_sha=hashlib.sha256(packet.read_bytes()).hexdigest()
source_sha=hashlib.sha256(source.read_bytes()).hexdigest()
aliases=[{"NF-U2-01"},{"NF-U2-02"},{"U2:CUSP_FULL_KAHLER","U2:A:FULL_CUSP"},{"U2:LEGENDRE_EXACT","U2:A:LEGENDRE"}]
events=[json.loads(line) for line in (R/"INVENTORY_CHECK_PROVENANCE.jsonl").open() if line.strip()]
records=[]
proposals=[]
for index,((start,heading),ids) in enumerate(zip(headings,aliases),1):
    end=headings[index][0]-1 if index<len(headings) else len(body)
    eid="FINDING:"+relative+"#"+heading
    old=inv[eid]
    exact=re.search(r"^## U2-NF"+str(index)+r"\. .*?\n(.*?)(?=^## |\Z)",packet_text,re.M|re.S).group(1).strip()
    history=[e for e in events if e["event"].get("statement_id",e["event"].get("result_id")) in ids]
    assert history, (index,ids)
    history_ids=sorted(e["history_event_id"] for e in history)
    audit=[e for e in history if any("audit_a/" in p for p in e["locations"])]
    assert audit, (index,"later independent audit missing")
    records.append({"packet_id":"U2-NF"+str(index),"row_id":old["row_id"],"source_id":eid,
                    "source_block_location":relative+":"+str(start)+"-"+str(end),
                    "source_sha256":source_sha,"statement_packet":"records/"+packet.name+"#U2-NF"+str(index),
                    "packet_sha256":packet_sha,"historical_statement_ids":";".join(sorted(ids)),
                    "historical_event_ids":";".join(history_ids),
                    "latest_historical_scope":"Writer checks followed by independent reader-A confirmation on4December2026, at the exact recorded scopes; no new run is inferred",
                    "current_inventory_status_unchanged":old["status"],
                    "current_exposure":"Source-exposed statement isolation; original source proofs not included in packet",
                    "original_short_excerpt":old["statement"],"isolated_statement":exact})
    checks=json.loads(old["checks"])
    checks["historical_event_ids"]=history_ids
    checks["historical_event_registry"]="records/INVENTORY_CHECK_PROVENANCE.jsonl"
    checks["manual_statement_isolation"]={"record":"records/INVENTORY_CHAPTER02_INLINE_MAP.tsv",
                                          "packet":"records/"+packet.name,"packet_sha256":packet_sha,
                                          "exposure":"Inventory curator read source proofs; sent statements only",
                                          "current_mathematical_check":"None newly asserted by isolation",
                                          "historical_audit_boundary":"The earlier source header's pending audit is followed by actual independent reader-A checks; these are preserved rather than relabeled unchecked"}
    proposals.append({"source_id":eid,"review_state":"DOCUMENTARY RECONCILIATION PROPOSAL; no mathematical status promotion",
                      "set":{"current_proposed_statement":exact,
                             "current_qualification_source":"records/"+packet.name+"#U2-NF"+str(index),
                             "current_qualification_status":"Exact full source statement isolated; current chapter proof/placement acceptance remains pending",
                             "checks":json.dumps(checks,ensure_ascii=False,sort_keys=True)}})

fields=[k for k in records[0] if k not in {"isolated_statement","original_short_excerpt"}]
with (R/"INVENTORY_CHAPTER02_INLINE_MAP.tsv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter="\t");w.writeheader();w.writerows({k:r[k] for k in fields} for r in records)
(R/"INVENTORY_CHAPTER02_INLINE_RECONCILIATION_PROPOSED.jsonl").write_text("".join(json.dumps(r,ensure_ascii=False,sort_keys=True)+"\n" for r in proposals))

# Only the raw intake table is enriched here; the main inventory's current
# mathematical statuses are unchanged. Preserve old extraction in the receipt.
rawpath=R/"INVENTORY_CHAPTER02_RAW_SCOPE.tsv"
with rawpath.open() as f:
    rd=csv.DictReader(f,delimiter="\t");rawfields=rd.fieldnames;raw=list(rd)
byid={r["source_id"]:r for r in records}
prior=[]
for row in raw:
    if row["source_id"] not in byid:continue
    prior.append(dict(row))
    r=byid[row["source_id"]]
    row["statement_only"]=r["isolated_statement"]
    row["statement_extraction"]="Manually isolated exact hypotheses, formulas and scope in INVENTORY_CHAPTER02_INLINE_STATEMENTS.md; no source proof included"
    row["historical_event_ids"]=r["historical_event_ids"]
    row["recovered_statement_location"]=r["source_block_location"]
with rawpath.open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=rawfields,delimiter="\t");w.writeheader();w.writerows(raw)
countpath=R/"INVENTORY_CHAPTER02_RAW_COUNTS.json"
counts=json.loads(countpath.read_text())
counts["previous_heading_only_finding_rows"]=counts.pop("heading_only_finding_rows",[])
counts["heading_only_finding_rows"]=[]
counts["manual_inline_isolation"]={"rows":4,"packet":"records/"+packet.name,"packet_sha256":packet_sha,
                                    "map":"records/INVENTORY_CHAPTER02_INLINE_MAP.tsv",
                                    "no_current_mathematical_promotion":True}
countpath.write_text(json.dumps(counts,ensure_ascii=False,indent=2)+"\n")

ddo=S/"library/arXiv_2610.23778/DDO_arxiv.tex"
receipts={"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
          "packet_sha256":packet_sha,"finding_source_sha256":source_sha,
          "actual_source_block_ranges":{r["packet_id"]:r["source_block_location"] for r in records},
          "prior_raw_heading_extractions":prior,
          "records":records,
          "historical_source_identity_register":str((unit/"SOURCE_IDENTITIES.tsv").relative_to(S)),
          "supplied_DDO_statement_currently_opened":{"path":str(ddo.relative_to(S)),"lines":"85-93","sha256":hashlib.sha256(ddo.read_bytes()).hexdigest(),
                                                    "scope":"Introduction standing hypotheses and Normalization statement only; no new full-paper check"},
          "Antieau_source_boundary":"The exactv1 target and historical source hashes are supplied by the prior source/audit receipts. No new external raw-source opening is claimed by this inventory isolation.",
          "proof_exposure_boundary":"Curator source-exposed; packet proof-free. Root and the fresh worker must receive packet before original proof bodies.",
          "main_statuses_changed":False}
(R/"INVENTORY_CHAPTER02_INLINE_IDENTITIES.json").write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"isolated_rows":len(records),"packet_sha256":packet_sha,"raw_scope_rows":len(raw),
                  "historical_events_per_row":{r['packet_id']:len(r['historical_event_ids'].split(';')) for r in records},
                  "main_statuses_changed":False},indent=2))
