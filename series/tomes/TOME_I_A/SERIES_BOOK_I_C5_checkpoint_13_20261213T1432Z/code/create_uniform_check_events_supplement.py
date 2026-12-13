#!/usr/bin/env python3
"""Append an immutable uniform-presentations event supplement; do not rewrite history."""

import csv
import hashlib
import io
import json
import runpy
from datetime import datetime, timezone
from pathlib import Path


TOME = Path(__file__).resolve().parents[1]
RECORDS = TOME / "records"
BASELINE_HASHES = {
    "CURRENT_RUN_CHECK_EVENTS.tsv": "09d98e33ae524517b9af14b9f3066cd9dcbb67571e1d4837d0b4366e870a952c",
    "CURRENT_RUN_CHECK_EVENTS_README.md": "3f8eee0365be4af183e7d5525802a289dd1a0a55c0090d05b1e0ba11b26f572b",
    "CURRENT_RUN_CHECK_EVENTS_RECEIPT.json": "38a83a81dd439670321695862258b794c7eddf034163c9b00274ab704ea7c37d",
}
BUILDER_HASH = "67983b3e9f5bc56488a525b6aa3f814a4992772b19726c67858f8f4baa511e3a"
ROOT_RECEIPT_HASH = "18619b8d77e19227dccd004651cf083a43b4294856056c2cdf0c63414cf42655"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    original = {}
    for name, expected in BASELINE_HASHES.items():
        p = RECORDS / name
        data = p.read_bytes()
        assert sha(data) == expected, name
        original[p] = data
    builder_file = TOME / "code/consolidate_current_run_check_events.py"
    assert sha(builder_file.read_bytes()) == BUILDER_HASH
    # Load only the field/evidence helpers; do not run the original consolidation.
    module = runpy.run_path(str(builder_file), run_name="provisional_ledger_helpers")
    registration = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    b = module["Builder"](registration)
    schema = module["SCHEMA"]
    baseline = list(csv.DictReader(io.StringIO(original[RECORDS / "CURRENT_RUN_CHECK_EVENTS.tsv"].decode()), delimiter="\t"))
    assert len(baseline) == 358 and list(baseline[0]) == schema
    baseline_receipt = json.loads(original[RECORDS / "CURRENT_RUN_CHECK_EVENTS_RECEIPT.json"])

    root_path = "records/independent/UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json"
    assert sha(b.raw(root_path)) == ROOT_RECEIPT_HASH
    c = b.obj(root_path)
    freeze_path = "records/independent/UNIFORM_PRESENTATIONS_ISOLATED_REPROOF_FREEZE.json"
    assert sha(b.raw(freeze_path)) == c["freeze_receipt_sha256"]
    f = b.obj(freeze_path)
    control_path = c["control_receipt"]
    assert sha(b.raw(control_path)) == c["control_receipt_sha256"]
    control = b.obj(control_path)
    assert len(c["exact_rows"]) == 1
    rid = c["exact_rows"][0]
    assert rid == "E:VOL_III_D_SCHEMES_papers:theorem-uniform-adic-presentations"
    assert c["independent_freeze_utc"] == f["frozen_at_utc"]
    assert c["proof_sha256"] == f["artifacts"][0]["sha256"]
    _, inv = b.tab("INVENTORY.tsv")
    _, adjudications = b.tab("records/ADJUDICATIONS.tsv")
    b.inventory = {rid: next(x for x in inv if x["row_id"] == rid)}
    b.adj = {rid: next(x for x in adjudications if x["row_id"] == rid)}
    row = b.adj[rid]
    assert row["printed_label"] == "not printed"
    pending = baseline_receipt["pending_unaccepted_records"][0]
    assert pending["source"] == freeze_path and pending["sha256"] == c["freeze_receipt_sha256"]

    common_evidence = [
        b.ev(c["proof_record"], c["proof_sha256"], "whole independent proof"),
        b.ev(f["source_packet"]["path"], f["source_packet"]["sha256"], "sole input statement packet"),
        b.ev(root_path, ROOT_RECEIPT_HASH, "later acceptance and exact occurrence binding"),
        b.ev("records/ADJUDICATIONS.tsv", role="current metadata snapshot after root acceptance"),
    ]
    b.add(source=freeze_path, locator="#/frozen_at_utc;#/result", row_id=rid,
          when=f["frozen_at_utc"], who=c["independent_worker"], kind="independent re-proof",
          phase="accepted same-model strict statement-only full-main reconstruction",
          group="STRICT_FREEZE:UNIFORM_PRESENTATIONS",
          outcome="The original complete isolated reconstruction is now accepted at this exact occurrence. Its freeze date remains the original date; acceptance is separately dated and supersedes the earlier pending item.",
          accepted_strict=True, accepted_at=c["checked_at"], scope=module["jdump"](f["result"]),
          boundary=c["exposure_boundary"], evidence=common_evidence,
          quote_boundary="scope_quote is the exact frozen result object. The sole packet/exposure chronology is frozen in the proof receipt. Current inherited and human credits are preserved as later metadata, not attributed to the worker's source reading.",
          notes="Supersedes only the pending disposition at CURRENT_RUN_CHECK_EVENTS_RECEIPT.json#/pending_unaccepted_records/0; that earlier snapshot is preserved. No earlier proof date or acceptance date is changed.")
    b.add(source=control_path, locator="#/computed_at", row_id=rid, when=control["computed_at"],
          who=control["who"], kind="computation or formal certificate",
          phase="finite exact computation; not formal verification", group="COMPUTATION:UNIFORM_PRESENTATIONS",
          outcome="The previously performed exact computation recorded 680 finite stabilization checks with zero failed assertions. It did not test the infinite counterexample by finite enumeration. This registrar did not rerun the computation.",
          scope=module["jdump"]({k: control[k] for k in ["finite_stabilization_checks", "failed_assertions", "rank_one_control", "relation_base_change_control", "known_positive_case", "infinite_counterexample_tested_by_finite_enumeration"]}),
          boundary=control["verification_boundary"],
          evidence=[b.ev("code/check_uniform_presentation_controls.py", control["script_sha256"], "original finite-control program")],
          quote_boundary="scope_quote contains exact selected fields of the computation record; no finite computation is promoted to an infinite proof or formal certificate.")
    b.add(source=root_path, locator="#/checked_at;#/exact_rows", row_id=rid, when=c["checked_at"],
          who=c["who"], kind="targeted proof check", phase="post-freeze source-aware root comparison",
          group="ROOT_COMPARISON:UNIFORM_PRESENTATIONS", outcome=c["outcome"], scope=c["outcome"],
          boundary="Root read the complete independent proof and then the precise target statement/proof region recorded in this receipt. No new external human reading is claimed. This is a source-aware second same-model check, not another independent reconstruction.",
          evidence=[b.ev(c["proof_record"], c["proof_sha256"], "reviewed independent proof"), b.ev(c["comparison_record"], c["comparison_sha256"], "complete root comparison"), b.ev(control_path, c["control_receipt_sha256"], "separately timed finite computation")],
          quote_boundary="outcome and scope_quote are exact source receipt outcome; target reading boundaries and unchanged human provenance remain in the same receipt.",
          notes="This is the later acceptance that supersedes the baseline pending item. It creates no new mathematical status or printed admission.")
    after = {k: row[k] for k in ["credited_to", "remaining_admission_work", "proof_record", "proof_sha256", "comparison_record", "comparison_sha256", "mathematical_status", "printed_label"]}
    b.add(source=root_path, locator="#/metadata_before", row_id=rid, when=c["checked_at"], who=c["who"],
          kind="administrative metadata supplement", phase="root metadata supplement after independent acceptance",
          group="ROOT_METADATA:UNIFORM_PRESENTATIONS",
          outcome="Root supplemented the existing occurrence's credit/check/remaining-admission metadata. The original adjudication timestamp, proof/comparison bindings, mathematical verdict and printed status remain unchanged.",
          scope=module["jdump"]({"before_from_root_receipt": c["metadata_before"], "after_from_current_adjudication_snapshot": after}),
          boundary="Administrative metadata consequence of the separately recorded source-aware root acceptance; no additional proof or strict movement is claimed.",
          evidence=[b.ev("records/ADJUDICATIONS.tsv", role="after-acceptance current metadata snapshot"), b.ev("INVENTORY.tsv", role="after-acceptance current occurrence metadata")],
          quote_boundary="scope_quote combines the verbatim metadata_before object of the root receipt with exact selected current ADJUDICATIONS.tsv fields for this same row.",
          notes="The root receipt's checked_at timestamps the grouped review and metadata supplementation; no separately observed metadata time is invented | Earlier baseline snapshot hashes remain historical and are not overwritten by these later metadata updates.")

    b.events.sort(key=lambda e: (e["event_utc"], e["event_group_id"]))
    assert len(b.events) == 4 and not b.unresolved
    assert all(e["inventory_row_id"] == rid and not e["printed_statement_id"] for e in b.events)
    assert len({e["event_id"] for e in b.events}) == 4
    assert not {e["event_id"] for e in b.events}.intersection(e["event_id"] for e in baseline)
    assert sum(e["accepted_strict_full_main_reproof"] == "true" for e in b.events) == 1
    for p, data in b.cache.items():
        assert p.read_bytes() == data, "Input changed during supplement preparation: " + str(p)
    for p, data in original.items():
        assert p.read_bytes() == data, "Baseline changed: " + str(p)

    prefix = "CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT"
    ledger_path = RECORDS / (prefix + ".tsv")
    readme_path = RECORDS / (prefix + "_README.md")
    receipt_path = RECORDS / (prefix + "_RECEIPT.json")
    for p in [ledger_path, readme_path, receipt_path]:
        assert not p.exists(), "Refusing to overwrite an existing immutable supplement: " + str(p)
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=schema, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(b.events)
    ledger_data = stream.getvalue().encode()
    readme = """# Uniform-presentations event supplement

This immutable supplement appends four events to the preserved 358-event provisional snapshot: one accepted strict statement-only freeze, one finite computation, one later root comparison, and one distinct metadata supplement. It uses exactly the existing schema and leaves the printed statement identifier empty. Its sole inventory occurrence is `E:VOL_III_D_SCHEMES_papers:theorem-uniform-adic-presentations`.

The original freeze occurred at **2026-12-10 04:07:47.627997 UTC**. The finite computation was recorded at **04:13:07.776798 UTC**. Root acceptance and its associated metadata supplement were recorded at **04:15:10.226788 UTC**. The later acceptance does not change the earlier freeze date. The 680 recorded finite checks were not rerun here and carry no formal-verification claim.

The pending item at `CURRENT_RUN_CHECK_EVENTS_RECEIPT.json#/pending_unaccepted_records/0` was accurate at the original snapshot time. It is now explicitly superseded by the later accepted-freeze/root-comparison events in this supplement; the prior receipt and its wording are preserved. This is an append-only chronology, not a replacement snapshot.

Together, the baseline and this supplement contain **362 per-occurrence events**, **four accepted strict reconstruction groups**, and **ten strict reconstruction occurrence rows**. Those occurrence counts do not count separate workers or separate full proofs. No future fibration adjudication is included or inferred.

The consolidated README and receipt were read for classification and timestamp issues. No misclassification or missing event timestamp was identified within their stated snapshot. The later uniform-presentations acceptance is a subsequent state change, recorded here. Existing explicitly unresolved mapping/actor/date items remain unresolved.

The baseline ledger, README, receipt, original proofs, and original registries are not edited. All new supplement files are created exclusively and made read-only. No final printed `CHECK_EVENTS.tsv`, upload or archive is produced. This records work is not strict mathematical movement.
"""
    readme += "\nSupplement registration UTC: `" + registration + "`.\n"
    readme_data = readme.encode()
    receipt = {
        "kind": "immutable_uniform_presentations_current_run_check_event_supplement",
        "registered_at_utc": registration, "registered_by": module["REGISTRAR"],
        "exact_schema": schema, "supplement_event_count": 4, "exact_inventory_row": rid,
        "original_event_times": [{"event_id": e["event_id"], "phase": e["event_phase"], "source_time_value": e["source_time_value"], "event_utc": e["event_utc"]} for e in b.events],
        "baseline_preserved_sha256": BASELINE_HASHES,
        "superseded_pending_item": {"source": "records/CURRENT_RUN_CHECK_EVENTS_RECEIPT.json", "source_sha256": BASELINE_HASHES["CURRENT_RUN_CHECK_EVENTS_RECEIPT.json"], "pointer": "/pending_unaccepted_records/0", "original_item_quote": pending, "later_acceptance_source": root_path, "later_acceptance_sha256": ROOT_RECEIPT_HASH, "accepted_at_utc": c["checked_at"], "superseding_event_ids": [e["event_id"] for e in b.events if e["event_group_id"] in {"STRICT_FREEZE:UNIFORM_PRESENTATIONS", "ROOT_COMPARISON:UNIFORM_PRESENTATIONS"}], "prior_item_erased_or_rewritten": False},
        "combined_counts": {"per_occurrence_events": 362, "accepted_strict_full_main_groups": 4, "strict_occurrence_rows": 10},
        "consolidated_document_review": {"review_completed_at_utc": registration, "documents": ["records/CURRENT_RUN_CHECK_EVENTS_README.md", "records/CURRENT_RUN_CHECK_EVENTS_RECEIPT.json"], "concrete_misclassification_or_missing_event_timestamp_issues": [], "later_state_change": "The old pending uniform-presentations item is superseded by this later root acceptance; it was not an error at the original snapshot.", "existing_unresolved_items": "The eleven explicitly recorded unresolved mapping/actor/date items remain unchanged; no author, event time, or future adjudication is guessed.", "broader_retesting_performed": False},
        "input_evidence_sha256": {b.short(p): sha(data) for p, data in b.cache.items()},
        "builder_helper_sha256": BUILDER_HASH, "supplement_script_sha256": sha(Path(__file__).read_bytes()),
        "output_sha256": {ledger_path.name: sha(ledger_data), readme_path.name: sha(readme_data)},
        "created_only": [str(ledger_path), str(readme_path), str(receipt_path)], "filesystem_mode": "0444",
        "immutable_policy": "No overwrite or edit. Further corrections or events require a new named supplement.",
        "all_printed_statement_ids_empty": True, "printed_CHECK_EVENTS_created": False,
        "baseline_ledger_and_receipt_modified": False, "inventory_or_adjudications_modified_by_this_script": False,
        "frozen_proofs_or_receipts_modified": False, "computations_rerun": False,
        "new_strict_mathematical_movement": 0, "new_human_or_formal_verification_claim": False,
        "future_fibration_events_inferred": False, "uploads_or_archives_created": False,
    }
    receipt_data = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
    for p, data in [(ledger_path, ledger_data), (readme_path, readme_data), (receipt_path, receipt_data)]:
        with p.open("xb") as output:
            output.write(data)
        p.chmod(0o444)
    for p, data in original.items():
        assert p.read_bytes() == data
    print(json.dumps({"registered_at_utc": registration, "event_count": 4,
                      "baseline_event_count_unchanged": 358,
                      "combined_strict_groups": 4,
                      "outputs": {str(p): sha(p.read_bytes()) for p in [ledger_path, readme_path, receipt_path]},
                      "concrete_document_review_issues": []}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
