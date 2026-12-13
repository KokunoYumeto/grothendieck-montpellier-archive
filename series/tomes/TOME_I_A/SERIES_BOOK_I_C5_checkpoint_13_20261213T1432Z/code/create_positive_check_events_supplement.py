#!/usr/bin/env python3
"""Append existing positive-characteristic events; never rewrite earlier ledgers.

Standalone schema/evidence helpers were copied from the read/hash-bound earlier
supplement as a reference. No earlier script is imported, executed or changed.
This program performs records-integrity checks only, not mathematical tests.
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
PREFIX = "CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT"
PRESERVED = {
 "records/CURRENT_RUN_CHECK_EVENTS.tsv":"09d98e33ae524517b9af14b9f3066cd9dcbb67571e1d4837d0b4366e870a952c",
 "records/CURRENT_RUN_CHECK_EVENTS_README.md":"3f8eee0365be4af183e7d5525802a289dd1a0a55c0090d05b1e0ba11b26f572b",
 "records/CURRENT_RUN_CHECK_EVENTS_RECEIPT.json":"38a83a81dd439670321695862258b794c7eddf034163c9b00274ab704ea7c37d",
 "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv":"76a039eb50eafa04bd9ec2502f6a4e2c926744191ffe7c301ab57ae9dc4c0876",
 "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_README.md":"3e02c32186b1a9b4085e23ee5ecaf76dd5272db3409aab74b1c017fb7d93aa4d",
 "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_RECEIPT.json":"12954f6596f07333c4f2de3c40e5712e3807b0bf2ec8743ccbd7a6571ba78d88",
 "records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv":"265d0828fe1b6c8cb5ea42b1d292035b49823430ee7e79ad10eb44318d2f32f9",
 "records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.md":"c8c8e9994dedc36c056fc9fdb7b78ab76c32d99887b0f44e2125ceb9a147f742",
 "records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.receipt.json":"37468b434a3664b88ce126d7a2e6f20306f3a1b0847652066f039298921af7b9",
 "code/consolidate_current_run_check_events.py":"67983b3e9f5bc56488a525b6aa3f814a4992772b19726c67858f8f4baa511e3a",
 "code/create_uniform_check_events_supplement.py":"35f9c5cffd153f05ffaf7b141e3f8a0628d09369ffe7118cad6a51a172145457",
 "code/create_power_and_vertical_check_events_supplement.py":"fbe4fd8e11bd90f4f58d8fe880219798a1ae4e370618f33fedafc6ebb2918bd6",
}
APPROVAL = "records/APPROVED_POSITIVE_CHARACTERISTIC_MAIN_01.json"
APPROVAL_SHA = "7063b0da9960e1c586c0eb79079ab291b001189c456a60429939531270134f09"
COMPARISON = "records/independent/POSITIVE_CHARACTERISTIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json"
COMPARISON_SHA = "f23d8ce14d452ef4fcc6c18f8f3d9c9aa2a4296e5dac7fe2d24c9c2b2a1874ef"
FREEZE = "records/independent/POSITIVE_CHARACTERISTIC_ISOLATED_REPROOF.freeze.json"
CONTROL_SCRIPT = "code/check_positive_characteristic_controls.py"
TARGETS = {
 "E:VOL_III_D_SCHEMES:theorem-positive-characteristic-power-series-criterion",
 "E:VOL_III_D_SCHEMES_papers:theorem-positive-characteristic-power-series-criterion",
 "PAPER:ecbed200ce1f:theorem-positive-characteristic-power-series-criterion",
 "PAPER:9ccac8f2b802:theorem-positive-characteristic-power-series-criterion",
 "PAPER:41541ef43117:theorem-positive-characteristic-power-series-criterion",
}

SCHEMA = ['event_id', 'event_group_id', 'inventory_row_id', 'printed_statement_id', 'date', 'event_utc', 'source_time_value', 'event_time_basis', 'who', 'type', 'event_phase', 'outcome', 'mathematical_status_as_recorded', 'accepted_strict_full_main_reproof', 'accepted_at_utc', 'scope_quote', 'credit_quote', 'source_exposure_boundary', 'source_record_locator', 'source_record_sha256', 'quoted_fields_boundary', 'evidence_json', 'mapping_status', 'historical_checks_reference', 'registered_at_utc', 'registered_by', 'registration_is_strict_mathematical_movement', 'human_verification_claim', 'formal_verification_claim', 'notes']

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
    for name, expected in PRESERVED.items():
        assert sha(r.raw(name)) == expected, "Preserved input hash mismatch: " + name
    assert sha(r.raw(APPROVAL)) == APPROVAL_SHA
    assert sha(r.raw(COMPARISON)) == COMPARISON_SHA
    prior_paths = ["records/CURRENT_RUN_CHECK_EVENTS.tsv",
                   "records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv",
                   "records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv"]
    prior_ledgers = []
    for path, expected_count in zip(prior_paths, [358, 4, 24]):
        fields, rows = r.tab(path)
        assert fields == SCHEMA and len(rows) == expected_count
        prior_ledgers.extend(rows)
    assert len(prior_ledgers) == 386
    old_ids = {x["event_id"] for x in prior_ledgers}
    assert len(old_ids) == 386
    previous_receipt = r.obj("records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.receipt.json")
    assert previous_receipt["counts"]["combined_accepted_strict_full_main_groups"] == 5
    assert previous_receipt["counts"]["combined_strict_reconstruction_occurrences"] == 12
    _, inv = r.tab("INVENTORY.tsv")
    _, adj = r.tab("records/ADJUDICATIONS.tsv")
    r.inventory = {x["row_id"]: x for x in inv if x["row_id"] in TARGETS}
    r.adjudications = {x["row_id"]: x for x in adj if x["row_id"] in TARGETS}
    assert set(r.inventory) == set(r.adjudications) == TARGETS
    assert all(x["printed_label"] == "not printed" for x in r.inventory.values())
    assert all(x["printed_label"] == "not printed" for x in r.adjudications.values())
    history_hash = sha(r.raw("records/INPUT_CHECKS.tsv"))

    a, c, f = r.obj(APPROVAL), r.obj(COMPARISON), r.obj(FREEZE)
    assert set(c["exact_rows"]) == {x["row_id"] for x in a["approved_rows"]} == TARGETS
    assert {x["eid"] for x in a["human_placements"]} == TARGETS
    assert a["root_review_completed"] is True and a["strict_progress_review_movement"] is False
    assert c["checked_at"] == a["root_approved_at"] == "2026-12-10T04:57:08.950468+00:00"
    assert a["root_comparison_receipt"] == COMPARISON and a["root_comparison_receipt_sha256"] == COMPARISON_SHA
    assert sha(r.raw(FREEZE)) == c["freeze_receipt_sha256"]
    freeze_time = f["actual_utc_times"]["proof_completed_and_frozen"]
    assert freeze_time == c["independent_freeze_utc"] == "2026-12-10T04:27:56.366789+00:00"
    assert f["record_whole_file_sha256"] == c["proof_sha256"]
    assert f["status"] == "complete" and f["retained_mathematical_gaps"] == []
    frozen_evidence = [r.evidence(path, recorded, "root-approved frozen input; registrar hashes only")
                       for path, recorded in a["frozen_input_hashes"].items()]
    proof = r.evidence(c["proof_record"], c["proof_sha256"], "complete frozen isolated proof")
    statement = r.evidence(f["statement_path"], f["statement_sha256"], "initial statement-only packet")
    root_text = r.evidence(c["comparison_record"], c["comparison_sha256"], "complete later source-aware root comparison; no original composition date inferred")
    target = r.evidence(c["target_reading"]["path"], c["target_reading"]["sha256"], "target source recorded as read by root; registrar hashes only")
    human_receipt = r.evidence(c["human_provenance_receipt"], c["human_provenance_receipt_sha256"], "approved source-placement and historical-credit metadata; not a mathematical review by registrar")
    human_freeze = r.evidence("records/HUMAN_POWER_SERIES_POSITIVE_FREEZE.json", c["human_provenance_freeze_sha256"], "separate human-provenance freeze")
    control_path = c["control_receipt"]
    control = r.obj(control_path)
    assert sha(r.raw(control_path)) == c["control_receipt_sha256"]
    assert control["checked_at"] == "2026-12-10T04:40:34.107371+00:00"
    assert control["formal_verification"] is False
    control_program = r.evidence(CONTROL_SCRIPT, control["script_sha256"], "original finite-control program; not executed")
    finite_counts = {
        "assembly_cases": len(control["assembly_controls"]),
        "perfect_field_square_zero_cases": len(control["perfect_field_square_zero_controls"]),
        "recorded_multiplicativity_checks": sum(x["multiplicativity_checks"] for x in control["perfect_field_square_zero_controls"]),
        "inseparable_adverse_cases": len(control["inseparable_adverse_controls"])}
    assert finite_counts == {"assembly_cases": 16, "perfect_field_square_zero_cases": 3,
                             "recorded_multiplicativity_checks": 3400, "inseparable_adverse_cases": 4}
    assert all(all(x[key] is True for key in ["rational_series_inverse_identity", "finite_frobenius_reconstruction", "coefficient_powers_have_zero_derivative"])
               for x in control["assembly_controls"])

    for index, item in enumerate(a["approved_rows"]):
        rid = item["row_id"]
        row = r.adjudications[rid]
        for key in ["mathematical_status", "checked_scope", "relation_to_input", "proof_record", "proof_sha256", "comparison_record", "comparison_sha256", "credited_to", "human_source_placement", "remaining_admission_work"]:
            assert row[key] == item[key], (rid, key)
        assert row["mathematical_status"] == "proved"
        assert row["recorded_at"] == "2026-12-10T04:57:11.563930+00:00"
        assert row["event_id"] not in old_ids
        placement = next(x for x in a["human_placements"] if x["eid"] == rid)
        r.add(source=FREEZE, pointer="#/actual_utc_times/proof_completed_and_frozen;#/result",
              row_id=rid, when=freeze_time, who=c["independent_worker"], kind="independent re-proof",
              phase="accepted same-model strict statement-only full-main reconstruction",
              group="STRICT_FREEZE:POSITIVE_CHARACTERISTIC", strict=True, accepted_at=c["checked_at"],
              outcome="The complete isolated main-statement reconstruction was frozen at its original recorded time and later accepted at this exact occurrence. One physical reconstruction covers five variants; acceptance is separately dated.",
              scope=jdump({key: f[key] for key in ["status", "result", "retained_mathematical_gaps"]}),
              boundary=c["exposure_boundary"],
              evidence=[proof, statement, r.evidence(COMPARISON, COMPARISON_SHA, "later root acceptance and exact five-occurrence binding")],
              quote_boundary="scope_quote is exact selected frozen-receipt content. The recorded bounded human field-lemma access and isolation limits remain in the full frozen receipt; later target/provenance exposure is separate.",
              notes="The original completion/freeze time is used; earlier derivation completion was not precisely timed and is not invented. No target or source-placement reading is attributed to the isolated period beyond its actual log.")
        r.add(source=control_path, pointer="#/checked_at", row_id=rid,
              when=control["checked_at"], who=control["who"], kind="computation or formal certificate",
              phase="finite exact computation; not formal verification", group="COMPUTATION:POSITIVE_CHARACTERISTIC",
              outcome="Previously recorded controls contain 16 assembly cases, three perfect-field square-zero cases recording 3,400 multiplicativity checks, and four inseparability adverse cases. The registrar only counts recorded entries and does not rerun mathematical tests.",
              scope=jdump({key: value for key, value in control.items() if key not in {"checked_at", "who"}}),
              boundary=control["limits"], evidence=[control_program],
              quote_boundary="scope_quote is the exact control object except actor/time fields. Counts in the outcome are derived from existing list lengths and recorded integer totals, not new test runs.",
              notes="Finite controls are not promoted to a proof of infinite absolute-rank obstructions, arbitrary universal lifting, or a formal certificate.")
        r.add(source=COMPARISON, pointer="#/checked_at;#/exact_rows", row_id=rid,
              when=c["checked_at"], who=c["who"], kind="targeted proof check",
              phase="post-freeze source-aware root comparison", group="ROOT_COMPARISON:POSITIVE_CHARACTERISTIC",
              outcome=c["outcome"], scope=c["outcome"],
              boundary=c["root_full_review"] + " " + c["exposure_boundary"],
              evidence=[proof, root_text, target, r.evidence(control_path, c["control_receipt_sha256"], "separately timed finite controls"), human_receipt, human_freeze],
              quote_boundary="outcome and scope_quote are exact root-receipt outcome. All actual later root human readings and limitations remain in that receipt. The registrar makes no new human-source reading claim.",
              basis="Root comparison receipt checked_at is the completed source-aware review/acceptance time; it is not the comparison file's original composition time or filesystem mtime",
              notes="The original root-comparison composition time is not independently supplied; no additional creation event is dated from mtime. Inherited inputs already claimed the result proved, so strict progress from open input remains zero.")
        r.add(source=APPROVAL, pointer="#/root_approved_at;#/approved_rows/" + str(index),
              row_id=rid, when=a["root_approved_at"], who=a["root_reader"], kind="administrative metadata supplement",
              phase="root acceptance and source-placement metadata", group="ROOT_METADATA:POSITIVE_CHARACTERISTIC",
              outcome="Root approved this exact occurrence's scope, inherited credits, proof/comparison bindings, human-source placement and remaining admission work. Source placement is administrative metadata, not an additional mathematical check or independent reconstruction.",
              scope=jdump({"approved_occurrence": item, "approved_human_placement_metadata": placement}),
              status=item["mathematical_status"],
              boundary="Administrative acceptance/provenance metadata from the root-approved packet. No human theorem is rechecked, no source tier is newly decided by the registrar, and no printed admission is made.",
              evidence=[human_receipt, human_freeze, r.evidence("records/ADJUDICATIONS.tsv", role="current accepted metadata snapshot"), r.evidence("INVENTORY.tsv", role="current exact occurrence snapshot")],
              quote_boundary="scope_quote contains the exact approved_rows item and matching exact human_placements item. Existing correct credits, historical source variants, access limits and whole-entry/component tiers are preserved.",
              basis="Approval packet root_approved_at timestamps its grouped approval; no separate file-write timestamp is invented",
              notes="The five source-placement rows remain within this administrative group. They do not add five mathematical reviews or another strict proof group.")
        r.add(source="records/ADJUDICATIONS.tsv", pointer="[row_id=" + rid + ";event_id=" + row["event_id"] + "]",
              row_id=rid, when=row["recorded_at"], who=row["who"], kind="targeted proof check",
              phase="accepted adjudication: source-aware proof review/use", group="ADJUDICATION:POSITIVE_CHARACTERISTIC_MAIN_01",
              event_id=row["event_id"], status=row["mathematical_status"], scope=row["checked_scope"], credit=row["credited_to"],
              outcome="Previously accepted adjudication at this exact occurrence. Registration preserves the original event ID, actor wording, timestamp and proved verdict without repeating the review.",
              boundary="Source-aware root acceptance of an independently frozen proof. Exact recorded relation_to_input: " + row["relation_to_input"],
              evidence=[proof, root_text, r.evidence(APPROVAL, APPROVAL_SHA, "root approval and exact occurrence binding")],
              quote_boundary="Actor, original event ID, source time, checked scope, credited_to and mathematical status are verbatim adjudication fields; the generic worker wording is not silently replaced.",
              basis="ADJUDICATIONS.tsv/recorded_at is the actual registry adjudication time, separate from the earlier root acceptance and proof freeze",
              notes="Five original occurrence IDs share one physical registry approval-batch group; no five new proofs are claimed.")

    r.events.sort(key=lambda x: (x["event_utc"], x["event_group_id"], x["inventory_row_id"], x["event_id"]))
    assert len(r.events) == 25
    assert len({x["event_id"] for x in r.events}) == 25
    assert not old_ids.intersection(x["event_id"] for x in r.events)
    assert {x["inventory_row_id"] for x in r.events} == TARGETS
    assert all(not x["printed_statement_id"] for x in r.events)
    assert all(x["registration_is_strict_mathematical_movement"] == "false" for x in r.events)
    groups = collections.defaultdict(list)
    for event in r.events:
        groups[event["event_group_id"]].append(event)
    assert len(groups) == 5 and all(len(rows) == 5 for rows in groups.values())
    combined = prior_ledgers + r.events
    strict = [x for x in combined if x["accepted_strict_full_main_reproof"] == "true"]
    strict_groups = collections.defaultdict(list)
    for event in strict:
        strict_groups[event["event_group_id"]].append(event["inventory_row_id"])
    assert len(combined) == 411 and len(strict) == 17 and len(strict_groups) == 6
    assert len({x["inventory_row_id"] for x in strict}) == 17
    assert len({x["event_group_id"] for x in combined}) == 299
    physical_groups = [{"event_group_id": key, "occurrence_events": len(rows),
                        "event_utc": sorted({x["event_utc"] for x in rows}),
                        "inventory_rows": sorted({x["inventory_row_id"] for x in rows}),
                        "event_ids": [x["event_id"] for x in rows], "phase": rows[0]["event_phase"]}
                       for key, rows in sorted(groups.items())]
    inherited_unresolved = previous_receipt["inherited_unresolved_items_still_unresolved"]
    inherited_undated = previous_receipt["new_undated_events_left_unresolved"]
    assert len(inherited_unresolved) == 10 and len(inherited_undated) == 1
    new_undated = [{"source": c["comparison_record"], "sha256": c["comparison_sha256"],
                    "issue": "No independently recorded original composition/freeze timestamp for the root-comparison prose. The actual root review is dated by checked_at; filesystem mtime is neither read nor substituted for composition.",
                    "creation_event_emitted": False}]
    counts = {"prior_occurrence_events_preserved": 386, "new_occurrence_events": 25,
              "new_physical_or_work_event_groups": 5, "combined_occurrence_events": 411,
              "combined_event_groups": 299, "combined_accepted_strict_full_main_groups": 6,
              "combined_strict_reconstruction_occurrences": 17,
              "new_accepted_adjudication_occurrences": 5, "new_proved_adjudications": 5,
              "source_placement_rows_classified_as_administrative_metadata": 5,
              "source_placement_rows_counted_as_new_mathematical_checks": 0,
              "earlier_unresolved_metadata_items_preserved": 10,
              "earlier_undated_vertical_composition_items_preserved": 1,
              "new_undated_root_comparison_composition_items": 1,
              "new_mathematical_reviews_performed": 0, "new_strict_progress_from_open_input": 0}
    r.unchanged()
    if check_only:
        print(json.dumps({"check_only": True, "counts": counts, "groups": physical_groups,
                          "source_hashes_verified": True, "outputs_written": False}, ensure_ascii=False, indent=2))
        return

    outputs = [RECORDS / (PREFIX + suffix) for suffix in [".tsv", ".md", ".receipt.json"]]
    assert all(not p.exists() for p in outputs), "Refusing to overwrite an immutable supplement"
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=SCHEMA, delimiter="\t", lineterminator="\n")
    writer.writeheader(); writer.writerows(r.events)
    ledger_data = stream.getvalue().encode()
    readme = """# Positive-characteristic acceptance event supplement

This append-only administrative supplement preserves all **386** earlier occurrence events and adds **25** events in **five** physical/work groups. The combined ledger has **411** occurrence events and **299** groups. Six accepted strict full-main reconstruction groups cover **17 exact inventory occurrences**. One physical positive-characteristic reconstruction covers five registered variants; five occurrence rows do not mean five independent proofs or five workers.

## Physical groups and actual dates

| Physical/work group | Occurrence events | Actual source event UTC |
| --- | ---: | --- |
"""
    for group in physical_groups:
        readme += "| `" + group["event_group_id"] + "` | 5 | " + "; ".join(group["event_utc"]) + " |\n"
    readme += """
The original proof completion/freeze remains **2026-12-10 04:27:56.366789 UTC**. The finite controls remain **04:40:34.107371 UTC**. Root review and approval metadata remain **04:57:08.950468 UTC**. The five original registry adjudication IDs retain the distinct time **04:57:11.563930 UTC**. No acceptance is backdated to the proof freeze, and no filesystem modification time is used as a proof or comparison composition time.

The control record contains 16 assembly cases, three perfect-field square-zero cases recording 3,400 multiplicativity checks, and four inseparability adverse cases. This registrar counts existing metadata only; no mathematical control program or proof test was rerun. The finite/infinite limits and explicit absence of formal verification are preserved.

The five source-placement rows are preserved within the **administrative acceptance-metadata group**. They are not additional mathematical checks, strict reconstructions, or human expert verification. The complete approved credit/access/tier metadata is copied at its exact occurrence boundary; source reading is attributed to its recorded readers, not to this registrar.

## Exact five occurrences

"""
    for rid in sorted(TARGETS):
        readme += "- `" + rid + "`\n"
    readme += """
All five mathematical adjudications are recorded as proved. Every printed statement identifier remains empty. No final printed ledger, chapter admission, new mathematical verdict or newly settled open result is asserted by this registration. The source receipts explicitly record zero strict progress from previously open input.

## Preserved unresolved boundaries

The ten earlier unresolved metadata/mapping/actor/date items remain unresolved. The original undated root vertical-proof composition boundary remains unchanged. The root positive-characteristic comparison also has no separately supplied original composition/freeze timestamp; only its documented completed review/acceptance is registered. Its filesystem mtime is not read or used. No extra creation event is invented.

The earlier power/vertical supplement's exclusion of positive-characteristic acceptance was accurate at its own registration time. This later supplement appends the now-documented acceptance without altering that earlier boundary. The uniform pending-item resolution and exact vertical numerical-control mapping correction remain in their preserved receipts; they are not erased, duplicated, or broadened here.

## Integrity and reproduction

The baseline, uniform supplement, power/vertical supplement, all earlier scripts, frozen proofs and receipts, inventory, adjudications, and inherited-check registry are unchanged. All newly bound frozen-source hashes were checked against held bytes. Earlier embedded source hashes remain historical snapshots and are not rewritten to match later mutable registries.

The standalone script copies established schema/evidence helpers as text from the earlier reference; it does not import, execute, or modify earlier scripts. Its `--check-only` mode validates record schemas, exact occurrence bindings, timestamps, counts and source hashes without writing. Normal mode exclusively creates these three new supplement files and refuses overwrite. The outputs and new script are made read-only.

No mathematical reviews, mathematical tests, source-placement adjudications, human expert checks, formal verifications, central registry edits, uploads, or archives are performed by this registrar. New strict mathematical movement is zero.
"""
    readme += "\nRegistration UTC: `" + r.registration + "`.\n\nRegistrar: " + REGISTRAR + ".\n"
    readme_data = readme.encode()
    receipt = {
        "kind": "immutable_positive_characteristic_current_run_check_event_supplement",
        "registered_at_utc": r.registration, "registered_by": REGISTRAR,
        "exact_schema": SCHEMA, "counts": counts, "new_physical_group_summary": physical_groups,
        "exact_new_occurrences": sorted(TARGETS),
        "combined_accepted_strict_exact_rows": dict(sorted(strict_groups.items())),
        "original_event_times": [{key: x[key] for key in ["event_id", "event_group_id", "inventory_row_id", "source_time_value", "event_utc", "accepted_at_utc", "event_time_basis"]} for x in r.events],
        "original_adjudication_ids_preserved": {rid: r.adjudications[rid]["event_id"] for rid in sorted(TARGETS)},
        "preserved_prior_files_sha256": PRESERVED,
        "earlier_unresolved_metadata_items_preserved": inherited_unresolved,
        "earlier_undated_vertical_composition_boundary_preserved": inherited_undated,
        "new_undated_root_comparison_boundary": new_undated,
        "prior_exact_mapping_resolution_preserved": previous_receipt["exact_mapping_and_pending_scope_resolution"],
        "prior_uniform_pending_resolution_preserved": previous_receipt["pending_uniform_resolution_already_in_preserved_supplement"],
        "prior_positive_exclusion_boundary": "The power/vertical supplement truthfully excluded positive acceptance at its own registration time. This later accepted record supplements that snapshot without rewriting it.",
        "finite_control_counts_from_existing_record": finite_counts,
        "finite_control_limit_quote": control["limits"],
        "source_placement_classification": "Five exact source-placement rows are retained only within the administrative acceptance-metadata events; zero additional mathematical-check events or strict proof groups arise from source placement.",
        "input_evidence_sha256": {r.short(p): sha(data) for p, data in sorted(r.cache.items(), key=lambda pair: str(pair[0]))},
        "inherited_check_registry_observed_sha256": history_hash,
        "script_path": str(Path(__file__).resolve()), "script_sha256": sha(Path(__file__).read_bytes()),
        "reference_scripts_executed_or_imported": False,
        "output_sha256": {outputs[0].name: sha(ledger_data), outputs[1].name: sha(readme_data)},
        "created_supplement_files_only": [str(p) for p in outputs],
        "new_code_created_separately": str(Path(__file__).resolve()),
        "filesystem_mode": "0444", "immutable_policy": "Exclusive creation, read-only, no in-place amendment; later work requires a new named supplement.",
        "all_printed_statement_ids_empty": True, "printed_CHECK_EVENTS_created": False,
        "all_prior_386_events_unchanged": True,
        "frozen_inputs_modified": False, "central_registries_modified": False,
        "mathematical_tests_or_control_programs_rerun": False,
        "new_mathematical_reviews_performed": 0, "new_strict_progress_from_open_input": 0,
        "human_or_formal_verification_claimed": False, "uploads_or_archives_created": False,
        "administrative_exposure_boundary": "Post-freeze records administration only. Approval/comparison/freeze/control metadata and exact current registry rows were read. Proofs, source-placement artifacts, target source and control code were hash-bound without a new mathematical review or execution. The first large approval display was truncated in provenance metadata; all decisive event/schema fields were retrieved separately. No external source was opened.",
    }
    receipt_data = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
    r.unchanged()
    for path, data in zip(outputs, [ledger_data, readme_data, receipt_data]):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(fd, "wb") as out:
            out.write(data); out.flush(); os.fsync(out.fileno())
    with outputs[0].open() as src:
        assert list(csv.DictReader(src, delimiter="\t")) == r.events
    r.unchanged()
    Path(__file__).chmod(0o444)
    print(json.dumps({"registered_at_utc": r.registration, "counts": counts,
                      "outputs": {str(p): sha(p.read_bytes()) for p in outputs},
                      "script_sha256": sha(Path(__file__).read_bytes()),
                      "status": "New positive supplement frozen; all prior protected inputs unchanged"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true")
    main(parser.parse_args().check_only)
