#!/usr/bin/env python3
"""Append-only valuation event registration; no mathematical tests or reviews.
Schema/evidence helper text was copied from a frozen reference script, which
was neither imported nor executed. All prior ledgers remain immutable.
"""
from __future__ import annotations
import argparse, collections, csv, hashlib, io, json, os
from datetime import datetime, timezone
from pathlib import Path
TOME = Path(__file__).resolve().parents[1]
WORKSPACE = TOME.parents[1]
RECORDS = TOME / "records"
REGISTRAR = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/power_series_isolated; administrative registration"
PREFIX = "CURRENT_RUN_CHECK_EVENTS_VALUATION_SUPPLEMENT"
RID = "E:DOSSIER_EGA_SGA:C-SA13-227"
APPROVAL = "records/APPROVED_VALUATION_INERTIA_01.json"
APPROVAL_SHA = "7a5b6def9c45d90ca1891263d55c82d2ad71d31d73cbeba511444f3a17a9caea"
COMPARISON = "records/independent/VALUATION_INERTIA_ROOT_COMPARISON_RECEIPT.json"
COMPARISON_SHA = "dc775ad7568e309a6f4110436617707dc633b9e9d33b9d7435d86ab2ead20012"
FREEZE = "records/independent/VALUATION_INERTIA_ISOLATED_EXPOSURE_FREEZE.json"
REFEREE = "records/independent/VALUATION_INERTIA_SOURCE_AWARE_REFEREE.receipt.json"
CONTROL = "records/independent/VALUATION_INERTIA_SOURCE_AWARE_REFEREE.controls.json"
CENSUS = "records/HUMAN_ENTRY_CENSUS.json"
CENSUS_TSV = "records/HUMAN_ENTRY_CENSUS.tsv"
SCHEMA = ['event_id', 'event_group_id', 'inventory_row_id', 'printed_statement_id', 'date', 'event_utc', 'source_time_value', 'event_time_basis', 'who', 'type', 'event_phase', 'outcome', 'mathematical_status_as_recorded', 'accepted_strict_full_main_reproof', 'accepted_at_utc', 'scope_quote', 'credit_quote', 'source_exposure_boundary', 'source_record_locator', 'source_record_sha256', 'quoted_fields_boundary', 'evidence_json', 'mapping_status', 'historical_checks_reference', 'registered_at_utc', 'registered_by', 'registration_is_strict_mathematical_movement', 'human_verification_claim', 'formal_verification_claim', 'notes']
PRESERVED = {'records/CURRENT_RUN_CHECK_EVENTS.tsv': '09d98e33ae524517b9af14b9f3066cd9dcbb67571e1d4837d0b4366e870a952c', 'records/CURRENT_RUN_CHECK_EVENTS_README.md': '3f8eee0365be4af183e7d5525802a289dd1a0a55c0090d05b1e0ba11b26f572b', 'records/CURRENT_RUN_CHECK_EVENTS_RECEIPT.json': '38a83a81dd439670321695862258b794c7eddf034163c9b00274ab704ea7c37d', 'records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv': '76a039eb50eafa04bd9ec2502f6a4e2c926744191ffe7c301ab57ae9dc4c0876', 'records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_README.md': '3e02c32186b1a9b4085e23ee5ecaf76dd5272db3409aab74b1c017fb7d93aa4d', 'records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT_RECEIPT.json': '12954f6596f07333c4f2de3c40e5712e3807b0bf2ec8743ccbd7a6571ba78d88', 'records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv': '265d0828fe1b6c8cb5ea42b1d292035b49823430ee7e79ad10eb44318d2f32f9', 'records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.md': 'c8c8e9994dedc36c056fc9fdb7b78ab76c32d99887b0f44e2125ceb9a147f742', 'records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.receipt.json': '37468b434a3664b88ce126d7a2e6f20306f3a1b0847652066f039298921af7b9', 'code/consolidate_current_run_check_events.py': '67983b3e9f5bc56488a525b6aa3f814a4992772b19726c67858f8f4baa511e3a', 'code/create_uniform_check_events_supplement.py': '35f9c5cffd153f05ffaf7b141e3f8a0628d09369ffe7118cad6a51a172145457', 'code/create_power_and_vertical_check_events_supplement.py': 'fbe4fd8e11bd90f4f58d8fe880219798a1ae4e370618f33fedafc6ebb2918bd6', 'records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.tsv': 'f1cd3f435cc6e56aa4e5ae69f4dfa13d965b11695b4b1987838f6c75fc4b77cd', 'records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.md': '35aaf41e89f0322971407a843c3e9335914b852ee712e9331e8a76628c6ecfb8', 'records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.receipt.json': '0afa0ce7bd32a090529584b8aaee0cafb98eb8ae1c15645a0dddb0dd044c47cf', 'code/create_positive_check_events_supplement.py': '7bb05ee743cfd1b60a89acb7d526c89c4833bc2857b82e803c97f9504eb60909'}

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
    for name,h in PRESERVED.items(): assert sha(r.raw(name)) == h, name
    assert sha(r.raw(APPROVAL)) == APPROVAL_SHA
    assert sha(r.raw(COMPARISON)) == COMPARISON_SHA
    old=[]
    prior_paths=['records/CURRENT_RUN_CHECK_EVENTS.tsv','records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv','records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv','records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.tsv']
    for path,n in zip(prior_paths,[358,4,24,25]):
        fields,rows=r.tab(path); assert fields==SCHEMA and len(rows)==n; old.extend(rows)
    assert len(old)==411 and len({x['event_id'] for x in old})==411
    assert len({x['event_group_id'] for x in old})==299
    assert not any(x['inventory_row_id']==RID for x in old)
    prev=r.obj('records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.receipt.json')
    _,inv=r.tab('INVENTORY.tsv'); _,adj=r.tab('records/ADJUDICATIONS.tsv')
    r.inventory={x['row_id']:x for x in inv if x['row_id']==RID}
    r.adjudications={x['row_id']:x for x in adj if x['row_id']==RID}
    assert set(r.inventory)==set(r.adjudications)=={RID}
    row=r.adjudications[RID]
    assert row['printed_label']==r.inventory[RID]['printed_label']=='not printed'
    a,c,f,ref,control=[r.obj(x) for x in [APPROVAL,COMPARISON,FREEZE,REFEREE,CONTROL]]
    assert len(a['approved_rows'])==len(a['human_placements'])==1
    item=a['approved_rows'][0]; placement=a['human_placements'][0]
    assert item['row_id']==placement['eid']==f['entry_id']==ref['entry_id']==RID
    assert c['exact_rows']==[RID]
    for key in ['mathematical_status','checked_scope','relation_to_input','proof_record','proof_sha256','comparison_record','comparison_sha256','credited_to','human_source_placement','remaining_admission_work']:
        assert row[key]==item[key], key
    assert a['root_comparison_receipt']==COMPARISON and a['root_comparison_receipt_sha256']==COMPARISON_SHA
    assert a['root_approved_at']==c['checked_at']=='2026-12-10T05:15:53.542970+00:00'
    assert a['strict_progress_review_movement'] is c['strict_progress_review_movement'] is True
    assert a['timed_progress_review_performed'] is c['timed_progress_review_performed'] is False
    assert row['recorded_at']=='2026-12-10T05:15:53.761322+00:00'
    assert row['event_id']=='CURRENT:ca4dd102b6dd601e'
    assert sha(r.raw(FREEZE))==c['freeze_receipt_sha256']
    assert sha(r.raw(REFEREE))==c['referee_receipt_sha256']
    assert sha(r.raw(CONTROL))==c['finite_control_sha256']
    assert f['freeze_time_utc']==c['independent_freeze_utc']=='2026-12-10T05:06:20.222032+00:00'
    assert ref['freeze_utc']=='2026-12-10T05:14:42.353632+00:00'
    assert control['completed_at_utc']=='2026-12-10T05:12:31.885544+00:00'
    initial_event=next(x for x in f['chronology'] if x.get('order')==3)
    assert initial_event['time_utc']=='2026-12-10T04:59:50.668622+00:00'
    assert ref['not_statement_only'] is True and ref['not_cross_model'] is True
    initial=r.evidence(f['initial_freeze']['path'],f['initial_freeze']['sha256'],'pre-human-source initial derivation; registrar hashes only')
    statement=r.evidence(f['initial_input']['path'],f['initial_input']['sha256'],'initial statement packet; registrar hashes only')
    proof=r.evidence(c['proof_record'],c['proof_sha256'],'final isolated question proof; not a main-theorem classification')
    root_text=r.evidence(c['comparison_record'],c['comparison_sha256'],'source-aware root comparison; separate original composition time not supplied')
    human_note=r.evidence(c['human_source_note'],c['human_source_note_sha256'],'root historical-credit and source-access record; registrar hashes only')
    input_snapshot=r.evidence(c['exact_input_snapshot'],c['exact_input_snapshot_sha256'],'exact inherited input snapshot; registrar hashes only')
    referee_text=r.evidence('records/independent/VALUATION_INERTIA_SOURCE_AWARE_REFEREE.md',c['source_aware_referee_sha256'],'separate exposed source-aware referee')
    control_code=r.evidence('records/independent/VALUATION_INERTIA_SOURCE_AWARE_REFEREE.controls.py',control['script_sha256'],'finite algebraic control code; not rerun')
    for path,h in ref['artifact_sha256'].items(): r.evidence(path,h,'referee-bound frozen artifact')
    for x in f['frozen_artifacts']: r.evidence(x['path'],x['sha256'],'worker frozen artifact')
    census=r.obj(CENSUS); _,census_rows=r.tab(CENSUS_TSV)
    census_row=next(x for x in census_rows if x['row_id']==RID)
    assert census['recorded_at']=='2026-12-10T05:16:35.442909+00:00'
    assert sum(census['tiers'].values())==383
    assert census_row['whole_entry_tier']=='d' and census_row['printed_label']=='not printed'
    assert census_row['root_approval_record']==APPROVAL and census_row['checked_scope']==item['checked_scope']
    assert 'who' not in census and 'recorded_by' not in census
    history_hash=sha(r.raw('records/INPUT_CHECKS.tsv'))
    finite_counts={'full_conjugate_product_cases':len(control['norm_controls']),'prime_denominator_cases':len(control['prime_denominator_controls']),'adverse_stabilizer_and_equality_cases':ref['control_result_summary']['adverse_stabilizer_and_equality_cases']}
    assert finite_counts=={'full_conjugate_product_cases':3,'prime_denominator_cases':5,'adverse_stabilizer_and_equality_cases':3}
    common=dict(row_id=RID)
    r.add(**common,source=FREEZE,pointer='#/chronology/2;#/initial_timestamp_correction',
          when=initial_event['time_utc'],who=c['independent_worker'],kind='independent re-proof',
          phase='initial isolated derivation checkpoint; not the final accepted question proof',group='INITIAL_DERIVATION:VALUATION_INERTIA',
          outcome='Initial derivation recorded before human-primary consultation. The inaccurate provisional header range remains frozen; the explicit receipt correction supplies the recorded event time.',
          scope=jdump({'initial_derivation_event':initial_event,'initial_timestamp_correction':f['initial_timestamp_correction']}),
          boundary='Only the statement packet before initial derivation; chronology and exposure are the original worker receipt attestations, not a new isolation audit by this registrar.',
          evidence=[initial,statement,r.evidence(COMPARISON,COMPARISON_SHA,'root confirmation of initial-time correction')],
          quote_boundary='scope_quote copies the exact chronology event and timestamp correction. Later credits are explicitly separate metadata.',
          basis='Original exposure receipt chronology order 3 time_utc, with explicit initial_timestamp_correction and later root confirmation. The source correction was based on original file creation/mtime corroborated by clock; this registrar neither reads filesystem timestamps nor substitutes them for an undated event.',
          notes='This checkpoint is not counted as a second accepted reconstruction or a strict full-main proof.')
    r.add(**common,source=FREEZE,pointer='#/freeze_time_utc;#/outcome',
          when=f['freeze_time_utc'],who=c['independent_worker'],kind='independent re-proof',
          phase='accepted same-model strict isolated question proof; not a full-main reconstruction',group='STRICT_QUESTION_FREEZE:VALUATION_INERTIA',
          outcome='Final isolated proof settles one precise inherited unresolved valuation assertion: an explicit counterexample to the unrestricted claim and a proved controlled correction. Later root acceptance is separately dated.',
          scope=jdump(f['outcome']),status=item['mathematical_status'],accepted_at=c['checked_at'],
          boundary='Statement-only initial derivation followed by logged human-primary standard-lemma consultation before final freeze; no target or other agent proof before that freeze, as attested in the original exposure receipt.',
          evidence=[proof,statement,r.evidence(COMPARISON,COMPARISON_SHA,'later root acceptance and precise question scope'),{'classification':'accepted_strict_isolated_question_proof','counts_as_full_main_reproof':False,'exact_occurrence':RID}],
          quote_boundary='scope_quote is the exact original frozen outcome object, including its geometric scope limit.',
          notes='accepted_strict_full_main_reproof is false deliberately. Separate question counters record this one accepted strict isolated question proof. This registration performs no new mathematical work.')
    r.add(**common,source=CONTROL,pointer='#/completed_at_utc',
          when=control['completed_at_utc'],who=control['worker'],kind='computation or formal certificate',
          phase='finite exact algebraic boundary controls; not formal verification',group='COMPUTATION:VALUATION_INERTIA',
          outcome='Recorded finite evidence contains three full conjugate-product cases, five prime-denominator cases and three adverse stabilizer/equality boundary cases. No control was rerun by the registrar.',
          scope=jdump({key:val for key,val in control.items() if key not in ['worker','started_at_utc','completed_at_utc']}),
          boundary=control['limits'],evidence=[control_code],
          quote_boundary='Exact recorded control object except actor/time fields; case totals are counts of already recorded entries.',
          notes='The control start time is retained in evidence; event_utc uses the recorded completion, not creation mtime. Finite evidence is not promoted to the infinite proof.')
    r.add(**common,source=REFEREE,pointer='#/freeze_utc;#/verdict',
          when=ref['freeze_utc'],who=c['source_aware_referee'],kind='targeted proof check',
          phase='source-aware exposed-proof referee freeze; not independent statement-only work',group='SOURCE_AWARE_REFEREE:VALUATION_INERTIA',
          outcome='The separate exposed referee accepted the counterexample and arbitrary-DVR Gauss correction, retaining the surrounding geometric compatibility boundary.',
          scope=jdump(ref['verdict']),status=item['mathematical_status'],
          boundary='The referee read the complete supplied proof, original exposure receipt and statement packet, then six exact human Stacks pages. Its root-comparison non-exposure before freeze remains distinct from later administrative metadata access.',
          evidence=[referee_text,proof,r.evidence(CONTROL,c['finite_control_sha256'],'separately timed finite controls')],
          quote_boundary='scope_quote is the exact referee verdict. This is explicitly an exposed-proof review, not another isolated reconstruction.',
          notes='Original freeze and exposure receipt remain unchanged.')
    r.add(**common,source=COMPARISON,pointer='#/checked_at;#/exact_rows',
          when=c['checked_at'],who=c['who'],kind='targeted proof check',
          phase='post-freeze source-aware root comparison',group='ROOT_COMPARISON:VALUATION_INERTIA',
          outcome='Root accepted the counterexample and controlled correction for this exact previously unresolved valuation question after reading the frozen proof, initial derivation, exposed referee and scoped human provenance.',
          scope=jdump({key:c[key] for key in ['type','root_full_reading','strict_progress_review_movement','strict_progress_scope','timed_progress_review_performed']}),
          status=item['mathematical_status'],boundary=c['target_exposure']+' '+c['root_full_reading'],
          evidence=[proof,root_text,human_note,input_snapshot,referee_text],
          quote_boundary='scope_quote retains exact root review/progress fields. Prior mathematical progress is recorded, not newly performed by this administrative registration.',
          basis='Root comparison receipt checked_at records completed source-aware review/acceptance. No separate original comparison-composition date is inferred from it or from filesystem mtime.',
          notes='One precise inherited unresolved question was settled in the original review. This is not a solution of broad inherited subject groups or of surrounding geometric compatibility.')
    r.add(**common,source=APPROVAL,pointer='#/root_approved_at;#/approved_rows/0;#/human_placements/0',
          when=a['root_approved_at'],who=a['root_reader'],kind='administrative metadata supplement',
          phase='root acceptance and source-placement metadata registration',group='ROOT_METADATA:VALUATION_INERTIA',
          outcome='Root approved this exact question occurrence, inherited credits, human-source placement, proof bindings, corrected scope and remaining admission work. Source placement is administrative metadata.',
          scope=jdump({'approved_occurrence':item,'approved_human_placement_metadata':placement}),status=item['mathematical_status'],
          boundary='Exact metadata from the accepted root packet. No human passage is newly reviewed and no source tier is newly decided by this registrar.',
          evidence=[human_note,r.evidence(CENSUS,role='later administrative census snapshot; timestamp is not proof time and census actor not recorded'),r.evidence(CENSUS_TSV,role='later exact occurrence census metadata'),r.evidence('records/ADJUDICATIONS.tsv',role='current adjudication snapshot'),r.evidence('INVENTORY.tsv',role='current exact inventory snapshot')],
          quote_boundary='scope_quote contains exact approved row and matching placement. Later census bytes are evidence only, not backdated into approval and not another mathematical check.',
          notes='Census snapshot time 2026-12-10T05:16:35.442909+00:00 and total 383 placed rows are retained in the receipt. No census event or census-writer actor is inferred; original_reader is not a writer attribution.')
    r.add(**common,source='records/ADJUDICATIONS.tsv',pointer='[row_id='+RID+';event_id='+row['event_id']+']',
          when=row['recorded_at'],who=row['who'],kind='targeted proof check',
          phase='accepted adjudication: source-aware proof review/use',group='ADJUDICATION:VALUATION_INERTIA_01',
          event_id=row['event_id'],status=row['mathematical_status'],credit=row['credited_to'],scope=row['checked_scope'],
          outcome='Previously accepted exact adjudication: false as stated, with the counterexample and the corrected statement. Original event ID, actor wording, timestamp and scope are retained.',
          boundary='Recorded relation_to_input: '+row['relation_to_input'],
          evidence=[proof,root_text,r.evidence(APPROVAL,APPROVAL_SHA,'root approval and exact occurrence binding')],
          quote_boundary='Original event ID, timestamp, actor, checked scope, mathematical status and credited_to are copied verbatim.',
          basis='ADJUDICATIONS.tsv/recorded_at timestamps the actual registry adjudication, separately from root review and proof freeze.',
          notes='The generic worker actor wording is not silently replaced. No adjudication is newly performed here.')
    r.events.sort(key=lambda x:(x['event_utc'],x['event_group_id'],x['event_id']))
    assert len(r.events)==len({x['event_id'] for x in r.events})==7
    assert not {x['event_id'] for x in old}.intersection(x['event_id'] for x in r.events)
    assert {x['inventory_row_id'] for x in r.events}=={RID}
    assert all(not x['printed_statement_id'] and x['accepted_strict_full_main_reproof']=='false' and x['registration_is_strict_mathematical_movement']=='false' for x in r.events)
    groups=[{'event_group_id':x['event_group_id'],'event_id':x['event_id'],'inventory_row_id':RID,'occurrence_events':1,'event_utc':x['event_utc'],'phase':x['event_phase']} for x in r.events]
    assert len({x['event_group_id'] for x in groups})==7
    combined=old+r.events
    strict_main=[x for x in combined if x['accepted_strict_full_main_reproof']=='true']
    assert len(combined)==418 and len({x['event_group_id'] for x in combined})==306
    assert len(strict_main)==17 and len({x['event_group_id'] for x in strict_main})==6
    assert len({x['inventory_row_id'] for x in strict_main})==17
    assert all(x['inventory_row_id']!=RID for x in strict_main)
    earlier_unresolved=prev['earlier_unresolved_metadata_items_preserved']
    old_undated=prev['earlier_undated_vertical_composition_boundary_preserved']+prev['new_undated_root_comparison_boundary']
    assert len(earlier_unresolved)==10 and len(old_undated)==2
    new_undated={'source':c['comparison_record'],'sha256':c['comparison_sha256'],'issue':'No separately recorded original root-comparison composition/freeze timestamp. The completed review is recorded at checked_at. No mtime is read or substituted.','creation_event_emitted':False}
    counts={'prior_occurrence_events_preserved':411,'new_occurrence_events':7,'new_physical_or_work_event_groups':7,'combined_occurrence_events':418,'combined_event_groups':306,'combined_accepted_strict_full_main_groups':6,'combined_strict_full_main_occurrences':17,'new_accepted_strict_isolated_question_groups':1,'new_accepted_strict_isolated_question_occurrences':1,'combined_strict_full_main_and_question_groups':7,'combined_strict_full_main_and_question_occurrences':18,'new_accepted_adjudication_occurrences':1,'registered_existing_resolved_open_question_occurrences':1,'new_mathematical_reviews_performed_by_registration':0,'new_strict_mathematical_movement_by_registration':0,'source_placement_rows_within_administrative_metadata':1,'source_placement_rows_counted_as_mathematical_checks':0,'extra_census_events':0,'earlier_unresolved_metadata_items_preserved':10,'earlier_undated_composition_boundaries_preserved':2,'new_undated_composition_boundaries':1}
    r.unchanged()
    if check_only:
        print(json.dumps({'check_only':True,'counts':counts,'groups':groups,'all_protected_inputs_unchanged':True,'outputs_written':False},indent=2));return
    outputs=[RECORDS/(PREFIX+s) for s in ['.tsv','.md','.receipt.json']]
    assert all(not p.exists() for p in outputs),'Refusing to overwrite immutable supplement'
    stream=io.StringIO(newline='');writer=csv.DictWriter(stream,fieldnames=SCHEMA,delimiter='\t',lineterminator='\n');writer.writeheader();writer.writerows(r.events)
    tsv=stream.getvalue().encode()
    md='''# Valuation question event supplement

This append-only administrative supplement preserves all **411** earlier occurrence events and adds **seven** distinct stages for `E:DOSSIER_EGA_SGA:C-SA13-227`. The combined ledger contains **418 occurrence events in 306 physical/work groups**.

The accepted strict full-main reconstruction count remains **six groups covering 17 exact occurrences**. The valuation result is **one separately classified accepted strict isolated question proof covering one exact occurrence**. Together these categories contain seven accepted strict proof groups covering 18 occurrences; the question proof is not silently promoted to a main-theorem group. Its initial derivation checkpoint is not an additional accepted proof.

## Distinct recorded stages

| Stage/group | Actual event UTC | Occurrence events |
| --- | --- | ---: |
'''
    for g in groups:md+='| `'+g['event_group_id']+'` | '+g['event_utc']+' | 1 |\n'
    md+='''
## Time and exposure boundaries

The initial derivation time is **receipt-attested**: the original exposure receipt explicitly corrects its inaccurate provisional header range to 04:59:50.668622 UTC, based on the original creation/mtime and corroborating clock. Root later confirms that correction. This registrar does not read current filesystem timestamps, independently reconstruct historical timing, or use mtime to supply a missing review-composition date. The inaccurate original header and correction receipt are preserved unchanged.

The final isolated question proof was frozen at 05:06:20.222032 UTC. Its acceptance is separately recorded at 05:15:53.542970 UTC. The exposed referee remains a source-aware review, not another statement-only reconstruction. The finite controls completed at 05:12:31.885544 UTC and are evidence only; none was rerun here. The registry adjudication retains original event `CURRENT:ca4dd102b6dd601e` at 05:15:53.761322 UTC and the original generic worker wording.

The original root-comparison composition time remains undated; the actual completed review uses its receipt's `checked_at`. No extra creation event is invented. The two earlier undated composition boundaries and ten earlier unresolved metadata items remain unchanged.

## Source placement and precise progress

One exact human-source placement is retained inside the administrative root-acceptance metadata group. The later census snapshot is recorded as evidence at **05:16:35.442909 UTC**, with **383** individually placed rows. Its JSON has no census-writer actor; the occurrence row's original readers are not treated as the census writer. No extra census event or inferred actor is emitted, and source placement contributes no mathematical-check event.

The root-approved original review records one precise previously unresolved valuation assertion as decided false with a proved controlled correction. This is distinct from the main-theorem reconstruction counts and from the two broad inherited area questions. Surrounding geometric compatibility is not declared settled. The present administrative registration performs **zero new mathematical reviews and zero new strict mathematical movement**; it records the already completed question decision without erasing or duplicating its scope.

## Integrity

The schema is exactly the existing 30-column schema. All new `printed_statement_id` fields remain empty. All new `accepted_strict_full_main_reproof` fields are false deliberately; the question-proof classification is explicit in its event phase, evidence, and this receipt's separate counters. All new `registration_is_strict_mathematical_movement` fields are false.

All prior ledgers, receipts, scripts, frozen proofs and controls retain their hashes. Mutable inventory, adjudication and census files are held as exact evidence snapshots and are not edited. Existing embedded historical hashes are never rewritten to match newer registry states. The previous uniform pending-item resolution and vertical numerical-control mapping correction remain preserved.

The new standalone registrar uses earlier helper/schema text only as a reference; it imports or executes no earlier registrar and reruns no mathematical program. Its check-only mode writes nothing. Normal mode exclusively creates these three supplement files, verifies their serialization and all protected inputs, and makes the outputs and script read-only. No central edits, printed admission, human expert or formal verification claim, upload, or archive is made.
'''
    md+='\nRegistration UTC: `'+r.registration+'`.\n\nRegistrar: '+REGISTRAR+'.\n'
    md_data=md.encode()
    receipt={
        'kind':'immutable_valuation_question_current_run_check_event_supplement',
        'registered_at_utc':r.registration,'registered_by':REGISTRAR,'exact_schema':SCHEMA,'counts':counts,
        'new_physical_group_summary':groups,'exact_occurrence':RID,
        'question_proof_classification':{'event_group_id':'STRICT_QUESTION_FREEZE:VALUATION_INERTIA','accepted_strict_isolated_question_proof':True,'accepted_strict_full_main_reproof':False,'accepted_at_utc':utc(c['checked_at']),'scope':c['strict_progress_scope']},
        'original_event_times':[{k:x[k] for k in ['event_id','event_group_id','source_time_value','event_utc','event_time_basis','accepted_at_utc']} for x in r.events],
        'initial_timestamp_correction_exact':f['initial_timestamp_correction'],
        'root_initial_timestamp_confirmation_exact':c['initial_creation_time_correction'],
        'all_prior_411_events_unchanged':True,'preserved_prior_files_sha256':PRESERVED,
        'inherited_unresolved_metadata_items_preserved':earlier_unresolved,
        'inherited_undated_composition_boundaries_preserved':old_undated,
        'new_undated_composition_boundary':new_undated,
        'prior_exact_mapping_resolution_preserved':prev['prior_exact_mapping_resolution_preserved'],
        'prior_uniform_pending_resolution_preserved':prev['prior_uniform_pending_resolution_preserved'],
        'later_census_administrative_snapshot':{'source':CENSUS,'source_sha256':sha(r.raw(CENSUS)),'recorded_at':census['recorded_at'],'placed_rows':sum(census['tiers'].values()),'exact_row':census_row,'census_writer_actor_recorded':False,'extra_event_emitted':False,'mathematical_check':False,'boundary':'Later administrative snapshot only; original_reader is not used as writer attribution. Root explicitly instructed seven stages and no additional census event.'},
        'root_original_strict_question_progress_record':{k:c[k] for k in ['strict_progress_review_movement','strict_progress_scope','timed_progress_review_performed']},
        'finite_control_counts_from_existing_record':finite_counts,'finite_control_limit_quote':control['limits'],
        'source_placement_is_mathematical_check':False,'new_mathematical_reviews_performed_by_registration':0,'new_strict_mathematical_movement_by_registration':0,
        'input_evidence_sha256':{r.short(p):sha(data) for p,data in sorted(r.cache.items(),key=lambda pair:str(pair[0]))},
        'inherited_check_registry_observed_sha256':history_hash,
        'script_path':str(Path(__file__).resolve()),'script_sha256':sha(Path(__file__).read_bytes()),
        'reference_scripts_imported_or_executed':False,
        'output_sha256':{outputs[0].name:sha(tsv),outputs[1].name:sha(md_data)},
        'created_supplement_files_only':[str(x) for x in outputs],'new_code_created_separately':str(Path(__file__).resolve()),
        'immutable_policy':'Exclusive creation, read-only 0444, no in-place amendment.',
        'all_printed_statement_ids_empty':True,'frozen_inputs_modified':False,'central_registries_modified':False,
        'mathematical_controls_rerun':False,'human_or_formal_verification_claimed':False,'uploads_or_archives_created':False,
        'administrative_exposure_boundary':'This distinct post-referee task read approval, comparison/exposure/referee/control receipts and exact current registry/census metadata. Proofs, initial derivation, human note, snapshot and control code were hash-bound rather than newly mathematically reviewed. A date/composition/freeze text search in the root comparison exposed matching lines 3,9,44,46,62,72,86,88; incidental mathematical content occurred because composition matched decomposition. That reading occurred only after the referee freeze and was not a new mathematical review. No human primary source was newly opened for this administrative task.'}
    receipt_data=(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode()
    r.unchanged()
    for p,data in zip(outputs,[tsv,md_data,receipt_data]):
        fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o444)
        with os.fdopen(fd,'wb') as handle:handle.write(data);handle.flush();os.fsync(handle.fileno())
    with outputs[0].open() as handle:assert list(csv.DictReader(handle,delimiter='\t'))==r.events
    r.unchanged();Path(__file__).chmod(0o444)
    print(json.dumps({'registered_at_utc':r.registration,'counts':counts,'outputs':{str(p):sha(p.read_bytes()) for p in outputs},'script_sha256':sha(Path(__file__).read_bytes()),'status':'Valuation supplement frozen; all protected prior inputs unchanged'},indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-only',action='store_true')
    main(parser.parse_args().check_only)
