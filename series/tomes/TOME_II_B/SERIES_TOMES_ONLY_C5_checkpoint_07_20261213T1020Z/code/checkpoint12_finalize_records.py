#!/usr/bin/env python3
"""Finalize checkpoint12 from ACTUAL build and root visual-review receipts.

Prepared only by /root/inventory; do not infer that this script has run.
Use --apply only after the actual build, checker and root visual review.
This script does not build, inspect images, admit Chapter3, change a master,
or perform scheduled substantive review08.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, hashlib, io, json, os, re, subprocess

R=Path(__file__).resolve().parents[1]
EDITIONS=("TOME","TOME_WITH_HIS_TEXT")
DUE="2026-12-05T21:14:20Z"
REVIEW08_DUE="2026-12-05T21:15:00Z"
INVENTORY_SHA="fdfb5770885586edd98406b8f96bbe5041ce32ebf1db51086a39321b4ea4a316"
EVENT_SHA="22faf674b7fcdb7912927b84224d81224f97dac4a72e8ebd5d00997d83b5d5d3"
PINNED={
 "records/CH03_EDITORIAL_INTEGRATION_RECEIPT.json":"e9b01eb7350c02094b4f599f40007a2537d98ecc148c15f445e9bc6139e9d0ec",
 "records/CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json":"6bf40c339fb132167d60a40e302c57a661c09bf57b1b4bbe03c665d6128cf4b9",
 "records/CH03_KS_SATURATION_ROOT_INTEGRATION.json":"ccef4d54b8b92c2ad41c222b62fa76225d6a7a7a71fe692c4d621149c5b9af32",
 "records/CH03_SATURATION_EDITORIAL_FOLLOWUP.json":"ee17c2494d21b5a924f106d593ca13857e4145fa55d28a4f4cf237f052108b99",
 "records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json":"a198bd0974910c6ad5999c39e4880eb30abcd3526985cc1d9d4a5f033385c3fa",
 "records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION_EXPOSURE.json":"87b697456b9558d9369359ad7efc138ac9c448fed1d0cc0f0c2ed8870abc4cde",
 "records/CH03_BLIND_SURFACE_PRIMARY_AUDIT_ROOT_READ.json":"f5dcc33c6fcf89589214525812a7d288a240f4303ebfef71adbe1eddcadbb790",
 "records/CH03_BLIND_SURFACE_FINAL_ROOT_READ.json":"ee2157bcd845d105bc4470f6b117dd351555ad99b5d26258d8baab97a12e4804",
 "records/CH03_SECOND_BLIND_BLOCH_ROOT_READ.json":"70c887cc8d6358ac904df9ff6a4ef92a56cfea1b9149c5334c54dd45909904a2",
 "records/derivations/ch03_surface_global_reduction_precomparison_exposure_receipt_2026-12-05.json":"33f5c94a9edc4d1f71f9c17db45658caacea557d9ecd3c40c2b2a4ad0513630c",
 "records/derivations/ch03_bloch_second_blind_guletskii_case1_final_manifest.json":"e46ec16af59d32d10d7b49b960e07d33b50536140464213aa17d2dea074bee92",
 "records/CH03_KS_COVER_SPREAD_ROOT_REVIEW.json":"7643988fc449cd15b8037a5a6e7d5925be38f07ede4273faa376ddee680a83e8",
 "records/CH03_GULETSKII_CASE1_ROOT_COMPARISON.json":"1cfb7cc7e0c171522801e52bffb536d64da623c0db88860aa18cf5977aca3671",
 "records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json":"07bda67e5839598f93217e502c71ddfdb4bedf7179cf638293a20dda22ae82f9",
}
DOCS=("REPORT.md","DECISIVE_STEPS.md","TOME_PLAN.md","PROGRESS_LEDGER.md","records/HOW_THE_RUN_WORKED.md")

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def path(s):
    p=Path(s)
    return p if p.is_absolute() else R/p
def rel(p):
    try:return str(p.relative_to(R))
    except ValueError:return str(p)
def read_json(p):return json.loads(p.read_text())
def atomic(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    q=p.with_name(p.name+".tmp")
    with q.open("w",encoding="utf-8",newline="") as f:f.write(s)
    os.replace(q,p)
def dump_new(p,value):
    assert not p.exists(),str(p)
    atomic(p,json.dumps(value,ensure_ascii=False,indent=2)+"\n")
def receipt(p):
    p=path(p)
    return {"path":rel(p),"sha256":sha(p),"record":read_json(p)}
def parse_log(p):
    text=p.read_text(errors="replace")
    widths=[float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)",text)]
    return dict(horizontal_overflows=widths,
      horizontal_overflows_above_2pt=[x for x in widths if x>2],
      vertical_overflows=[float(x) for x in re.findall(r"Overfull \\vbox \(([\d.]+)pt too high\)",text)],
      missing_characters=[s for s in text.splitlines() if "Missing character:" in s],
      unresolved_references=[s for s in text.splitlines() if "undefined" in s.lower() and ("Reference" in s or "Citation" in s)])
def input_graph():
    seen={}
    def visit(p):
        p=p.resolve()
        if p in seen:return
        assert p.is_relative_to(R.resolve()),p
        text=p.read_text()
        seen[p]=text
        clean=re.sub(r"(?<!\\)%[^\n]*","",text)
        for name in re.findall(r"\\(?:input|include)\{([^}]+)\}",clean):
            q=R/name
            if not q.suffix:q=q.with_suffix(".tex")
            assert q.exists(),("missing input",q)
            visit(q)
    visit(R/"TOME.tex")
    return seen

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply",action="store_true",help="write checkpoint records after validating all supplied evidence")
    ap.add_argument("--build-report",required=True)
    ap.add_argument("--visual-review",required=True)
    ap.add_argument("--checker-log",required=True)
    ap.add_argument("--telegram-receipt",required=True)
    ap.add_argument("--accepted-telegram",default="003")
    ap.add_argument("--review-receipt",help="read-only: existing review08 if completed, otherwise review07")
    ap.add_argument("--ks-geometric-receipt",default="records/CH03_KS_COVER_SPREAD_ROOT_REVIEW.json",help="actual latest integration/comparison receipt; defaults to root's complete914-line review")
    ap.add_argument("--guletskii-receipt",default="records/CH03_GULETSKII_CASE1_ROOT_COMPARISON.json",help="actual latest root bounded-review/integration receipt")
    ap.add_argument("--surface-comparison-receipt",help="actual later exposed candidate-comparison receipt, if completed")
    ap.add_argument("--extra-receipt",action="append",default=[])
    args=ap.parse_args()
    now=datetime.now(timezone.utc).isoformat()
    target=R/"records/CHECKPOINT_12_CONSTRUCTION_STATE.json"
    intent=R/"records/CHECKPOINT_12_FINALIZATION_INTENT.json"
    outgoing=R/"TOME_II_B_checkpoint_12_out.md"
    assert not target.exists() and not outgoing.exists() and not intent.exists(),"Checkpoint12 already written or partial transaction needs inspection."

    for name,digest in PINNED.items():assert sha(R/name)==digest,("frozen receipt changed",name)
    csv.field_size_limit(10**8)
    rows=list(csv.DictReader((R/"INVENTORY.tsv").open(),delimiter="\t"))
    events=list(csv.DictReader((R/"CHECK_EVENTS.tsv").open(),delimiter="\t"))
    inherited=sum(x["provenance"].startswith("inherited") for x in events)
    current=sum(x["provenance"]=="current run" for x in events)
    assert (len(rows),inherited,current,len(events))==(9450,17924,411,18335)
    assert sha(R/"INVENTORY.tsv")==INVENTORY_SHA and sha(R/"CHECK_EVENTS.tsv")==EVENT_SHA
    admitted=R/"records/CH03_CHAPTER_ADMISSION.json"
    assert not admitted.exists(),"Chapter3 state has changed: prepare a new finalizer rather than silently changing this one."
    protected={str(p.relative_to(R)):sha(p) for p in [
      R/"INVENTORY.tsv",R/"CHECK_EVENTS.tsv",R/"LIBRARY_LINKS.tsv",
      R/"records/INVENTORY_AMENDMENTS.jsonl",R/"chapters/03_surface_zero_cycles.tex"
    ]}
    for pattern in ("CH03_CONSOLIDATED_*","CH03_EDITORIAL_*"):
        for p in (R/"records").glob(pattern):
            if p.is_file():protected[str(p.relative_to(R))]=sha(p)
    graph=input_graph()
    assert not any(p.name=="03_surface_zero_cycles.tex" for p in graph),"Global draft has been input."
    assert not any(p.name.startswith("04_") for p in graph),"This checkpoint is scoped to unfinished Chapter3."
    graph_hashes={rel(p):sha(p) for p in graph}
    findings=R/"chapters/00_ch03_new_findings.tex"
    findings_headings=re.findall(r"^\\(?:textbf|paragraph)\{([^}]*)\}",findings.read_text(),re.M)
    findings_group_heading="Corrections and additional arguments for known results."
    assert findings_headings.count(findings_group_heading)==1,"Expected the single findings grouping heading."
    count_findings=sum(heading!=findings_group_heading for heading in findings_headings)
    assert count_findings>=27,"The 22 editorial findings, two saturation findings, bounded trace correction and two geometric findings are required."
    assert any(p.name=="03_balanced_trace_correction.tex" for p in graph)
    assert "thm:ch03-ks-full-saturation" in (R/"chapters/03_kuga_satake_saturation.tex").read_text()
    assert any(p.name=="03_kuga_satake_saturation.tex" for p in graph)
    editorial=read_json(R/"records/CH03_EDITORIAL_INTEGRATION_RECEIPT.json")
    assert editorial["summary"]["anchors"]==42
    assert editorial["summary"]["idea_dispositions"]==17
    assert editorial["summary"]["new_idea_paragraphs"]==16
    assert editorial["summary"]["formal_and_proof_blocks_unchanged"]==173

    # These are actual receipts supplied by the coordinator, not generated inspection claims.
    buildpath=path(args.build_report);visualpath=path(args.visual_review)
    build=read_json(buildpath);visual=read_json(visualpath)
    assert set(EDITIONS)<=set(build)
    assert visual.get("reviewer") and visual.get("scope") and visual.get("inspected_utc")
    visual_by={Path(x["pdf"]).stem:x for x in visual["pdfs"]}
    assert set(visual_by)==set(EDITIONS)
    pdfs={};inspections=0
    for name in EDITIONS:
        pdf=R/(name+".pdf");log=R/(name+".log")
        v=visual_by[name]
        assert sha(pdf)==v["sha256"],("visual receipt does not match final PDF",name)
        for source in list(graph)+[R/"TOME_references.bib",R/"TOME_WITH_HIS_TEXT.tex",R/"tools/hislayer.sty"]:
            assert source.stat().st_mtime_ns<=pdf.stat().st_mtime_ns,("source newer than supplied final PDF",name,rel(source))
        info=subprocess.run(["pdfinfo",str(pdf)],check=True,text=True,capture_output=True).stdout
        page_count=int(re.search(r"^Pages:\s+(\d+)",info,re.M)[1])
        assert page_count==v["physical_pages"],name
        inspected=v["visually_inspected_physical_pages"]
        assert inspected and len(inspected)==len(set(inspected))
        assert all(isinstance(n,int) and 1<=n<=page_count for n in inspected)
        assert v.get("finding"),"Record the actual visual finding, including any limitation."
        actual=parse_log(log)
        for key,value in actual.items():assert build[name][key]==value,("build report/log mismatch",name,key)
        assert not actual["horizontal_overflows_above_2pt"]
        assert not actual["vertical_overflows"] and not actual["missing_characters"] and not actual["unresolved_references"]
        log_text=log.read_text(errors="replace")
        output=re.search(r"Output written on\s+"+re.escape(name)+r"\.pdf\s*\((\d+)\s+pages?,\s*(\d+)\s+bytes\)",log_text,re.S)
        assert output,("missing final LuaTeX output line",name)
        assert int(output[1])==page_count and int(output[2])==pdf.stat().st_size
        assert "LuaHBTeX" in log_text or "LuaTeX" in log_text
        pdfs[name]={"pages":page_count,"sha256":sha(pdf),"bytes":pdf.stat().st_size,
                   "log_sha256":sha(log),"visual_pages":inspected,"actual_visual_finding":v["finding"]}
        inspections+=len(inspected)
    if "unique_page_inspections" in visual:assert inspections==visual["unique_page_inspections"]
    checker=path(args.checker_log)
    assert checker.read_text().strip()=="complete","Actual mechanical checker has not completed."
    telegram=receipt(args.telegram_receipt)
    reviewpath=path(args.review_receipt) if args.review_receipt else (
       R/"records/PROGRESS_REVIEW_08.json" if (R/"records/PROGRESS_REVIEW_08.json").exists()
       else R/"records/PROGRESS_REVIEW_07.json")
    review=receipt(reviewpath)
    assert review["record"].get("review") in (7,8)
    # No scheduled review is synthesized and no movement counter is changed.
    latest={}
    for key,value in (("ks_geometric",args.ks_geometric_receipt),
                      ("guletskii",args.guletskii_receipt),
                      ("surface_candidate_comparison",args.surface_comparison_receipt)):
        latest[key]=receipt(value) if value else None
    extras=[receipt(x) for x in args.extra_receipt]
    geometric_status=("A later actual receipt is supplied; its exact comparison/integration scope is retained without a chapter admission."
                      if latest["ks_geometric"] else
                      "The914-line addendum was root-read, and its author was authorized to integrate it; no final integration is claimed without a supplied receipt.")
    guletskii_status=("Root's bounded trace-versus-point correction is integrated before the pending part; its supplied receipt retains the exact source/proof scope. No Bloch counterexample or whole-paper verdict is inferred."
                      if latest["guletskii"] else
                      "The bounded quintic audit is frozen; root reading/integration was active at preparation and no completed integration is claimed here.")
    surface_status=("A later exposed candidate-comparison receipt is supplied; it does not retroactively convert either strict failure or the306-line partial reconstruction into a blind global proof."
                    if latest["surface_candidate_comparison"] else
                    "The306-line precomparison reconstruction is frozen incomplete; subsequent candidate comparison remains pending in this checkpoint record.")
    source_evidence={p:{"sha256":h} for p,h in PINNED.items()}
    for key,r in latest.items():
        if r:source_evidence[r["path"]]={"sha256":r["sha256"]}
    for r in extras:source_evidence[r["path"]]={"sha256":r["sha256"]}
    state={
      "recorded_utc":now,"checkpoint_due_utc":DUE,"completion_status":"INCOMPLETE",
      "chapter3_admitted":False,"global_surface_in_current_PDFs":False,
      "global_surface_draft_sha256":sha(R/"chapters/03_surface_zero_cycles.tex"),
      "master_rows":9450,"inherited_events":17924,"current_events":411,
      "inventory_sha256":INVENTORY_SHA,"check_events_sha256":EVENT_SHA,
      "last_accepted_telegram":args.accepted_telegram,"telegram_listing_receipt":telegram,
      "pdfs":pdfs,"build_report":{"path":rel(buildpath),"sha256":sha(buildpath),"report":build},
      "visual_review":{"path":rel(visualpath),"sha256":sha(visualpath),"record":visual},
      "mechanical_checker":{"path":rel(checker),"sha256":sha(checker),"result":"complete; mechanical only"},
      "input_graph":graph_hashes,"editorial_integration":{
        "initial_findings":22,"root_saturation_findings":2,"root_bounded_trace_finding":1,"geometric_addendum_findings":2,"actual_current_findings_entries":count_findings,
        "new_IDEA_explanations":16,"existing_IDEA14_retained":True,"proof_anchors":42,
        "original_formal_and_proof_blocks_preserved_at_editorial_integration":173,
        "qualification":"This preservation is relative to that integration's pre-edit snapshot; later saturation/geometric additions are separately recorded."},
      "KS_saturation":"Full879-line supplement and591-line control program read by root; two distinct saturation methods and form comparison accepted at exact scope;16positive/11negative controls rerun, not a separately authored root program.",
      "KS_geometric_addendum":geometric_status,
      "local_obstruction":"All555lines of the primary audit were root-read; targeted local finite-presentation/base-flat applicability gates closed, not a strict global surface proof.",
      "strict_surface_attempts":"Two separate strict global attempts remain unsuccessful; failed reconstruction is neither a counterexample nor a located defect in another candidate.",
      "global_precomparison":"306lines frozen before candidate reading; localization/numerical specialization reconstructed, total diagonal coefficient nonvanishing not established.",
      "later_candidate_comparison":surface_status,
      "Guletskii_bounded_audit":guletskii_status,
      "Guletskii_scope":"Smooth quintic hasq=0,pg=4; balanced correspondence controls its trace cycle, not an individual generic point. This falsifies the general local Case1 implication, not Bloch's conjecture or the project-owned Quot argument.",
      "latest_optional_receipts":latest,"additional_receipts":extras,"source_evidence":source_evidence,
      "consolidated_packet":"Frozen and unapplied; later approved production deltas do not constitute master admission.",
      "last_substantive_review":review,"scheduled_review08_utc":REVIEW08_DUE,
      "review08_created_by_this_script":False,
      "consecutive_reviews_without_movement":review["record"].get("consecutive_reviews_without_movement"),
      "remaining_gate":"Complete actual global comparison and strict verification requirements; reconcile all new Chapter3 statements/known inputs/IDEAs/methods/backlinks with individual root judgments; finish both layouts and chapter admission before Chapter4.",
      "master_mutations":False,"new_mathematical_events":0}
    layout_text="\n".join(f"- {name}: {x['pages']}pages; SHA256 {x['sha256']}; {len(x['visual_pages'])} distinct inspected physical pages. Actual finding: {x['actual_visual_finding']}" for name,x in pdfs.items())
    report=f"""
## Checkpoint12 — current unfinished state

Recorded {now}; scheduled checkpoint {DUE}. The tome remains INCOMPLETE.
Chapters1 and2 are admitted; Chapter3 is not. The master remains9450rows,
with17924inherited and411current events, unchanged in bytes. The frozen
consolidation and editorial proposal packets remain historical evidence,
not mathematical admissions. The global surface draft is still outside
the recursively checked book input graph.

The approved editorial integration added the two-depth chapter opening,
22findings,16new IDEA explanations alongside the existing fourteenth
explanation,42proof-page anchors and three paired manuscript passages.
That pass preserved173original formal/proof blocks after removing only
its new anchors. Later additions comprise two saturation findings, the bounded
trace correction and two geometric findings; the
current findings file contains{count_findings}entries. Later mathematical
additions are distinct from the earlier preservation claim.

Root read the entire879-line full-Clifford supplement and591-line control
program, and reran its16positive/11negative controls. Both the spin-multiplicity
and invariant-bimodule/amplification methods are retained, together with the
full-module form comparison and actual two-slot cycle action. Finite controls
are not all-dimensional proofs and the rerun is not a new independent program.
The initial actual algebraic-input premise remains. {geometric_status}

The actual obstruction primary audit was read in all555lines. The finite-free
flatness argument, family determinant trace, arbitrary-base rank-one factors,
equivariant Quot presentation, actual fixed cotangent morphism and compatible
relative triangle close targeted local applicability gates at their stated
hypotheses. They do not prove the global surface conclusion. Both strict
global attempts remain unsuccessful. The later306-line precomparison derivation
reconstructed localization and numerical specialization but did not prove
nonvanishing of the complete diagonal coefficient. {surface_status}

The Guletskii audit isolates the trace-versus-single-point inference in
arXiv2512.12451v1, p15, Case1. Its smooth-quintic test hasq=0 andpg=4.
A balanced complete-intersection correspondence has a constant trace class
while its individual generic point retains cycle transcendence degree two.
The source's target-specific algebraicity premise is not supplied by that
test, so this is not a counterexample to Bloch's conjecture. The independent
project-owned Quot route is unaffected by this bounded diagnosis.
{guletskii_status}

### Actual build, checker and visual evidence

The finalizer did not run LuaLaTeX or view an image. It verified the supplied
build report against the actual TeX logs, PDF page/byte counts and final
PDF hashes, and consumed root's existing visual receipt:
{rel(visualpath)}. Its inspected-page lists are copied without inventing
additional inspection. Total inspected physical pages across editions:
{inspections}.
{layout_text}

The supplied checker log prints complete; that result is mechanical.
No master event or chapter admission follows. Review08 is scheduled separately
for21:15UTC; this finalizer does not create it or alter its movement counter.
The latest existing review supplied is review{review['record']['review']}.
"""
    decisive=f"""
## {now} — checkpoint12 proof boundaries

The substantive local movement is recorded in the root saturation comparison
and the actual obstruction primary-audit reading. Two strict surface failures
remain unchanged. The306-line precomparison global derivation does not establish
the total coefficient's nonvanishing. The quintic counterexample separates a
trace relation from an individual generic point and is confined to that local
source inference. No numerical control, exposed internal audit, editorial
integration or mechanical checker pass is relabelled as a strict global reproof.
"""
    plan=f"""
## {now} — checkpoint12 gate

Chapter3 remains unadmitted and the global surface draft remains uninput.
Editorial integration and the root's saturation production are recorded.
{geometric_status}
{surface_status}
Complete source-specific reconciliation and the mathematical gate before
Chapter4. Review08 at21:15UTC is handled separately by root.
"""
    ledger=f"""
## {now} — checkpoint12 preparation

Timed checkpoint, not a substantive review. Master9450rows and17924+411events
remain byte-preserved. The actual build and visual evidence are recorded in
CHECKPOINT_12_CONSTRUCTION_STATE.json. Review08 is neither synthesized nor
counted by this finalizer; no movement counter is reset.
"""
    how=f"""
## {now} — retaining exposure and editorial chronology

The22-entry editorial packet was integrated only after root's explicit review,
with anchors inserted first and exact original mathematical blocks compared.
The KS saturation supplement had a distinct statement-first origin, followed
by root's disclosed exposed comparison; the later geometric addendum received
a separate authorized integration exposure receipt. The two strict global
surface failures and the later306-line partial reconstruction remain separately
frozen. Guletskii's point/trace audit began after a disclosed diagnostic hint;
its quintic refinement is not called a blind discovery. This checkpoint imports
actual build/visual receipts and creates no retrospective proof or viewing event.
"""
    telegram_text=f"""# TOME II B — checkpoint12 outgoing telegram

Status: INCOMPLETE. Chapters1 and2 admitted; Chapter3 remains the writing/admission
gate. Work continues after this timed checkpoint. Latest accepted incoming
telegram: {args.accepted_telegram}; exact listing receipt: {telegram['path']}.

Masters remain9450rows,17924inherited events and411current events, byte-identical.
The frozen consolidation packet is unapplied. The global surface draft is
outside both current PDF input graphs, and no global Bloch theorem is admitted.

The approved editorial production now includes the two-depth opening,22findings,
16new IDEA explanations plus the preserved existing fourteenth,42proof anchors,
the credited Beauville–Voisin mechanism, the explicit pending surface route,
and three exact paired reader passages. The editorial pass preserved173original
formal/proof blocks. Root separately added two saturation findings and the bounded trace correction; actual
current findings count:{count_findings}.

The full KS saturation/control comparison is complete at the recorded scope:
both distinct methods, full-form comparison and actual cycle conversion are
retained. Root read879supplement lines and591control-program lines, then reran
16positive/11negative finite controls. No initial algebraic-cycle existence
premise is removed. {geometric_status}

The555-line actual-obstruction primary audit closes its stated local applicability
gates. Both strict surface-main attempts remain unsuccessful. The306-line frozen
precomparison reconstruction does not prove the full diagonal coefficient
nonzero. {surface_status}

A bounded audit of Guletskii arXiv2512.12451v1 p15 Case1 separates the trace
zero-cycle from a single generic point. The smooth-quintic construction has
q=0,pg=4 and a balanced correspondence with constant trace but a generic point
of cycle transcendence degree two. It refutes the general local implication,
not Bloch's conjecture or the separate Quot proof. {guletskii_status}

Actual final PDFs and source evidence are pinned in CHECKPOINT_12_CONSTRUCTION_STATE.json.
{layout_text}
Visual scope is exactly the supplied root receipt; no image inspection was
performed or invented by this finalizer. Mechanical complete is not mathematical
completion. Review08 is separately due21:15UTC.

Remaining work: final global comparison/verification, exact Chapter3 occurrence,
known-input, distinct-method and library joins for the new additions, then
chapter admission. No Chapter4 drafting has begun. Still useful documentary
material: original bodies14/018,14/023,14/119,14/125,14/130; work does not wait
for a reply.
"""
    summary={"mode":"apply" if args.apply else "validate-only","recorded_utc":now,
        "pdfs":{k:{"pages":v["pages"],"sha256":v["sha256"]} for k,v in pdfs.items()},
        "visual_pages":inspections,"master_rows":9450,"events":18335,
        "chapter3_admitted":False,"global_surface_input":False,
        "scheduled_review_created":False,"current_findings":count_findings}
    if not args.apply:
        print(json.dumps(summary,indent=2));return

    marker="## Checkpoint12 — current unfinished state"
    assert marker not in (R/"REPORT.md").read_text()
    history=R/"records/HISTORY_BEFORE_CHECKPOINT12_FINALIZATION"
    assert not history.exists();history.mkdir()
    histories={}
    for name in DOCS:
        source=R/name;dest=history/name;dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(source.read_bytes());histories[name]=sha(source)
    dump_new(intent,{"at_utc":now,"history":rel(history),"before_documents":histories,
       "protected":protected,"input_graph":graph_hashes,
       "actual_receipts":{"build":rel(buildpath),"visual":rel(visualpath),"checker":rel(checker)},
       "no_build_or_visual_execution":True})
    for name,addition in zip(DOCS,(report,decisive,plan,ledger,how)):
        atomic(R/name,(R/name).read_text()+addition)
    assert (R/"REPORT.md").read_text().splitlines()[0]=="INCOMPLETE"
    assert not outgoing.exists();atomic(outgoing,telegram_text)
    for name,digest in protected.items():assert sha(R/name)==digest,name
    for name,digest in graph_hashes.items():assert sha(R/name)==digest,name
    state["finalizer_code_sha256"]=sha(Path(__file__))
    state["before_document_hashes"]=histories
    state["after_document_hashes"]={name:sha(R/name) for name in DOCS}
    state["outgoing_telegram_sha256"]=sha(outgoing)
    dump_new(target,state)
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()

