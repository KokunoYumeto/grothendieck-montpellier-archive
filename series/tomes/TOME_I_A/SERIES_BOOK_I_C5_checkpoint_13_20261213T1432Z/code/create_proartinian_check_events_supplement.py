#!/usr/bin/env python3
"""Additive pro-Artinian event registration; no new mathematical verdict.

The preceding registrar is copied as helper text, never imported or executed.
Check-only writes nothing. Normal mode exclusively creates and freezes three
new outputs and this new script. Verify-frozen reproduces their byte streams
with stored registration time while bound input snapshots remain unchanged.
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
PREFIX = "CURRENT_RUN_CHECK_EVENTS_PROARTINIAN_SUPPLEMENT"
REGISTRAR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/network_main_isolated; administrative registration"
PREVIOUS = "records/CURRENT_RUN_CHECK_EVENTS_NETWORKS_SUPPLEMENT.receipt.json"
PREVIOUS_SHA = "596934f5fc6ae6321908f4b1008750455a6f8127a7d3f94d6b9997bc6e336719"
REFERENCE_SCRIPT = "code/create_networks_check_events_supplement.py"
REFERENCE_SCRIPT_SHA = "d5c77f6252f7584b5cf3483527b0839bae1f443ea543ef990d7f26055a7e3f75"
SCHEMA = ["event_id", "event_group_id", "inventory_row_id", "printed_statement_id", "date", "event_utc", "source_time_value", "event_time_basis", "who", "type", "event_phase", "outcome", "mathematical_status_as_recorded", "accepted_strict_full_main_reproof", "accepted_at_utc", "scope_quote", "credit_quote", "source_exposure_boundary", "source_record_locator", "source_record_sha256", "quoted_fields_boundary", "evidence_json", "mapping_status", "historical_checks_reference", "registered_at_utc", "registered_by", "registration_is_strict_mathematical_movement", "human_verification_claim", "formal_verification_claim", "notes"]
def sha(data):
    return hashlib.sha256(data).hexdigest()


def jdump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def utc(value):
    dt = datetime.fromisoformat(value.replace(" UTC", "+00:00").replace("Z", "+00:00"))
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


CASE = {
    'rid': 'E:VOL_III_D_SCHEMES:theorem-proartinian-lifting',
    'approval': 'records/APPROVED_PROARTINIAN_LIFTING_ISOLATED_RECONSTRUCTION.json',
    'approval_sha': '01af5ff641e240d3913594b8dfcea1efb9d2f62c6b93607c5249a9ae2090684c',
    'root': 'records/independent/PROARTINIAN_LIFTING_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
    'root_sha': 'b97a68805562f56ecf7f89ee518644b4707e8e911cd600980f9ef2054409cee5',
    'freeze': 'records/independent/PROARTINIAN_LIFTING_ISOLATED_EXPOSURE_RECEIPT.json',
    'freeze_sha': '957b7a870f0163181f890bac7f71a6bba15e81775b5f785d1de2079ec6bceec5',
    'post': 'records/independent/PROARTINIAN_LIFTING_ISOLATED_COMPARISON_RECEIPT.json',
    'post_sha': '1745035a3818c5da32654846891dc5064d2efb9915f772d6b90bc052fd892d79',
    'control': 'records/PROARTINIAN_LIFTING_CONTROL.json',
    'control_code': 'code/check_proartinian_lifting_controls.py',
    'candidate': 'records/independent/PROARTINIAN_LIFTING_ROOT_PRETARGET_DERIVATION.md',
    'approval_time': '2026-12-10T05:53:31.725229+00:00',
    'original_adjudication_id': 'CURRENT:279affe84e8c77f6',
}
PRIOR_LEDGERS = [
    ('records/CURRENT_RUN_CHECK_EVENTS.tsv', 358),
    ('records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv', 4),
    ('records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv', 24),
    ('records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.tsv', 25),
    ('records/CURRENT_RUN_CHECK_EVENTS_VALUATION_SUPPLEMENT.tsv', 7),
    ('records/CURRENT_RUN_CHECK_EVENTS_NETWORKS_SUPPLEMENT.tsv', 13),
]


def build(registration):
    r = Registrar(registration)
    r.evidence(PREVIOUS, PREVIOUS_SHA, 'immutable baseline through networks')
    prev = r.obj(PREVIOUS)
    assert prev['exact_schema'] == SCHEMA
    assert prev['counts']['combined_occurrence_events'] == 431
    assert prev['counts']['combined_event_groups'] == 317
    preserved = dict(prev['preserved_prior_files_sha256'])
    preserved.update({PREVIOUS: PREVIOUS_SHA, REFERENCE_SCRIPT: REFERENCE_SCRIPT_SHA})
    preserved.update({'records/' + n: h for n, h in prev['output_sha256'].items()})
    for name, digest in preserved.items():
        r.evidence(name, digest, 'immutable prior ledger, receipt or registrar')
    earlier = dict(prev['earlier_hash_bound_frozen_evidence_preserved'])
    earlier.update(prev['network_frozen_artifacts_hash_verified'])
    for name, digest in prev['input_evidence_sha256'].items():
        if name.startswith('records/independent/') or name.startswith('records/APPROVED_NETWORK') or name in ['records/NETWORK_MAIN_CONTROL.json', 'records/NETWORK_SOURCE_CONTROL.json']:
            earlier[name] = digest
    for name, digest in earlier.items():
        r.evidence(name, digest, 'earlier frozen evidence; hash-only preservation')
    old = []
    for name, count in PRIOR_LEDGERS:
        fields, rows = r.tab(name)
        assert fields == SCHEMA and len(rows) == count
        old.extend(rows)
    assert len(old) == len({e['event_id'] for e in old}) == 431
    assert len({e['event_group_id'] for e in old}) == 317
    old_strict = [e for e in old if e['accepted_strict_full_main_reproof'] == 'true']
    assert len(old_strict) == 19 and len({e['event_group_id'] for e in old_strict}) == 8
    _, inventory = r.tab('INVENTORY.tsv')
    _, adjudications = r.tab('records/ADJUDICATIONS.tsv')
    rid = CASE['rid']
    r.inventory = {x['row_id']: x for x in inventory if x['row_id'] == rid}
    r.adjudications = {x['row_id']: x for x in adjudications if x['row_id'] == rid}
    assert set(r.inventory) == set(r.adjudications) == {rid}
    census = r.obj('records/HUMAN_ENTRY_CENSUS.json')
    r.raw('records/HUMAN_ENTRY_CENSUS.tsv')
    history_hash = sha(r.raw('records/INPUT_CHECKS.tsv'))
    for key in ['approval', 'root', 'freeze', 'post']:
        r.evidence(CASE[key], CASE[key + '_sha'], 'accepted exact pro-Artinian evidence')
    a, c, f, p, control = [r.obj(CASE[k]) for k in ['approval', 'root', 'freeze', 'post', 'control']]
    assert a['exact_rows'] == c['exact_rows'] == [rid]
    assert f['target_occurrence'] == p['target_occurrence'] == rid
    assert a['root_approved_at'] == c['checked_at'] == CASE['approval_time']
    assert a['root_comparison_receipt_sha256'] == CASE['root_sha']
    assert a['mathematical_status_changed'] is c['mathematical_status_changed'] is False
    assert a['strict_progress_review_movement'] is c['strict_progress_review_movement'] is False
    prior = a['prior_adjudication_before_metadata_addition']
    row = r.adjudications[rid]
    assert prior['event_id'] == row['event_id'] == CASE['original_adjudication_id']
    for key in ['recorded_at', 'proof_record', 'proof_sha256', 'comparison_record', 'comparison_sha256', 'mathematical_status']:
        assert row[key] == prior[key], 'Original adjudication binding changed: ' + key
    assert sum(e['event_id'] == CASE['original_adjudication_id'] for e in old) == 1
    for key in ['proof', 'comparison']:
        r.evidence(prior[key + '_record'], prior[key + '_sha256'], 'original adjudication artifact preserved')
    assert f['human_primary_source_lookups'] == f['target_proof_exposures'] == []
    assert f['external_mathematical_sources_consulted'] is False
    assert c['initial_snapshot_separately_preserved'] is c['mathematical_body_identical_initial_to_final'] is True
    assert f['final_derivation']['mathematical_changes_from_initial'] == []
    artifacts = {}
    for name, digest in c['frozen_artifact_hashes'].items():
        e = r.evidence('records/independent/' + name if '/' not in name else name, digest, 'root-bound frozen reconstruction artifact')
        artifacts[e['path']] = e['observed_sha256']
    initial = r.evidence(f['initial_derivation']['path'], f['initial_derivation']['sha256'], 'separately retained initial snapshot')
    proof = r.evidence(c['proof_record'], c['proof_sha256'], 'accepted isolated final proof')
    root_text = r.evidence(c['comparison_record'], c['comparison_sha256'], 'completed root comparison prose')
    candidate = r.evidence(CASE['candidate'], role='separate source-aware root candidate')
    statement = r.evidence(f['mathematical_inputs_in_exposure_order'][0]['path'], f['mathematical_inputs_in_exposure_order'][0]['sha256'], 'sole prefreeze mathematical input')
    for item in p['earlier_frozen_records']:
        r.evidence(item['path'], item['sha256'], 'worker comparison verifies earlier frozen artifact')
    r.evidence(p['detached_hash_manifest'], role='worker comparison detached hash manifest')
    control_evidence = r.evidence(CASE['control'], c['control_sha256'], 'completed finite controls; not rerun')
    control_code = r.evidence(CASE['control_code'], control['program_sha256'], 'control program; not executed')
    assert control['total_derivation_identities'] == 28728
    assert utc(f['initial_derivation']['hash_recorded_at_utc']) == utc(c['independent_initial_freeze_utc'])
    assert utc(f['final_derivation']['freeze_recorded_at_utc']) == utc(c['independent_freeze_utc'])
    actor, root = c['independent_worker'], c['who']
    proof_group = 'STRICT_FREEZE:PROARTINIAN_LIFTING'
    exposure = c['exposure_boundary']
    r.add(case=CASE, source=CASE['freeze'], pointer='#/initial_derivation/hash_recorded_at_utc',
          when=f['initial_derivation']['hash_recorded_at_utc'], who=actor,
          kind='administrative metadata supplement', phase='initial statement-only derivation snapshot and exposure boundary', group=proof_group,
          outcome='Initial complete derivation separately retained; same mathematical body as final; not a second accepted proof.',
          scope=jdump({'initial_derivation': f['initial_derivation'], 'exact_scope': f['exact_scope']}), boundary=exposure,
          quote_boundary='Exact initial snapshot and scope fields; later body-identity attestation comes from root receipt.',
          evidence=[initial, statement, {'root_body_identity_sha256': c['mathematical_body_sha256']}],
          notes='The initial statement read has no observed exact time. Its hash was verified at 05:39:29 UTC; this is not substituted for read time.')
    r.add(case=CASE, source=CASE['freeze'], pointer='#/final_derivation/freeze_recorded_at_utc',
          when=f['final_derivation']['freeze_recorded_at_utc'], who=actor, kind='independent re-proof',
          phase='complete isolated final proof frozen before all target and human-source exposure', group=proof_group,
          outcome=c['outcome'], scope=jdump(f['exact_scope']), boundary=exposure,
          quote_boundary='Exact freeze scope and later root outcome; only this final row carries accepted strict main credit.',
          evidence=[proof, initial, statement, r.evidence(CASE['root'], CASE['root_sha'])],
          strict=True, accepted_at=c['checked_at'],
          notes='One accepted full-main proof group/exact occurrence. Initial and final mathematical bodies are identical; only record-status wording differs.')
    candidate_boundary = c['root_pretarget_candidate_boundary']
    assert '05:43:47' in candidate_boundary and 'not a strict statement-only proof' in candidate_boundary
    r.add(case=CASE, source=CASE['root'], pointer='#/root_pretarget_candidate_boundary',
          when='2026-12-10T05:43:47Z', who=root, kind='targeted proof check',
          phase='separate source-aware root candidate; first observed file hash', group='SOURCE_AWARE_CANDIDATE:PROARTINIAN_LIFTING_ROOT',
          outcome='Separate substantive candidate workgroup registered without strict statement-only or accepted-proof credit.',
          scope=candidate_boundary, boundary=candidate_boundary,
          quote_boundary='Exact root exposure/time-boundary statement; candidate header corroborates abstract and worker-message exposure.',
          evidence=[candidate], basis='Root receipt explicitly attests first observed file hash at 05:43:47 UTC; date 2026-12-10 supplied by dated root task and same-session receipt. This is not composition, creation, freeze, independent-proof acceptance, or filesystem mtime.',
          notes='One separate source-aware workgroup because a distinct substantive derivation is retained. No strict proof or mathematical verdict is added; candidate composition time remains unrecorded.')
    r.add(case=CASE, source=CASE['control'], pointer='#/finished_at', when=control['finished_at'],
          who=control['reader'], kind='computation or formal certificate', phase='finite lifting controls completed', group='FINITE_CONTROL:PROARTINIAN_LIFTING',
          outcome='Existing finite-control completion registered; no computation rerun and no infinite theorem certificate inferred.',
          scope=jdump(control), boundary=c['control_scope'], quote_boundary='Exact existing control record fields.',
          evidence=[control_evidence, control_code])
    r.add(case=CASE, source=CASE['post'], pointer='#/freeze_recorded_at_utc', when=p['freeze_recorded_at_utc'],
          who=actor, kind='targeted proof check', phase='postfreeze source-aware worker comparison including actual human-source reads', group='WORKER_POSTFREEZE_COMPARISON:PROARTINIAN_LIFTING',
          outcome='Completed worker comparison registered separately from the statement-only proof.', scope=jdump(p['findings']),
          boundary=jdump({'first_exposures': p['first_exposures'], 'exposure_limits': p['exposure_limits']}),
          quote_boundary='Exact comparison findings and first-exposure metadata; complete exposure sequence retained in receipt.',
          evidence=[proof, {'human_primary_sources': p['human_primary_sources']}],
          notes='First human lookup 05:46:40 UTC is after both freezes. Actual PDF exposure interval 05:46:40–05:46:45 is not replaced by later 05:47:42 logging. Human reads belong to this comparison group.')
    r.add(case=CASE, source=CASE['root'], pointer='#/checked_at;#/outcome', when=c['checked_at'],
          who=root, kind='targeted proof check', phase='completed source-aware root comparison and exact acceptance', group='ROOT_COMPARISON:PROARTINIAN_LIFTING',
          outcome=c['outcome'], scope=jdump({k:c[k] for k in ['outcome','root_full_reading','variant_boundary','mathematical_status_changed','strict_progress_review_movement']}),
          boundary=jdump({k:c[k] for k in ['root_current_target_reading','root_human_reading','historical_human_access']}),
          quote_boundary='Exact root outcome, reading, variant and unchanged-status/progress fields.',
          evidence=[proof, root_text, control_evidence],
          basis='Root checked_at dates the completed review and acceptance, not original composition of the root comparison prose.')
    assert len(a['human_placements']) == 1 and a['human_placements'][0]['eid'] == rid
    r.add(case=CASE, source=CASE['approval'], pointer='#/root_approved_at;#/human_placements/0', when=a['root_approved_at'],
          who=a['root_reader'], kind='administrative metadata supplement', phase='root approval and preserved source/credit metadata', group='ROOT_METADATA:PROARTINIAN_LIFTING',
          outcome='Approved exact source/credit scope retained; original proved adjudication and proof bindings preserved.',
          scope=jdump({k:a[k] for k in ['exact_rows','root_review_completed','human_placements','mathematical_status_changed','strict_progress_review_movement','printed_admission']}),
          boundary='Existing approved metadata only; no primary source newly opened, no source-tier decision, no printed admission or propagation to SA23-D-3.',
          quote_boundary='Exact selected approval fields including complete placement/credit scope; later current registry credits quoted verbatim.',
          evidence=[r.evidence(CASE['root'], CASE['root_sha']), r.evidence('records/ADJUDICATIONS.tsv'), r.evidence('INVENTORY.tsv')],
          notes='Original CURRENT:279affe84e8c77f6 at 01:47:20.486969 UTC is already in baseline and is not duplicated.')
    r.events.sort(key=lambda e:(e['event_utc'],e['event_group_id'],e['event_id']))
    assert len(r.events) == len({e['event_id'] for e in r.events}) == 7
    assert len({e['event_group_id'] for e in r.events}) == 6
    assert not {e['event_id'] for e in old}.intersection(e['event_id'] for e in r.events)
    assert all(e['inventory_row_id'] == rid and not e['printed_statement_id'] and e['registration_is_strict_mathematical_movement'] == 'false' for e in r.events)
    combined = old + r.events
    strict = [e for e in combined if e['accepted_strict_full_main_reproof'] == 'true']
    assert len(combined) == 438 and len({e['event_group_id'] for e in combined}) == 323
    assert len(strict) == len({e['inventory_row_id'] for e in strict}) == 20
    assert len({e['event_group_id'] for e in strict}) == 9
    inherited_unresolved = prev['inherited_unresolved_metadata_items_preserved']
    inherited_undated = prev['inherited_undated_composition_boundaries_preserved'] + prev['new_undated_root_composition_boundaries']
    assert len(inherited_unresolved) == 10 and len(inherited_undated) == 5
    counts = {
        'prior_occurrence_events_preserved':431, 'prior_physical_or_work_groups_preserved':317,
        'new_occurrence_events':7, 'new_physical_or_work_event_groups':6,
        'combined_occurrence_events':438, 'combined_event_groups':323,
        'newly_registered_accepted_strict_full_main_groups':1, 'newly_registered_accepted_strict_full_main_occurrences':1,
        'combined_accepted_strict_full_main_groups':9, 'combined_strict_full_main_occurrences':20,
        'accepted_strict_isolated_question_groups_preserved':1, 'accepted_strict_isolated_question_occurrences_preserved':1,
        'combined_strict_full_main_and_question_groups':10, 'combined_strict_full_main_and_question_occurrences':21,
        'initial_boundary_events_counted_as_independent_proofs':0, 'new_prefreeze_human_lookup_events':0,
        'separate_source_aware_root_candidate_groups':1, 'root_candidate_accepted_strict_proofs':0,
        'new_adjudication_events':0, 'duplicated_original_adjudication_events':0,
        'new_mathematical_reviews_performed_by_registration':0, 'new_strict_mathematical_movement_by_registration':0,
        'inherited_unresolved_metadata_items_preserved':10, 'inherited_undated_composition_boundaries_preserved':5,
        'new_undated_root_composition_boundaries':2,
    }
    paths = [RECORDS/(PREFIX+s) for s in ['.tsv','.md','.receipt.json']]
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream,fieldnames=SCHEMA,delimiter='\t',lineterminator='\n')
    writer.writeheader(); writer.writerows(r.events)
    tsv = stream.getvalue().encode()
    assert list(csv.DictReader(io.StringIO(tsv.decode()),delimiter='\t')) == r.events
    md = '''# Pro-Artinian lifting event supplement

This additive administrative record preserves **431 occurrence events in 317 physical/work groups** and adds **7 events in 6 groups**, producing **438 events in 323 groups**. It covers only `E:VOL_III_D_SCHEMES:theorem-proartinian-lifting`.

There are now **9 accepted strict full-main groups covering 20 exact occurrences**. The valuation result remains **1 separate accepted strict isolated question group covering 1 occurrence**. Together these categories contain 10 groups and 21 occurrences. This registration adds no mathematical verdict, printed admission or strict progress movement.

## Stages and counting

| Recorded UTC | Workgroup | Stage | Accepted strict main |
| --- | --- | --- | --- |
'''
    for e in r.events:
        md += '| '+e['event_utc']+' | '+e['event_group_id']+' | '+e['event_phase']+' | '+e['accepted_strict_full_main_reproof']+' |\n'
    md += '''
## Exposure boundaries

The isolated initial derivation was separately retained and hashed at 05:41:10 UTC. The final proof and exposure receipt froze at 05:42:27 UTC. The recorded mathematical bodies are identical; their body hash is retained in the receipt. These two rows share one proof workgroup. The initial row records evidence and carries no accepted-proof flag; the final row is the single accepted strict reconstruction. Acceptance is separately dated 05:53:31.725229 UTC.

Only the statement packet was read before either freeze. There was no prefreeze human lookup or target-proof exposure. The actual initial statement-read time was not observed; its 05:39:29 UTC hash verification is not substituted for that time. Worker target-proof exposure began at 05:45:15 UTC. Human-primary lookup began at 05:46:40 UTC, and PDF-text exposure occurred in the recorded 05:46:40–05:46:45 interval. Later logging at 05:47:42 does not replace the actual exposure interval. Those human reads are included in the worker comparison workgroup frozen at 05:51:24 UTC.

The root candidate is a distinct substantive derivation and therefore receives one separate **source-aware workgroup**, with **no strict-proof credit**. Its header and root receipt explicitly disclose prior exposure to the abstract and the worker's candidate message. The 05:43:47 UTC event is the first observed file hash, not a creation or freeze time. Its composition time remains unrecorded. The completed root comparison uses its actual checked_at timestamp; its original prose-composition time is also not invented.

## Controls, source scopes and preservation

The existing finite control completed at 05:47:42.953352 UTC and records 28,728 exact derivation identities, the known three-lift case, finite directed diamonds, and negative controls for nonsquare-zero differences and midpoint maps. Its full recorded scope and limits remain hash-bound. The registrar does not rerun it or treat it as an infinite theorem proof or formal certificate.

The root approval's exact source and credit scopes are preserved. These include the EGA statement and withdrawn published proof, Deligne, Bergman's affine compactness and Cohen's closed profinite quotients; the existing Hua AI-source correction remains intact. No new human-source review or tier determination occurs here. The neighboring SA23-D-3 variant receives no propagated verdict.

The original adjudication `CURRENT:279affe84e8c77f6` at 01:47:20.486969 UTC already appears in the baseline; it is not emitted again. Its time, status and original proof/comparison bindings remain unchanged. Later credit text is quoted as current registry metadata, with no suggestion that later credits existed at earlier event times.

All previous ledgers, receipts, registrars and hash-bound evidence are preserved. The ten inherited unresolved metadata items and five prior undated composition boundaries remain recorded. The network-main initial bytes that were not separately retained remain explicitly unavailable; their inherited attestation is preserved without pretending to reverify those bytes. In contrast, both pro-Artinian initial and final files are separately present and hash-verified.

The 30-column schema is unchanged. Printed identifiers are empty and registration strict-movement flags are false. Current inventory, adjudication and census files are read-only snapshots; no registry, census, old freeze or previous event ledger is edited. No B access, upload, archive, checkpoint or full raw source copy occurs.

## Reproduction

Run the new script with `--check-only` for validation without writes. Normal mode exclusively creates the three new supplement outputs and freezes them and the new script as read-only. `--verify-frozen` recomputes and compares all output bytes using the stored registration timestamp while bound inputs remain unchanged. Prior registrars are neither imported nor executed, and mathematical controls are not rerun.
'''
    md += '\nRegistration UTC: '+r.registration+'.\n\nRegistrar: '+REGISTRAR+'.\n'
    md_bytes = md.encode()
    group_rows = collections.defaultdict(list)
    for e in r.events: group_rows[e['event_group_id']].append(e)
    receipt = {
        'kind':'immutable_proartinian_current_run_check_event_supplement',
        'registered_at_utc':r.registration,'registered_by':REGISTRAR,'exact_schema':SCHEMA,'counts':counts,
        'exact_occurrences':[rid],
        'new_physical_group_summary':[{'event_group_id':g,'occurrence_events':len(es),'exact_rows':sorted({e['inventory_row_id'] for e in es}),'event_utc_values':[e['event_utc'] for e in es],'accepted_strict_proof_events':sum(e['accepted_strict_full_main_reproof']=='true' for e in es)} for g,es in sorted(group_rows.items())],
        'accepted_strict_proof_groups':[{'event_group_id':proof_group,'row_id':rid,'initial_freeze_utc':utc(c['independent_initial_freeze_utc']),'final_freeze_utc':utc(c['independent_freeze_utc']),'accepted_at_utc':utc(c['checked_at']),'initial_and_final_share_workgroup':True,'accepted_proofs_in_workgroup':1,'mathematical_body_identical_initial_to_final':True,'mathematical_body_sha256':c['mathematical_body_sha256'],'identity_basis':'existing root comparison attestation; not a new mathematical verdict'}],
        'original_event_times':[{k:e[k] for k in ['event_id','event_group_id','source_time_value','event_utc','event_time_basis','accepted_at_utc']} for e in r.events],
        'grouping_rule':'Initial/final snapshots are one strict proof workgroup; candidate is one separate source-aware non-strict derivation workgroup dated by observed hash only.',
        'root_candidate_classification':{'event_group_id':'SOURCE_AWARE_CANDIDATE:PROARTINIAN_LIFTING_ROOT','separate_substantive_workgroup':True,'accepted_strict_full_main_reproof':False,'exact_root_boundary':candidate_boundary,'first_hash_observed_at_utc':'2026-12-10T05:43:47Z','date_basis':'dated 2026-12-10 root task plus same-session receipt','composition_time_observed':False,'freeze_time_claimed':False,'mtime_used':False,'candidate_header_read_in_registration':'first 25 lines, including disclosure and beginning of affine argument; remaining bytes hash-bound; no new mathematical verdict'},
        'isolated_exposure_boundary':{'exact_root_boundary':exposure,'initial_statement_read_time_observed':False,'statement_hash_verification_time':f['mathematical_inputs_in_exposure_order'][0]['hash_verification_recorded_at_utc'],'human_primary_source_lookups_before_freeze':f['human_primary_source_lookups'],'target_proof_exposures_before_freeze':f['target_proof_exposures'],'initial_snapshot':initial,'final_snapshot':proof},
        'actual_human_lookup_and_comparison_exposures':{'worker_first_exposures':p['first_exposures'],'worker_actual_exposure_order':p['actual_exposure_order'],'worker_human_primary_sources':p['human_primary_sources'],'worker_exposure_limits':p['exposure_limits'],'root_target_reading':c['root_current_target_reading'],'root_human_reading':c['root_human_reading'],'root_historical_human_access':c['historical_human_access'],'separate_undated_human_events_emitted':False},
        'finite_control_counts_and_scope_from_existing_records':control,
        'prior_431_events_unchanged':True,'preserved_prior_files_sha256':preserved,'earlier_hash_bound_frozen_evidence_preserved':earlier,
        'proartinian_frozen_artifacts_hash_verified':artifacts,
        'original_adjudication_events_preserved_without_duplication':[prior],
        'inherited_unresolved_metadata_items_preserved':inherited_unresolved,
        'inherited_undated_composition_boundaries_preserved':inherited_undated,
        'new_undated_root_composition_boundaries':[{'source':CASE['candidate'],'sha256':candidate['observed_sha256'],'issue':'First observed file hash is dated; original composition and freeze are not.','creation_event_emitted':False,'first_hash_observation_event_emitted':True},{'source':c['comparison_record'],'sha256':c['comparison_sha256'],'issue':'Completed review uses checked_at; original prose composition time unrecorded.','creation_event_emitted':False}],
        'inherited_network_main_initial_bytes_unavailable':prev['main_initial_bytes_unavailable'],
        'prior_exact_mapping_resolution_preserved':prev['prior_exact_mapping_resolution_preserved'],
        'prior_uniform_pending_resolution_preserved':prev['prior_uniform_pending_resolution_preserved'],
        'valuation_question_classification_preserved':prev['valuation_question_classification_preserved'],
        'new_mathematical_reviews_performed_by_registration':0,'new_strict_mathematical_movement_by_registration':0,
        'source_placement_is_new_mathematical_check':False,
        'later_census_snapshot_metadata_only':{'source':'records/HUMAN_ENTRY_CENSUS.json','sha256':sha(r.raw('records/HUMAN_ENTRY_CENSUS.json')),'recorded_at':census.get('recorded_at'),'census_event_emitted':False,'source_tier_decision_performed':False},
        'input_evidence_sha256':{r.short(path):sha(data) for path,data in sorted(r.cache.items(),key=lambda z:str(z[0]))},
        'inherited_check_registry_observed_sha256':history_hash,'reference_script_path':REFERENCE_SCRIPT,'reference_script_sha256':REFERENCE_SCRIPT_SHA,'reference_scripts_imported_or_executed':False,
        'script_path':str(Path(__file__).resolve()),'script_sha256':sha(Path(__file__).read_bytes()),
        'output_sha256':{paths[0].name:sha(tsv),paths[1].name:sha(md_bytes)},
        'created_supplement_files_only':[str(path) for path in paths],'new_code_created_separately':str(Path(__file__).resolve()),
        'immutable_policy':'Exclusive creation, read-only 0444, no in-place amendment.',
        'all_printed_statement_ids_empty':True,'frozen_inputs_modified':False,'central_registries_modified':False,'census_modified':False,
        'mathematical_controls_rerun':False,'human_or_formal_verification_claimed':False,'B_access_performed':False,'raw_source_copies_created':False,'uploads_archives_or_checkpoints_created':False,
        'administrative_exposure_boundary':'Separate bookkeeping task. Read existing receipt/approval/control metadata, current exact registry metadata and first 25 root-candidate lines. Other proof and comparison prose bytes are hash-bound only. No target paper or primary-human page opened, no mathematical verdict, no B access.',
    }
    receipt_bytes = (json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode()
    r.unchanged()
    return r, counts, paths, [tsv,md_bytes,receipt_bytes]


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
                      "status": "Pro-Artinian supplement frozen; old ledgers and protected inputs unchanged"}, indent=2))


if __name__ == "__main__":
    main()
