#!/usr/bin/env python3
"""Extract exact statement/version witnesses and proof paths, never proof bodies."""
import csv
import hashlib
import json
import re
from pathlib import Path

D=Path(__file__).resolve().parents[1]
R=D/"records"
S=D.parent/"source"
inv={r["source_id"]:r for r in csv.DictReader((D/"INVENTORY.tsv").open(),delimiter="\t")}
ids=["E:RESEARCH_SA15:thm:DE-inf","E:RESEARCH_SA17:B:largest-literature-class",
     "E:RESEARCH_SA17:B:positive-closure","E:STACKS_EXT_01_LIBRARY:remark-differential-operators"]
records=[]
structured={}
for source_name in ("LIBRARY_UNITS.jsonl","STACKS_INTEGRATION.jsonl"):
    source_path=S/"index"/source_name
    source_hash=hashlib.sha256(source_path.read_bytes()).hexdigest()
    for line_number,line in enumerate(source_path.open(),1):
        value=json.loads(line)
        key=value.get("eid",value.get("id"))
        if key in ids:
            structured.setdefault(key,[]).append({"path":str(source_path),"line":line_number,
                                                 "statement_field":"statement","proof_field":"proof",
                                                 "proof_characters":len(value.get("proof", "")),
                                                 "sha256":source_hash,
                                                 "version":"cleaned library unit" if source_name=="LIBRARY_UNITS.jsonl" else "later integration witness"})
md=["# Chapter 2 supplementary source boundaries", "", "This file contains exact original statement excerpts, separately labelled later cleaned/integration statements, and local proof paths only. No original proof body is included. Source-authored status words remain historical; no current mathematical acceptance is inferred. No accepted Chapter1 item is changed.", "",
    "## Routing boundary", "", "The two SA17 ring-class statements concern the ordinary crystalline Dieudonne functor for Barsotti–Tate groups on a PD crystalline site relative to the canonical divided powers on p. They do not concern ordinary non-PD infinitesimal crystals. Their current Chapter2 keyword route requires explicit later-Dieudonne routing review. The DE-inf statement concerns ordinary non-PD infinitesimal cohomology over W(k), and must be separated from field, finite-Witt and completed/formal-base variants.", ""]
for index,eid in enumerate(ids,1):
    row=inv[eid]
    loc=row["source_location"]
    m=re.match(r"^(.*):(\d+)-(\d+)$",loc)
    assert m,loc
    path=S/m.group(1)
    if not path.is_file() and (S/"runs"/m.group(1)).is_file():
        path=S/"runs"/m.group(1)
    exists=path.is_file()
    native=row["statement"]
    if exists:
        lines=path.read_text().splitlines()
        excerpt="\n".join(lines[int(m.group(2))-1:int(m.group(3))])
        assert "\\begin{proof}" not in excerpt
        native=excerpt
    checks=json.loads(row["checks"])
    record={"source_id":eid,"row_id":row["row_id"],"library_number":row["library_number"],
            "library_url":row["library_url"],"source_statement_location":loc,
            "local_source_path":str(path),"local_source_available":exists,
            "source_sha256":hashlib.sha256(path.read_bytes()).hexdigest() if exists else "",
            "original_statement":native,"indexed_statement":row["statement"],
            "local_proof_location_only":row["proof_location"],
            "later_library_statement":row["library_proposed_statement"],
            "later_integration_statement":row["integration_proposed_statement"],
            "library_version_record":row["library_clean_record"],
            "integration_origin":row["integration_origin"],"integration_action":row["integration_action"],
            "historical_event_ids":checks.get("historical_event_ids",[]),
            "source_recorded_status":row["source_recorded_status"],
            "current_status_unchanged":row["status"],
            "current_route_unchanged":row["chapter_key"],
            "available_structured_statement_and_proof_locations":structured.get(eid,[]),
            "proof_body_included":False}
    records.append(record)
    md += ["## " + str(index) + ". " + eid, "",
           "Library identity: **"+row["library_number"]+"**. Exact original statement locator: `"+loc+"`.", "",
           ("Available local source: `"+str(path)+"`. Source SHA256: `"+record["source_sha256"]+"`." if exists else "The original archive locator is recorded in the index, but that native source file is absent from the supplied source tree. Its indexed statement and separately retained same-eid cleaned/integration witnesses remain available below; absence is not equated with an open mathematical claim."), "",
           "### Native source statement", "", "```tex", native, "```", "",
           "Proof location only: `"+(row["proof_location"] or "No separate proof location recorded for this remark")+"`. No proof text copied.", ""]
    for witness in structured.get(eid,[]):
        md += ["Available structured witness: `"+witness["path"]+":"+str(witness["line"])+"`, fields `statement` and `proof` ("+str(witness["proof_characters"])+" proof characters). Version: "+witness["version"]+". Whole-file SHA256 `"+witness["sha256"]+"`. The proof field is not reproduced.", ""]
    if row["library_proposed_statement"]:
        md += ["### Later cleaned library statement (separate source version)", "", "```tex",row["library_proposed_statement"],"```", ""]
    if row["integration_proposed_statement"]:
        md += ["### Later integration statement (separate source version)", "", "```tex",row["integration_proposed_statement"],"```", ""]
    md += ["Historical event IDs: "+("; ".join(record["historical_event_ids"]) or "none recorded on this row")+".", "",
           "Current status preserved: "+row["status"]+". Current route preserved pending explicit decision: "+row["chapter_key"]+".", ""]
    if "SA17" in eid:
        md += ["**Necessary category distinction:** the term ordinary refers here to the classical crystalline Dieudonne functor for p-divisible groups, equipped with F,V on the crystalline PD site. The U versus U_et distinction is the literal ring-class union versus its etale-local closure; direct products are products of rings/disjoint unions of schemes, not fibre products. None of these source closure assertions is independently certified by extraction.", ""]
    if "DE-inf" in eid:
        md += ["**Variant boundary:** the later cleaned statement explicitly chooses ordinary nilpotent W(k)-thickenings, continuous p-adic etale cohomology, ordinary tensor product, and retention of p-power torsion. This is stronger/more specific than an unspecified rational slope-zero slogan. It does not silently identify the Spec/Spf or finite-W_n formulations on manuscript7/017.", ""]
    if "remark-differential" in eid:
        md += ["**Necessary hypothesis distinction:** principal-parts representability has no smoothness assumption. Finite-type differential smoothness is an additional condition for finite locally free principal parts and the stratification/D-module equivalence. The cited statement explicitly does not identify differential smoothness with the effective lifting/descent hypotheses for ordinary crystals.", ""]
(R/"INVENTORY_CHAPTER02_SUPPLEMENTARY_BOUNDARIES.md").write_text("\n".join(md)+"\n")
(R/"INVENTORY_CHAPTER02_SUPPLEMENTARY_BOUNDARIES.json").write_text(json.dumps({"scope":"Exact statement/source versions and proof paths only; no proof bodies or mathematical status changes", "rows":records},ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"rows":len(records),"all_native_source_paths_available":all(r['local_source_available'] for r in records),"no_proof_bodies":True},indent=2))
