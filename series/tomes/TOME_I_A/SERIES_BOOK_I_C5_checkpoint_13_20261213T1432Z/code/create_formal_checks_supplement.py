#!/usr/bin/env python3
"""Register approved formal-algebra work and an incomplete SA12 attempt.

The configuration binds actual root approvals, completed reviews and adjudication
events. No accepted flag can be emitted without those existing source records.
This program performs administrative validation only, never a mathematical check.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import csv
import hashlib
import io
import json
import os
import create_deligne_sa12_check_events_supplement as base

R = Path(__file__).resolve().parents[1]
D = R / 'records'
P = 'CURRENT_RUN_CHECK_EVENTS_FORMAL_SUPPLEMENT'
CONFIG = 'records/FORMAL_EVENT_REGISTRATION_INPUTS.json'
PREVIOUS = 'records/CURRENT_RUN_CHECK_EVENTS_FIELDS_SUPPLEMENT.receipt.json'
PREVIOUS_SHA = '7fe4a94d6bef241d573283295e53d1c27b4e5d1ad44c0e0140263515d7ad6cb6'
REG = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_sa12_check_register; administrative registration'
base.REGISTRAR = REG
HELD_ID = 'E:DOSSIER_EGA_SGA:C-SA23-ega-060'
SA_WORKER = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sa12_third_statement_only'
SA_SCOPE = r'Topological finite generation of \(Q(X,Y)\) for a normal connected proper scheme \(X\) over an algebraically closed field and a proper closed subset \(Y\), imposing tameness only at the codimension-one boundary points of this fixed \(X\).'


def sha(value):
    return hashlib.sha256(value).hexdigest()


def field(obj, dotted):
    for key in dotted.split('.'):
        obj = obj[key]
    return obj


def freeze_new(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(fd, 'wb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def build(stamp):
    r = base.Registrar(stamp)
    config = r.obj(CONFIG)
    r.evidence('code/prepare_formal_event_registration_inputs.py',role='configuration preparation program; no mathematical check')
    prev = r.obj(PREVIOUS)
    r.evidence(PREVIOUS, PREVIOUS_SHA)
    r.evidence('code/create_deligne_sa12_check_events_supplement.py',
               '2ddb0d1cecd10841b9d90919c17bd43925ee4346a366bba4220755326e9c95ca',
               'read-only helper class imported; old main registration not invoked')
    r.schema = prev['exact_schema']
    old = []
    for component in prev['combined_register_components']:
        r.evidence(component['path'], component['sha256'])
        fields, rows = r.tab(component['path'])
        assert fields == r.schema and len(rows) == component['event_count']
        old.extend(rows)
    assert len(old) == len({e['event_id'] for e in old}) == 525
    assert len({e['event_group_id'] for e in old}) == 350
    _, inv = r.tab('INVENTORY.tsv')
    _, adj = r.tab('records/ADJUDICATIONS.tsv')
    r.inventory = {x['row_id']: x for x in inv}
    r.adjudications = {x['row_id']: x for x in adj}
    r.evidence('records/INPUT_CHECKS.tsv')
    cache_name = 'work/input_registration_cache/SOURCE_RECORDS.jsonl'
    cache_records = [json.loads(line) for line in r.raw(cache_name).decode().splitlines()]
    new_bindings = {}
    case_summaries = []
    old_ids = {e['event_id'] for e in old}
    for case in config['cases']:
        key = case['key']
        apppath, rootpath = case['approval_path'], case['root_receipt_path']
        app, root = r.obj(apppath), r.obj(rootpath)
        r.evidence(apppath, case['approval_sha256'])
        r.evidence(rootpath, case['root_receipt_sha256'])
        assert app['root_review_completed'] is True
        assert app['strict_progress_review_movement'] is False
        ids = case['exact_ids']
        assert len(ids) == 3 and HELD_ID not in ids
        assert set(ids) == {x['row_id'] for x in app['approved_rows']}
        approval_time = app['root_approved_at']
        root_time = root[case['root_time_key']]
        assert base.utc(root_time) == base.utc(approval_time)
        root_actor = app['root_reader']
        worker = case['worker']
        proof = r.evidence(case['final_proof_path'], case['final_proof_sha256'], 'accepted independent final proof')
        r.evidence(case['root_comparison_path'], case['root_comparison_sha256'])
        bindings = []
        for line_no, item in enumerate(cache_records, 1):
            if item.get('row_id') in ids and item.get('raw_text_sha256') == case['source_statement_sha256']:
                assert sha(item['raw_text'].encode()) == case['source_statement_sha256']
                bindings.append({'row_id': item['row_id'], 'source_kind': item['source_kind'],
                                 'cache_line': line_no, 'raw_text_sha256': item['raw_text_sha256'],
                                 'locators': item['locators'], 'historical_check_ids': item['historical_check_ids']})
        assert len(bindings) == 3 and {x['row_id'] for x in bindings} == set(ids)
        new_bindings[key] = bindings
        stage_objects = []
        for stage in case['independent_stages']:
            obj = r.obj(stage['receipt'])
            r.evidence(stage['receipt'], stage['receipt_sha256'])
            assert obj[stage['artifact_key']] == stage['artifact_path']
            assert obj[stage['artifact_hash_key']] == stage['artifact_sha256']
            ev = r.evidence(stage['artifact_path'], stage['artifact_sha256'])
            when = obj[stage['time_key']]
            assert base.utc(when) < base.utc(case['target_exposure_lower_bound_utc'])
            if stage['accepted_stage']:
                assert stage['artifact_sha256'] == case['independent_final_proof_sha256']
            stage_objects.append((stage, obj, when, ev))
        assert sum(stage['accepted_stage'] for stage, obj, when, ev in stage_objects) == 1
        postpath = case['worker_comparison_receipt_path']
        post = r.obj(postpath)
        r.evidence(postpath, case['worker_comparison_receipt_sha256'])
        assert post[case['post_time_key']]
        for item in case['additional_frozen_artifacts']:
            r.evidence(item['path'], item['sha256'], item.get('role', 'frozen comparison evidence'))
        cpath = case['control_path']
        control = r.obj(cpath)
        r.evidence(cpath, case['control_sha256'])
        control_code = r.evidence(control['program'], control['program_sha256'], 'existing finite program; not rerun')
        assert control['new_inventory_statuses'] == control['strict_movement'] == 0
        presentation_stages=[]
        for stage in case.get('presentation_stages',[]):
            obj=r.obj(stage['receipt'])
            r.evidence(stage['receipt'],stage['receipt_sha256'])
            when=field(obj,stage['time_key'])
            assert base.utc(when)>base.utc(case['target_exposure_upper_bound_utc'])
            assert obj['mathematical_content_changed'] is False
            assert obj['new_unaided_claim'] is False
            correction=obj['exact_change']
            old_bytes=r.raw(obj['original_frozen_final']['path'])
            new_bytes=r.raw(obj['corrected_copy']['path'])
            offset=correction['zero_based_original_byte_offset']
            old_segment=bytes.fromhex(correction['old_segment_hex'])
            new_segment=bytes.fromhex(correction['new_segment_hex'])
            assert old_bytes[offset:offset+len(old_segment)]==old_segment
            assert old_bytes[:offset]+new_segment+old_bytes[offset+len(old_segment):]==new_bytes
            assert sha(old_bytes)==case['independent_final_proof_sha256']
            assert sha(new_bytes)==obj['corrected_copy']['sha256']==root['presentation_copy_sha256']
            corrected_ev=r.evidence(obj['corrected_copy']['path'],obj['corrected_copy']['sha256'],'post-source presentation copy; original mathematical freeze retained')
            presentation_stages.append((stage,when,corrected_ev))
        for rid in ids:
            a = next(x for x in app['approved_rows'] if x['row_id'] == rid)
            scope = a['checked_scope']
            for stage, obj, when, ev in stage_objects:
                accepted = stage['accepted_stage']
                r.add(rid=rid, source=stage['receipt'], pointer='#/' + stage['time_key'], when=when,
                      who=worker, kind='independent re-proof' if accepted else 'administrative metadata supplement',
                      phase=stage['phase'], group='STRICT_FREEZE:' + key,
                      outcome=stage['outcome'], scope=scope, boundary=case['independent_exposure_boundary'],
                      evidence=[ev, r.evidence(rootpath)], strict=accepted,
                      accepted=approval_time if accepted else '', notes=stage.get('notes', ''))
            for stage,when,corrected_ev in presentation_stages:
                r.add(rid=rid,source=stage['receipt'],pointer='#/'+stage['time_key'].replace('.','/'),when=when,
                      who=worker,kind='administrative metadata supplement',phase='post-source presentation-only corrected proof copy',
                      group='STRICT_FREEZE:'+key,outcome='One control byte replaced by its intended literal LaTeX command; exact byte replacement verified. No mathematical change or new independent proof.',
                      scope=scope,boundary='This copy was created after target and human-source exposure. Original initial and final mathematical bytes remain preserved; only the original final stage carries strict credit.',evidence=[proof,corrected_ev])
            r.add(rid=rid, source=cpath, pointer='#/recorded_at_utc', when=control['recorded_at_utc'],
                  who=control['who'], kind='computation or formal certificate',
                  phase='existing finite controls; no formal certificate', group='FINITE_CONTROL:' + key,
                  outcome=case['control_outcome'], scope=scope, boundary=control['scope_limit'],
                  evidence=[control_code], notes='No mathematical program rerun by registrar. Finite outcomes do not prove the arbitrary-scope theorem.')
            r.add(rid=rid, source=postpath, pointer='#/' + case['post_time_key'], when=post[case['post_time_key']],
                  who=worker, kind='targeted proof check', phase='completed source-aware worker comparison',
                  group='WORKER_POSTFREEZE_COMPARISON:' + key, outcome=case['post_outcome'], scope=scope,
                  boundary=case['post_exposure_boundary'], evidence=[proof])
            r.add(rid=rid, source=rootpath, pointer='#/' + case['root_time_key'], when=root_time,
                  who=root_actor, kind='targeted proof check', phase='completed root source-aware comparison and acceptance',
                  group='ROOT_COMPARISON:' + key, outcome='Root accepted precisely these three complete occurrences; registration performs no new mathematical review.',
                  scope=scope, boundary=case['root_exposure_boundary'], evidence=[proof])
            r.add(rid=rid, source=apppath, pointer='#/root_approved_at;#/approved_rows[row_id=' + rid + ']',
                  when=approval_time, who=root_actor, kind='administrative metadata supplement',
                  phase='exact occurrence and source-credit approval', group='ROOT_METADATA:' + key,
                  outcome='Existing approval and its individual scope/credit reasons retained. No printed admission or strict progress movement.',
                  scope=scope, boundary='Actual completed approval only; no acceptance inferred from a worker report.')
            aj = r.adjudications[rid]
            assert aj['event_id'] not in old_ids
            assert aj['proof_sha256'] == case['final_proof_sha256']
            assert aj['comparison_sha256'] == case['root_comparison_sha256']
            r.add(rid=rid, source='records/ADJUDICATIONS.tsv', pointer='[row_id=' + rid + ';event_id=' + aj['event_id'] + ']',
                  when=aj['recorded_at'], who=aj['who'], kind='targeted proof check',
                  phase='existing accepted adjudication: proof review/use', group=aj['event_id'],
                  outcome='Original adjudication event registered once; no new verdict is made by the registrar.',
                  scope=scope, boundary='Source-aware root adjudication; independent proof stage separately recorded.', event_id=aj['event_id'])
        case_summaries.append({'key': key, 'exact_ids': ids, 'root_approval_time': approval_time,
                               'independent_stages': case['independent_stages'], 'comparison_boundaries': case['post_exposure_boundary'],
                               'control_receipt': cpath, 'control_sha256': case['control_sha256']})

    sa = config['sa12_third']
    for item in sa['artifacts']:
        r.evidence(item['path'], item['sha256'], 'preserved incomplete-attempt artifact')
    freeze_path = 'records/independent/SA12_THIRD_STATEMENT_ONLY_FINAL_FREEZE_RECEIPT.md'
    exposure_path = 'records/independent/SA12_THIRD_STATEMENT_ONLY_EXPOSURE_RECEIPT.md'
    freeze_text, exposure_text = r.raw(freeze_path).decode(), r.raw(exposure_path).decode()
    boundary = 'Initial proof was clean but incomplete at the full proper scope. Later accidental AI target statements and methodological snippets were exposed before the source-assisted final record. No target page or full AI proof was opened, and no full-main reconstruction succeeded.'
    sa_stages = [
        (freeze_path, '#Frozen mathematical records: initial post-write clock', '2026-12-10T06:44:08Z', 'independent re-proof attempt (partial)', 'clean initial incomplete derivation frozen', 'Complete unaided projective argument and nonprojective obstruction retained; no full-main proof.'),
        (exposure_path, '#Retrieval2 observed by06:44:48UTC', '2026-12-10T06:44:48Z', 'administrative metadata supplement', 'first accidental AI target snippet exposure', 'Visible AI target statements and methodological pointers disclosed; initial frozen bytes unaffected.'),
        (exposure_path, '#Retrieval3 observed by06:46:03UTC', '2026-12-10T06:46:03Z', 'administrative metadata supplement', 'second accidental AI target snippet exposure', 'Human-domain filter failed; actual visible target snippets retained honestly.'),
        (freeze_path, '#Frozen mathematical records: final post-write clock', '2026-12-10T06:58:31Z', 'targeted proof check', 'source-assisted final incomplete derivation frozen', 'Projective case and subsidiary scopes recorded; arbitrary proper nonprojective positive-characteristic scope still unresolved by this reconstruction. No literature-open claim.'),
    ]
    for source, pointer, when, kind, phase, outcome in sa_stages:
        clock = when[11:19]
        assert clock in (freeze_text if source == freeze_path else exposure_text)
        r.add(source=source, pointer=pointer, when=when, who=SA_WORKER, kind=kind,
              phase=phase, group='INCOMPLETE_ATTEMPT:SA12_THIRD', outcome=outcome,
              scope=SA_SCOPE, boundary=boundary,
              basis='Explicit actual post-write or post-retrieval clock in the source receipt; a completion upper bound, not an invented start time.',
              notes='Exact inventory mapping not supplied; no strict accepted proof, changed status or progress movement.', status='incomplete full-scope attempt')
    srp = sa['root_receipt_path']
    sr = r.obj(srp)
    r.evidence(srp, sa['root_receipt_sha256'])
    r.add(source=srp, pointer='#/' + sa['root_time_key'], when=sr[sa['root_time_key']], who=sa['root_actor'],
          kind='targeted proof check', phase='root review preserving incomplete third reconstruction',
          group='ROOT_PARTIAL:SA12_THIRD', outcome=sa['root_outcome'], scope=SA_SCOPE,
          boundary=sa['root_read_boundary'], evidence=[r.evidence(freeze_path)],
          notes='No strict full-main acceptance and no mathematical status or printed admission.', status='root-reviewed incomplete attempt')
    r.events.sort(key=lambda e:(e['event_utc'], e['event_group_id'], e['event_id']))
    allrows = old + r.events
    assert len(allrows) == len({e['event_id'] for e in allrows})
    strict = collections.defaultdict(set)
    for e in allrows:
        if e['accepted_strict_full_main_reproof'] == 'true':
            strict[e['event_group_id']].add(e['inventory_row_id'])
    assert HELD_ID not in {e['inventory_row_id'] for e in r.events}
    assert not any(e['accepted_strict_full_main_reproof'] == 'true' for e in r.events if not e['inventory_row_id'])
    assert all(not e['printed_statement_id'] and e['registration_is_strict_mathematical_movement'] == 'false' for e in r.events)
    counts = {'prior_occurrence_events_preserved': len(old),
              'prior_physical_or_work_groups_preserved': len({e['event_group_id'] for e in old}),
              'new_occurrence_events': len(r.events), 'new_physical_or_work_event_groups': len({e['event_group_id'] for e in r.events}),
              'combined_occurrence_events': len(allrows), 'combined_event_groups': len({e['event_group_id'] for e in allrows}),
              'combined_accepted_strict_full_main_groups': len(strict), 'combined_strict_full_main_occurrences': sum(map(len, strict.values())),
              'accepted_strict_isolated_question_groups_preserved': 1, 'accepted_strict_isolated_question_occurrences_preserved': 1,
              'new_adjudication_events_registered': 6, 'new_mathematical_verdicts_by_registration': 0,
              'new_strict_movement_by_registration': 0, 'new_unmapped_events': 5}
    assert counts['new_occurrence_events'] == 53 and counts['new_physical_or_work_event_groups'] == 18
    assert counts['combined_accepted_strict_full_main_groups'] == 13 and counts['combined_strict_full_main_occurrences'] == 34
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=r.schema, delimiter='\t', lineterminator='\n')
    writer.writeheader(); writer.writerows(r.events)
    tb = stream.getvalue().encode()
    assert list(csv.DictReader(io.StringIO(tb.decode()), delimiter='\t')) == r.events
    md = f'''# Formal projectivity, smooth descent and the third SA12 attempt

The ordered union preserves all nine earlier TSV ledgers and adds {len(r.events)} events in {counts['new_physical_or_work_event_groups']} groups, giving {len(allrows)} events in {counts['combined_event_groups']} groups. There are {len(strict)} accepted strict full-main groups covering {sum(map(len,strict.values()))} exact occurrences, plus the separate valuation question in one group covering one occurrence.

## Accepted reconstructions

Each formal-algebra theorem contributes one accepted reconstruction group and three exact occurrences. The projectivity initial attempt, first final proof, and corrected final proof are three preserved stages of one group. Only corrected final proof v2 carries accepted strict flags. The rank-zero wording correction and all earlier bytes remain visible. The descent initial and final proofs likewise form one group, with only its final stage accepted.

The descent presentation-only v2 copy is a later stage of that same group. It replaces one control byte with the intended literal LaTeX command. The registrar verifies the exact byte replacement without assessing mathematics. Its physical creation follows target and human-source exposure, and its copied historical header does not change that date. The strict mathematical freeze remains the original final proof.

For each theorem the finite controls, source-aware worker comparison, source-aware root comparison, exact approval, and original adjudication events are kept distinct. Root approval dates are taken from actual immutable approvals. No acceptance was inferred from a worker report or a message. Prior root strict-quotient checks already registered in the fields supplement are not duplicated.

The held dossier identifier `{HELD_ID}` receives no new event or acceptance. Its complete current paper variant does not restore the truncated older text. The three descent mappings are exact PAPER occurrences; no E identifier is inferred.

## Incomplete third SA12 attempt

The initial derivation was clean and incomplete at the full proper scope. The recorded post-write clock is 06:44:08 UTC. Accidental AI target snippets were visible by 06:44:48 and 06:46:03 UTC; both exposures are recorded as stages of the same incomplete attempt. The later source-assisted final record was frozen after writing by 06:58:31 UTC. It still did not prove or refute the arbitrary proper nonprojective positive-characteristic statement. These records do not assert that the theorem is open in the literature.

The initial, two exposure boundaries and final snapshot form one attempt group. The later root review is a separate group. All five exact inventory mappings remain unresolved because the records supply no exact row identity. None receives a strict accepted-proof flag, mathematical status change, printed admission or progress movement.

## Controls, sources and preservation

The projectivity controls contain 672 exact finite monomial cases and the recorded nonflat, fixed-exponent and module-stability checks. The descent controls test the square-zero retraction mechanism and faithful detection of explicit obstructions, including the nonflat split case and failures after removing square-zero or faithfulness assumptions. These finite checks are not infinite theorem proofs or formal certificates. No control program was rerun for registration.

All source-aware exposure distinctions and source locators remain in the bound original receipts. Full source captures remain outside the deliverable tree. Historical credits, all prior TSV bytes and all initial proof bytes are preserved. This administrative registration makes no mathematical judgment or human-source placement, and modifies no central inventory, adjudication, census, report, progress review or checkpoint.

The current combined register is the ordered union listed in the receipt. The final printed-label CHECK_EVENTS.tsv is still deferred. The registrar imports only the previously frozen helper class; it does not invoke any prior registrar's main operation. Use --check-only before creation and --verify-frozen after creation. Verification permits later mutable central-registry snapshots to evolve while validating every immutable component and bound artifact.

Registration UTC: {r.registration}.

Registrar: {REG}.
'''.encode()
    rp = 'records/' + P + '.tsv'
    receipt = {'kind': 'immutable_formal_algebra_and_incomplete_sa12_event_supplement',
               'registered_at_utc': r.registration, 'registered_by': REG, 'exact_schema': r.schema, 'counts': counts,
               'combined_register_components': prev['combined_register_components'] + [{'path': rp, 'event_count': len(r.events), 'sha256': sha(tb)}],
               'previous_receipt': {'path': PREVIOUS, 'sha256': PREVIOUS_SHA},
               'strict_main_groups_recomputed': {g: sorted(v) for g,v in strict.items()},
               'case_summaries': case_summaries, 'exact_current_variant_bindings': new_bindings,
               'held_truncated_dossier_received_new_event': False,
               'sa12_initial_and_final_preserved': sa, 'sa12_independent_full_main_accepted': False,
               'source_time_records': [{k:e[k] for k in ['event_id','event_group_id','source_time_value','event_utc','event_time_basis','accepted_at_utc']} for e in r.events],
               'configuration': config,
               'input_evidence_sha256': {r.short(p):sha(b) for p,b in sorted(r.cache.items(),key=lambda x:str(x[0]))},
               'output_sha256': {P+'.tsv':sha(tb),P+'.md':sha(md)}, 'script_sha256': sha(Path(__file__).read_bytes()),
               'protected_inputs_modified': False, 'central_registries_modified': False,
               'new_mathematical_reviews_by_registration': 0, 'new_strict_mathematical_movement': 0,
               'B_opened': False, 'raw_source_copies_created': False, 'controls_rerun': False,
               'prior_unresolved_metadata_preserved_by_reference': PREVIOUS,
               'administrative_exposure': 'Existing receipts, metadata, exact cache statements and scope boundaries read; full JSON parsed and hash-bound. Repetitive finite-case arrays validated structurally rather than mathematically rechecked. Proof artifacts hash-bound; selected exposure headers read. No target proof or human original freshly opened by registrar.'}
    rb = (json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode()
    r.unchanged()
    return r, counts, [(D/(P+'.tsv'),tb),(D/(P+'.md'),md),(D/(P+'.receipt.json'),rb)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check-only',action='store_true')
    mode.add_argument('--verify-frozen',action='store_true')
    args = parser.parse_args()
    if args.verify_frozen:
        rr=json.loads((D/(P+'.receipt.json')).read_text())
        assert sha(Path(__file__).read_bytes())==rr['script_sha256']
        for name,h in rr['output_sha256'].items(): assert sha((D/name).read_bytes())==h
        for c in rr['combined_register_components']: assert sha((R/c['path']).read_bytes())==c['sha256']
        for p,h in rr['input_evidence_sha256'].items():
            if p in ['INVENTORY.tsv','records/ADJUDICATIONS.tsv']: continue
            actual=R.parents[1]/p if p.startswith(('work/','SERIES_BOOK_I/')) else R/p
            assert sha(actual.read_bytes())==h,p
        print(json.dumps({'verified_frozen':True,'counts':rr['counts'],'outputs_written':False},indent=2)); return
    r,counts,outputs=build(datetime.now(timezone.utc).isoformat())
    if args.check_only:
        print(json.dumps({'check_only':True,'counts':counts,'outputs_written':False},indent=2)); return
    assert all(not p.exists() for p,b in outputs), 'Refusing an existing supplement'
    for p,b in outputs: freeze_new(p,b)
    r.unchanged()
    Path(__file__).chmod(0o444)
    print(json.dumps({'registered_at_utc':r.registration,'counts':counts,'outputs':{str(p):sha(b) for p,b in outputs}},indent=2))


if __name__ == '__main__':
    main()
