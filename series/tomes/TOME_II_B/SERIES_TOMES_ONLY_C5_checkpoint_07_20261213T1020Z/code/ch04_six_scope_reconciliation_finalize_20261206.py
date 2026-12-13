#!/usr/bin/env python3
"""Finalize the six-row documentary source scope, preserving earlier audit versions."""
from pathlib import Path
import ast
import csv
import datetime
import hashlib
import io
import json

WORK = Path("/workspace/scratch/5bf771930fc0")
ROOT = WORK / "TOME_II_B"
OUT = ROOT / "records/source_audits/ch04_six_scope_20261206"
REC = ROOT / "records/SOURCE_RECORDS/index_reconciliation.jsonl"
INV = ROOT / "INVENTORY.tsv"
SOURCE = WORK / "source/index/ENTRIES_TOME.tsv"
V1 = OUT / "SOURCE_SCOPE_REPORT_V1.md"
EXPECTED = {
    SOURCE: "a4c18b91dca2fb53c33f30d7f3103df39e55bf2f1d6f237456e7cdaf7c0072e8",
    REC: "665b057a6f5fdfa44d55d5965fcde70b9d27998de6ffb2b046c46e2252133484",
    INV: "f01ea771f4230bced0ba7c46b115e1980e1ba91147eb1366f76c2e36f90c9d87",
    V1: "86ba3d2e9e9a0ab5b9ab912c71cc8f53b74cba482db5cb73771cbc6eb4c40f0b",
}
HISTORICAL = [
    (ROOT / "code/ch04_s345_master_review_v3_decisions_20261206.py",
     "babe0a9d27317ea34e0d1dca09ba7be61ef19c4112267d29a50a84d2a6e53cf3"),
    (ROOT / "code/ch04_s345_master_review_v3_decisions_postreview_20261206.py",
     "3ae752aa1d2eadd660050d0f478fdf3bd54cf8f0d938a36bfe5b3090dc85f3be"),
]
NUMBERS = {"IDX-00953":15,"IDX-00963":25,"IDX-00965":27,"IDX-00966":28,"IDX-00967":29,"IDX-00968":30}
records = json.loads((OUT / "SIX_SOURCE_RECORDS_EXACT.json").read_text())
targets = {x["index"]: x for x in records}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def encode(value):
    return (json.dumps(value,ensure_ascii=False,indent=2)+"\n").encode("utf-8")

def save(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError("Refusing to overwrite audit bytes: "+str(path))
    else:
        with path.open("xb") as stream:
            stream.write(data)
    if path.read_bytes()!=data:
        raise RuntimeError("Physical readback mismatch: "+str(path))
    return {"path":str(path),"bytes":len(data),"sha256":sha(data)}

inputs = {}
for path,expected in EXPECTED.items():
    data=path.read_bytes()
    if sha(data)!=expected:
        raise RuntimeError("Input hash changed: "+str(path))
    inputs[str(path)]={"bytes":len(data),"sha256":expected}
rec_raw=REC.read_bytes()
rec_rows={}
offset=0
for number,line in enumerate(rec_raw.splitlines(keepends=True),1):
    row=json.loads(line)
    key=row.get("row_id")
    if key in targets:
        rec_rows[key]={
            "source_file":str(REC),"source_file_sha256":sha(rec_raw),
            "physical_lines_inclusive":[number,number],
            "byte_interval_zero_based_half_open":[offset,offset+len(line)],
            "raw_record_sha256":sha(line),"record":row,
            "saved_raw_record":save(OUT/"excerpts"/(key+"_reconciliation_raw.jsonl"),line),
        }
    offset+=len(line)
assert set(rec_rows)==set(targets)

inv_raw=INV.read_bytes()
inv_lines=inv_raw.splitlines(keepends=True)
inv_offsets=[0]
for line in inv_lines:
    inv_offsets.append(inv_offsets[-1]+len(line))
reader=csv.DictReader(io.StringIO(inv_raw.decode("utf-8"),newline=""),delimiter="\t")
last=reader.line_num
master_rows={}
for row in reader:
    start=last+1
    end=reader.line_num
    last=end
    key=row.get("row_id")
    if key in targets:
        raw_row=inv_raw[inv_offsets[start-1]:inv_offsets[end]]
        master_rows[key]={
            "source_file":str(INV),"source_file_sha256":sha(inv_raw),
            "physical_lines_inclusive":[start,end],
            "byte_interval_zero_based_half_open":[inv_offsets[start-1],inv_offsets[end]],
            "raw_record_sha256":sha(raw_row),"record":row,
            "saved_raw_record":save(OUT/"excerpts"/(key+"_master_raw.tsv"),raw_row),
        }
assert set(master_rows)==set(targets)

comparisons=[]
for key,source in targets.items():
    rec=rec_rows[key]["record"]
    master=master_rows[key]["record"]
    witness=source["row"]["text"]
    assert rec["statements_as_supplied"]=={"index_text":witness}
    assert master["statement"]==witness
    assert rec["eid"]==master["source_id"]==source["row"]["eid"]
    assert rec["library_clean"] is None
    assert rec["library_number_record"]=={}
    assert rec["inherited_volume_rows"]==[]
    assert rec["inherited_check_event_ids"]==[]
    assert rec["statement_locator_resolution"]["paths"]==[]
    assert rec["proof_locator_resolution"]["locator"]==""
    comparisons.append({
        "unit":source["unit"],"index":key,"claim":source["claim"],
        "complete_source_witness":source,
        "reconciliation":rec_rows[key],"current_master":master_rows[key],
        "literal_equality_checks":{
            "reconciliation_index_text_equals_supplied_index_text":True,
            "master_statement_equals_supplied_index_text":True,
            "eid_and_master_source_id_equal":True,
        },
        "cleanup_layers":{
            "statements_as_supplied_keys":list(rec["statements_as_supplied"]),
            "separate_cleaned_statement_supplied":False,
            "separate_before_cleanup_statement_supplied":False,
            "library_clean":None,"library_number_record":{},
            "reason":"The only supplied statement layer is index_text. No alternate cleanup field or library unit is joined to this exact record.",
        },
        "enclosing_record_boundary":{
            "characters":source["decoded_text_characters"],
            "mathematical_statement_complete":source["mathematical_statement_field_complete"],
            "metadata_clipped":source["incomplete_tail_field"] is not None,
            "original_DOSSIER_continuation_supplied":False,
            "recorded_original_line_range":[rec["statement_locator_resolution"]["first_line"],rec["statement_locator_resolution"]["last_line"]],
        },
        "fault_and_history_policy":"Preserve source fault notes, source historical statuses, current master status/checks/credit/reason, and the absence of a certain inherited event join. This audit applies no placement."
    })
comparison_receipt=save(OUT/"SIX_RECONCILIATION_MASTER_COMPARISON_V2.json",encode(comparisons))

history=[]
for path,expected in HISTORICAL:
    raw=path.read_bytes()
    assert sha(raw)==expected
    text=raw.decode("utf-8")
    tree=ast.parse(text)
    found={}
    for node in ast.walk(tree):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=="decision" and node.args and isinstance(node.args[0],ast.Constant):
            number=node.args[0].value
            if number in NUMBERS.values():
                found[number]={"physical_lines_inclusive":[node.lineno,node.end_lineno],
                               "exact_source_segment":ast.get_source_segment(text,node)}
    assert set(found)==set(NUMBERS.values())
    history.append({"path":str(path),"bytes":len(raw),"sha256":expected,
                    "six_unchanged_historical_decisions":{key:found[number] for key,number in NUMBERS.items()}})
history_receipt=save(OUT/"HISTORICAL_DECISION_BOUNDARIES_UNCHANGED.json",encode(history))

old=V1.read_text()
old_section="""## Cleanup layers still distinct

The six source-index witnesses contain fate, present_status, prior_present_status and prior_computation. Those fields have been preserved and read. They are historical source-audit layers; they are not automatically identical to the separate TOME cleanup fields statement_before_cleanup or a current master statement.

At this report version, the working TOME symlink still has no restored target, and no known master-witness/reconciliation filename was found in the surviving workspace. The exact cleaned/before-cleanup TOME comparison is therefore pending the restored metadata locator. This version does not claim that comparison complete and does not infer a missing original tail from a narrower cleaned statement.
"""
new_section="""## Cleanup and current-master comparison: complete

The restored file records/SOURCE_RECORDS/index_reconciliation.jsonl contains an exact record for each of the six targets. Each statements_as_supplied dictionary has exactly one key, index_text, whose value equals the full supplied source-index text. Each library_clean value is null, library_number_record is empty, inherited_volume_rows is empty, and inherited_check_event_ids is empty. There is no separate cleaned statement or before-cleanup statement supplied for any of these six records. This is an evidenced absence, not an unresolved guess about a lost join.

Each current INVENTORY.tsv statement is literally equal to that same index_text. The exact current master rows, including status, checks, credit and reason, have been extracted unchanged. No row has been reclassified. In particular, lack of a certain inherited check-event join remains a documentary limitation, not a claim that the mathematics has never been checked.

The source fields fate, present_status, prior_present_status and prior_computation remain distinct historical source-audit layers. Their prior/current wording is preserved above; these fields have not been relabeled as TOME cleanup statements.

For all six original statement locators, the restored reconciliation records first_line and last_line, an empty resolved-path list, and the resolution 'original path not supplied under this exact origin'. The proof locator is empty and its resolution is 'no locator supplied'. Thus the numerical suffixes are explicitly represented as claimed original line ranges in supplied metadata, but the original JSON bytes and actual line contents cannot be independently checked because that file is absent.
"""
assert old_section in old
report=old.replace("# Six Chapter 4 source scopes: supplied-witness audit",
                   "# Six Chapter 4 source scopes: final supplied-witness and reconciliation audit",1)
report=report.replace(old_section,new_section,1)
report=report.replace(
    "The original file is absent, so the unit and accuracy of its numerical suffix cannot be independently checked from that file.",
    "The restored reconciliation labels this numerical suffix as first_line/last_line. The original file is absent, so the actual line contents and boundaries cannot be independently checked from that file.")
append=[
    "",
    "## Exact restored reconciliation and master locators",
    "",
    "- Reconciliation SHA256: "+EXPECTED[REC]+".",
    "- Current inventory SHA256: "+EXPECTED[INV]+".",
    "- Source-index SHA256 remains "+EXPECTED[SOURCE]+".",
    "",
    "| Unit / index | Reconciliation lines | Reconciliation bytes [start,end) | Current master lines | Current master bytes [start,end) |",
    "|---|---|---|---|---|",
]
for c in comparisons:
    r=c["reconciliation"];m=c["current_master"]
    append.append(f"| {c['unit']} / {c['index']} | {r['physical_lines_inclusive']} | {r['byte_interval_zero_based_half_open']} | {m['physical_lines_inclusive']} | {m['byte_interval_zero_based_half_open']} |")
append += [
    "",
    "The complete records and exact raw excerpts are in SIX_RECONCILIATION_MASTER_COMPARISON_V2.json and its linked excerpt files. Every equality stated here was checked on the actual decoded strings, in addition to hashing the physical inputs.",
    "",
    "## Correction of earlier provisional scope wording",
    "",
    "The earlier original and post-review 53-decision programs are preserved unchanged. Their six exact decision-call segments and original line ranges are copied into HISTORICAL_DECISION_BOUNDARIES_UNCHANGED.json. This audit neither rewrites those old records nor creates a replacement historical proof event.",
    "",
    "The corrected present classification is:",
    "",
    "- U0149, U0159, U0161, U0162 and U0164: the mathematical statement field is complete; the enclosing modern audit/index excerpt is clipped at 4,000 characters in later metadata; the cited original DOSSIER continuation is not supplied.",
    "- U0163: the supplied 3,809-character modern audit/index field list closes completely. It has no 4,000-character clipping residual. The cited primary manuscript/JSON origin remains unavailable as an independent source.",
    "",
    "Earlier generic references to a 'missing tail' must not be used to suggest that these six mathematical statement fields are themselves cut off. Where earlier offline intakes could not certify missing hypotheses because only a decision summary was live, that provisional uncertainty is now replaced by the full supplied mathematical fields quoted above. Hypotheses genuinely absent from those complete fields remain absent: a complete field is not an excuse to invent a compatibility definition, a coefficient/projectivity condition or a dual reindexing convention.",
    "",
    "The six-dimensional example also has a specific provenance correction. The earlier offline response could only identify the non-Poincare qualification as a retained audit diagnosis. The physical source now shows that this qualification is already explicit in computation.inherited_record and prior_present_status. This resolves the provisional attribution boundary; it does not claim that manuscript scans have now been read.",
    "",
    "The old statements and their checks remain historical records. The new source-scope classification supersedes any broader inference from their shorthand but makes no automatic master admission, library merge or proof-event addition.",
    "",
    "## Final execution scope",
    "",
    "The write scope is limited to this worker's code and records/source_audits folder. Source files, canonical masters, production chapters, check-event files and library links remain unchanged. No root new-proof file was read. The audit reports source statements and documentary boundaries; it is not an independent mathematical proof or a comparison with the newly derived formulations.",
    "",
]
report_bytes=(report+"\n".join(append)).encode("utf-8")
report_receipt=save(OUT/"SOURCE_SCOPE_REPORT_V2.md",report_bytes)
for path,expected in EXPECTED.items():
    assert sha(path.read_bytes())==expected, "Read-only input changed during audit: "+str(path)
for path,expected in HISTORICAL:
    assert sha(path.read_bytes())==expected, "Historical decision source changed"
final={
    "utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "report":report_receipt,"comparison":comparison_receipt,"preserved_history":history_receipt,
    "input_hashes":inputs,
    "six_complete_mathematical_statement_fields":True,
    "five_clipped_enclosing_metadata_excerpts":True,
    "complete_unclipped_supplied_record":"IDX-00967",
    "cleanup_comparison_complete":True,
    "separate_cleaned_or_before_cleanup_statement_supplied":False,
    "all_six_master_statements_literally_equal_supplied_source_index_text":True,
    "root_newproof_files_read":False,"new_proof_events":0,
    "source_mutations":0,"master_mutations":0,"production_mutations":0,
    "V1_preserved_sha256":EXPECTED[V1],
}
receipt_out=save(OUT/"SOURCE_SCOPE_REPORT_V2_RECEIPT.json",encode(final))
print(json.dumps({"report":report_receipt,"receipt":receipt_out,"comparison_sha256":comparison_receipt["sha256"],
                  "history_sha256":history_receipt["sha256"]},ensure_ascii=False))
