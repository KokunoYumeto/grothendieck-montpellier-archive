#!/usr/bin/env python3
"""Provenance and proposed placements for the first Cartier unit.

No proof status is upgraded here.  The proposals await the current author's and
independent worker's checks.  Matching a source ID or label proves provenance,
not mathematical equivalence.
"""
import collections
import csv
import json
import re
from pathlib import Path

csv.field_size_limit(10**9)
REC = Path(__file__).resolve().parent
OUT = REC.parent
SRC = OUT.parent / "source"
DRAFT = next((SRC / "draft").glob("*checkpoint*"))
UNIT = DRAFT / "work/book/c_cartier_trace_pairing"


def tsv(p):
    return list(csv.DictReader(p.open(encoding="utf-8"), delimiter="\t"))


def js(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def write_tsv(p, rows, columns):
    with p.open("w", encoding="utf-8", newline="") as h:
        w=csv.DictWriter(h, fieldnames=columns, delimiter="\t")
        w.writeheader(); w.writerows(rows)


inventory=tsv(OUT / "INVENTORY.tsv")
byid={r["source_id"]:r for r in inventory}
bylabel=collections.defaultdict(list)
for r in inventory:
    for label in r["source_labels"].split(" ; "):
        if label:
            bylabel[label].append(r)
events=[json.loads(s) for s in (REC / "INVENTORY_CHECK_PROVENANCE.jsonl").read_text().splitlines()]
event_ids=collections.defaultdict(list)
for e in events:
    event_ids[e["event"].get("statement_id", "")].append(e["history_event_id"])

groups={
 "CT9-1": ["QUOTIENT-PAIRING","ANTIDIAGONAL"],
 "CT9-2": ["DETERMINANT","PFAFFIAN","PBASE-GEOMETRY"],
 "CT9-3": ["THETA","CONIC"],
 "CT9-4": ["IMPERFECT-UNIVERSAL"],
 "CT9-5": ["CURVE-BASECHANGE","HODGE-SEQUENCE","CONJUGATE-SEQUENCE","CROSSMAPS","CUP-ALTERNATION","ALPHA-BETA","FV","ORDINARY","Q-COHOMOLOGY","ELLIPTIC"],
 "CT9-boundary-forms": ["BOUNDARY-PAIRING","BOUNDARY-SIGN-RANK","BOUNDARY-EXAMPLE","BOUNDARY-COHOMOLOGY"]}
group_by_id={"C-TR:"+i:g for g,ids in groups.items() for i in ids}
checks={
 "CT9-1":["C-TR:pairing-constants","C-TR:coefficient-rank","B-C9:quotient-index"],
 "CT9-2":["C-TR:determinant","C-TR:Pfaffian","B-C9:determinant-Pfaffian","B-C9:nonreduced-coordinate-change"],
 "CT9-3":["C-TR:theta-degree","C-TR:conic-norm","C-TR:conic-root-and-twist","B-C9:theta-and-conic"],
 "CT9-4":["C-TR:imperfect-universal","B-C9:imperfect-field-quantifier"],
 "CT9-5":["C-TR:curve-degeneration","C-TR:FV-ranks","C-TR:Q-cohomology","C-TR:elliptic-forms","B-C9:curve-exact-sequences","B-C9:two-Frobenius-ranks","B-C9:elliptic-example"],
 "CT9-boundary-forms":["C-TR:boundary-sign-rank","B-C9:higher-rank-sign"],
 "CT9-background":["C-TR:Stacks-trace","C-TR:Stacks-finite","C-TR:Stacks-duality","B-C9:Stacks-finite-originals","B-C9:Stacks-duality-originals"]}
printed={
 "C-TR:THETA":"prop:c-trace-theta-line",
 "C-TR:IMPERFECT-UNIVERSAL":"prop:c-trace-imperfect-universal",
 "C-TR:PBASE-GEOMETRY":"prop:c-trace-pfaffian",
 "C-TR:CURVE-BASECHANGE":"thm:c-trace-curve-sequences",
 "C-TR:CUP-ALTERNATION":"prop:c-trace-curve-transpose",
 "C-TR:ORDINARY":"prop:c-trace-curve-transpose",
 "C-TR:Q-COHOMOLOGY":"prop:c-trace-curve-transpose",
 "C-TR:BOUNDARY-COHOMOLOGY":"prop:c-trace-higher-boundaries",
 "C-TR:BOUNDARY-EXAMPLE":"prop:c-trace-higher-boundaries",
 "C-TR:FINITE-INTERSECTION":"subsec:c-trace-residues",
 "C-TR:RESTRICTED-P":"subsec:c-trace-global"}
current_coverage={x["source_id"]:x for x in tsv(REC / "CARTIER_COVERAGE.tsv")} if (REC / "CARTIER_COVERAGE.tsv").exists() else {}
maps=[];proposals=[]
for result in tsv(UNIT / "RESULTS_CITED.tsv"):
    sid="DRAFT_RESULT:"+result["id"]; row=byid[sid]
    group=group_by_id.get(result["id"],"CT9-background")
    oldlabels=re.findall(r"(?:prop|thm|lem|cor|eq|ex|subsec|sec):[A-Za-z0-9_:.-]+",result["theorem"])
    target=current_coverage.get(sid,{}).get("printed_labels") or printed.get(result["id"],oldlabels[0] if oldlabels else "not yet assigned")
    source_rows=sorted({x["row_id"] for lab in oldlabels for x in bylabel.get(lab,[]) if x["source_id"]!=sid})
    historic=checks[group]
    history_ids=sorted({e for s in historic for e in event_ids.get(s,[])})
    maps.append({"finding_id":group,"inventory_row_id":row["row_id"],"source_id":sid,"source_result_id":result["id"],
                 "source_label":result["theorem"],"related_inventory_rows":" ; ".join(source_rows),
                 "relation":"Exact source-ledger statement; related formal labels are placement candidates, not an asserted equivalence",
                 "earlier_check_statement_ids":" ; ".join(historic),"earlier_event_ids":" ; ".join(history_ids),
                 "proposed_printed_label":target,"current_status":"Historical checks preserved; current proof and source comparison pending",
                 "notes":"No exact eid counterpart in ENTRIES_TOME.tsv was found for this cote-93 unit. The source result ID is retained without inventing an eid."})
    proposals.append({"source_id":sid,"set":{"place":"Cartier trace, exact-form duality and curve Frobenius / "+target,
                        "chapter_key":"12","routing_status":"source statement matched to authored unit",
                        "routing_reason":"Exact C-TR ledger locator; joined to "+group+" without upgrading proof status.",
                        "checks":js({"historical_event_ids":history_ids,"historical_statement_ids":historic,
                                      "historical_scope":result["status"],"current_run":"Source reconciliation only; no mathematical check asserted"})},
                      "proposed_label_only":target,"requires":"Apply printed_label and mathematical status only after current proof/source check."})
    if result["id"] == "C-TR:NONSMOOTH-TRACE":
        maps[-1]["notes"] += " Current writer/referee corrects the inherited phrase 'A sheaf trace requires concentration': finite pushforward induces the map on H^{-n} without concentration; concentration is required only for a whole-complex single-sheaf identification. See INVENTORY_CURRENT_QUALIFICATIONS.jsonl; the inherited text is unchanged."
        proposals[-1]["current_qualification_record"] = "records/INVENTORY_CURRENT_QUALIFICATIONS.jsonl#DRAFT_RESULT:C-TR:NONSMOOTH-TRACE"

for row in inventory:
    sid=row["source_id"]
    if row["source"]=="idea" and row["source_labels"] in {"C-GM-05","CR05"}:
        group="CT9-all" if row["source_labels"]=="C-GM-05" else "PD-FINITE"
        maps.append({"finding_id":group,"inventory_row_id":row["row_id"],"source_id":sid,"source_result_id":row["source_labels"],
                     "source_label":"sec:cartier-trace-pairing" if group=="CT9-all" else "sec:pd-algebra","related_inventory_rows":"",
                     "relation":"Source idea with exact duplicate occurrence already recorded in the inventory",
                     "earlier_check_statement_ids":"","earlier_event_ids":"","proposed_printed_label":"sec:cartier-trace-pairing" if group=="CT9-all" else "sec:pd-algebra",
                     "current_status":"Mathematical placement awaits checked chapter","notes":row["reason"]})
    if sid.startswith("FINDING:") and "/NEW_FINDINGS_C_CARTIER_TRACE.md#CT9-" in sid:
        match=re.search(r"#(CT9-[1-5])",sid);group=match[1]
        target={"CT9-1":"prop:c-trace-quotient-pairing","CT9-2":"prop:c-trace-pfaffian","CT9-3":"prop:c-trace-theta-line","CT9-4":"prop:c-trace-imperfect-universal","CT9-5":"prop:c-trace-curve-transpose"}[group]
        maps.append({"finding_id":group,"inventory_row_id":row["row_id"],"source_id":sid,"source_result_id":group,"source_label":"",
                     "related_inventory_rows":" ; ".join(m["inventory_row_id"] for m in maps if m["finding_id"]==group),
                     "relation":"Finding record contains the listed separate source statements; print each mathematical result once",
                     "earlier_check_statement_ids":" ; ".join(checks[group]),"earlier_event_ids":" ; ".join(sorted({e for s in checks[group] for e in event_ids.get(s,[])})),
                     "proposed_printed_label":target,"current_status":"Prior same-model audit recorded; current re-derivation pending",
                     "notes":"No exact index/library/integration counterpart found; the inherited check is not erased and is not treated as this run's re-proof."})

pdids=["CL-SA15-005","CL-SA15-006","CL-SA15-007","CL-SA15-008","CL-SA15-009","CL-SA15-010","CL-SA15-011","SA15-6","SA15-7","SA15-8","SA15-9","SA15-10","LINK:107"]
for short in pdids:
    eid="E:DOSSIER_CRISTAUX_DESCENTES:"+short
    row=byid[eid]
    subset={"CL-SA15-005":"initial truncated PD ring with exact compatibility convention",
            "CL-SA15-006":"factorial valuations and integrality of lambda_i",
            "CL-SA15-007":"monic box basis and triangular translation",
            "CL-SA15-008":"all-r coefficient-ideal normal form",
            "CL-SA15-009":"length and scalar-annihilator consequences",
            "CL-SA15-010":"weighted monomial truncation",
            "CL-SA15-011":"factorial centering identity",
            "SA15-6":"earlier record of the initial-object claim",
            "SA15-7":"earlier record of the centering identity",
            "SA15-8":"earlier record of the all-r normal form",
            "SA15-9":"earlier finite-reduction computation proposal; do not identify with a general proof",
            "SA15-10":"earlier weighted-carry truncation claim",
            "LINK:107":"bibliographic/source link to Hua, not itself the normal-form theorem"}[short]
    maps.append({"finding_id":"PD-FINITE","inventory_row_id":row["row_id"],"source_id":eid,"source_result_id":short,
                 "source_label":"eq:pd-coefficient-normal-form","related_inventory_rows":"","relation":subset,
                 "earlier_check_statement_ids":"See original embedded item review and the volume check record","earlier_event_ids":"",
                 "proposed_printed_label":"eq:pd-coefficient-normal-form","current_status":"Preserve recorded handwritten/general/finite checks; current proof/source comparison pending",
                 "notes":"This claim is a component or source link, not an exact duplicate of every assertion in PD-FINITE. Hua's reported r=0 formalization does not certify the all-r or PD-descent statements."})
    proposals.append({"source_id":eid,"set":{"place":"Divided powers and coefficient rings / finite normal forms",
                        "chapter_key":"2","routing_status":"actual source statement compared",
                        "routing_reason":"PD-FINITE component: "+subset},"requires":"Preserve separate scope; do not merge all seven CL entries or convert reported formalization into a current kernel check."})

cols=["finding_id","inventory_row_id","source_id","source_result_id","source_label","related_inventory_rows","relation",
      "earlier_check_statement_ids","earlier_event_ids","proposed_printed_label","current_status","notes"]
write_tsv(REC / "CARTIER_ROW_MAP.tsv", maps, cols)
(REC / "INVENTORY_CARTIER_PROPOSALS.jsonl").write_text("".join(js(p)+"\n" for p in proposals),encoding="utf-8")
print(js({"cartier_map_rows":len(maps),"nontruth_status_proposals":len(proposals),"no_exact_index_eid_found_for":"CT9-1 through CT9-5; C-TR source IDs retained"}))
