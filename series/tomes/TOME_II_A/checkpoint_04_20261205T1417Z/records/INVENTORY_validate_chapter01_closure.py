#!/usr/bin/env python3
"""Validate the approved selected-chapter register, not the unfinished tome."""
import csv
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

D=Path(__file__).resolve().parents[1]
R=D/"records"
rows=list(csv.DictReader((D/"INVENTORY.tsv").open(),delimiter="\t"))
inv={r["source_id"]:r for r in rows}
decisions=[json.loads(l) for l in (R/"INVENTORY_CHAPTER01_ACCEPTED_DECISIONS.jsonl").read_text().splitlines() if l]
labels=set(re.findall(r"\\label\{([^}]+)\}",(D/"chapters/02_divided_powers_transport.tex").read_text()))
settled={"proved","known, cited","false as stated; corrected statement proved"}
ch1=[r for r in rows if r["chapter_key"]=="01"]
missing=[(r["source_id"],label) for r in decisions for label in r.get("all_component_labels",[]) if label and label not in labels]
unapplied=[(r["source_id"],k) for r in decisions for k,v in r["set"].items() if inv[r["source_id"]].get(k)!=v]
pending=[(r["source_id"],r["status"]) for r in ch1 if r["status"] not in settled|{"documentary record; not printed separately"}]
counts=Counter(r["status"] for r in ch1)
reason_max=max(Counter(r["reason"] for r in rows if r["status"] in settled).values())
carry=list(csv.DictReader((R/"INVENTORY_CHAPTER02_MANDATORY_CARRYOVER.tsv").open(),delimiter="\t"))
assert len(carry)==34 and len({r["source_id"] for r in carry})==34
assert all(inv[r["source_id"]]["chapter_key"]=="02" for r in carry)
assert len(rows)==len(inv)==9222
assert sum(r["source"]=="index" for r in rows)==6897
assert len(decisions)==len({r["source_id"] for r in decisions})==239
assert len(ch1)==205 and not missing and not unapplied and not pending
assert reason_max<=3
history=R/"INVENTORY_CHECK_PROVENANCE.jsonl"
hist_count=sum(1 for line in history.open() if line.strip())
assert hist_count==36756
links=list(csv.DictReader((D/"LIBRARY_LINKS.tsv").open(),delimiter="\t"))
assert len(links)==4 and all(r["page"] and r["theorem_number"] for r in links)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
reader=json.loads((R/"CHAPTER01_SUCCESSOR_READER_VISUAL.json").read_text())
record={"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
        "scope":"Selected Chapter1 source reconciliation and approved inventory only; the complete tome remains incomplete",
        "inventory_rows":len(rows),"unique_source_ids":len(inv),"assigned_original_eids":6897,
        "selected_chapter01_rows":len(ch1),"chapter01_status_counts":dict(counts),
        "approved_chapter01_decision_keys":len(decisions),"mandatory_chapter02_carryovers":34,
        "new_successor_rows_applied":35,"unapplied_decisions":unapplied,"undeclared_labels":missing,
        "chapter01_unresolved_mathematical_rows":pending,"all_settled_reason_max_multiplicity":reason_max,
        "all_tome_settled_status_counts":dict(Counter(r["status"] for r in rows if r["status"] in settled)),
        "retained_historical_event_objects":hist_count,"historical_registry_sha256":sha(history),
        "chapter_sha256":sha(D/"chapters/02_divided_powers_transport.tex"),
        "successor_referee_sha256":sha(R/"CHAPTER01_REFEREE_SUCCESSOR.md"),
        "main_pdf_sha256":sha(D/"TOME.pdf"),"reader_pdf_sha256":sha(D/"TOME_WITH_HIS_TEXT.pdf"),
        "reader_visual_record":"records/CHAPTER01_SUCCESSOR_READER_VISUAL.json",
        "reader_visual_sha256":sha(R/"CHAPTER01_SUCCESSOR_READER_VISUAL.json"),
        "four_aux_derived_library_links":links,
        "literal_reading_boundary":"The overwritten5/035 box and other retained ink alternatives remain documentary records; no unproved reconstructed theorem was fabricated from them.",
        "no_execution_inflation":"Proof, build and visual evidence is attributed to the actual retained root/referee records. The inventory author performed reconciliation and register validation only."}
(R/"INVENTORY_CHAPTER01_STAGE5_VALIDATION.json").write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n")
lines=["# Chapter 1 inventory closure", "", "The selected Chapter1 register is closed at the accepted successor `"+record["chapter_sha256"]+"`. Root approved the35-row final delta after the separate mathematical referee and both final PDF build/visual gates. This is a chapter-level closure; the complete tome remains incomplete.", "",
       "## Exact disposition", "", "| Category | Rows |", "|---|---:|"]
lines += ["| "+k+" | "+str(v)+" |" for k,v in counts.items()]
lines += ["| Total selected Chapter1 rows | 205 |", "", "The32 documentary rows have individual source-specific explanations. The34 required Chapter2 carryovers remain explicitly routed there with their prior mathematical statuses; they have not been accepted by this chapter's proofs. Together these205+34 rows give239 unique accepted reconciliation decisions.", "",
          "All6,897 assigned original eids remain present in the9,222-row inventory. All36,756 historical event objects are retained. The whole inventory now records131 proved,109 known/cited and7 false-as-stated/corrected statements; other chapters retain their pending dispositions. No accepted reason is reused more than three times.", "",
          "## Scope and credit", "", "The successor closes the real-valued valuation theorem, exact finite coefficient refinement/converse, Witt Artinian specialization, literal axiom corrections, full ordinary-pro CartesianQ comparison and the all-prime finite-PD detector. The detector includes its exact polynomial and uniform total-weight nilpotence; no subsequent Dieudonne/crystalline application is accepted here. The Witt residue identification must agree with the W(k)-structure.", "",
          "PE-1/PE-3 are credited to the classical envelope presentation and its one-generator specialization. PE-2 retains its explicit complete prime-power ring formulation. Pointwise Exp/Log and the weaker weighted-logarithm counterexample are now credited to Grothendieck1974 at the opened exact scope; earlier current derivations remain check evidence. The literal overwritten5/035 box is a separate documentary reading gate, not a fictional unresolved mathematical theorem.", "",
          "## Current library links", "", "| Library number | Printed result | Main page |", "|---|---|---:|"]
lines += ["| "+r["library_number"]+" | "+r["theorem_number"]+" (`"+r["label"]+"`) | "+r["page"]+" |" for r in links]
lines += ["", "## Audit and next source handoff", "", "`INVENTORY_CHAPTER01_STAGE5_VALIDATION.json` is the authoritative current validation; earlier stage/gap/proposal files remain historical review evidence and are superseded where accepted by `INVENTORY_CHAPTER01_SUCCESSOR_APPROVAL_RECEIPT.json`. `INVENTORY_CHAPTER01_ACCEPTED_DECISIONS.jsonl` is the builder's accepted decision layer.", "",
          "The mandatory34-row statement-only handoff is in `INVENTORY_CHAPTER02_MANDATORY_STATEMENTS.md` and its TSV. The broader raw189-row candidate scope is in `INVENTORY_CHAPTER02_RAW_SCOPE.tsv`, with all24 unit2 ledger entries and source versions. It is not yet a complete Chapter2 theorem packet and makes no new mathematical acceptance claim.", "",
          "No chapter prose or proof was modified by this inventory closure. Build/visual execution credit remains with the actual root and referee records. Both final PDF hashes and the exact referee/reader hashes are stored in the validation JSON."]
(R/"INVENTORY_CHAPTER01_CLOSURE.md").write_text("\n".join(lines)+"\n")
print(json.dumps({k:v for k,v in record.items() if k not in {"four_aux_derived_library_links"}},ensure_ascii=False,indent=2))
