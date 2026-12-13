#!/usr/bin/env python3
"""Register prior power-series and vertical-fibration events, without changing history.

The two earlier ledger scripts are read/hash-bound references only. This script
neither imports nor executes them, and performs no mathematical review or control.
"""
from __future__ import annotations
import argparse
import collections
import csv
import hashlib
import io
import json
import os
from datetime import datetime, timezone
from pathlib import Path

TOME = Path(__file__).resolve().parents[1]
WORKSPACE = TOME.parents[1]
RECORDS = TOME / "records"
REGISTRAR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/power_series_isolated; administrative registration"
PREFIX = "CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT"
SCHEMA = [
    "event_id", "event_group_id", "inventory_row_id", "printed_statement_id",
    "date", "event_utc", "source_time_value", "event_time_basis", "who", "type",
    "event_phase", "outcome", "mathematical_status_as_recorded",
    "accepted_strict_full_main_reproof", "accepted_at_utc", "scope_quote",
    "credit_quote", "source_exposure_boundary", "source_record_locator",
    "source_record_sha256", "quoted_fields_boundary", "evidence_json",
    "mapping_status", "historical_checks_reference", "registered_at_utc",
    "registered_by", "registration_is_strict_mathematical_movement",
    "human_verification_claim", "formal_verification_claim", "notes",
]
PRESERVED = {
    "records/CURRENT_RUN_CHECK_EVENTS.tsv": "09d98e33ae524517b9af14b9f3066cd9dcbb67571e1d4837d0b4366e870a952c",
    "records/CURRENT_RUN_CHECK_EVENTS_README.md": "3f8eee0365be4af183e7d5525802a289dd1a0a55c0090d05b1e0ba11b26f572b",
    "records/CURRENT_RUN_CHECK_EVENTS_RECEIPT.json": "38a83a81dd439670321695862258b794c7eddf034163c9b00274ab704ea7c37d",
    "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv": "76a039eb50eafa04bd9ec2502f6a4e2c926744191ffe7c301ab57ae9dc4c0876",
    "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_README.md": "3e02c32186b1a9b4085e23ee5ecaf76dd5272db3409aab74b1c017fb7d93aa4d",
    "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_RECEIPT.json": "12954f6596f07333c4f2de3c40e5712e3807b0bf2ec8743ccbd7a6571ba78d88",
    "code/consolidate_current_run_check_events.py": "67983b3e9f5bc56488a525b6aa3f814a4992772b19726c67858f8f4baa511e3a",
    "code/create_uniform_check_events_supplement.py": "35f9c5cffd153f05ffaf7b141e3f8a0628d09369ffe7118cad6a51a172145457",
}
EXPECTED = {
    "records/independent/POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json": "76a723af31b625182e3b4e81da2956d17ec2d3a73db17bda5205b1aa00653421",
    "records/APPROVED_SA12_VERTICAL_FIBRATIONS_01.json": "7e64c2fcdc8d5e44e4d76848a9510ebc72960875d62afc6637cf27d37afe6e5f",
    "records/SA12_SUPPLEMENT_SCOPE_CONTROL_RECEIPT.json": "f908ef18f496bddf3fbbf8419f7b0b7616fb9fe551aaddcf64d7a85c24786e67",
}
POWER_IDS = {
    "E:VOL_III_D_SCHEMES:theorem-characteristic-zero-power-series-obstruction",
    "E:VOL_III_D_SCHEMES_papers:theorem-characteristic-zero-power-series-obstruction",
}
VERTICAL_IDS = {"E:RESEARCH_SA12:D:" + x for x in (
    "vertical-fibration-exact", "vertical-fibration-multiplicity",
    "surface-map-to-curve", "vertical-fibration-models")}
MODEL_ID = "E:RESEARCH_SA12:D:vertical-fibration-models"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def jdump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def utc(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("No timezone in source timestamp: " + value)
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


class Registrar:
    def __init__(self):
        self.registration = utc(datetime.now(timezone.utc).isoformat())
        self.cache = {}
        self.events = []
        self.inventory = {}
        self.adjudications = {}

    def resolve(self, name):
        p = Path(name)
        if p.is_absolute():
            return p
        if p.parts[0] in {"inputs", "work", "upload", "SERIES_BOOK_I"}:
            return WORKSPACE / p
        return TOME / p

    def short(self, name):
        p = self.resolve(name)
        try:
            return str(p.relative_to(TOME))
        except ValueError:
            return str(p)

    def raw(self, name):
        p = self.resolve(name)
        if p not in self.cache:
            self.cache[p] = p.read_bytes()
        return self.cache[p]

    def obj(self, name):
        return json.loads(self.raw(name))

    def tab(self, name):
        reader = csv.DictReader(io.StringIO(self.raw(name).decode("utf-8-sig")), delimiter="\t")
        return reader.fieldnames, list(reader)

    def evidence(self, name, recorded=None, role="evidence"):
        actual = sha(self.raw(name))
        if recorded is not None:
            assert actual == recorded, "Evidence hash mismatch: " + str(name)
        return {"path": self.short(name), "role": role,
                "recorded_sha256": recorded or "", "observed_sha256": actual,
                "recorded_hash_matches": actual == recorded if recorded else None}

    def add(self, *, source, pointer, row_id, when, who, kind, phase, group,
            outcome, scope, boundary, quote_boundary, evidence=(), credit=None,
            status="", strict=False, accepted_at="", notes="", basis=None,
            event_id=None):
        assert row_id in self.inventory
        assert "TOME_I_A" in who
        event_utc = utc(when)
        eid = event_id or "CURRENT_RUN:" + sha(jdump(
            [self.short(source), pointer, row_id, phase, when]).encode())[:20]
        if credit is None:
            credit = self.adjudications[row_id]["credited_to"]
            quote_boundary += "; credit_quote is exact later ADJUDICATIONS.tsv snapshot metadata, not a claim that those later credits existed at the earlier event time"
        row = dict.fromkeys(SCHEMA, "")
        row.update(
            event_id=eid, event_group_id=group, inventory_row_id=row_id,
            printed_statement_id="", date=event_utc[:10], event_utc=event_utc,
            source_time_value=when,
            event_time_basis=basis or "Exact source timestamp identified by source_record_locator; no filesystem time or registration time substituted",
            who=who, type=kind, event_phase=phase, outcome=outcome,
            mathematical_status_as_recorded=status,
            accepted_strict_full_main_reproof="true" if strict else "false",
            accepted_at_utc=utc(accepted_at) if accepted_at else "",
            scope_quote=scope, credit_quote=credit, source_exposure_boundary=boundary,
            source_record_locator=self.short(source) + pointer,
            source_record_sha256=sha(self.raw(source)),
            quoted_fields_boundary=quote_boundary,
            evidence_json=jdump([self.evidence(source, role="source event record"), *evidence]),
            mapping_status="exact inventory row",
            historical_checks_reference="records/INPUT_CHECKS.tsv; inherited links remain in INVENTORY.tsv/checks; not re-performed or rewritten",
            registered_at_utc=self.registration, registered_by=REGISTRAR,
            registration_is_strict_mathematical_movement="false",
            human_verification_claim="none claimed by this registration",
            formal_verification_claim="none claimed by this registration", notes=notes)
        self.events.append(row)
        return row

    def unchanged(self):
        for p, data in self.cache.items():
            assert p.read_bytes() == data, "Protected input changed concurrently: " + str(p)


def main(check_only=False):
    r = Registrar()
    for name, expected in {**PRESERVED, **EXPECTED}.items():
        assert sha(r.raw(name)) == expected, "Preserved/source hash mismatch: " + name
    schema, baseline = r.tab("records/CURRENT_RUN_CHECK_EVENTS.tsv")
    schema_u, uniform = r.tab("records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv")
    assert schema == schema_u == SCHEMA
    assert len(baseline) == 358 and len(uniform) == 4
    old_receipt = r.obj("records/CURRENT_RUN_CHECK_EVENTS_RECEIPT.json")
    uniform_receipt = r.obj("records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_RECEIPT.json")
    old_ids = {x["event_id"] for x in baseline + uniform}
    assert len(old_ids) == 362

    _, inventory = r.tab("INVENTORY.tsv")
    _, adjudications = r.tab("records/ADJUDICATIONS.tsv")
    wanted = POWER_IDS | VERTICAL_IDS
    r.inventory = {x["row_id"]: x for x in inventory if x["row_id"] in wanted}
    r.adjudications = {x["row_id"]: x for x in adjudications if x["row_id"] in wanted}
    assert set(r.inventory) == set(r.adjudications) == wanted
    assert all(x["printed_label"] == "not printed" for x in r.inventory.values())
    assert all(x["printed_label"] == "not printed" for x in r.adjudications.values())
    history_hash = sha(r.raw("records/INPUT_CHECKS.tsv"))

    cp = "records/independent/POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json"
    fp = "records/independent/POWER_SERIES_ISOLATED_REPROOF.freeze.json"
    c, f = r.obj(cp), r.obj(fp)
    assert set(c["exact_rows"]) == POWER_IDS
    assert sha(r.raw(fp)) == c["freeze_receipt_sha256"]
    assert c["independent_freeze_utc"] == f["proof_frozen_utc"]
    assert c["proof_sha256"] == f["proof_sha256"]
    control_path = c["control_receipt"]
    control = r.obj(control_path)
    assert sha(r.raw(control_path)) == c["control_receipt_sha256"]
    finite_counts = {"finite_identity_checks": len(control["finite_identity_checks"]),
                     "degree_gap_controls": len(control["degree_gap_controls"]),
                     "inseparability_controls": len(control["inseparability_controls"])}
    assert finite_counts == {"finite_identity_checks": 45, "degree_gap_controls": 72, "inseparability_controls": 4}
    assert all(x["identity_verified"] is True for x in control["finite_identity_checks"])
    assert control["formal_verification"] is False
    power_proof = r.evidence(c["proof_record"], c["proof_sha256"], "whole isolated characteristic-zero proof")
    packet = r.evidence(f["statement_packet"]["path"], f["statement_packet"]["sha256"], "sole statement-only input packet")
    comparison = r.evidence(c["comparison_record"], c["comparison_sha256"], "complete later root comparison")
    target = r.evidence(c["target_reading"]["path"], c["target_reading"]["sha256"], "root's recorded target source; registrar hashes only")

    for rid in sorted(POWER_IDS):
        row = r.adjudications[rid]
        old = next(x for x in baseline if x["event_id"] == row["event_id"])
        assert old["inventory_row_id"] == rid and old["event_utc"] == utc(row["recorded_at"])
        assert row["mathematical_status"] == c["metadata_before"][rid]["mathematical_status"] == "proved"
        for key in ["proof_record", "proof_sha256", "comparison_record", "comparison_sha256"]:
            assert row[key] == c["metadata_before"][rid][key]
        r.add(source=fp, pointer="#/proof_frozen_utc;#/claim_status", row_id=rid,
              when=f["proof_frozen_utc"], who=c["independent_worker"], kind="independent re-proof",
              phase="accepted same-model strict statement-only full-main reconstruction",
              group="STRICT_FREEZE:POWER_SERIES_CHAR0", strict=True, accepted_at=c["checked_at"],
              outcome="The complete characteristic-zero reconstruction was frozen at the original time and later accepted at this exact occurrence. One physical proof covers two occurrences; acceptance is not backdated.",
              scope=jdump({key: f[key] for key in ["claim_status", "remaining_mathematical_gaps", "statement_packet"]}),
              boundary=c["exposure_boundary"],
              evidence=[power_proof, packet, r.evidence(cp, EXPECTED[cp], "later root acceptance and exact two-occurrence binding")],
              quote_boundary="scope_quote contains exact selected fields of the frozen receipt. Later root acceptance and exact occurrence binding are separate evidence and timestamps.",
              notes="Only the characteristic-zero main statement is accepted here. The later source-aware fibration task is a separate exposure period; no positive-characteristic acceptance is inferred.")
        r.add(source=control_path, pointer="#/checked_at", row_id=rid,
              when=control["checked_at"], who=control["who"], kind="computation or formal certificate",
              phase="finite exact computation; not formal verification", group="COMPUTATION:POWER_SERIES_CHAR0",
              outcome="Previously recorded finite controls: 45 finite identity checks, 72 degree-gap controls, and four inseparability adverse controls. This registration neither reruns them nor upgrades them to an infinite proof or formal verification.",
              scope=jdump({key: value for key, value in control.items() if key not in {"checked_at", "who"}}),
              boundary=control["limits"],
              evidence=[r.evidence(cp, EXPECTED[cp], "root acceptance binding of this separately timed finite control")],
              quote_boundary="scope_quote is the exact control object with only actor/time fields omitted. The outcome's counts are list lengths, not new mathematical computations.",
              notes="The finite-prime-field adverse cases are controls for the characteristic-zero separability hypothesis; they do not accept the separate positive-characteristic main statement.")
        r.add(source=cp, pointer="#/checked_at;#/exact_rows", row_id=rid,
              when=c["checked_at"], who=c["who"], kind="targeted proof check",
              phase="post-freeze source-aware root comparison", group="ROOT_COMPARISON:POWER_SERIES_CHAR0",
              outcome=c["outcome"], scope=c["outcome"],
              boundary="Complete isolated proof and exact target statement/proof were read by source-aware root after the earlier isolated freeze. This registrar performs no new mathematical review. " + c["exposure_boundary"],
              evidence=[power_proof, comparison, target, r.evidence(control_path, c["control_receipt_sha256"], "separately timed finite control")],
              quote_boundary="outcome and scope_quote are exact root-receipt outcome. Root's target read ranges remain at the receipt's target_reading field.")
        after = {key: row[key] for key in ["credited_to", "remaining_admission_work", "proof_record", "proof_sha256", "comparison_record", "comparison_sha256", "mathematical_status", "printed_label", "recorded_at", "event_id"]}
        r.add(source=cp, pointer="#/checked_at;#/metadata_before/" + rid, row_id=rid,
              when=c["checked_at"], who=c["who"], kind="administrative metadata supplement",
              phase="root metadata supplement after independent acceptance", group="ROOT_METADATA:POWER_SERIES_CHAR0",
              outcome="Root supplemented credit/check/admission metadata for the exact occurrence. The old adjudication ID, timestamp, verdict and original proof/comparison bindings remain unchanged.",
              scope=jdump({"before_from_root_receipt": c["metadata_before"][rid], "after_from_current_adjudication_snapshot": after}),
              boundary="Metadata consequence of the separately recorded root acceptance; no new theorem, source-placement batch, proof check, or strict movement is performed by registration.",
              evidence=[r.evidence("records/ADJUDICATIONS.tsv", role="later current metadata snapshot"), r.evidence("INVENTORY.tsv", role="later exact occurrence metadata")],
              quote_boundary="scope_quote preserves the exact per-occurrence metadata_before object and exact selected current adjudication fields.",
              basis="Root receipt checked_at dates the grouped comparison/metadata approval; no separate metadata-file write time is invented",
              notes="Earlier source hashes and acceptance dates remain historical. Positive-characteristic and whole-volume admission work are not superseded.")

    ap = "records/APPROVED_SA12_VERTICAL_FIBRATIONS_01.json"
    approval = r.obj(ap)
    assert approval["root_review_completed"] is True
    assert {x["row_id"] for x in approval["approved_rows"]} == VERTICAL_IDS
    assert approval["human_placement_changes"] == 0
    assert approval["strict_progress_review_movement"] is False
    rp = approval["referee_receipt"]
    referee = r.obj(rp)
    assert sha(r.raw(rp)) == approval["referee_receipt_sha256"]
    assert set(referee["target_dispositions"]) == VERTICAL_IDS
    assert referee["report_sha256"] == "6bf06e074250b21f0dd31208c2b111ea44fdd59ce0c938faccd03c9830bf935d"
    root_proof = r.evidence(referee["reviewed_root_file"]["path"], referee["reviewed_root_file"]["sha256"], "complete root proof/review; original composition timestamp not supplied")
    referee_proof = r.evidence(referee["report_path"], referee["report_sha256"], "complete frozen source-aware referee report")
    credits = r.evidence(approval["preserved_credit_bundle"], approval["preserved_credit_bundle_sha256"], "preserved inherited human/AI credit bundle; registrar hashes only")
    scope_path = "records/SA12_SUPPLEMENT_SCOPE_CONTROL_RECEIPT.json"
    scope_control = r.obj(scope_path)
    assert {x["row_id"] for x in scope_control["bindings"]} == {MODEL_ID}
    scope_note = r.evidence("records/" + scope_control["note"], scope_control["note_sha256"], "earlier precise numerical-scope control")
    pending_phrase = "Root review is required before an entry-level adjudication."
    assert pending_phrase in r.raw("records/" + scope_control["note"]).decode()
    old_unmapped = next(x for x in old_receipt["unresolved_mappings_or_attributions"]
                        if x.get("event_id") == "CURRENT_RUN:265e0d957a305bb0c6a0")
    assert old_unmapped["source"] == scope_path
    original_scope_event = next(x for x in baseline if x["event_id"] == old_unmapped["event_id"])
    assert original_scope_event["inventory_row_id"] == ""
    assert original_scope_event["source_record_sha256"] == EXPECTED[scope_path]
    metadata_by_id = {}
    adjudication_by_id = {}

    for index, item in enumerate(approval["approved_rows"]):
        rid = item["row_id"]
        row = r.adjudications[rid]
        for key in ["mathematical_status", "checked_scope", "relation_to_input", "proof_record", "proof_sha256", "comparison_record", "comparison_sha256", "credited_to", "remaining_admission_work"]:
            assert row[key] == item[key], (rid, key)
        assert row["event_id"] not in old_ids
        assert utc(row["recorded_at"]) == "2026-12-10T04:32:12.989229Z"
        assert item["proof_sha256"] == referee["reviewed_root_file"]["sha256"]
        assert item["comparison_sha256"] == referee["report_sha256"]
        mapping_evidence = r.evidence(ap, EXPECTED[ap], "later root approval and exact four occurrence bindings")
        r.add(source=rp, pointer="#/report_frozen_utc;#/target_dispositions/" + rid, row_id=rid,
              when=referee["report_frozen_utc"],
              who=referee["credit"] + "; " + referee["book"] + "; " + referee["worker"],
              kind="targeted proof check", phase="source-aware adversarial referee freeze",
              group="SOURCE_AWARE_REFEREE_FREEZE:SA12_VERTICAL_FIBRATIONS",
              accepted_at=approval["reviewed_at"],
              outcome=referee["verdict"],
              scope=jdump({"verdict": referee["verdict"], "target_disposition": referee["target_dispositions"][rid]}),
              boundary=referee["review_mode"] + " The prior characteristic-zero freeze remains a separate exposure period. Actual human passages and limitations remain in this frozen referee receipt.",
              evidence=[referee_proof, root_proof, mapping_evidence],
              quote_boundary="scope_quote contains the exact frozen verdict and exact per-target disposition. No statement-only or human-verification status is inferred.",
              notes="One physical referee report covers four occurrences. Later acceptance is dated separately; the strict full-main reconstruction flag remains false.")
        r.add(source=ap, pointer="#/reviewed_at;#/approved_rows/" + str(index), row_id=rid,
              when=approval["reviewed_at"], who=approval["root"], kind="targeted proof check",
              phase="source-aware root review of complete proof and referee", group="ROOT_REVIEW:SA12_VERTICAL_FIBRATIONS",
              outcome=approval["review_scope"], scope=item["checked_scope"],
              boundary=approval["review_scope"],
              evidence=[root_proof, referee_proof, r.evidence(rp, approval["referee_receipt_sha256"], "referee freeze and actual source-reading boundaries")],
              quote_boundary="outcome is exact review_scope; scope_quote is exact checked_scope of this approved row. This is the dated root review, not an invented earlier root-proof composition event.",
              basis="APPROVED_SA12_VERTICAL_FIBRATIONS_01.json/reviewed_at is the actual completed root review time, distinct from the later registry adjudication timestamp")
        notes = "Approval packet metadata is recorded at reviewed_at; no separate metadata-file creation timestamp is invented. Human-placement changes remain zero."
        evs = [credits, r.evidence("records/ADJUDICATIONS.tsv", role="current accepted metadata snapshot"), r.evidence("INVENTORY.tsv", role="current exact occurrence metadata")]
        if rid == MODEL_ID:
            notes += " The original unbound baseline numerical-control event is preserved. This registration explicitly resolves its mapping from the already recorded bindings to this exact row and records the later root adjudication; the administrative mapping-resolution time is registered_at_utc."
            evs += [r.evidence(scope_path, EXPECTED[scope_path], "earlier exact binding omitted by baseline mapping"), scope_note]
        metadata_by_id[rid] = r.add(source=ap, pointer="#/reviewed_at;#/approved_rows/" + str(index), row_id=rid,
              when=approval["reviewed_at"], who=approval["root"], kind="administrative metadata supplement",
              phase="root acceptance metadata and exact scope binding", group="ROOT_METADATA:SA12_VERTICAL_FIBRATIONS",
              outcome="Root approved the exact scope, inherited credits, proof/referee bindings and remaining admission work for this occurrence. No new human-source placement or printed admission is created.",
              scope=jdump(item), status=item["mathematical_status"],
              boundary="Administrative acceptance metadata from the approved source-aware review. It is distinct from both the referee freeze and the subsequent registry adjudication event.",
              evidence=evs, quote_boundary="scope_quote is the complete exact approved_rows item; original false-literal/corrected wording and qualitative limits are preserved.",
              basis="Root approval packet reviewed_at timestamps its recorded acceptance metadata; later ADJUDICATIONS.tsv/recorded_at is registered in a separate event", notes=notes)
        adjudication_by_id[rid] = r.add(source="records/ADJUDICATIONS.tsv",
              pointer="[row_id=" + rid + ";event_id=" + row["event_id"] + "]", row_id=rid,
              when=row["recorded_at"], who=row["who"], kind="targeted proof check",
              phase="accepted adjudication: source-aware proof review/use", group="ADJUDICATION:SA12_VERTICAL_FIBRATIONS_01",
              event_id=row["event_id"], status=row["mathematical_status"],
              outcome="Previously accepted current-run adjudication at this exact occurrence. Registration preserves its original ID, actor field, timestamp and recorded verdict; no mathematical recheck is performed.",
              scope=row["checked_scope"], credit=row["credited_to"],
              boundary="Source-aware proof review/use. Exact recorded relation_to_input: " + row["relation_to_input"],
              evidence=[root_proof, referee_proof, mapping_evidence],
              quote_boundary="scope_quote, credit_quote, actor, mathematical status, event ID and timestamp are exact current adjudication fields. The original generic worker actor wording is retained; the root approval actor is separately bound.",
              basis="ADJUDICATIONS.tsv/recorded_at is the actual registry adjudication time, not the earlier root-review time or a proof-freeze time",
              notes="Four existing per-occurrence adjudication IDs share one physical approval-batch group. No new independent proof, human review, formal certificate or strict movement is claimed.")

    r.events.sort(key=lambda x: (x["event_utc"], x["event_group_id"], x["inventory_row_id"], x["event_id"]))
    assert len(r.events) == 24
    assert len({x["event_id"] for x in r.events}) == 24
    assert not old_ids.intersection(x["event_id"] for x in r.events)
    assert {x["inventory_row_id"] for x in r.events} == wanted
    assert all(not x["printed_statement_id"] for x in r.events)
    assert all(x["registration_is_strict_mathematical_movement"] == "false" for x in r.events)
    new_groups = collections.defaultdict(list)
    for row in r.events:
        new_groups[row["event_group_id"]].append(row)
    assert len(new_groups) == 8
    combined = baseline + uniform + r.events
    strict = [x for x in combined if x["accepted_strict_full_main_reproof"] == "true"]
    strict_groups = collections.defaultdict(list)
    for row in strict:
        strict_groups[row["event_group_id"]].append(row["inventory_row_id"])
    assert len(strict) == 12 and len(strict_groups) == 5
    assert len({x["inventory_row_id"] for x in strict}) == 12
    assert len(combined) == 386
    assert sum(x["accepted_strict_full_main_reproof"] == "true" for x in r.events) == 2
    assert all(x["inventory_row_id"] in POWER_IDS for x in r.events if x["accepted_strict_full_main_reproof"] == "true")
    group_summary = [{"event_group_id": key, "occurrence_events": len(rows),
                      "source_event_times": sorted({x["event_utc"] for x in rows}),
                      "inventory_rows": sorted({x["inventory_row_id"] for x in rows}),
                      "event_ids": [x["event_id"] for x in rows], "phase": rows[0]["event_phase"]}
                     for key, rows in sorted(new_groups.items())]
    new_unresolved = [{
        "source": referee["reviewed_root_file"]["path"],
        "sha256": referee["reviewed_root_file"]["sha256"],
        "issue": "No separately recorded exact composition or initial freeze timestamp for the root vertical proof. Its actual later review is registered at the approval packet reviewed_at. Neither first-read time, filesystem time, nor acceptance time is substituted for original composition.",
        "event_emitted_for_undated_creation": False}]
    resolution = {
        "original_unresolved_item": old_unmapped,
        "original_baseline_event": {key: original_scope_event[key] for key in ["event_id", "event_group_id", "inventory_row_id", "event_utc", "source_record_locator", "source_record_sha256"]},
        "source_exact_binding_pointer": scope_path + "#/bindings",
        "source_sha256": EXPECTED[scope_path],
        "exact_inventory_row": MODEL_ID,
        "finding": "The original frozen receipt already binds both registered variants to this one occurrence. The baseline unresolved-mapping statement was overcautious; the old event remains unchanged and this supplement records the exact resolution.",
        "mapping_resolution_registered_at_utc": r.registration,
        "later_acceptance_metadata_event": metadata_by_id[MODEL_ID]["event_id"],
        "later_adjudication_event": adjudication_by_id[MODEL_ID]["event_id"],
        "later_root_review_utc": utc(approval["reviewed_at"]),
        "later_adjudication_utc": adjudication_by_id[MODEL_ID]["event_utc"],
        "pending_note_text_superseded": pending_phrase,
        "pending_note_path": "records/" + scope_control["note"],
        "pending_note_sha256": scope_control["note_sha256"],
        "superseded_scope": "Only waiting for the root adjudication of the literal unchanged-bound reading and its corrected scope. Qualitative finite generation, broader SA12 partial attempts and whole-volume admission are not relabeled.",
        "old_event_note_or_receipt_modified": False,
        "additional_mathematical_event_created_by_mapping_resolution": False,
    }
    counts = {
        "baseline_occurrence_events_preserved": 358,
        "uniform_supplement_occurrence_events_preserved": 4,
        "new_supplement_occurrence_events": 24,
        "new_physical_or_work_event_groups": 8,
        "combined_occurrence_events": 386,
        "combined_event_groups": len({x["event_group_id"] for x in combined}),
        "combined_accepted_strict_full_main_groups": 5,
        "combined_strict_reconstruction_occurrences": 12,
        "new_accepted_adjudication_occurrences": 4,
        "new_vertical_status_counts": dict(collections.Counter(x["mathematical_status"] for x in approval["approved_rows"])),
        "inherited_unresolved_items_preserved_in_prior_receipt": len(old_receipt["unresolved_mappings_or_attributions"]),
        "inherited_exact_mapping_items_resolved_here": 1,
        "inherited_unresolved_items_remaining": len(old_receipt["unresolved_mappings_or_attributions"]) - 1,
        "new_undated_event_items_left_unresolved": 1,
        "new_mathematical_reviews": 0, "new_strict_mathematical_movement": 0,
    }
    assert counts["combined_event_groups"] == 294
    r.unchanged()
    if check_only:
        print(json.dumps({"check_only": True, "registration_would_be": r.registration,
                          "counts": counts, "physical_groups": group_summary,
                          "all_source_hashes_verified": True, "outputs_written": False}, ensure_ascii=False, indent=2))
        return

    output_paths = [RECORDS / (PREFIX + suffix) for suffix in [".tsv", ".md", ".receipt.json"]]
    assert all(not p.exists() for p in output_paths), "Refusing to overwrite immutable supplement output"
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=SCHEMA, delimiter="\t", lineterminator="\n")
    writer.writeheader(); writer.writerows(r.events)
    ledger_data = stream.getvalue().encode()
    readme = """# Power-series and vertical-fibration event supplement

This is an append-only administrative supplement. It preserves the baseline **358** occurrence events and the existing uniform-presentations supplement's **four** events, and adds **24** occurrence events in **eight** physical/work groups. The combined count is **386** occurrence events and **294** event groups. The same physical work can bind several inventory occurrences; those occurrence rows are not separate proofs or separate workers.

The accepted strict full-main reconstruction count is now **five physical groups covering twelve exact occurrences**: Henselian A (four), Henselian B (four), Meromorphic (one), Uniform Presentations (one), and the characteristic-zero power-series obstruction (two). The vertical reviews remain source-aware and do not increase that strict reconstruction count.

## Registered physical groups and actual dates

| Physical/work group | Occurrence events | Actual source event UTC |
| --- | ---: | --- |
"""
    for group in group_summary:
        readme += "| `" + group["event_group_id"] + "` | " + str(group["occurrence_events"]) + " | " + "; ".join(group["source_event_times"]) + " |\n"
    readme += """
The characteristic-zero freeze retains **04:16:19.990477 UTC**. The finite control retains **04:25:18.078975 UTC**. The later root comparison and its metadata approval retain **04:25:50.124579 UTC**. The control record contains 45 finite identity checks, 72 degree-gap controls, and four inseparability adverse controls; none was rerun by this registrar, and none is promoted to a proof of an infinite assertion or a formal certificate.

The source-aware vertical referee freeze retains **04:31:21.116476 UTC**. The completed root review and its approval-packet metadata retain **04:32:12.587512 UTC**. The four original adjudication IDs retain the distinct registry time **04:32:12.989229 UTC**. Their common group represents the one recorded approval batch; all four original per-occurrence event IDs are preserved. Three verdicts are proved. The fourth is false as stated only for the literal unchanged numerical-bound reading, with the counterexample and corrected normal-numerical/nonnormal-qualitative scopes retained verbatim.

## Exact occurrence boundaries

"""
    for rid in sorted(wanted):
        readme += "- `" + rid + "`\n"
    readme += """
All new rows use exactly the established schema, leave `printed_statement_id` empty, and set `registration_is_strict_mathematical_movement` to false. No final printed ledger is created. The original generic actor wording in the four adjudication rows is retained; the root's actor identity is separately quoted from the approval packet.

## One exact mapping correction and pending-state resolution

The baseline event `CURRENT_RUN:265e0d957a305bb0c6a0` was left without an inventory mapping. Its already-frozen source receipt, `SA12_SUPPLEMENT_SCOPE_CONTROL_RECEIPT.json`, actually contains two variant bindings to the single occurrence `E:RESEARCH_SA12:D:vertical-fibration-models`. The new receipt records that precise mapping correction and the later root adjudication. The old event, its timestamp, hashes, wording and empty mapping remain unchanged as the historical snapshot.

The earlier scope note's sentence “Root review is required before an entry-level adjudication.” is now superseded only for that exact numerical-scope item. The new metadata row and original adjudication ID record the later accepted false-literal/corrected outcome. The correction does not resolve the general SA12 isolated partial attempt, its missing occurrence mappings, or any broader provenance/admission gate. The mapping-resolution registration date is explicitly separated from the earlier source event and later root review dates.

The old uniform-presentations pending item was already superseded by the preserved uniform supplement; this supplement carries that link forward without duplicating its event. Ten other inherited mapping/actor/date items remain unresolved. The root vertical proof has no separately recorded original composition/freeze timestamp, so that undated event remains unresolved; its actual later review is registered at its documented time.

## Integrity and limits

The baseline ledger/README/receipt, existing uniform supplement, both reference scripts, original proofs and freezes, inventory, adjudications, and inherited-check registry were not edited. Earlier source hashes inside existing rows are historical snapshot bindings; they are not rewritten to match later mutable registry snapshots. Every newly recorded proof, receipt and source hash was checked against held bytes.

No positive-characteristic proof acceptance is included. The finite-prime-field adverse checks belong only to the characteristic-zero control. No source-placement batch is anticipated or added. This registrar performed no new mathematical review, no strict mathematical movement, no human or formal verification, no computation rerun, and no upload or archive.

The new script uses the earlier consolidation and uniform supplement scripts as read/hash-bound references only; it does not import, execute, or overwrite them. Its `--check-only` mode validates schemas, dates, exact occurrence bindings, source hashes and output counts without writing. Its normal mode creates only the new supplement files exclusively and refuses an overwrite. All outputs and the new script are frozen read-only.
"""
    readme += "\nRegistration UTC: `" + r.registration + "`.\n\nRegistrar: " + REGISTRAR + ".\n"
    readme_data = readme.encode()
    receipt = {
        "kind": "immutable_power_and_vertical_current_run_check_event_supplement",
        "registered_at_utc": r.registration, "registered_by": REGISTRAR,
        "exact_schema": SCHEMA, "counts": counts,
        "new_physical_group_summary": group_summary,
        "combined_accepted_strict_exact_rows": dict(sorted(strict_groups.items())),
        "exact_new_inventory_occurrences": sorted(wanted),
        "original_event_times": [{key: row[key] for key in ["event_id", "event_group_id", "inventory_row_id", "source_time_value", "event_utc", "accepted_at_utc", "event_time_basis"]} for row in r.events],
        "original_vertical_adjudication_ids_preserved": {rid: adjudication_by_id[rid]["event_id"] for rid in sorted(VERTICAL_IDS)},
        "physical_group_convention": "Four original vertical per-occurrence adjudication IDs share one explicit approval-batch group, because their source packet and actual registry time are shared. This does not count four proof constructions.",
        "preserved_baseline_uniform_and_reference_hashes": PRESERVED,
        "pending_uniform_resolution_already_in_preserved_supplement": uniform_receipt["superseded_pending_item"],
        "exact_mapping_and_pending_scope_resolution": resolution,
        "inherited_unresolved_snapshot_preserved": old_receipt["unresolved_mappings_or_attributions"],
        "inherited_unresolved_items_still_unresolved": [x for x in old_receipt["unresolved_mappings_or_attributions"] if x != old_unmapped],
        "new_undated_events_left_unresolved": new_unresolved,
        "finite_control_counts_from_record": finite_counts,
        "finite_control_limit_quote": control["limits"],
        "input_evidence_sha256": {r.short(p): sha(data) for p, data in sorted(r.cache.items(), key=lambda item: str(item[0]))},
        "inherited_check_registry_observed_sha256": history_hash,
        "script_path": str(Path(__file__).resolve()), "script_sha256": sha(Path(__file__).read_bytes()),
        "reference_scripts_executed_or_imported": False,
        "output_sha256": {output_paths[0].name: sha(ledger_data), output_paths[1].name: sha(readme_data)},
        "created_supplement_files_only": [str(p) for p in output_paths],
        "new_code_created_separately": str(Path(__file__).resolve()),
        "filesystem_mode": "0444", "immutable_policy": "Exclusive creation, read-only, no in-place amendment; later changes require a new named supplement.",
        "all_printed_statement_ids_empty": True, "printed_CHECK_EVENTS_created": False,
        "baseline_or_uniform_outputs_modified": False,
        "inventory_adjudications_or_historical_checks_modified": False,
        "frozen_proofs_or_receipts_modified": False,
        "new_mathematical_reviews_performed": 0, "new_strict_mathematical_movement": 0,
        "computations_rerun": False, "human_or_formal_verification_claimed": False,
        "positive_characteristic_acceptance_registered": False,
        "new_source_placement_batches_registered_or_anticipated": False,
        "uploads_or_archives_created": False,
        "administrative_exposure_boundary": "Post-freeze administration only. Source receipts, exact registry metadata and the two reference scripts were read; frozen mathematical artifacts were hashed for binding, not newly mathematically reviewed. Earlier broad tool displays were truncated, so critical schema/source fields were retrieved in narrower calls. No external source was consulted for this registration.",
    }
    receipt_data = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
    r.unchanged()
    for path, data in zip(output_paths, [ledger_data, readme_data, receipt_data]):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(fd, "wb") as out:
            out.write(data); out.flush(); os.fsync(out.fileno())
    with output_paths[0].open() as src:
        assert list(csv.DictReader(src, delimiter="\t")) == r.events
    r.unchanged()
    Path(__file__).chmod(0o444)
    print(json.dumps({"registered_at_utc": r.registration, "counts": counts,
                      "outputs": {str(p): sha(p.read_bytes()) for p in output_paths},
                      "new_script_sha256": sha(Path(__file__).read_bytes()),
                      "status": "Frozen new supplement; all protected originals unchanged"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true")
    main(parser.parse_args().check_only)
