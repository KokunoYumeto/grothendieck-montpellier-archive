#!/usr/bin/env python3
"""Create a provisional, evidence-bound current-run ledger without editing inputs.

This program registers prior events. It does not perform mathematical checks.
The final printed-label CHECK_EVENTS.tsv is deliberately never created.
"""

from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path


TOME = Path(__file__).resolve().parents[1]
WORKSPACE = TOME.parents[1]
RECORDS = TOME / "records"
PROMPT = WORKSPACE / "upload/12_SERIES_BOOK_I_PROMPT.md"
REGISTRAR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/meromorphic_reproof_isolated; administrative consolidation"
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
ADJ_SCHEMA = [
    "row_id", "cluster", "mathematical_status", "checked_scope", "relation_to_input",
    "proof_record", "comparison_record", "credited_to", "human_source_placement",
    "remaining_admission_work", "who", "human_expert_review", "formal_certificate",
    "printed_label", "recorded_at", "event_id", "proof_sha256", "comparison_sha256",
]


def jdump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def utc(value):
    if value.endswith(" UTC"):
        dt = datetime.strptime(value, "%Y-%m-%d %H:%M:%S UTC").replace(tzinfo=timezone.utc)
    else:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            raise ValueError("A source timestamp has no timezone: " + value)
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


class Builder:
    def __init__(self, registration):
        self.registration = utc(registration)
        self.cache = {}
        self.events = []
        self.unresolved = []
        self.pending = []

    def resolve(self, name):
        p = Path(name)
        if p.is_absolute():
            return p
        if str(p).startswith("SERIES_BOOK_I/"):
            return WORKSPACE / p
        return TOME / p

    def short(self, path):
        p = self.resolve(path)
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
        r = csv.DictReader(io.StringIO(self.raw(name).decode("utf-8-sig")), delimiter="\t")
        return r.fieldnames, list(r)

    def ev(self, name, recorded=None, role="evidence"):
        data = self.raw(name)
        observed = digest(data)
        if recorded is not None and recorded != observed:
            raise ValueError("Recorded evidence hash mismatch: " + str(name))
        return {"path": self.short(name), "role": role, "recorded_sha256": recorded or "",
                "observed_sha256": observed, "recorded_hash_matches": recorded == observed if recorded else None}

    def quote_credit(self, row_id):
        return self.adj.get(row_id, {}).get("credited_to", self.inventory.get(row_id, {}).get("credited_to", ""))

    def add(self, *, source, locator, row_id="", when, who, kind, phase, outcome,
            group=None, evidence=(), scope="", credit=None, boundary="", quote_boundary="",
            accepted_strict=False, accepted_at="", status="", notes="", event_id=None):
        if row_id and row_id not in self.inventory:
            raise ValueError("Unknown inventory row: " + row_id)
        if "TOME_I_A" not in who:
            who += "; TOME_I_A (run context appended by registrar; original actor field retained in source)"
        when_utc = utc(when)
        key = [self.short(source), locator, row_id, phase, when]
        eid = event_id or "CURRENT_RUN:" + digest(jdump(key).encode())[:20]
        refs = [self.ev(source, role="source event record"), *evidence]
        # A source event may bind the same file in more than one role; retain roles.
        if credit is None:
            credit = self.quote_credit(row_id)
            if credit:
                quote_boundary += "; credit_quote is verbatim from the current ADJUDICATIONS.tsv or INVENTORY.tsv snapshot for this row, not a claim that later credit metadata existed at the early event date"
        e = dict.fromkeys(SCHEMA, "")
        e.update(event_id=eid, event_group_id=group or eid, inventory_row_id=row_id,
                 printed_statement_id="", date=when_utc[:10], event_utc=when_utc,
                 source_time_value=when, event_time_basis=notes.split(" | ")[0] if " | " in notes else "Source timestamp explicitly identified by source_record_locator; no filesystem modification time used",
                 who=who, type=kind, event_phase=phase, outcome=outcome,
                 mathematical_status_as_recorded=status,
                 accepted_strict_full_main_reproof="true" if accepted_strict else "false",
                 accepted_at_utc=utc(accepted_at) if accepted_at else "", scope_quote=scope,
                 credit_quote=credit, source_exposure_boundary=boundary,
                 source_record_locator=self.short(source) + locator,
                 source_record_sha256=digest(self.raw(source)), quoted_fields_boundary=quote_boundary,
                 evidence_json=jdump(refs), mapping_status="exact inventory row" if row_id else "unresolved inventory mapping; event retained without invented statement identity",
                 historical_checks_reference="records/INPUT_CHECKS.tsv; inherited links remain in INVENTORY.tsv/checks; not re-performed or rewritten",
                 registered_at_utc=self.registration, registered_by=REGISTRAR,
                 registration_is_strict_mathematical_movement="false",
                 human_verification_claim="none claimed by this registration",
                 formal_verification_claim="none claimed by this registration", notes=notes)
        self.events.append(e)
        if not row_id:
            self.unresolved.append({"event_id": eid, "source": self.short(source),
                                    "issue": "No exact inventory occurrence is explicitly bound by this event receipt. No stronger or compound statement mapping was inferred."})

    def prepare(self):
        prompt_lines = self.raw(PROMPT).decode().splitlines()
        self.prompt_excerpt = "\n".join(prompt_lines[898:904])
        assert "the statement id is the printed label" in self.prompt_excerpt
        fields, inv = self.tab("INVENTORY.tsv")
        self.inventory = {x["row_id"]: x for x in inv}
        assert len(self.inventory) == len(inv)
        assert all(not x["printed_label"].strip() or x["printed_label"] == "not printed" for x in inv)
        fields, rows = self.tab("records/ADJUDICATIONS.tsv")
        assert fields == ADJ_SCHEMA, fields
        self.adj = {x["row_id"]: x for x in rows}
        assert len(self.adj) == len(rows)
        _, history = self.tab("records/INPUT_CHECKS.tsv")
        self.historical_count = len(history)
        self.adjudication_count = len(rows)
        self.adjudication_status_counts = dict(collections.Counter(x["mathematical_status"] for x in rows))
        for x in rows:
            assert x["mathematical_status"] in {"proved", "known, cited", "false as stated, with the counterexample and the corrected statement"}
            assert x["printed_label"] == "not printed"
            self.add(source="records/ADJUDICATIONS.tsv",
                     locator="[row_id=" + x["row_id"] + ";event_id=" + x["event_id"] + "]",
                     row_id=x["row_id"], when=x["recorded_at"], who=x["who"],
                     kind="targeted proof check", phase="existing accepted adjudication: proof review/use",
                     outcome="Accepted current-run adjudication. The recorded mathematical status is quoted separately; consolidation neither repeats the check nor upgrades its method.",
                     event_id=x["event_id"], status=x["mathematical_status"],
                     scope=x["checked_scope"], credit=x["credited_to"],
                     boundary="Source-aware targeted proof review/use. Strict statement-only independence is not inferred from a filename, inherited type, or prose claim. Exact recorded relation_to_input: " + x["relation_to_input"],
                     quote_boundary="scope_quote, credit_quote, mathematical_status_as_recorded and the appended relation_to_input are verbatim fields of this current source-row snapshot. Later metadata supplements are separate events.",
                     evidence=[self.ev(x["proof_record"], x["proof_sha256"], "accepted proof/review binding"), self.ev(x["comparison_record"], x["comparison_sha256"], "accepted comparison binding")],
                     notes="ADJUDICATIONS.tsv/recorded_at is the recorded review/use acceptance timestamp, not an original proof-freeze time | Current exact scope and credits are a snapshot; later scope/credit supplements are not backdated as original proof work.")

    def strict_events(self):
        specifications = [
            ("HENSELIAN_A", "records/independent/HENSELIAN_A_ISOLATED_REPROOF_FREEZE.json", "records/independent/HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json", "frozen_at_utc", "reconstruction_file", "reconstruction_sha256", "statement_input", "statement_sha256"),
            ("HENSELIAN_B", "records/independent/HENSELIAN_B_CLEAN_REPROOF_FREEZE.json", "records/independent/HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json", "frozen_at_utc", "proof_file", "proof_sha256", None, None),
            ("MEROMORPHIC", "records/independent/MEROMORPHIC_ISOLATED_REPROOF_FREEZE.json", "records/independent/MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json", "frozen_utc", "proof_path", "whole_proof_and_source_exposure_log_sha256", "statement_packet_path", "statement_packet_sha256"),
        ]
        self.strict_rows = {}
        for name, freeze_path, compare_path, time_key, proof_key, hash_key, statement_key, statement_hash_key in specifications:
            f, c = self.obj(freeze_path), self.obj(compare_path)
            self.strict_rows[name] = c["exact_rows"]
            assert c["proof_sha256"] == f[hash_key]
            ev = [self.ev(f[proof_key], f[hash_key], "whole frozen proof"), self.ev(compare_path, role="later acceptance and exact-row binding")]
            if statement_key:
                ev.append(self.ev(f[statement_key], f[statement_hash_key], "statement-only packet"))
            else:
                ev.append(self.ev("records/independent/HENSELIAN_B_STATEMENT_ONLY_PACKET.md", "ca75bfcd6fb93ff6dda838349f6646ab1af605e4a50fe398194da44cf524dd27", "statement-only packet explicitly identified by root comparison"))
            boundary = {
                "HENSELIAN_A": "Initial exact main statement and definitions; permitted human sources; fully logged filename/title-only exposure. Freeze explicitly records no target or team proof content before freeze. Root acceptance separately verifies strict scope.",
                "HENSELIAN_B": "Initial exact main statement; permitted human-library metadata and restricted human-primary searches. Freeze explicitly records no related AI paper, earlier worker report, other project content, or parent mathematical hints. Root comparison explicitly accepts the strict main-statement gate only for the four bound occurrences.",
                "MEROMORPHIC": "Initial exact main statement and definitions; named human Stacks passages; disclosed filename-only inventory. Full exposure log is part of the frozen proof. No target or team proof before freeze; source-aware root acceptance is later.",
            }[name]
            scope = f.get("proved_scope", f.get("status", f.get("all_asserted_features_addressed", "")))
            if not isinstance(scope, str):
                scope = jdump(scope)
            for rid in c["exact_rows"]:
                self.add(source=freeze_path, locator="#/" + time_key, row_id=rid,
                         when=f[time_key], who=c["independent_worker"], kind="independent re-proof",
                         phase="accepted same-model strict statement-only full-main reconstruction", group="STRICT_FREEZE:" + name,
                         outcome="Complete reconstruction frozen at the source time; later accepted at the exact occurrence by the separately recorded root comparison. Acceptance is not backdated to the freeze.",
                         accepted_strict=True, accepted_at=c["checked_at"], scope=scope,
                         boundary=boundary, evidence=ev,
                         quote_boundary="scope_quote is verbatim proof-freeze proved_scope/status/features; exact occurrence binding is from " + compare_path + "#/exact_rows",
                         notes="The frozen proof date is preserved exactly; registration is administrative and does not count as mathematical movement.")
                self.add(source=compare_path, locator="#/checked_at;#/exact_rows", row_id=rid,
                         when=c["checked_at"], who=c["who"], kind="targeted proof check",
                         phase="post-freeze source-aware root comparison", group="ROOT_COMPARISON:" + name,
                         outcome=c["outcome"], scope=c["outcome"],
                         boundary=c.get("independence_boundary", c.get("exposure_boundary", "Root had prior target/source exposure. This is a post-freeze source-aware check, not another independent reconstruction; exact reading boundaries remain in the receipt and comparison.")),
                         evidence=[self.ev(c["proof_record"], c["proof_sha256"], "reviewed independent proof"), self.ev(c["comparison_record"], c["comparison_sha256"], "whole root comparison")],
                         quote_boundary="outcome and scope_quote are verbatim source receipt outcome; all source/target reading boundaries are in the same hash-bound receipt.")
                if "metadata_changes" in c:
                    detail = next(x for x in c["metadata_changes"] if x["row_id"] == rid)
                    pointer = "#/metadata_changes[row_id=" + rid + "]"
                else:
                    detail = c["metadata_before"]
                    pointer = "#/metadata_before"
                # Large historical-check strings stay in the original receipt, not duplicated here.
                detail = {k: v for k, v in detail.items() if "inventory_checks" not in k}
                self.add(source=compare_path, locator=pointer, row_id=rid, when=c["checked_at"],
                         who=c["who"], kind="administrative metadata supplement",
                         phase="root metadata supplement after independent acceptance", group="ROOT_METADATA:" + name,
                         outcome="Recorded supplement to admission-work and credit/source metadata. Mathematical verdicts, historical checks, frozen proofs, and printed admission remain unchanged.",
                         scope=jdump(detail), boundary="Administrative metadata event associated with the source-aware root comparison; no independent proof or new mathematical status is asserted.",
                         quote_boundary="scope_quote is the exact prior-metadata object in the cited receipt, excluding bulky inventory-check-reference strings; those remain at the cited source pointer.",
                         notes="The receipt's checked_at timestamps the grouped comparison and metadata update; no separate metadata clock observation is invented | This is distinct from both the earlier freeze and the proof-review event.")

    def addenda_and_partial(self):
        p = "records/independent/HENSELIAN_A_ISOLATED_STRUCTURAL_STRESS_TEST_FREEZE.json"
        d = self.obj(p)
        for rid in self.strict_rows["HENSELIAN_A"]:
            self.add(source=p, locator="#/frozen_at_utc", row_id=rid, when=d["frozen_at_utc"],
                     who=d["author_credit"] + "; TOME_I_A; " + d["agent"], kind="targeted proof check",
                     phase="isolated post-freeze structural stress test", group="STRESS:HENSELIAN_A",
                     outcome=d["finding"], scope=d["finding"],
                     boundary="Same isolated worker stress-tested its own proof; no target/team proof or comparison read. Additional human readings are explicitly logged in the addendum receipt. This is not a second full-main reconstruction.",
                     evidence=[self.ev(d["addendum_file"], d["addendum_sha256"], "frozen structural stress test")],
                     quote_boundary="outcome and scope_quote are verbatim finding; original main-occurrence mapping follows the later root receipt exact_rows.")
        p = "records/independent/MEROMORPHIC_ISOLATED_REPROOF_DENOMINATOR_ADDENDUM_FREEZE.json"
        d = self.obj(p)
        rid = self.strict_rows["MEROMORPHIC"][0]
        self.add(source=p, locator="#/frozen_utc", row_id=rid, when=d["frozen_utc"],
                 who="GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/meromorphic_reproof_isolated",
                 kind="targeted proof check", phase="isolated post-freeze denominator stress test", group="STRESS:MEROMORPHIC",
                 outcome="Complete arbitrary-family denominator stress test and controls frozen; original proof and receipt preserved.",
                 scope=jdump({"exact_result": d["exact_result"], "controls_proved": d["controls_proved"]}),
                 boundary="Own proof and parent stress-test questions only; no new external mathematical source, target, or team proof was read. Not another full-main statement-only reconstruction.",
                 evidence=[self.ev(d["addendum_path"], d["whole_addendum_sha256"], "whole denominator stress test")],
                 quote_boundary="scope_quote is verbatim exact_result and controls_proved from the source receipt.")
        p = "records/independent/MEROMORPHIC_DENOMINATOR_ADDENDUM_ROOT_REVIEW_RECEIPT.json"
        d = self.obj(p)
        self.add(source=p, locator="#/checked_at;#/exact_row", row_id=d["exact_row"], when=d["checked_at"],
                 who=d["who"], kind="targeted proof check", phase="root whole-addendum review", group="ROOT_STRESS:MEROMORPHIC",
                 outcome=d["outcome"], scope=d["outcome"], boundary="Source-aware root review after isolated addendum freeze; no human or formal verification. Existing mathematical status is unchanged.",
                 evidence=[self.ev(path, sha, "root-bound addendum/control evidence") for path, sha in d["files"].items()],
                 quote_boundary="outcome and scope_quote are verbatim source outcome.")
        p = "records/MEROMORPHIC_FINITE_DENOMINATOR_CONTROL.json"
        d = self.obj(p)
        self.add(source=p, locator="#/computed_at", row_id=rid, when=d["computed_at"], who=d["who"],
                 kind="computation or formal certificate", phase="finite exact computation; not formal verification", group="COMPUTATION:MEROMORPHIC_FINITE",
                 outcome="Recorded exact finite computation completed with zero failed assertions. The infinite-family assertion was not computationally tested; no formal certificate is claimed.",
                 scope=jdump({k: d[k] for k in ["definition", "known_case", "positive_test", "negative_control", "exact_restriction_checks", "failed_assertions", "infinite_family_claim_tested"]}),
                 boundary=d["certificate_boundary"], evidence=[self.ev("code/check_meromorphic_finite_control.py", d["script_sha256"], "original computation program")],
                 quote_boundary="scope_quote is a verbatim selected-field object from the original computation record; this consolidator did not rerun that computation.")
        for phase, p in [
            ("isolated partial checkpoint", "records/independent/SA12_GLOBAL_ISOLATED_REPROOF_CHECKPOINT_20261210T034812Z.json"),
            ("isolated final partial freeze", "records/independent/SA12_GLOBAL_ISOLATED_REPROOF_FREEZE.json"),
        ]:
            d = self.obj(p)
            self.add(source=p, locator="#/freeze_utc", when=d["freeze_utc"],
                     who=d["credit"] + "; TOME_I_A; " + d["agent"], kind="independent re-proof attempt (partial)",
                     phase=phase, group="SA12_PARTIAL:" + phase, status="general main statement unproved and unrefuted by this attempt",
                     outcome="Partial derivation frozen. This event does not satisfy the full general-main independent re-proof requirement and is not a refutation of that main statement.",
                     scope=jdump({"proved_scope": d["proved_scope"], "status": d.get("exact_general_statement_status", d.get("status")), "negative_control": d.get("negative_control"), "remaining_gap": d.get("remaining_gap", "")}),
                     boundary="No target/team proof read; limited out-of-domain target-title and principal-statement-fragment exposure is explicitly disclosed. No accepted strict full-main independence is inferred.",
                     evidence=[self.ev(d["derivation_path"], d["derivation_sha256"], "whole frozen partial derivation"), self.ev(d["input_path"], d["input_sha256"], "exact attempted statement")],
                     quote_boundary="scope_quote is a selected-field object quoted exactly from the source receipt. No inventory occurrence is assigned solely by title or apparent similarity.")
        p = "records/independent/SA12_GLOBAL_ISOLATED_ROOT_SCOPE_REVIEW_RECEIPT.json"
        d = self.obj(p)
        assert d["statement_only_requirement_satisfied_for_general_main"] is False
        self.add(source=p, locator="#/reviewed_at", when=d["reviewed_at"], who=d["who"],
                 kind="targeted proof check", phase="root review accepting only isolated partial scopes", group="ROOT_PARTIAL:SA12",
                 outcome="Root accepted exactly the recorded partial scopes. The general-main independent re-proof remains unmet; no mathematical status or printed admission changed.",
                 scope=jdump({"accepted_independent_scopes": d["accepted_independent_scopes"], "full_general_main_reproof": d["full_general_main_reproof"]}),
                 boundary="Root reviewed the whole isolated partial proof after its freeze. Earlier complete source-aware proof remains a distinct event; no upgrade of partial scope.",
                 evidence=[self.ev(d["proof_record"], d["proof_sha256"], "reviewed partial proof"), self.ev(d["comparison_record"], d["comparison_sha256"], "root partial-scope review")],
                 quote_boundary="scope_quote is verbatim accepted_independent_scopes and full_general_main_reproof; the receipt provides no exact inventory occurrence mapping.")

    def metadata_and_corrections(self):
        p = "records/APPROVED_SCHEMES_CORE_HUMAN_PLACEMENTS_01.json"
        d = self.obj(p)
        for i, item in enumerate(d["metadata_changes"]):
            scope_change = bool(item.get("scope_correction"))
            self.add(source=p, locator="#/metadata_changes/" + str(i), row_id=item["row_id"],
                     when=d["root_approved_at"], who=d["root_reader"],
                     kind="scope correction" if scope_change else "administrative provenance supplement",
                     phase="root exact-scope correction" if scope_change else "root human-source metadata placement",
                     group="SCHEMES_CORE_SCOPE" if scope_change else "SCHEMES_CORE_PROVENANCE",
                     outcome="Explicit correction to the central scope paraphrase; underlying frozen proofs and verdicts unchanged." if scope_change else "Human-source placement metadata approved; mathematical verdicts, frozen proofs and printed fields unchanged.",
                     scope=jdump(item), credit=item.get("after", {}).get("credited_to", self.quote_credit(item["row_id"])),
                     boundary=d["boundary"],
                     quote_boundary="scope_quote is the complete exact metadata_changes item, including before/after and any raw binding; credit_quote is its after.credited_to when supplied, otherwise the current row credit.")
        p = "records/APPROVED_HUA_ORIGIN_CORRECTIONS_01.json"
        d = self.obj(p)
        for i, item in enumerate(d["metadata_changes"]):
            self.add(source=p, locator="#/metadata_changes/" + str(i), row_id=item["row_id"],
                     when=d["recorded_at"], who=d["who"], kind="administrative provenance supplement",
                     phase="root source-origin correction", group="HUA_ORIGIN_CORRECTION",
                     outcome="Source-origin metadata corrected; whole-entry tiers, mathematical verdicts and frozen proofs unchanged.",
                     scope=jdump(item), boundary="Source-aware provenance classification; no human authorship is inferred from an AI comparison source, and no new mathematical check is claimed.",
                     quote_boundary="scope_quote is the exact metadata_changes item in the source receipt.")
        p = "records/APPROVED_SA12_SUPPLEMENT_HUMAN_PLACEMENTS_01.json"
        d = self.obj(p)
        assert d["mathematical_status_changed"] is False
        for i, item in enumerate(d["human_placements"]):
            self.add(source=p, locator="#/human_placements/" + str(i), row_id=item["eid"],
                     when=d["root_approved_at"], who=d["root_reader"], kind="administrative provenance supplement",
                     phase="root SA12 human-source placement", group="SA12_SUPPLEMENT_PROVENANCE",
                     outcome="Whole-entry human-source placement approved at the stated boundary; no new mathematical status, strict main re-proof or printed admission is asserted.",
                     scope=jdump(item), boundary=d["root_map_review"] + " " + d["human_statement_boundary"] + " " + d["nonnormal_numerical_boundary"],
                     quote_boundary="scope_quote is the complete exact human_placements item, preserving named human/AI credits, actual readers, access limits and scope qualifications.")
        p = "records/HUMAN_PRIME_TO_P_PRODUCT_CORRECTION.json"
        d = self.obj(p)
        self.add(source=p, locator="#/recorded_at", when=d["recorded_at"], who=d["who"],
                 kind="scope correction", phase="characteristic convention correction in source-aware review", group="PRIME_TO_P_SCOPE_CORRECTION",
                 outcome="Recorded correction to a definition in the source-aware review. The correction receipt does not enumerate exact affected inventory occurrences, so mapping is left unresolved.",
                 scope=jdump({"correction": d["correction"], "scope_change": d["scope_change"]}),
                 boundary="Source-aware correction identified by root; no independent reconstruction or new main-proof event.",
                 evidence=[self.ev("records/HUMAN_PRIME_TO_P_PRODUCT_REVIEW.md", d["new_review_sha256"], "corrected review")],
                 quote_boundary="scope_quote is verbatim correction and scope_change.")
        p = "records/independent/SA12_FIXED_BOUNDARY_NORMALIZATION_RECEIPT.json"
        d = self.obj(p)
        self.add(source=p, locator="#/recorded_at", when=d["recorded_at"], who=d["who"],
                 kind="proof correction", phase="normalization justification addendum", group="SA12_NORMALIZATION_CORRECTION",
                 outcome="An explicit local proof correction was frozen with root adoption still pending at this event time. Later source-aware acceptance is not backdated.",
                 scope=jdump({"status": d["status"], "correction": d["correction"]}),
                 boundary="Source-aware correction following root criticism; not a statement-only independent proof.",
                 evidence=[self.ev("records/independent/SA12_FIXED_BOUNDARY_NORMALIZATION_ADDENDUM.md", d["addendum_sha256"], "correction addendum")],
                 quote_boundary="scope_quote is verbatim status and correction; exact inventory mapping is not given by this receipt.")
        p = "records/independent/SA12_FIXED_BOUNDARY_SOURCE_REVIEW_REVISION_RECEIPT.json"
        d = self.obj(p)
        self.add(source=p, locator="#/recorded_at_utc", when=d["recorded_at_utc"], who=d["prepared_by"],
                 kind="proof correction", phase="separate corrected source-aware review", group="SA12_REVIEW_REVISION",
                 outcome="A distinct revised review incorporates the proof correction and recorded formatting repairs. Original frozen files remain preserved; theorem scope is not enlarged.",
                 scope=jdump({"mathematical_changes": d["mathematical_changes"], "scope_unchanged": d["scope_unchanged"]}),
                 boundary=d["exposure"], evidence=[self.ev(d["revised_review"]["path"], d["revised_review"]["sha256"], "revised source-aware review")],
                 quote_boundary="scope_quote is verbatim mathematical_changes and scope_unchanged. Exact occurrence mapping is not invented from shared filenames.")
        p = "records/SA12_SUPPLEMENT_SCOPE_CONTROL_RECEIPT.json"
        d = self.obj(p)
        self.add(source=p, locator="#/created_utc", when=d["created_utc"], who=d["model"] + "; TOME_I_A; " + d["reader"],
                 kind="targeted proof check", phase="bounded numerical-scope control", group="SA12_NUMERICAL_SCOPE_CONTROL",
                 outcome="A recorded numerical-scope counterexample is retained only at its stated interpretation; qualitative finite generation and the general main theorem are not refuted.",
                 scope=d["scope"], boundary="Source-aware check of exact old wording and separately bounded variants. No new inventory adjudication is asserted.",
                 evidence=[self.ev("records/" + d["note"], d["note_sha256"], "numerical-scope control")],
                 quote_boundary="scope_quote is verbatim source scope. Variant bindings remain in the receipt; the current ledger does not substitute a stronger inventory assertion.")
        # These records lack enough metadata for a precise additional event.
        for p, issue in [
            ("records/SCHEMES_CORE_SOURCE_SCOPE_CORRECTIONS.json", "The list has no event timestamp or actor field. The two independently dated root-approved network scope changes are registered above; no event dates are invented for the remaining list items."),
            ("records/HUMAN_CREDIT_REVISIONS_02.json", "The receipt has a timestamp and 81 row changes but no actor field. Current credits are preserved verbatim in the adjudication snapshot; no additional actor is inferred for these changes."),
            ("records/APPROVED_HUMAN_SCOPE_CLARIFICATIONS_01.json", "Four scope clarifications have a timestamp and exact rows but no actor field. Retained as an unresolved event attribution rather than assigning an author by filename."),
            ("records/HENSELIAN_B_PRIME_IMPORT_CORRECTION.json", "A timestamp and two status-label normalization rows are recorded, but the actor is not stated. No proof, credit, or mathematical scope changed; actor attribution remains unresolved."),
        ]:
            self.unresolved.append({"source": p, "sha256": digest(self.raw(p)), "issue": issue})
        p = "records/independent/UNIFORM_PRESENTATIONS_ISOLATED_REPROOF_FREEZE.json"
        d = self.obj(p)
        self.pending.append({"source": p, "sha256": digest(self.raw(p)),
                             "recorded_freeze_fields": {k: v for k, v in d.items() if any(s in k.lower() for s in ["utc", "time", "status"])},
                             "disposition": "Not counted as an accepted independent re-proof. Root explicitly reported that this newly frozen proof had not yet been read or adopted during this consolidation task. No acceptance is inferred from the filename or worker status."})

    def finish(self, check_only=False):
        ids = [e["event_id"] for e in self.events]
        assert len(ids) == len(set(ids))
        assert all(e["printed_statement_id"] == "" and "TOME_I_A" in e["who"] for e in self.events)
        assert all(e["registration_is_strict_mathematical_movement"] == "false" for e in self.events)
        assert sum(e["event_phase"].startswith("existing accepted adjudication") for e in self.events) == self.adjudication_count
        strict = [e for e in self.events if e["accepted_strict_full_main_reproof"] == "true"]
        assert len(strict) == 9
        assert {e["event_group_id"] for e in strict} == {"STRICT_FREEZE:HENSELIAN_A", "STRICT_FREEZE:HENSELIAN_B", "STRICT_FREEZE:MEROMORPHIC"}
        assert not any("SA12" in e["event_group_id"] and e["accepted_strict_full_main_reproof"] == "true" for e in self.events)
        self.events.sort(key=lambda e: (e["event_utc"], e["event_group_id"], e["inventory_row_id"], e["event_id"]))
        counts = dict(sorted(collections.Counter(e["type"] for e in self.events).items()))
        original_hashes = {self.short(p): digest(data) for p, data in sorted(self.cache.items(), key=lambda x: str(x[0]))}
        for p, data in self.cache.items():
            if p.read_bytes() != data:
                raise RuntimeError("An input changed during consolidation; no output written: " + str(p))
        summary = {"row_event_count": len(self.events), "accepted_adjudication_events": self.adjudication_count,
                   "accepted_strict_main_reproof_groups": 3, "strict_reproof_occurrence_rows": len(strict),
                   "types": counts, "unresolved_mapping_or_attribution_items": len(self.unresolved),
                   "historical_check_count_preserved": self.historical_count,
                   "registration_utc": self.registration, "new_strict_mathematical_movement": 0}
        if check_only:
            print(json.dumps(summary, indent=2, ensure_ascii=False))
            return
        paths = [RECORDS / "CURRENT_RUN_CHECK_EVENTS.tsv", RECORDS / "CURRENT_RUN_CHECK_EVENTS_README.md", RECORDS / "CURRENT_RUN_CHECK_EVENTS_RECEIPT.json"]
        if any(p.exists() for p in paths):
            raise FileExistsError("Refusing to overwrite existing provisional outputs; review them or choose a new version explicitly.")
        out = io.StringIO(newline="")
        writer = csv.DictWriter(out, fieldnames=SCHEMA, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(self.events)
        ledger_bytes = out.getvalue().encode("utf-8")
        readme = """# Provisional current-run check events

This is an administrative consolidation of recorded events for TOME_I_A. It performs no mathematical recheck and makes no new mathematical verdict, independent-proof acceptance, human-verification claim, formal-verification claim, or strict progress movement.

## Why the final printed ledger is absent

The controlling prompt, `upload/12_SERIES_BOOK_I_PROMPT.md`, lines 899–904, says that the statement identifier in the final check ledger is the printed label. All current inventory/adjudication occurrences are unprinted. Accordingly this file is named `records/CURRENT_RUN_CHECK_EVENTS.tsv`, has a separate `inventory_row_id`, and leaves every `printed_statement_id` empty. It does not create `CHECK_EVENTS.tsv` or substitute an inventory identifier for a printed label.

## What is registered

Every accepted adjudication row is included once as a targeted proof-review/use event at its source `recorded_at` timestamp. No independent statement-only status is inferred from old file names, labels or check types. The scope and credits copied from that registry are expressly current-snapshot quotations; later metadata changes are not represented as proof work performed at the original acceptance time.

The separately accepted strict reconstructions are Henselian A, Henselian B and Meromorphic. Their freezes, later source-aware root comparisons, and associated root metadata supplements are distinct event groups. Their exact occurrence mappings come from the root comparison receipts. Three physical independent reconstructions cover nine inventory occurrences; nine ledger rows do not mean nine independent workers or nine separately reconstructed proofs.

The SA12 checkpoint, final partial attempt, and root partial-scope review remain partial. They do not satisfy the general-main independent reconstruction requirement and do not refute that main statement. Their receipts do not give exact occurrence bindings, so their inventory mapping is left empty and recorded as unresolved. The newly frozen uniform-presentations proof is not counted as accepted: root had explicitly reported no adoption yet when assigning this consolidation boundary.

The ledger also separates isolated stress tests, the already performed finite denominator computation, the root addendum review, explicitly dated scope/proof corrections, and selected root provenance supplements. The newly approved twenty SA12 human placements are provenance events only. No numerical control is promoted to an infinite proof or to a formal certificate. No additional root or human reading is claimed by this registrar.

## Field meanings and time boundaries

| Fields | Meaning |
|---|---|
| `event_id`, `event_group_id` | Stable per-occurrence event identity and shared physical/work-group identity. Existing adjudication event IDs are preserved. |
| `inventory_row_id`, `printed_statement_id` | Exact current occurrence when explicitly bound; printed identifier always empty. Blank inventory IDs are unresolved, not invented. |
| `date`, `event_utc`, `source_time_value`, `event_time_basis` | Actual timestamp from the identified source record, including original freeze times. No file modification time or consolidation time is substituted. |
| `who`, `type`, `event_phase`, `outcome` | Actor and work actually recorded. TOME_I_A is present in every actor field. Administrative and partial events retain explicit distinct types. |
| `accepted_strict_full_main_reproof`, `accepted_at_utc` | Strict full-main flag only for the three separately reviewed reconstructions; later acceptance time kept separate from freeze. |
| `scope_quote`, `credit_quote`, `quoted_fields_boundary` | Exact older text and its source boundary. Quoted mathematical wording is not rewritten by the registrar. |
| `source_record_locator`, `source_record_sha256`, `evidence_json` | Precise source row/JSON location and SHA256 bindings. Recorded proof/comparison hashes are checked against held bytes; unhashed source metadata receives a clearly separate observed hash. |
| `source_exposure_boundary`, `mapping_status` | Actual reading/independence limits and exact-versus-unresolved occurrence mapping. |
| `registered_at_utc`, `registered_by` | Administrative registration time and actor, distinct from every earlier event date. |
| `historical_checks_reference` | Original inherited registry and its existing inventory links; historical events are not copied into current-run events. |
| `registration_is_strict_mathematical_movement` | Always false. Recording earlier work is not new strict mathematical movement. |

The original `INVENTORY.tsv`, `records/ADJUDICATIONS.tsv`, `records/INPUT_CHECKS.tsv`, frozen proofs and receipts are unchanged. Historical checks remain in `INPUT_CHECKS.tsv`, with their original wording, authors, dates, types, and limitations. This consolidation does not rerun them.

## Deliberate limits

This ledger is exact for the explicitly enumerated source records; it is not a fabricated complete chronology of every file in the workspace. Undated corrections, unattributed metadata changes, and missing exact occurrence mappings are listed in the receipt. Other old files named “reproof” do not automatically become accepted strict independent events. Scope correction, source placement, mathematical status, editorial admission and printed publication are separate concepts here.

## Reproduction and integrity

Run `python3 code/consolidate_current_run_check_events.py --check-only` to validate source schemas, exact occurrence existence, the included evidence hashes, the blank printed identifiers, and event classification without writing. The default mode creates only the three new provisional outputs and refuses to overwrite existing ones. `--registration-utc` can reproduce an explicitly recorded registration timestamp. The script never writes any original input, inventory, adjudication, frozen proof, historical-check registry, or printed ledger. This validation is records integrity work, not proof verification.

"""
        readme += "Registration UTC: `" + self.registration + "`.\n\n"
        readme += "Current snapshot: **" + str(len(self.events)) + " per-occurrence events**, including **" + str(self.adjudication_count) + " accepted adjudication events**, **three accepted strict reconstruction groups**, and **" + str(self.historical_count) + " historical events preserved in their original registry**.\n"
        readme_bytes = readme.encode()
        receipt = {
            "kind": "provisional_current_run_check_event_consolidation", "who": REGISTRAR,
            "registered_at_utc": self.registration, "summary": summary,
            "controlling_prompt": {"path": str(PROMPT), "sha256": digest(self.raw(PROMPT)), "lines_read_for_rule": "899–904", "verbatim_excerpt": self.prompt_excerpt},
            "adjudication_schema_read": ADJ_SCHEMA, "ledger_schema": SCHEMA,
            "adjudication_status_counts_as_recorded": self.adjudication_status_counts,
            "strict_exact_row_bindings": self.strict_rows,
            "unresolved_mappings_or_attributions": self.unresolved, "pending_unaccepted_records": self.pending,
            "input_checks_untouched": True, "original_input_hashes_verified_unchanged": original_hashes,
            "output_sha256": {paths[0].name: digest(ledger_bytes), paths[1].name: digest(readme_bytes)},
            "script_path": str(Path(__file__).resolve()), "script_sha256": digest(Path(__file__).read_bytes()),
            "created_only": [str(p) for p in paths], "printed_CHECK_EVENTS_created": False,
            "all_printed_statement_ids_empty": True, "new_mathematical_reviews_performed": 0,
            "new_strict_mathematical_movement": 0, "historical_checks_reperformed": 0,
            "inventory_or_adjudications_modified": False, "frozen_proofs_or_receipts_modified": False,
            "human_or_formal_verification_claimed": False, "uploads_or_archives_created": False,
            "administrative_exposure_boundary": "Isolation had explicitly ended before this administrative task. The registrar read current own-tome records, event metadata and selected review passages, plus the controlling prompt. Hashing a source artifact is not claimed as a new mathematical reading or proof check. No external website or AI paper was opened for consolidation.",
        }
        receipt_bytes = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode()
        for p, data in zip(paths, [ledger_bytes, readme_bytes, receipt_bytes]):
            with p.open("xb") as f:
                f.write(data)
        # Read back only the newly generated ledger for serialization/integrity.
        with paths[0].open(newline="") as f:
            reread = list(csv.DictReader(f, delimiter="\t"))
        assert reread == self.events
        for p, data in self.cache.items():
            if p.read_bytes() != data:
                raise RuntimeError("A protected input changed concurrently after output writing: " + str(p))
        print(json.dumps({**summary, "outputs": {str(p): digest(p.read_bytes()) for p in paths}}, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--registration-utc", default=datetime.now(timezone.utc).isoformat())
    args = ap.parse_args()
    b = Builder(args.registration_utc)
    b.prepare()
    b.strict_events()
    b.addenda_and_partial()
    b.metadata_and_corrections()
    b.finish(args.check_only)


if __name__ == "__main__":
    main()
