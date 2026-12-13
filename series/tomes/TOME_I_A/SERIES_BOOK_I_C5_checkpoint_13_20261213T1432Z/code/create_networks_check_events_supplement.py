#!/usr/bin/env python3
"""Additive network event registration, with no new mathematical adjudication.

The schema and evidence helper pattern were read from the valuation registrar.
No earlier registrar is imported or executed, and no mathematical control runs.
Normal mode exclusively creates three supplement files and freezes this script.
Check-only mode writes nothing. Verify-frozen mode reproduces all three byte
streams with the stored registration time, provided the inputs are unchanged.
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
RECORDS = TOME / "records"
PREFIX = "CURRENT_RUN_CHECK_EVENTS_NETWORKS_SUPPLEMENT"
REGISTRAR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/network_main_isolated; administrative registration"
PREVIOUS = "records/CURRENT_RUN_CHECK_EVENTS_VALUATION_SUPPLEMENT.receipt.json"
PREVIOUS_SHA = "cfbeb6e610ccb614c25ced14f49dc7c30932902820da54d6bb7b0c5f36015306"
REFERENCE_SCRIPT = "code/create_valuation_check_events_supplement.py"
REFERENCE_SCRIPT_SHA = "1da28b66456f6ef75446cf9a427bcb761f96b290e4ebc4185437f6aea96dc028"
SCHEMA = ["event_id", "event_group_id", "inventory_row_id", "printed_statement_id", "date", "event_utc", "source_time_value", "event_time_basis", "who", "type", "event_phase", "outcome", "mathematical_status_as_recorded", "accepted_strict_full_main_reproof", "accepted_at_utc", "scope_quote", "credit_quote", "source_exposure_boundary", "source_record_locator", "source_record_sha256", "quoted_fields_boundary", "evidence_json", "mapping_status", "historical_checks_reference", "registered_at_utc", "registered_by", "registration_is_strict_mathematical_movement", "human_verification_claim", "formal_verification_claim", "notes"]
CASES = {
    "NETWORK_MAIN": {
        "rid": "E:VOL_III_D_SCHEMES_papers:theorem-network-reconstruction",
        "approval": "records/APPROVED_NETWORK_MAIN_ISOLATED_RECONSTRUCTION.json",
        "approval_sha": "bf7bad9f362e4d359a4a62aabb8786aad33921b95b145dddeaf0546549a5ae73",
        "root": "records/independent/NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json",
        "root_sha": "4f64d382971f49ab7bec664f2c7b9fdd34ddae9555517a52c0702b5f48a62384",
        "freeze": "records/independent/NETWORK_MAIN_ISOLATED_RECEIPT.json",
        "freeze_sha": "3c40323342bd68b357e9b20800892b74cae27552d1d5d83da50ee273c09c22ba",
        "post": "records/independent/NETWORK_MAIN_POSTFREEZE_TARGET_COMPARISON_RECEIPT.json",
        "post_sha": "a2646135d0e33cf8ef2bb24bf00df734410347d69e4d3e9867598e9e48d82459",
        "control": "records/NETWORK_MAIN_CONTROL.json",
        "control_code": "code/check_network_main_controls.py",
        "approval_time": "2026-12-10T05:24:29.816950+00:00",
        "original_adjudication_id": "CURRENT:cc8954c205960ae9",
    },
    "NETWORK_SOURCE": {
        "rid": "E:VOL_III_D_SCHEMES_papers:theorem-network-source",
        "approval": "records/APPROVED_NETWORK_SOURCE_ISOLATED_RECONSTRUCTION.json",
        "approval_sha": "64640f530f28a96cd5cd4848bb7913319098e300e8b2c11a208eae65a806848b",
        "root": "records/independent/NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON_RECEIPT.json",
        "root_sha": "17740b44a8b153290a9843c23f6f79ff76321607f2def58adf29123ed8856456",
        "freeze": "records/independent/NETWORK_SOURCE_ISOLATED_EXPOSURE_RECEIPT.json",
        "freeze_sha": "37d7e6145de1d6fa4f3e2882a9b82242dc0489ecb14231617d2aa118612f0b92",
        "post": "records/independent/NETWORK_SOURCE_POSTFREEZE_EXPOSURE_RECEIPT.json",
        "post_sha": "5df54ef4e807e039af55b483940cd00698d3e55bd13e7b4dea509d5c70ccba64",
        "control": "records/NETWORK_SOURCE_CONTROL.json",
        "control_code": "code/check_network_source_controls.py",
        "approval_time": "2026-12-10T05:39:15.647832+00:00",
        "original_adjudication_id": "CURRENT:7eb505e5882165e9",
    },
}
PRIOR_LEDGERS = [
    ("records/CURRENT_RUN_CHECK_EVENTS.tsv", 358),
    ("records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv", 4),
    ("records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv", 24),
    ("records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.tsv", 25),
    ("records/CURRENT_RUN_CHECK_EVENTS_VALUATION_SUPPLEMENT.tsv", 7),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def jdump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def utc(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("Source time lacks timezone: " + value)
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


class Registrar:
    def __init__(self, registration):
        self.registration = utc(registration)
        self.cache = {}
        self.events = []
        self.inventory = {}
        self.adjudications = {}

    def resolve(self, name):
        p = Path(name)
        if not p.is_absolute():
            p = TOME / p
        p = p.resolve()
        assert p == TOME or TOME in p.parents, "Only TOME_I_A inputs are permitted"
        return p

    def short(self, name):
        return str(self.resolve(name).relative_to(TOME))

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
        return {
            "path": self.short(name), "role": role,
            "recorded_sha256": recorded or "", "observed_sha256": actual,
            "recorded_hash_matches": actual == recorded if recorded else None,
        }

    def add(self, *, case, source, pointer, when, who, kind, phase, group,
            outcome, scope, boundary, quote_boundary, evidence=(), strict=False,
            accepted_at="", notes="", basis=None):
        rid = case["rid"]
        assert rid in self.inventory and "TOME_I_A" in who
        event_utc = utc(when)
        eid = "CURRENT_RUN:" + sha(jdump([self.short(source), pointer, rid, phase, when]).encode())[:20]
        row = dict.fromkeys(SCHEMA, "")
        row.update(
            event_id=eid, event_group_id=group, inventory_row_id=rid,
            printed_statement_id="", date=event_utc[:10], event_utc=event_utc,
            source_time_value=when,
            event_time_basis=basis or "Exact recorded source timestamp identified by the locator; no filesystem time or registration time substituted",
            who=who, type=kind, event_phase=phase, outcome=outcome,
            mathematical_status_as_recorded=self.adjudications[rid]["mathematical_status"],
            accepted_strict_full_main_reproof="true" if strict else "false",
            accepted_at_utc=utc(accepted_at) if accepted_at else "",
            scope_quote=scope, credit_quote=self.adjudications[rid]["credited_to"],
            source_exposure_boundary=boundary,
            source_record_locator=self.short(source) + pointer,
            source_record_sha256=sha(self.raw(source)),
            quoted_fields_boundary=quote_boundary + "; credit_quote is exact later ADJUDICATIONS.tsv snapshot metadata, not a claim that all later credits existed at this earlier event time",
            evidence_json=jdump([self.evidence(source, role="source event receipt"), *evidence]),
            mapping_status="exact inventory row",
            historical_checks_reference="records/INPUT_CHECKS.tsv; old inherited references and old event ledgers remain unchanged",
            registered_at_utc=self.registration, registered_by=REGISTRAR,
            registration_is_strict_mathematical_movement="false",
            human_verification_claim="none claimed by this registration",
            formal_verification_claim="none claimed by this registration",
            notes=notes,
        )
        self.events.append(row)

    def unchanged(self):
        for path, data in self.cache.items():
            assert path.read_bytes() == data, "Protected input changed during registration: " + str(path)


def build(registration):
    r = Registrar(registration)
    r.evidence(PREVIOUS, PREVIOUS_SHA, "frozen baseline-through-valuation receipt")
    prev = r.obj(PREVIOUS)
    assert prev["exact_schema"] == SCHEMA
    assert prev["counts"]["combined_occurrence_events"] == 418
    assert prev["counts"]["combined_event_groups"] == 306
    preserved = dict(prev["preserved_prior_files_sha256"])
    preserved[PREVIOUS] = PREVIOUS_SHA
    preserved[REFERENCE_SCRIPT] = REFERENCE_SCRIPT_SHA
    for name, digest in prev["output_sha256"].items():
        preserved["records/" + name] = digest
    for name, digest in preserved.items():
        r.evidence(name, digest, "immutable prior ledger, receipt, or registrar")
    # Preserve hash-bound earlier independent artifacts; do not re-read mathematics.
    earlier_frozen = {}
    for name, digest in prev["input_evidence_sha256"].items():
        if name.startswith("records/independent/"):
            r.evidence(name, digest, "earlier frozen valuation evidence; hash-only preservation")
            earlier_frozen[name] = digest
    old = []
    for name, expected_count in PRIOR_LEDGERS:
        fields, rows = r.tab(name)
        assert fields == SCHEMA and len(rows) == expected_count
        old.extend(rows)
    assert len(old) == len({x["event_id"] for x in old}) == 418
    assert len({x["event_group_id"] for x in old}) == 306
    old_strict = [x for x in old if x["accepted_strict_full_main_reproof"] == "true"]
    assert len(old_strict) == 17 and len({x["event_group_id"] for x in old_strict}) == 6
    _, inventory = r.tab("INVENTORY.tsv")
    _, adjudications = r.tab("records/ADJUDICATIONS.tsv")
    target_ids = {c["rid"] for c in CASES.values()}
    r.inventory = {x["row_id"]: x for x in inventory if x["row_id"] in target_ids}
    r.adjudications = {x["row_id"]: x for x in adjudications if x["row_id"] in target_ids}
    assert set(r.inventory) == set(r.adjudications) == target_ids
    # These snapshots are protected inputs only. No census event or tier decision.
    census = r.obj("records/HUMAN_ENTRY_CENSUS.json")
    r.raw("records/HUMAN_ENTRY_CENSUS.tsv")
    history_hash = sha(r.raw("records/INPUT_CHECKS.tsv"))
    missing_initial = None
    time_boundaries = []
    human_exposures = {}
    controls = {}
    accepted = []
    old_adjudication_bindings = []
    new_undated = []
    all_network_artifacts = {}

    for tag, case in CASES.items():
        for field, digest_field in [("approval", "approval_sha"), ("root", "root_sha"),
                                    ("freeze", "freeze_sha"), ("post", "post_sha")]:
            r.evidence(case[field], case[digest_field], "exact accepted network evidence")
        a, c, f, p, control = [r.obj(case[x]) for x in ["approval", "root", "freeze", "post", "control"]]
        rid = case["rid"]
        row = r.adjudications[rid]
        prior = a["prior_adjudication_before_metadata_addition"]
        assert a["exact_rows"] == c["exact_rows"] == [rid]
        assert len(a["human_placements"]) == 1
        placement = a["human_placements"][0]
        assert placement["eid"] == rid and placement["printed_admission"] is False
        assert a["root_approved_at"] == c["checked_at"] == case["approval_time"]
        assert a["root_comparison_receipt"] == case["root"]
        assert a["root_comparison_receipt_sha256"] == case["root_sha"]
        assert a["mathematical_status_changed"] is c["mathematical_status_changed"] is False
        assert a["strict_progress_review_movement"] is c["strict_progress_review_movement"] is False
        assert a["printed_admission"] is c["printed_admission"] is False
        assert row["printed_label"] == r.inventory[rid]["printed_label"] == "not printed"
        assert row["credited_to"] == r.inventory[rid]["credited_to"]
        for key in ["row_id", "mathematical_status", "checked_scope", "proof_record",
                    "proof_sha256", "comparison_record", "comparison_sha256",
                    "recorded_at", "event_id"]:
            assert row[key] == prior[key], (rid, key)
        assert row["event_id"] == case["original_adjudication_id"]
        old_rows = [x for x in old if x["event_id"] == row["event_id"]]
        assert len(old_rows) == 1 and old_rows[0]["inventory_row_id"] == rid
        old_adjudication_bindings.append({
            "row_id": rid, "original_event_id": row["event_id"],
            "original_recorded_at": row["recorded_at"],
            "baseline_event_already_present": True, "duplicate_event_emitted": False,
            "metadata_changed_fields_not_new_adjudication": ["credited_to", "remaining_admission_work"],
        })
        actor = c["independent_worker"]
        proof = r.evidence(c["proof_record"], c["proof_sha256"], "accepted final proof; registrar hashes only")
        root_text = r.evidence(c["comparison_record"], c["comparison_sha256"], "completed root comparison; registrar hashes only")
        control_evidence = r.evidence(case["control"], c["control_sha256"], "already completed finite controls; not rerun")
        control_code = r.evidence(case["control_code"], control["script_sha256"], "finite control code; hash only, not imported or executed")
        for name, digest in a.get("frozen_artifact_hashes", {}).items():
            r.evidence(name, digest, "approval-bound frozen network artifact")
        for name, digest in c.get("frozen_artifact_hashes", {}).items():
            name = name if "/" in name else "records/independent/" + name
            r.evidence(name, digest, "root-bound frozen network artifact")
        # Earlier source-assisted proof bytes remain bound, not replaced.
        r.evidence(prior["proof_record"], prior["proof_sha256"], "preserved earlier source-assisted proof")
        r.evidence(prior["comparison_record"], prior["comparison_sha256"], "preserved earlier source-aware comparison")

        if tag == "NETWORK_MAIN":
            assert f["theorem"]["target_occurrence"] == p["assigned_occurrence"] == rid
            assert f["freeze"]["time_utc"] == c["independent_freeze_utc"] == "2026-12-10T05:13:39Z"
            assert p["independence_boundary"]["first_target_exposure_utc"] == c["first_worker_target_exposure_utc"] == "2026-12-10T05:14:51Z"
            initial = next(x for x in f["chronology"] if x["sequence"] == 3)
            initial_time = initial["clock_sample_after_utc"]
            initial_pointer = "#/chronology/2;#/chronology/3"
            assert initial_time == "2026-12-10T05:10:20Z"
            statement = r.evidence(f["assigned_input"]["path"], f["assigned_input"]["file_sha256"], "statement-only packet; hash only in this task")
            missing_initial = {
                "row_id": rid, "original_path_used": r.short(f["freeze"]["proof_path"]),
                "recorded_initial_sha256": initial["initial_derivation_sha256"],
                "recorded_initial_bytes": initial["initial_derivation_bytes"],
                "initial_hash_measurement_clock_after_utc": next(x for x in f["chronology"] if x["sequence"] == 4)["clock_sample_after_utc"],
                "separately_held_initial_bytes_available": False,
                "initial_bytes_reverified_by_registrar": False,
                "current_path_contains_final_version": True,
                "current_final_sha256": c["proof_sha256"],
                "recorded_hash_matches_current_initial_bytes": None,
                "root_boundary_exact": c["initial_derivation_boundary"],
                "disposition": "Preserve original hash/time attestation and explicit missing-byte boundary. Do not invent a recovered snapshot or compare the old hash with the final bytes.",
            }
            initial_evidence = [statement, missing_initial, r.evidence(case["root"], case["root_sha"], "root acknowledgment of missing initial bytes")]
            initial_scope = {"initial_derivation_event": initial, "initial_derivation_boundary": c["initial_derivation_boundary"]}
            initial_basis = "Original receipt chronology sequence 3 clock_sample_after_utc: observed completion boundary for the initial write, not an independently measured creation timestamp. Initial hash measurement has its own later recorded clock."
            initial_boundary = "Sole assigned statement before derivation. No target/team proof before final freeze. Later human-primary verification is a separate recorded stage."
            final_time = f["freeze"]["time_utc"]
            final_scope = f["theorem"]
            final_boundary = "Statement-only initial derivation, followed by logged human primary lemma verification before final freeze; no target/team proof before final freeze. Initial bytes were not separately retained."
            final_pointer = "#/freeze/time_utc;#/theorem"
            post_time = p["freeze"]["time_utc"]
            post_text = r.evidence(p["freeze"]["comparison_path"], p["freeze"]["comparison_sha256"], "worker postfreeze source-aware comparison")
            post_scope = p["verdict"]
            post_pointer = "#/freeze/time_utc;#/verdict"
            post_boundary = "First target exposure 2026-12-10T05:14:51Z, after 05:13:39Z freeze; exact paper/index scope and later Ferrand/Stacks primary readings recorded in the source-aware comparison receipt."
            human_exposures[tag] = {
                "before_initial_derivation": [],
                "between_initial_and_final": f["human_source_page_reads"],
                "pre_freeze_search_and_read_chronology": [x for x in f["chronology"] if x["sequence"] in [5, 6]],
                "postfreeze_worker_reads": p["human_primary_source_reads"],
                "postfreeze_worker_read_clock": "2026-12-10T05:16:19Z",
                "postfreeze_reads_counted_with_comparison": True,
                "root_reads": c["human_readings"],
                "root_reads_counted_with_root_comparison": True,
            }
            controls[tag] = {
                "fraction_equivalence_pairs": sum(x["fraction_equivalence_pairs"] for x in control["localizations"]),
                "compatible_germ_families": control["compatible_germ_families"],
                "operation_pairs": control["operation_pairs"],
                "embedded_point_unit_controls": control["embedded_nilpotent_control"]["bounded_local_unit_multiplier_checks"],
                "adverse_detecting_conditions": 2,
                "scope_quote": control["scope"],
            }
            assert controls[tag]["fraction_equivalence_pairs"] == 1166400
            control_time = control["completed_at"]
            control_actor = control["worker"]
            control_scope = {k: v for k, v in control.items() if k not in ["started_at", "completed_at", "worker"]}
            control_limit = control["scope"]
            control_pointer = "#/completed_at"
            time_boundaries.append({"row_id": rid, "initial_statement_read_time": None, "source_record": case["freeze"] + "#/chronology/0", "note": f["chronology"][0]["time_note"], "invented_statement_read_event": False})
        else:
            assert f["target_occurrence"] == p["target_occurrence"] == rid
            assert f["final_proof"]["frozen_at_utc"] == c["independent_freeze_utc"] == "2026-12-10T05:29:08.194637Z"
            assert p["first_target_read"]["first_target_file_read_started_utc"] == c["first_worker_target_exposure_utc"] == "2026-12-10T05:30:12.838587Z"
            assert c["initial_snapshot_separately_preserved"] is c["mathematical_body_identical_initial_to_final"] is True
            assert f["prohibited_exposures"]["human_primary_source_read"] is False
            assert f["prohibited_exposures"]["web_search_or_browsing_performed"] is False
            initial = next(x for x in f["chronology"] if x["sequence"] == 5)
            initial_time = initial["clock_utc"]
            initial_pointer = "#/chronology/4;#/initial_derivation"
            assert initial_time == "2026-12-10T05:28:09Z"
            statement = r.evidence(f["statement_input"]["path"], f["statement_input"]["sha256"], "statement-only packet; hash only in this task")
            initial_bytes = r.evidence(f["initial_derivation"]["path"], f["initial_derivation"]["sha256"], "separately preserved initial snapshot; registrar hashes only")
            initial_evidence = [statement, initial_bytes]
            initial_scope = {"initial_snapshot_hash_event": initial, "initial_derivation": f["initial_derivation"], "mathematical_body_identical_initial_to_final": c["mathematical_body_identical_initial_to_final"]}
            initial_basis = "Original receipt chronology sequence 5 clock_utc observed with the initial-snapshot hash, after writing it. It is a snapshot-observation boundary, not an inferred exact write or initial statement-read timestamp."
            initial_boundary = c["exposure_boundary"]
            final_time = f["final_proof"]["frozen_at_utc"]
            final_scope = {"target_occurrence": rid, "completion_checks": f["completion_checks"], "prohibited_exposures": f["prohibited_exposures"]}
            final_boundary = c["exposure_boundary"]
            final_pointer = "#/final_proof/frozen_at_utc;#/completion_checks"
            post_time = p["created_at_utc"]
            post_text = r.evidence(p["report"]["path"], p["report"]["sha256"], "worker postfreeze source-aware comparison")
            r.evidence(p["comparison_snapshot"]["path"], p["comparison_snapshot"]["sha256"], "comparison snapshot; hash only, no raw source copied")
            first = "records/independent/NETWORK_SOURCE_POSTFREEZE_FIRST_TARGET_EXPOSURE.json"
            r.evidence(first, "9c113c9cd5cbdea71dcd1e0ea49d08525770db2acd6050bf69d646b58a30da88", "separately recorded first target exposure")
            post_scope = {"result": p["result"], "findings": p["findings"]}
            post_pointer = "#/created_at_utc;#/result;#/findings"
            post_boundary = "Only the assigned statement preceded initial and final proofs. Target reading began at 05:30:12.838587Z after final freeze. All human-primary consultation is postfreeze, with the actual recorded before-batch clock and completion/report boundary retained."
            human_start = next(x for x in p["ordered_exposures"] if x["sequence"] == 4)
            human_exposures[tag] = {
                "before_initial_derivation": [],
                "between_initial_and_final": [],
                "postfreeze_worker_reads": p["primary_source_coverage"],
                "postfreeze_before_lookup_clock_boundary": human_start,
                "individual_lookup_completion_timestamp_recorded": False,
                "postfreeze_reads_counted_with_comparison": True,
                "no_separate_lookup_completion_event_invented": True,
                "root_reads": c["human_primary_readings"],
                "root_reads_counted_with_root_comparison": True,
                "root_Ferrand_reused_from_main_review_not_recounted": True,
            }
            controls[tag] = dict(control["enumeration"])
            controls[tag]["adverse_required_failure_observed"] = control["adverse_control"]["required_failure_observed"]
            controls[tag]["scope_quote"] = control["scope_limit"]
            assert controls[tag]["raw_fractions"] == 702 and controls[tag]["pair_checks"] == 246753
            control_time = control["finished_at"]
            control_actor = control["who"]
            control_scope = {k: v for k, v in control.items() if k not in ["started_at", "finished_at", "who"]}
            control_limit = control["scope_limit"]
            control_pointer = "#/finished_at"
            time_boundaries.append({"row_id": rid, "initial_statement_read_time": None, "source_record": case["freeze"] + "#/mathematical_exposures/0", "note": f["mathematical_exposures"][0]["timestamp_note"], "invented_statement_read_event": False})

        # One proof workgroup contains its initial metadata boundary and final proof.
        proof_group = "STRICT_FREEZE:" + tag
        r.add(case=case, source=case["freeze"], pointer=initial_pointer,
              when=initial_time, who=actor, kind="administrative metadata supplement",
              phase="initial derivation exposure/hash boundary within the same proof workgroup",
              group=proof_group, outcome="Initial derivation boundary retained as evidence; this is not a second independent proof or an additional accepted strict main.",
              scope=jdump(initial_scope), boundary=initial_boundary,
              quote_boundary="Exact initial chronology/hash and root exposure fields, with explicit evidence-availability qualification.",
              evidence=initial_evidence, basis=initial_basis,
              notes="Only the final proof event in this workgroup has accepted_strict_full_main_reproof=true.")

        if tag == "NETWORK_MAIN":
            lookup = next(x for x in f["chronology"] if x["sequence"] == 6)
            r.add(case=case, source=case["freeze"], pointer="#/chronology/5;#/human_source_page_reads",
                  when=lookup["clock_sample_after_utc"], who=actor, kind="targeted proof check",
                  phase="human-primary foundational lemma verification after initial derivation and before final freeze",
                  group="HUMAN_LOOKUP:NETWORK_MAIN_PRE_FREEZE",
                  outcome="Recorded Stacks primary-lemma verification after the complete initial derivation; no target or team proof exposure is recorded before final freeze.",
                  scope=jdump({"search_and_read_events": [x for x in f["chronology"] if x["sequence"] in [5, 6]], "human_source_page_reads": f["human_source_page_reads"], "source_usage": f["source_usage"]}),
                  boundary="Two recorded search queries followed by three bounded Stacks page reads. The original receipt retains all returned snippets and collateral human lemma exposure. No lookup is newly performed by this registrar.",
                  quote_boundary="Exact source chronology, page-read boundaries and source-usage metadata.",
                  evidence=[r.evidence(case["root"], case["root_sha"], "later root acceptance of the recorded exposure boundary")],
                  basis="Recorded clock immediately after the three-page read batch; preceding search batch has a separate 05:11:03Z clock in scope_quote. No finer read timing is inferred.")

        r.add(case=case, source=case["freeze"], pointer=final_pointer,
              when=final_time, who=actor, kind="independent re-proof",
              phase="accepted same-model strict full-main reconstruction; final freeze",
              group=proof_group, outcome="Previously completed final reconstruction accepted later by root for this one exact indexed occurrence.",
              scope=jdump(final_scope), boundary=final_boundary,
              quote_boundary="Exact final theorem/completion and exposure metadata; later acceptance is recorded separately.",
              evidence=[proof, statement, r.evidence(case["root"], case["root_sha"], "later exact-scope root acceptance")],
              strict=True, accepted_at=c["checked_at"],
              notes="Exactly one accepted strict proof is counted for this workgroup, irrespective of the separately recorded initial boundary.")

        r.add(case=case, source=case["control"], pointer=control_pointer,
              when=control_time, who=control_actor, kind="computation or formal certificate",
              phase="finite exact boundary controls; not formal verification",
              group="COMPUTATION:" + tag,
              outcome="Previously recorded finite controls retained with their original completion, actor and scope. No control is rerun.",
              scope=jdump(control_scope), boundary=control_limit,
              quote_boundary="Exact recorded control fields except actor and start/completion fields, which retain their own source locations.",
              evidence=[control_code],
              notes="The source-case reference to earlier nonreduced main controls is a reuse, not an additional control event.")

        r.add(case=case, source=case["post"], pointer=post_pointer,
              when=post_time, who=actor, kind="targeted proof check",
              phase="postfreeze source-aware worker comparison including its actual human-source reads",
              group="WORKER_POSTFREEZE_COMPARISON:" + tag,
              outcome="Previously completed source-aware comparison registered as exposed work, not an independent statement-only proof.",
              scope=jdump(post_scope), boundary=post_boundary,
              quote_boundary="Exact comparison result/verdict fields. First-target and actual human-read chronology are retained in evidence and the supplement receipt.",
              evidence=[post_text, proof, {"human_exposure_metadata": human_exposures[tag]}],
              notes="Postfreeze human readings are part of this comparison workgroup. A before-batch clock is not silently converted into an exact lookup completion.")

        root_scope = {k: c[k] for k in ["outcome", "root_full_reading", "mathematical_status_changed", "strict_progress_review_movement"]}
        r.add(case=case, source=case["root"], pointer="#/checked_at;#/outcome",
              when=c["checked_at"], who=c["who"], kind="targeted proof check",
              phase="postfreeze source-aware root comparison and exact acceptance",
              group="ROOT_COMPARISON:" + tag, outcome=c["outcome"],
              scope=jdump(root_scope), boundary=c["root_full_reading"],
              quote_boundary="Exact root outcome, reading and unchanged-status/progress fields.",
              evidence=[proof, root_text, post_text, control_evidence,
                        {"root_human_readings": human_exposures[tag]["root_reads"], "separate_undated_human_events_emitted": False}],
              basis="Root receipt checked_at records the completed review/acceptance. It does not supply an original composition time for the prose comparison.",
              notes="The inherited mathematical status was already proved; the original root receipt records no strict progress movement.")

        placement_keys = ["eid", "whole_entry_tier", "checked_statement_scope",
                          "human_source_keys", "human_exact_locations",
                          "whole_statement_search", "who", "printed_admission"]
        r.add(case=case, source=case["approval"], pointer="#/root_approved_at;#/human_placements/0",
              when=a["root_approved_at"], who=a["root_reader"], kind="administrative metadata supplement",
              phase="root acceptance and retained source/credit metadata",
              group="ROOT_METADATA:" + tag,
              outcome="Exact root acceptance metadata retained. Existing adjudication ID, original proof bindings and proved status are not replaced or re-emitted.",
              scope=jdump({"exact_rows": a["exact_rows"], "root_review_completed": a["root_review_completed"], "mathematical_status_changed": a["mathematical_status_changed"], "strict_progress_review_movement": a["strict_progress_review_movement"], "human_placement_subset": {k: placement[k] for k in placement_keys}}),
              boundary="Approved metadata only. No human primary passage is newly opened, no source tier is newly judged, and no printed admission occurs in this registration.",
              quote_boundary="Exact selected approval and placement fields; complete component credit remains hash-bound in the unchanged approval packet. credit_quote is the later exact registry snapshot.",
              evidence=[r.evidence(case["root"], case["root_sha"], "root acceptance binding"),
                        r.evidence("INVENTORY.tsv", role="read-only current exact inventory snapshot"),
                        r.evidence("records/ADJUDICATIONS.tsv", role="read-only exact current adjudication snapshot")],
              notes="The original 01:31:03.539141Z adjudication already appears in the baseline; no duplicate adjudication event is added.")
        accepted.append({
            "event_group_id": proof_group, "row_id": rid, "independent_worker": actor,
            "frozen_at_utc": final_time, "accepted_at_utc": utc(c["checked_at"]),
            "initial_event_type": "administrative metadata supplement",
            "initial_and_final_share_workgroup": True, "accepted_proofs_in_workgroup": 1,
            "proof_path": c["proof_record"], "proof_sha256": c["proof_sha256"],
        })
        new_undated.append({
            "source": c["comparison_record"], "sha256": c["comparison_sha256"],
            "issue": "No separately recorded original prose-composition time was supplied; root checked_at dates the completed review. No filesystem time or later acceptance time is substituted for composition.",
            "creation_event_emitted": False,
        })

    r.events.sort(key=lambda x: (x["event_utc"], x["event_group_id"], x["event_id"]))
    assert len(r.events) == len({x["event_id"] for x in r.events}) == 13
    assert len({x["event_group_id"] for x in r.events}) == 11
    assert not {x["event_id"] for x in old}.intersection(x["event_id"] for x in r.events)
    assert {x["inventory_row_id"] for x in r.events} == target_ids
    assert all(not x["printed_statement_id"] and x["registration_is_strict_mathematical_movement"] == "false" for x in r.events)
    assert sum(x["accepted_strict_full_main_reproof"] == "true" for x in r.events) == 2
    assert all(x["event_id"] not in {c["original_adjudication_id"] for c in CASES.values()} for x in r.events)
    combined = old + r.events
    strict = [x for x in combined if x["accepted_strict_full_main_reproof"] == "true"]
    assert len(combined) == 431 and len({x["event_group_id"] for x in combined}) == 317
    assert len(strict) == len({x["inventory_row_id"] for x in strict}) == 19
    assert len({x["event_group_id"] for x in strict}) == 8
    old_question = prev["question_proof_classification"]
    assert old_question["accepted_strict_isolated_question_proof"] is True
    assert old_question["accepted_strict_full_main_reproof"] is False
    inherited_unresolved = prev["inherited_unresolved_metadata_items_preserved"]
    inherited_undated = prev["inherited_undated_composition_boundaries_preserved"] + [prev["new_undated_composition_boundary"]]
    assert len(inherited_unresolved) == 10 and len(inherited_undated) == 3
    assert missing_initial is not None
    group_rows = collections.defaultdict(list)
    for event in r.events:
        group_rows[event["event_group_id"]].append(event)
    group_summary = [
        {"event_group_id": group, "occurrence_events": len(events),
         "exact_rows": sorted({e["inventory_row_id"] for e in events}),
         "event_utc_values": [e["event_utc"] for e in events],
         "accepted_strict_proof_events": sum(e["accepted_strict_full_main_reproof"] == "true" for e in events)}
        for group, events in sorted(group_rows.items())
    ]
    counts = {
        "prior_occurrence_events_preserved": 418, "prior_physical_or_work_groups_preserved": 306,
        "new_occurrence_events": 13, "new_physical_or_work_event_groups": 11,
        "combined_occurrence_events": 431, "combined_event_groups": 317,
        "newly_registered_accepted_strict_full_main_groups": 2,
        "newly_registered_accepted_strict_full_main_occurrences": 2,
        "combined_accepted_strict_full_main_groups": 8, "combined_strict_full_main_occurrences": 19,
        "accepted_strict_isolated_question_groups_preserved": 1,
        "accepted_strict_isolated_question_occurrences_preserved": 1,
        "combined_strict_full_main_and_question_groups": 9,
        "combined_strict_full_main_and_question_occurrences": 20,
        "initial_boundary_events_counted_as_independent_proofs": 0,
        "separately_registered_pre_freeze_human_lookup_groups": 1,
        "postfreeze_worker_comparison_groups_including_human_reads": 2,
        "new_adjudication_events": 0, "duplicated_original_adjudication_events": 0,
        "root_approval_metadata_groups": 2, "extra_census_events": 0,
        "source_placement_rows_counted_as_new_mathematical_checks": 0,
        "new_mathematical_reviews_performed_by_registration": 0,
        "new_strict_mathematical_movement_by_registration": 0,
        "inherited_unresolved_metadata_items_preserved": 10,
        "inherited_undated_composition_boundaries_preserved": 3,
        "new_undated_root_composition_boundaries": 2,
        "missing_separately_held_initial_byte_snapshots": 1,
    }
    out_paths = [RECORDS / (PREFIX + suffix) for suffix in [".tsv", ".md", ".receipt.json"]]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=SCHEMA, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(r.events)
    tsv = stream.getvalue().encode()
    assert list(csv.DictReader(io.StringIO(tsv.decode()), delimiter="\t")) == r.events
    md = """# Network reconstruction event supplement

This additive administrative supplement preserves the existing **418 occurrence events in 306 physical/work groups** and registers **13 additional occurrence events in 11 workgroups**, restricted to the accepted exact network main and source occurrences. The combined total is **431 occurrence events in 317 groups**.

The accepted strict full-main count is **eight groups covering 19 exact occurrences**. The valuation result remains **one separate strict isolated question group covering one occurrence**. Together these categories contain nine accepted strict proof groups covering 20 occurrences; the question is not promoted to a main theorem.

## Counting rules

Each network reconstruction has one proof workgroup containing its initial exposure/hash boundary and final accepted proof. The initial event is administrative evidence, with its strict-proof flag false; only the final event is an independent re-proof. The source theorem's initial and final mathematical bodies were recorded as identical. The main theorem's later source audit and clarifications are recorded as the same derivation, not a second proof.

The baseline already contains the original network adjudication IDs at 01:31:03.539141 UTC. They remain unchanged and are not re-emitted. New root comparison and acceptance-metadata events preserve the later work without replacing those original adjudications.

## Recorded stages

| Workgroup | Recorded UTC time or boundary | Event phase | Strict accepted main |
| --- | --- | --- | --- |
"""
    for event in r.events:
        md += "| " + event["event_group_id"] + " | " + event["event_utc"] + " | " + event["event_phase"] + " | " + event["accepted_strict_full_main_reproof"] + " |\n"
    md += """
## Exposure and unavailable evidence

For the network main, the complete initial derivation was recorded before human-source lookup. The 05:10:20 UTC value is the recorded clock after its write; its original hash was subsequently measured before lookup. The initial hash is 95ab410c25d80c167a4f038251d0dc68d1f285a89ed0a07200ff001ecc8736b7, with 31,096 recorded bytes. **Those initial bytes were not separately retained.** The path now contains the final proof. The initial hash is retained as an attestation, not falsely reverified against the final file. Root's exact acknowledgment of this boundary is preserved in the receipt.

The main worker's two Stacks searches and three bounded primary-page reads occurred after initial derivation and before the 05:13:39 UTC final freeze. Their completed read-batch clock is 05:11:13 UTC. First target exposure was 05:14:51 UTC. Later Ferrand and Stacks reads belong to the source-aware worker comparison frozen at 05:21:47 UTC. Its root acceptance is separately dated 05:24:29.816950 UTC.

For the source theorem, the initial snapshot is separately retained and hash-verified. The 05:28:09 UTC value records the observed snapshot hash, not an inferred creation time. Its final proof froze at 05:29:08.194637 UTC with the mathematical body unchanged. No human or target source was read before that freeze. Target exposure began at 05:30:12.838587 UTC. Human-primary consultation occurred afterward; the receipt gives a before-batch clock of 05:31:04 UTC but no exact individual lookup-completion timestamp. Those readings remain inside the source-aware comparison event at 05:34:31.666797 UTC. Root acceptance is dated 05:39:15.647832 UTC.

Neither initial statement-file read has an exact observed timestamp. No separate timestamped statement-read event is invented. The original composition times of the two root comparison prose files also remain undated: their actual completed reviews use the root receipts' checked_at times. The three earlier undated composition boundaries and ten earlier unresolved metadata items remain intact.

## Finite controls and reused evidence

The main control record reports 1,166,400 fraction-equivalence pairs, 36 compatible families, 1,296 operation pairs, 162 embedded-point unit controls, and two deliberately failed detecting conditions. Its completion was 05:21:09.495205 UTC.

The source control record reports 702 raw fractions, 246,753 pair comparisons and 1,404 closed-local membership checks, together with a known reconstruction and a deliberately rejected residue-only family. Its completion was 05:34:17.415987 UTC. Its reference to the earlier nonreduced main control is reuse, not another execution. No control is rerun by this registrar, and neither finite record is promoted to a proof or formal certificate.

## Metadata and preservation

Approved source and credit scopes are carried by exact approval/registry quotes and hash-bound approval packets. These include the existing correction that Hua's relevant formal and prose proofs are AI-source comparisons rather than human mathematical provenance. No new source placement or source search is performed.

Current inventory, adjudication and census files are read-only evidence snapshots. Their historical hashes in earlier receipts are not rewritten to match current versions. The two approval groups are administrative records, not new mathematical verdicts; both original root receipts explicitly record unchanged proved status and no strict progress movement. No census event, census-writer attribution, printed label or printed admission is introduced.

The schema is the unchanged 30-column schema. All new printed_statement_id fields are empty and all registration_is_strict_mathematical_movement fields are false. Earlier ledgers, receipts, code and hash-bound proofs remain unchanged. The registrar accesses only TOME_I_A, makes no raw source copies, imports or executes no previous registrar, and opens no human primary source for this administrative task.

Normal mode exclusively creates the three new supplement files and makes them and this new script read-only. Check-only mode writes nothing. Verify-frozen mode recomputes the byte streams with the stored registration time and verifies equality while the bound inputs remain unchanged. No central edit, upload, archive or checkpoint is made.
"""
    md += "\nRegistration UTC: " + r.registration + ".\n\nRegistrar: " + REGISTRAR + ".\n"
    md_bytes = md.encode()
    r.unchanged()
    for path, data in r.cache.items():
        name = r.short(path)
        if "NETWORK" in name and name.startswith("records/independent/"):
            all_network_artifacts[name] = sha(data)
    receipt = {
        "kind": "immutable_networks_current_run_check_event_supplement",
        "registered_at_utc": r.registration, "registered_by": REGISTRAR,
        "exact_schema": SCHEMA, "counts": counts,
        "exact_occurrences": sorted(target_ids), "new_physical_group_summary": group_summary,
        "accepted_strict_proof_groups": accepted,
        "original_event_times": [{k: e[k] for k in ["event_id", "event_group_id", "source_time_value", "event_utc", "event_time_basis", "accepted_at_utc"]} for e in r.events],
        "grouping_rule": "Initial derivation exposure/hash metadata and final proof share one workgroup per occurrence; only the final row is an independent re-proof and strict accepted main.",
        "main_initial_bytes_unavailable": missing_initial,
        "undated_initial_statement_read_boundaries": time_boundaries,
        "actual_human_lookup_and_comparison_exposures": human_exposures,
        "finite_control_counts_and_scope_from_existing_records": controls,
        "prior_418_events_unchanged": True, "preserved_prior_files_sha256": preserved,
        "earlier_hash_bound_frozen_evidence_preserved": earlier_frozen,
        "network_frozen_artifacts_hash_verified": all_network_artifacts,
        "original_adjudication_events_preserved_without_duplication": old_adjudication_bindings,
        "inherited_unresolved_metadata_items_preserved": inherited_unresolved,
        "inherited_undated_composition_boundaries_preserved": inherited_undated,
        "new_undated_root_composition_boundaries": new_undated,
        "prior_exact_mapping_resolution_preserved": prev["prior_exact_mapping_resolution_preserved"],
        "prior_uniform_pending_resolution_preserved": prev["prior_uniform_pending_resolution_preserved"],
        "valuation_question_classification_preserved": old_question,
        "later_census_snapshot_metadata_only": {
            "source": "records/HUMAN_ENTRY_CENSUS.json",
            "sha256": sha(r.raw("records/HUMAN_ENTRY_CENSUS.json")),
            "recorded_at": census.get("recorded_at"),
            "census_writer_actor_recorded": any(k in census for k in ["who", "recorded_by", "created_by"]),
            "census_event_emitted": False, "source_tier_decision_performed": False,
        },
        "new_mathematical_reviews_performed_by_registration": 0,
        "new_strict_mathematical_movement_by_registration": 0,
        "source_placement_is_new_mathematical_check": False,
        "input_evidence_sha256": {r.short(p): sha(data) for p, data in sorted(r.cache.items(), key=lambda pair: str(pair[0]))},
        "inherited_check_registry_observed_sha256": history_hash,
        "reference_script_path": REFERENCE_SCRIPT, "reference_script_sha256": REFERENCE_SCRIPT_SHA,
        "reference_scripts_imported_or_executed": False,
        "script_path": str(Path(__file__).resolve()), "script_sha256": sha(Path(__file__).read_bytes()),
        "output_sha256": {out_paths[0].name: sha(tsv), out_paths[1].name: sha(md_bytes)},
        "created_supplement_files_only": [str(p) for p in out_paths],
        "new_code_created_separately": str(Path(__file__).resolve()),
        "immutable_policy": "Exclusive creation, read-only 0444, no in-place amendment.",
        "all_printed_statement_ids_empty": True, "frozen_inputs_modified": False,
        "central_registries_modified": False, "census_modified": False,
        "mathematical_controls_rerun": False, "human_or_formal_verification_claimed": False,
        "B_access_performed": False, "raw_source_copies_created": False,
        "uploads_archives_or_checkpoints_created": False,
        "administrative_exposure_boundary": "Distinct bookkeeping task after the worker's completed proof and source-aware comparison. Read the valuation registrar/schema and prior receipt metadata, network exposure/postfreeze/root/control/approval receipts, and exact current network registry metadata. Proofs, initial source snapshot, comparison prose, comparison snapshot, old evidence and control code are hash-bound only in this task. No new mathematical review, primary-source opening, target-paper read or B access.",
    }
    receipt_bytes = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
    r.unchanged()
    return r, counts, out_paths, [tsv, md_bytes, receipt_bytes]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check-only", action="store_true")
    modes.add_argument("--verify-frozen", action="store_true")
    parser.add_argument("--registered-at", help="Explicit UTC registration time for reproducible reconstruction")
    args = parser.parse_args()
    if args.verify_frozen:
        assert not args.registered_at, "Verify-frozen uses its stored registration time"
        stored = json.loads((RECORDS / (PREFIX + ".receipt.json")).read_text())
        registration = stored["registered_at_utc"]
    else:
        registration = args.registered_at or datetime.now(timezone.utc).isoformat()
    r, counts, paths, data = build(registration)
    if args.check_only:
        print(json.dumps({"check_only": True, "counts": counts, "outputs_written": False,
                          "all_protected_inputs_unchanged": True}, indent=2))
        return
    if args.verify_frozen:
        for path, expected in zip(paths, data):
            assert path.read_bytes() == expected, "Frozen output differs or inputs changed: " + str(path)
        r.unchanged()
        print(json.dumps({"verified_frozen": True, "counts": counts,
                          "output_sha256": {str(p): sha(p.read_bytes()) for p in paths},
                          "script_sha256": sha(Path(__file__).read_bytes()),
                          "outputs_written": False}, indent=2))
        return
    assert all(not path.exists() for path in paths), "Refusing to overwrite an existing supplement"
    r.unchanged()
    for path, payload in zip(paths, data):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
    r.unchanged()
    for path, payload in zip(paths, data):
        assert path.read_bytes() == payload
    Path(__file__).chmod(0o444)
    print(json.dumps({"registered_at_utc": r.registration, "counts": counts,
                      "outputs": {str(p): sha(p.read_bytes()) for p in paths},
                      "script_sha256": sha(Path(__file__).read_bytes()),
                      "status": "Network supplement frozen; old ledgers and protected inputs unchanged"}, indent=2))


if __name__ == "__main__":
    main()
