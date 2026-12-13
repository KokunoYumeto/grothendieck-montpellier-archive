"""Bind the five actually printed and checked statements, preserving received history."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import re

A = Path(__file__).resolve().parents[1]
R = A / "records/C5_root/f61"
IDENTITY = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root"
SOURCE_IDENTITY = IDENTITY.rsplit(" / ", 1)[0] + " / a_source_map"
FRESH_IDENTITY = IDENTITY.rsplit(" / ", 1)[0] + " / a_fresh"
LABELS = ["lem:aq-affine-congruence", "thm:aq-f61-order-nine",
          "lem:aq-orientation-determinant", "thm:aq-f61-inflation",
          "lem:aq-average-normalization"]

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def load(rel):
    return json.loads((A / rel).read_text())

def new_json(path, data):
    with path.open("x") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

def tsv_text(header, rows):
    out = io.StringIO(newline="")
    w = csv.DictWriter(out, fieldnames=header, delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()

inventory = A / "INVENTORY.tsv"
assert sha(inventory) == "b2120e8efab930ae3e963dc1bac373dab26dca5983a986260b037f16de3c931e"
with inventory.open(newline="") as f:
    reader = csv.DictReader(f, delimiter="\t")
    header = reader.fieldnames
    rows = list(reader)
assert len(rows) == 10427
assert all(not r["status"] for r in rows)
before = {r["row_id"]: dict(r) for r in rows}
proposal = load("records/C5_workers/a_source_map/f61_monograph_review/F61_INVENTORY_BINDING_PROPOSAL.json")
native = next(r for r in rows if r["row_id"] == proposal["row_id"])
assert native == proposal["before_exact_fields"]
source = A / "chapters/01_arithmetic_quotient.tex"
assert sha(source) == "5d0d641b83cad04150d83bec660ae8499a4357c4b853e59fa96d344caeb37fcc"
tex = source.read_text()
pattern = re.compile(r"\\begin\{(lemma|theorem)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}", re.S)
blocks = {m.group(3): {"kind": m.group(1), "title": m.group(2),
                       "statement": m.group(0), "start_line": tex[:m.start()].count("\n") + 1}
          for m in pattern.finditer(tex)}
assert set(blocks) == set(LABELS)
assert blocks[LABELS[3]]["statement"] == proposal["mathematical_correspondence"]["complete_numbered_environment_exact"]
audit_path = A / "records/C5_A_build/REVIEW_attempt5_review1/AUDIT.json"
assert sha(audit_path) == "b91521a6d2c8b5bdb8c8f7df0256eaf1e0f7222ae9dcfd5de5e008fb30df46d3"
audit = json.loads(audit_path.read_text())
assert audit["automated_geometry_navigation_pass"] and not audit["blocking_findings"]
bindings = {}
for edition, detail in audit["editions"].items():
    assert sha(detail["aux_path"]) == detail["aux_sha256"]
    aux = Path(detail["aux_path"]).read_text()
    bindings[edition] = {}
    for label in LABELS:
        m = re.search(r"\\newlabel\{" + re.escape(label) + r"\}\{\{([^{}]+)\}\{([^{}]+)\}", aux)
        assert m, label
        assert label + ":proof" in aux
        bindings[edition][label] = {"theorem_number": m.group(1), "printed_page": m.group(2)}
assert bindings["TOME"] == bindings["TOME_WITH_HIS_TEXT"]
now = datetime.now(timezone.utc).isoformat()
events = []
evidence = {}

def add(label, rel, date_key, who, kind, scope, outcome="PASS", procedure=None):
    path = A / rel
    record = json.loads(path.read_text())
    date = record[date_key]
    evidence[rel] = {"sha256": sha(path), "event_time_field": date_key, "actual_date": date}
    check_id = "C5-A-" + hashlib.sha256((label + "|" + rel + "|" + kind).encode()).hexdigest()[:20]
    if procedure:
        scope += " Connected procedure: " + procedure + "; target bindings do not multiply its procedure count."
    events.append(dict(statement_id=label, date=date, who=who, type=kind,
                       outcome=outcome, scope=scope, record=rel, check_id=check_id))

rootbase = "records/C5_root/f61/"
workerbase = "records/C5_workers/"
add(LABELS[1], rootbase + "ROOT_FRESH_FREEZE_01.json", "at_utc", IDENTITY,
    "independent re-proof", "Complete 230-line order-nine proof frozen before inherited target-I proof/code comparison; declared statement and standard-method exposures remain part of its record.", procedure="C5-A-F61-ROOT-I")
add(LABELS[1], workerbase + "a_source_map/f61_root_I_review/NONWRITER_REVIEW.json", "sealed_at_utc", SOURCE_IDENTITY,
    "targeted proof check", "Complete nonwriter review of root's target-I argument and separately implemented source-aware replay; no new independent reconstruction.")
for label in [LABELS[1], LABELS[3]]:
    add(label, workerbase + "a_fresh/f61/F61_FREEZE_MANIFEST.json", "frozen_utc", FRESH_IDENTITY,
        "independent re-proof", "Complete target derivation frozen before inherited target proof comparison, at the exact declared classical interfaces and exposure baseline.", procedure="C5-A-F61-FRESH-P1")
    add(label, workerbase + "a_source_map/f61_fresh_first_review/NONWRITER_REVIEW.json", "sealed_utc", SOURCE_IDENTITY,
        "targeted proof check", "Complete source-aware review of frozen I and II before inherited target-II proof comparison; standard interfaces checked separately.")
for label in LABELS[:4]:
    add(label, rootbase + "ROOT_FIRST_REVIEW_II.json", "recorded_at_utc", IDENTITY,
        "targeted proof check", "Root read the entire 726-line derivation, 81-line appendix and 368-line verifier; this event checks the named statement as a component of the whole argument, not an additional fresh procedure.")
    add(label, rootbase + "ROOT_FRESH_WORKER_CONTROL_REPLAY.json", "finished_utc", IDENTITY,
        "computation or formal certificate", "Actual root replay of the same frozen program: 506424 assertions and ten expected negative controls across the shared packet; finite identities and sign models, not enumeration of the full group or formal proof-assistant certification.")
    add(label, workerbase + "a_source_map/f61_monograph_review/NONWRITER_REVIEW.json", "completed_at_utc", SOURCE_IDENTITY,
        "targeted proof check", "Complete source-aware monograph and source-credit review, including the eight-to-twenty-two coordinate bridge; no new independent procedure or whole-chapter admission.")
for label in LABELS[:2]:
    add(label, rootbase + "ROOT_AFFINE_FULL_CHAIN_CHECK.json", "completed_at_utc", IDENTITY,
        "computation or formal certificate", "Root's separate 42-edge implementation, source-aware after worker proof exposure: 187 exact assertions, all six integral affine certificates and six rejected wrong constants. No additional blind proof credit.")
add(LABELS[4], workerbase + "a_source_map/f61_monograph_review/NORMALIZATION_SUPPLEMENT.json", "completed_at_utc", SOURCE_IDENTITY,
    "targeted proof check", "Complete check of the newly printed renormalization lemma and proof, source normalization limits, corrected abstract and separate AI bibliographic credit.")

event_header = ["statement_id", "date", "who", "type", "outcome", "scope", "record", "check_id"]
with (A / "CHECK_EVENTS.tsv").open(newline="") as f:
    old_events = list(csv.DictReader(f, delimiter="\t"))
assert not old_events
assert len({e["check_id"] for e in events}) == len(events)
allowed = {"targeted proof check", "independent re-proof", "computation or formal certificate",
           "used and rechecked in this run", "carried as background without fault found",
           "refuted, with the refined statement's id"}
assert all(e["type"] in allowed and "TOME_III_A" in e["who"] for e in events)
changed = []
for label in LABELS:
    block = blocks[label]
    if label == LABELS[3]:
        row = native
    else:
        sid = "C5:TOME_III_A:" + label
        rid = "A-" + hashlib.sha256(sid.encode()).hexdigest()[:20]
        assert rid not in before
        row = {k: "" for k in header}
        row.update(row_id=rid, source="this run", source_locator="chapters/01_arithmetic_quotient.tex:" + str(block["start_line"]),
                   source_id=sid, id_namespace="c5_result", kind=block["kind"], inherited_check_count="0",
                   source_statement=block["statement"],
                   source_classification_as_received=json.dumps({"created_in_run": "SERIES_BOOK_III_C5", "created_at_utc": now,
                         "meaning": "New inventory identity for an actually printed statement; no mathematical-priority claim."}, ensure_ascii=False),
                   checks=json.dumps({"inherited_recorded_events": [], "inherited_other_check_metadata": [], "this_run": []}))
        rows.append(row)
    check_history = json.loads(row["checks"])
    assert check_history["this_run"] == []
    check_history["this_run"] = [dict(e) for e in events if e["statement_id"] == label]
    assert check_history["this_run"]
    row.update(statement=block["statement"], place="chapters/01_arithmetic_quotient.tex", printed_label=label,
               status="proved", checks=json.dumps(check_history, ensure_ascii=False, separators=(",", ":")),
               credited_to="Human statement and method inputs: Ribes; Ribes and Steinberg; Nakamura and Schneps; Lochak and Schneps; Milne, only at the statement-specific locators in PROVENANCE.tsv. Earlier AI inputs are credited separately.",
               origin="Tier (d): explicit compound statement proved from the cited human interfaces and displayed exact algebra. Inherited AI origin and this run's reconstruction history are distinct from human provenance; no novelty claim.",
               formal_or_ai_check="Complete proof plus named source-aware reviews and exact controls in this_run; no formal proof assistant or human certification. One fresh connected procedure covers targets I and II; root separately reconstructed I.",
               human_expert_review="No human expert review recorded.", processing_state="incorporated with complete checked proof at the displayed scope",
               publication_boundary="Current partial tome draft; chapter and whole-tome admission gates remain incomplete.")
    if label == LABELS[3]:
        row["reason"] = "The complete continuous cochain proves precisely the received normalized cup-plus-Bockstein inflation assertion on the full group; it does not settle the entire relative quotient or all odd classes."
        row["statement_faithfulness"] = "Exact native F61 assertion, with the received Bockstein notation identified at the stated paired character normalization; original source_statement and received classification retained verbatim."
    elif label == LABELS[1]:
        row["reason"] = "The exact two-cycle and zero-exponent hexagon identities imply the universal order-nine winding congruence without an automorphism hypothesis. The received December 4 AI result is retained as prior credit."
        row["statement_faithfulness"] = "New inventory identity after recorded bounded searches found no dedicated occurrence; not a new-priority claim or a second native F61 gap settlement."
    elif label == LABELS[0]:
        row["reason"] = "Six displayed integral affine certificates retain the multiplier and prove the stronger congruence for every allowed profinite parameter."
        row["statement_faithfulness"] = "The full commutator and exact cycle hypotheses, finite-image condition and affine multiplier are retained exactly in the printed statement."
    elif label == LABELS[2]:
        row["reason"] = "The explicit cyclic-cover presentation and central class-two quotient give the determinant at the required coefficient prime from the full-group peripheral action."
        row["statement_faithfulness"] = "The statement covers the full group and the specified two-dimensional quotient; no unproved arithmetic pairing identification is substituted."
    else:
        row["reason"] = "An exact substitution proves the correction of the earlier averaged coordinate for every parameter, and its reduction; no tangential Kummer identification is inferred."
        row["statement_faithfulness"] = "The literal old coordinate is cited separately, and the parameter-dependent correction is explicit; a prior record is not silently rewritten."
    changed.append({"row_id": row["row_id"], "label": label, **bindings["TOME"][label],
                    "kind": block["kind"], "events": len(check_history["this_run"]), "tier": "d"})

assert len(rows) == 10431
for r in rows:
    if r["row_id"] in before:
        old = before[r["row_id"]]
        if r["row_id"] != native["row_id"]:
            assert r == old
        else:
            for key in ["row_id", "source_id", "source", "source_locator", "source_statement", "source_classification_as_received", "inherited_check_count"]:
                assert r[key] == old[key]
            for key in ["inherited_recorded_events", "inherited_other_check_metadata"]:
                assert json.loads(r["checks"])[key] == json.loads(old["checks"])[key]
assert sum(r["status"] == "proved" for r in rows) == 5
assert sum(not r["status"] for r in rows) == 10426
before_files = {name: sha(A / name) for name in ["INVENTORY.tsv", "CHECK_EVENTS.tsv"]}
new_json(R / "FIRST_REGISTRY_NATIVE_BEFORE.json", proposal["before_exact_fields"])
for name, data in [("INVENTORY.tsv", tsv_text(header, rows)), ("CHECK_EVENTS.tsv", tsv_text(event_header, events))]:
    temp = A / (name + ".c5-first-new")
    with temp.open("x") as f:
        f.write(data)
    temp.replace(A / name)
receipt = {"at_utc": now, "identity": IDENTITY, "source_sha256": sha(source),
           "audit_sha256": sha(audit_path), "compiled_bindings": bindings,
           "changed_or_added_rows": changed, "native_rows_settled": 1,
           "new_inventory_identities": 4, "native_rows_unchanged": 10426,
           "inventory_rows": len(rows), "proved_printed_blocks": 5,
           "unassessed_rows": 10426, "check_event_rows": len(events),
           "independent_procedures": {"C5-A-F61-ROOT-I": [LABELS[1]], "C5-A-F61-FRESH-P1": [LABELS[1], LABELS[3]]},
           "no_five_native_gap_closures_claimed": True, "tier_counts_printed_scope": {"a": 0, "b": 0, "c": 0, "d": 5},
           "evidence": evidence, "files_before": before_files,
           "files_after": {name: sha(A / name) for name in before_files},
           "provenance_and_literature_companion_binding": "Prepared by the nonwriter and integrated by a separate guarded companion receipt.",
           "no_results_library_number_invented": True, "chapter_admission": False,
           "whole_tome_complete": False, "first_progress_review_due_utc": "2026-12-12T14:23:18.167396+00:00"}
new_json(R / "FIRST_ARITHMETIC_REGISTRY_BINDING.json", receipt)
with (A / "PROGRESS_LEDGER.md").open("a") as f:
    f.write("\n\n## " + now + ": first checked arithmetic section integrated\n\n"
            "The section is printed with five checked statement blocks and their actual compiled labels/numbers. "
            "The native F61 inflation entry is decided at its exact received scope; four auxiliary identities "
            "are added without new-priority claims. The inventory now has 10,431 rows: five proved and "
            "10,426 still unassessed. The exact proof events are now in CHECK_EVENTS.tsv, with two connected "
            "fresh procedures (root's target I, and the worker's joint I–II argument), not one procedure per "
            "computation assertion or per review. This is section integration and an actual native entry decision. "
            "It is not chapter admission, closure of the relative abelian question, or five native gap closures. "
            "The first timed A progress review remains due at 14:23:18.167396 UTC. Exact bindings and historical "
            "preservation checks: records/C5_root/f61/FIRST_ARITHMETIC_REGISTRY_BINDING.json.\n")
print(json.dumps({"at_utc": now, "receipt": str(R / "FIRST_ARITHMETIC_REGISTRY_BINDING.json"),
                  "sha256": sha(R / "FIRST_ARITHMETIC_REGISTRY_BINDING.json"),
                  "rows": len(rows), "events": len(events), "bindings": changed}, indent=2))
