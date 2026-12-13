#!/usr/bin/env python3
"""Append evidence-bound event records without performing mathematical reviews.

Old ledgers and all bound evidence are read-only inputs. Only this supplement's
new outputs are created. No printed-label ledger or mathematical registry is
changed. Original undecided timing and mapping boundaries are retained.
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
RECORDS = TOME / 'records'
PREFIX = 'CURRENT_RUN_CHECK_EVENTS_DELIGNE_SA12_SUPPLEMENT'
REGISTRAR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_sa12_check_register; administrative registration'
ROOT = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
TOR_WORKER = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_pro_tor_isolated'
SA_WORKER = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sa12_global_restart_isolated'
PREVIOUS = 'records/CURRENT_RUN_CHECK_EVENTS_PROARTINIAN_SUPPLEMENT.receipt.json'
PREVIOUS_SHA = 'b7f9a282c124853751ed60f4974f09553b6e03330cd82175be7cbbbbe2790d86'
PRIOR_LEDGERS = [
    ('records/CURRENT_RUN_CHECK_EVENTS.tsv', 358),
    ('records/CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv', 4),
    ('records/CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv', 24),
    ('records/CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.tsv', 25),
    ('records/CURRENT_RUN_CHECK_EVENTS_VALUATION_SUPPLEMENT.tsv', 7),
    ('records/CURRENT_RUN_CHECK_EVENTS_NETWORKS_SUPPLEMENT.tsv', 13),
    ('records/CURRENT_RUN_CHECK_EVENTS_PROARTINIAN_SUPPLEMENT.tsv', 7),
]
TOR_SCOPE = r'For every Noetherian-ring map \(A\to B\), ideal \(I\subseteq A\), finite \(A\)-module \(N\), finite \(B\)-module \(M\), and \(p\ge0\), the prescribed canonical pro-Tor comparison has pro-zero kernel and cokernel and gives the stated completion on inverse limits. No finiteness of \(B\) or \(M\) over \(A\) is added.'
FIELD_SCOPE = r'Current universal classification for arbitrary lifts of triangular equations of algebraic field extensions over local \((A,\mathfrak m,k)\): universal flatness, the finite-equation free bases when \(\mathfrak m\) is nil, and universal freeness precisely when \(\mathfrak m\) is \(T\)-nilpotent. This is work on the current variant, without an adjudication of any whole inventory row.'
SA_SCOPE = r'Topological finite generation of \(Q(X,Y)\) for a normal connected proper scheme \(X\) over an algebraically closed field and a proper closed subset \(Y\), with tameness only at the codimension-one points of this fixed \(X\) belonging to \(Y\).'
FIELD_HASH = '796346ad6e8640f1519a47a58404be5e6611f9eb08a72b26c144654bf698731d'
FIELD_IDS = [
    'PAPER:a2e9a6c5a208:theorem-deligne-fields',
    'PAPER:834f8b2ba46f:theorem-deligne-fields',
    'E:RESEARCH_SA23:SA23-B2-2',
    'E:VOL_III_D_SCHEMES:theorem-algebraic-field-universal-artinian-lifting',
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def utc(value):
    dt = datetime.fromisoformat(value.replace(' UTC', '+00:00').replace('Z', '+00:00'))
    assert dt.tzinfo is not None
    return dt.astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')


class Registrar:
    def __init__(self, registration):
        self.registration = utc(registration)
        self.cache = {}
        self.events = []

    def resolve(self, name):
        p = Path(name)
        if p.is_absolute():
            return p
        if str(p).startswith(('SERIES_BOOK_I/', 'work/')):
            return WORKSPACE / p
        return TOME / p

    def short(self, name):
        p = self.resolve(name).resolve()
        try:
            return str(p.relative_to(TOME))
        except ValueError:
            return str(p.relative_to(WORKSPACE))

    def raw(self, name):
        p = self.resolve(name)
        if p not in self.cache:
            self.cache[p] = p.read_bytes()
        return self.cache[p]

    def obj(self, name):
        return json.loads(self.raw(name))

    def tab(self, name):
        reader = csv.DictReader(io.StringIO(self.raw(name).decode('utf-8-sig')), delimiter='\t')
        return reader.fieldnames, list(reader)

    def evidence(self, name, recorded=None, role='existing evidence'):
        observed = sha(self.raw(name))
        assert not recorded or observed == recorded, 'Hash mismatch: ' + str(name)
        return {'path': self.short(name), 'recorded_sha256': recorded or '', 'observed_sha256': observed, 'role': role}

    def add(self, *, rid='', source, pointer, when, who, kind, phase, group,
            outcome, scope, boundary, evidence=(), strict=False, accepted='',
            basis='Explicit source timestamp; no filesystem time or registration time substituted.',
            notes='', event_id=None, status=None):
        assert not rid or rid in self.inventory
        assert 'TOME_I_A' in who
        eid = event_id or 'CURRENT_RUN:' + sha(compact([self.short(source), pointer, rid, phase, when]).encode())[:20]
        row = dict.fromkeys(self.schema, '')
        aj = self.adjudications.get(rid, {})
        row.update(event_id=eid, event_group_id=group, inventory_row_id=rid,
                   printed_statement_id='', date=utc(when)[:10], event_utc=utc(when),
                   source_time_value=when, event_time_basis=basis, who=who, type=kind,
                   event_phase=phase, outcome=outcome,
                   mathematical_status_as_recorded=aj.get('mathematical_status', '') if status is None else status,
                   accepted_strict_full_main_reproof='true' if strict else 'false',
                   accepted_at_utc=utc(accepted) if accepted else '', scope_quote=scope,
                   credit_quote=aj.get('credited_to', self.inventory.get(rid, {}).get('credited_to', '')),
                   source_exposure_boundary=boundary, source_record_locator=self.short(source)+pointer,
                   source_record_sha256=sha(self.raw(source)),
                   quoted_fields_boundary='Scope is administrative prose using LaTeX delimiters; source receipts are retained verbatim. Credit is exact current registry snapshot metadata, not a claim that later credits existed at the event time.',
                   evidence_json=compact([self.evidence(source, role='event source record'), *evidence]),
                   mapping_status='exact inventory row; scope limited to the identified variant' if rid else 'unresolved inventory mapping; no exact row assigned by this receipt',
                   historical_checks_reference='records/INPUT_CHECKS.tsv; all inherited events and references remain unchanged',
                   registered_at_utc=self.registration, registered_by=REGISTRAR,
                   registration_is_strict_mathematical_movement='false',
                   human_verification_claim='none claimed by this registration',
                   formal_verification_claim='none claimed by this registration', notes=notes)
        self.events.append(row)

    def unchanged(self):
        for path, data in self.cache.items():
            assert path.read_bytes() == data, 'Input changed during registration: ' + str(path)


def build(registration):
    r = Registrar(registration)
    r.evidence(PREVIOUS, PREVIOUS_SHA, 'immutable preceding supplement')
    prev = r.obj(PREVIOUS)
    r.schema = prev['exact_schema']
    assert len(r.schema) == 30
    preserved = dict(prev['preserved_prior_files_sha256'])
    preserved[PREVIOUS] = PREVIOUS_SHA
    preserved.update({'records/'+n:h for n,h in prev['output_sha256'].items()})
    preserved['code/create_proartinian_check_events_supplement.py'] = prev['script_sha256']
    for n,h in preserved.items():
        r.evidence(n,h,'immutable earlier ledger, receipt or registrar')
    earlier = dict(prev['earlier_hash_bound_frozen_evidence_preserved'])
    earlier.update(prev['proartinian_frozen_artifacts_hash_verified'])
    for n,h in prev['input_evidence_sha256'].items():
        if n.startswith('records/independent/') or n.startswith('records/APPROVED_PROARTINIAN') or n=='records/PROARTINIAN_LIFTING_CONTROL.json':
            earlier[n]=h
    for n,h in earlier.items():
        r.evidence(n,h,'hash-only preservation of earlier frozen evidence')
    old=[]
    for n,count in PRIOR_LEDGERS:
        fields,rows = r.tab(n)
        assert fields == r.schema and len(rows) == count
        old.extend(rows)
    assert len(old) == len({e['event_id'] for e in old}) == 438
    assert len({e['event_group_id'] for e in old}) == 323
    _, inv = r.tab('INVENTORY.tsv')
    _, adj = r.tab('records/ADJUDICATIONS.tsv')
    r.inventory = {x['row_id']:x for x in inv}
    r.adjudications = {x['row_id']:x for x in adj}
    inherited = r.evidence('records/INPUT_CHECKS.tsv',prev['inherited_check_registry_observed_sha256'])

    root_path='records/independent/DELIGNE_PRO_TOR_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
    approval_path='records/APPROVED_DELIGNE_PRO_TOR_ISOLATED.json'
    post_path='records/independent/DELIGNE_PRO_TOR_ISOLATED_POSTFREEZE_RECEIPT.json'
    root=r.obj(root_path); approval=r.obj(approval_path); post=r.obj(post_path)
    r.evidence(root_path,'a0f159794178440c3a2c84bd99666e0e487db03cf164151b7a1b7b196a716124')
    r.evidence(approval_path,'a5454f159f7979f0279f0077d0de798c20e9a75721657aed527c2958dda86e93')
    r.evidence(post_path,'41519e4932c80a1d91caf8aa956e74e9dc1e0284bb8a3aa542d3871514fbcb91')
    tor_ids=root['exact_rows']
    assert len(tor_ids)==4 and set(tor_ids)=={x['row_id'] for x in approval['approved_rows']}
    assert root['complete_independent_main_groups']==1 and root['registered_occurrences']==4
    assert not root['strict_progress_review_movement'] and not approval['strict_progress_review_movement']
    assert root['mathematical_changes_in_normalization']==0
    assert root['root_verified_reverse_240_operations'] is True
    new_artifacts={}
    for n,h in root['frozen_hashes'].items():
        name='records/independent/'+n
        new_artifacts[name]=h
        r.evidence(name,h,'root-bound frozen proof or receipt')
    for item in post['artifacts']:
        r.evidence(item['path'],item['sha256'],'postfreeze artifact; source captures remain excluded from ZIP')
    r.evidence(root['comparison_record'],root['comparison_sha256'])
    r.evidence(post['inputs']['statement_packet']['path'],post['inputs']['statement_packet']['sha256'])
    proof_ev=r.evidence('records/independent/DELIGNE_PRO_TOR_ISOLATED_INITIAL_DERIVATION.md',post['independence']['initial_proof_sha256'])
    assert post['independence']['external_math_sources_before_initial_and_final_freezes']==[]
    assert post['independence']['target_access_before_independent_final_freeze'] is False
    assert utc(root['first_target_exposure_utc']) > utc(root['independent_final_freeze_utc'])
    tor_boundary='Only the statement packet before the separately preserved initial and final freezes; no human-source lookup or target proof. Target reading began at '+root['first_target_exposure_utc']+'. Later normalization and source comparisons are source-aware.'
    control_specs=[('records/DELIGNE_PRO_TOR_CONTROL.json','code/check_deligne_pro_tor_controls.py','FINITE_CONTROL:DELIGNE_PRO_TOR',
                    '200 finite cases, 7804 factorization/transition identities, 60 nonisomorphic common-index cases, 60 known cases and 2550 vectors. The positive-variable sub-block is illustrative only; 77 adverse witnesses do not certify the infinite theorem.'),
                   ('records/DELIGNE_PRO_TOR_NONFINITE_A_CONTROL.json','code/check_deligne_nonfinite_A_control.py','FINITE_CONTROL:DELIGNE_PRO_TOR_NONFINITE_A',
                    r'9400 exact sparse-polynomial checks in eight settings for \(B=\mathbf F_p[x,y]/(xy)\); bounded normal forms only. The infinite normal-form argument remains separate, and omission of \(xy=0\) is an adverse control.')]
    controls=[]
    for name,code,group,scope in control_specs:
        c=r.obj(name)
        r.evidence(name,root['finite_controls'][name])
        ev=r.evidence(code,c['program_sha256'],'existing program; not rerun')
        controls.append({'receipt':name,'program':code,'data':c,'scope':scope})
        for rid in tor_ids:
            r.add(rid=rid,source=name,pointer='#/finished_at',when=c['finished_at'],who=c['who'],kind='computation or formal certificate',phase='existing finite-control completion; no formal certificate',group=group,outcome='Finite definition-based checks registered; no computation rerun and no infinite proof inferred.',scope=scope,boundary=root['control_limit'],evidence=[ev])
    tor_human='records/DELIGNE_PRO_TOR_ROOT_HUMAN_READING_01.md'
    r.raw(tor_human)
    assert '06:02:38 UTC' in r.raw(tor_human).decode()
    for rid in tor_ids:
        r.add(rid=rid,source=tor_human,pointer='#Actual clock sampled immediately after returned passages',when='2026-12-10T06:02:38Z',who=ROOT,kind='targeted proof check',phase='source-aware root human-component reading',group='HUMAN_COMPONENT_READING:DELIGNE_PRO_TOR_ROOT',outcome='Root full printed mathematical passages of Stacks 0GA5 and 0EGU and the local final-sentence correction recorded; no whole-theorem human attribution inferred.',scope=TOR_SCOPE,boundary='Root had prior target exposure. This reading is not isolated-worker exposure and does not affect that worker\'s prefreeze boundary.',basis='Root reading record states the clock was sampled immediately after the returned passages; it is a read-completion bound, not an exact per-page open time.')
        r.add(rid=rid,source=post_path,pointer='#/independence/initial_proof_freeze_utc',when=root['initial_proof_freeze_utc'],who=TOR_WORKER,kind='administrative metadata supplement',phase='separately preserved initial statement-only proof',group='STRICT_FREEZE:DELIGNE_PRO_TOR_FULL',outcome='Complete initial bytes retained; this row is not an additional accepted proof.',scope=TOR_SCOPE,boundary=tor_boundary,evidence=[proof_ev])
        r.add(rid=rid,source=post_path,pointer='#/independence/independent_final_freeze_utc',when=root['independent_final_freeze_utc'],who=TOR_WORKER,kind='independent re-proof',phase='final statement-only full reconstruction frozen',group='STRICT_FREEZE:DELIGNE_PRO_TOR_FULL',outcome='Exact full-main reconstruction accepted later by root; initial mathematical bytes unchanged.',scope=TOR_SCOPE,boundary=tor_boundary,evidence=[proof_ev,r.evidence(root_path)],strict=True,accepted=root['checked_at'])
        r.add(rid=rid,source=post_path,pointer='#/latex_normalization/created_utc',when=post['latex_normalization']['created_utc'],who=TOR_WORKER,kind='administrative metadata supplement',phase='reversible LaTeX normalization after target exposure',group='STRICT_FREEZE:DELIGNE_PRO_TOR_FULL',outcome='240 formatting operations, zero mathematical changes by the existing root check; not a second proof and not a pretarget typography freeze.',scope=TOR_SCOPE,boundary='Created after target and human exposure. Original pre-exposure mathematics remains in the untouched initial file.',evidence=[proof_ev,r.evidence(root['proof_record'],root['proof_sha256'])])
        r.add(rid=rid,source=post_path,pointer='#/final_verification/artifact_set_freeze_completed_utc',when=post['final_verification']['artifact_set_freeze_completed_utc'],who=TOR_WORKER,kind='targeted proof check',phase='completed postfreeze worker comparison',group='WORKER_POSTFREEZE_COMPARISON:DELIGNE_PRO_TOR_FULL',outcome=post['main_verdict'],scope=TOR_SCOPE,boundary='Target, raw variants, and official human sources read only after the isolated final freeze; exact exposure sequence is retained in the bound receipt.',evidence=[r.evidence('records/independent/DELIGNE_PRO_TOR_ISOLATED_POSTFREEZE_EXPOSURES.jsonl')],notes='This timestamp dates the completed comparison artifact set. The receipt\'s later own freeze is not independently sampled in its body; no replacement time is invented.')
        r.add(rid=rid,source=root_path,pointer='#/checked_at',when=root['checked_at'],who=ROOT,kind='targeted proof check',phase='root full source-aware comparison and acceptance',group='ROOT_COMPARISON:DELIGNE_PRO_TOR_FULL',outcome='Root accepted the exact full theorem and all four occurrences. This registration neither repeats the review nor changes its verdict.',scope=TOR_SCOPE,boundary=root['root_read_scope'],evidence=[r.evidence(root['comparison_record'],root['comparison_sha256'])])
        r.add(rid=rid,source=approval_path,pointer='#/root_approved_at;#/approved_rows[row_id='+rid+']',when=approval['root_approved_at'],who=ROOT,kind='administrative metadata supplement',phase='root exact occurrence and credit approval',group='ROOT_METADATA:DELIGNE_PRO_TOR_FULL',outcome='Four exact approved occurrences and preserved human/AI credit metadata recorded; whole-volume provenance and printed admission remain separate.',scope=TOR_SCOPE,boundary='Existing approval only; registrar makes no provenance-tier or mathematical judgment.',evidence=[r.evidence(root_path)])
        a=r.adjudications[rid]
        assert a['event_id'] not in {e['event_id'] for e in old}
        assert a['proof_sha256']==root['proof_sha256'] and a['comparison_sha256']==root['comparison_sha256']
        r.add(rid=rid,source='records/ADJUDICATIONS.tsv',pointer='[row_id='+rid+';event_id='+a['event_id']+']',when=a['recorded_at'],who=a['who'],kind='targeted proof check',phase='existing accepted adjudication: proof review/use',group=a['event_id'],outcome='Existing accepted adjudication registered once; no new check is performed here.',scope=TOR_SCOPE,boundary='Source-aware root acceptance; isolated reconstruction is recorded separately.',event_id=a['event_id'])

    field_receipt='records/independent/DELIGNE_FIELDS_ROOT_SOURCE_AWARE_DERIVATION_RECEIPT.json'
    f=r.obj(field_receipt)
    assert f['source_statement_sha256']==FIELD_HASH
    field_proof=r.evidence(f['path'],f['sha256'],'source-aware root derivation; no strict proof acceptance')
    packet=r.obj('records/independent/DELIGNE_FIELDS_STATEMENT_ONLY_RECEIPT.json')
    r.evidence(packet['path'],packet['sha256'])
    assert packet['source_occurrence']==FIELD_IDS[0]
    cache_name='work/input_registration_cache/SOURCE_RECORDS.jsonl'
    raw_records=[json.loads(line) for line in r.raw(cache_name).decode().splitlines()]
    field_bindings=[]
    for line_no,x in enumerate(raw_records,1):
        if x.get('row_id') in FIELD_IDS and x.get('raw_text_sha256')==FIELD_HASH:
            assert sha(x['raw_text'].encode())==FIELD_HASH
            field_bindings.append({k:x[k] for k in ['row_id','source_kind','raw_text_sha256','locators','historical_check_ids']})
            field_bindings[-1]['registration_cache_line']=line_no
    assert len(field_bindings)==4 and {x['row_id'] for x in field_bindings}==set(FIELD_IDS)
    field_human_receipt='records/DELIGNE_FIELDS_ROOT_HUMAN_READING_01_RECEIPT.json'
    fh=r.obj(field_human_receipt)
    human_ev=r.evidence(fh['reading_record'],fh['reading_sha256'])
    fc=r.obj('records/DELIGNE_FIELDS_CONTROL.json')
    r.evidence('records/DELIGNE_FIELDS_CONTROL.json',fh['control_sha256'])
    fc_code=r.evidence('code/check_deligne_fields_controls.py',fc['program_sha256'],'existing program; not rerun')
    for rid in FIELD_IDS:
        r.add(rid=rid,source=field_receipt,pointer='#/frozen_at',when=f['frozen_at'],who=f['worker'],kind='targeted proof check',phase='source-aware root field-classification derivation frozen',group='SOURCE_AWARE_CANDIDATE:DELIGNE_FIELDS_ROOT',outcome='Substantive root derivation retained without strict independence or new adjudication.',scope=FIELD_SCOPE,boundary=f['prior_target_exposure'],evidence=[field_proof],status='no new adjudication; source-aware work only')
        r.add(rid=rid,source='records/DELIGNE_FIELDS_CONTROL.json',pointer='#/finished_at',when=fc['finished_at'],who=fc['who'],kind='computation or formal certificate',phase='finite field-lifting controls completed; no formal certificate',group='FINITE_CONTROL:DELIGNE_FIELDS_ROOT',outcome='Eight full polynomial-quotient checks, adverse torsion control, and twelve finite squarefree tests; infinite classifications require their separate proofs.',scope=FIELD_SCOPE,boundary='Root source-aware. The two known cases are monic triangular lifts, not zero-error towers; the original wording is corrected in the later human-reading record.',evidence=[fc_code,human_ev],status='no new adjudication; finite control only')
        r.add(rid=rid,source=field_human_receipt,pointer='#/recorded_at',when=fh['recorded_at'],who=fh['who'],kind='targeted proof check',phase='source-aware root human components and control wording correction',group='HUMAN_COMPONENT_READING:DELIGNE_FIELDS_ROOT',outcome='Full printed statements/proofs of six Stacks local-flatness passages and the exact known-case wording correction recorded; no full classification attribution to those component sources.',scope=FIELD_SCOPE,boundary='Readings occurred after the root derivation freeze and before this receipt. Exact per-open clocks were not sampled. Earlier root target exposure remains disclosed.',evidence=[human_ev],basis='Timestamp is receipt completion; actual human reads are bounded between the root freeze and this receipt. It is not an invented exact per-page read time.',status='no new adjudication; human component reading only')

    sa_receipt='records/independent/SA12_GLOBAL_RESTART_ISOLATED_05_AUDIT_EXPOSURE_RECEIPT.md'
    sa=r.raw(sa_receipt).decode()
    r.evidence(sa_receipt,'ce345767759c66255515e92892d8c37a7f86be47a3f33642e38c3f41b0ac6638')
    sa_artifacts={
        'records/independent/SA12_GLOBAL_RESTART_ISOLATED_01_INITIAL_DERIVATION.md':'4f32e4bb69846b038c09bbfe763bb9116729e17bc60711c993cd5c6ed7d6a717',
        'records/independent/SA12_GLOBAL_RESTART_ISOLATED_02_EXPOSURE_RECEIPT.md':'63d4da5083dc274f64b0462ac3ba28e973885d0828dc653377d998fc6d48e620',
        'records/independent/SA12_GLOBAL_RESTART_ISOLATED_03_MATHEMATICAL_PROGRESS.md':'8fc80c306630aefbfee54b4ae5479ba6a6dabd0b4f487c53eebefd5ec0b327e9',
        'records/independent/SA12_GLOBAL_RESTART_ISOLATED_04_SOURCE_AWARE_ADVERSARIAL_AUDIT.md':'95623d5d4a29157a0a05a439998fd6f2f39673e0b9574686ed630c16d21be053',
    }
    sa_ev=[r.evidence(n,h,'preserved worker historical or audit artifact') for n,h in sa_artifacts.items()]
    assert '06:23:41' in sa and '06:27:23' in sa
    sa_boundary='Initial pre-search projective route was incomplete for the full proper theorem. Later searches exposed target/AI snippets, so subsequent progress and the explicitly assigned adversarial audit are source-aware. Earlier boundaries are not retroactively changed.'
    r.add(source=sa_receipt,pointer='#2 Frozen historical files; hash verification at06:23:41',when='2026-12-10T06:23:41Z',who=SA_WORKER,kind='administrative metadata supplement',phase='observed preservation of incomplete restart and actual exposures',group='PRESERVED_ATTEMPT:SA12_GLOBAL_RESTART',outcome='Three historical files preserved and hash-verified; initial full-main reconstruction was incomplete. No accepted independent proof is registered.',scope=SA_SCOPE,boundary=sa_boundary,evidence=sa_ev[:3],basis='Later exposure receipt explicitly dates historical hash verification at06:23:41 on10December2026. This is not the original writing, derivation or freeze time.',notes='Initial and progress files give only a calendar date. Their exact original times remain undetermined. Exact inventory mapping also remains unresolved.',status='incomplete independent attempt retained; no new adjudication')
    r.add(source=sa_receipt,pointer='#3 audit complete and hashed by06:27:23;#5 verdict',when='2026-12-10T06:27:23Z',who=SA_WORKER,kind='targeted proof check',phase='separate completed source-aware adversarial audit',group='SOURCE_AWARE_AUDIT:SA12_GLOBAL_RESTART',outcome='Worker reports no remaining fatal gap in the corrected general proper argument, retaining the proper henselian idempotent and finite-spanning-tree qualifications. Root acceptance is not inferred by this registrar.',scope=SA_SCOPE,boundary=sa_boundary,evidence=[sa_ev[3]],basis='Receipt explicitly records the completed audit hash at06:27:23 on10December2026; the earlier composition interval is not replaced by this observation.',notes='Exact v2 only. Claude Opus5.5 PartI/main PartII and earlier GPT-6Astra credits remain in the audit. No strict independent proof credit or propagated inventory verdict.',status='source-aware worker audit; no new adjudication')
    sa_root_path='records/independent/SA12_GLOBAL_RESTART_ISOLATED_ROOT_AUDIT_RECEIPT.json'
    sa_root=r.obj(sa_root_path)
    r.evidence(sa_root_path,'925800bd72e54a20458039d602017b9c48448924073a66c0da126726f2adde68')
    for artifact in sa_root['artifacts']:
        r.evidence(artifact['path'],artifact['sha256'],'root-read exact audit artifact')
    assert not sa_root['independent_reproof'] and not sa_root['historical_initial_attempt_upgraded']
    assert sa_root['new_mathematical_statuses']==sa_root['new_strict_movement']==0
    r.add(source=sa_root_path,pointer='#/completed_at_utc',when=sa_root['completed_at_utc'],who=sa_root['reader'],kind='targeted proof check',phase='completed root reading of source-aware audit and exposure receipt',group='ROOT_AUDIT:SA12_GLOBAL_RESTART',outcome=sa_root['conclusion'],scope=SA_SCOPE,boundary=sa_root['root_read_scope'],evidence=[r.evidence(sa_receipt),sa_ev[3]],notes='Root complete audit and exposure-receipt reading only. No renewed full target-source reading, strict reconstruction, changed mathematical status or printed admission.',status='source-aware root audit acceptance; no new adjudication')

    r.events.sort(key=lambda x:(x['event_utc'],x['event_group_id'],x['event_id']))
    old_ids={e['event_id'] for e in old}
    assert not old_ids.intersection(e['event_id'] for e in r.events)
    assert len(r.events)==len({e['event_id'] for e in r.events})==55
    assert len({e['event_group_id'] for e in r.events})==17
    combined=old+r.events
    strict=[e for e in combined if e['accepted_strict_full_main_reproof']=='true']
    assert len(combined)==493 and len({e['event_group_id'] for e in combined})==340
    assert len(strict)==24 and len({e['event_group_id'] for e in strict})==10
    assert all(not e['printed_statement_id'] and e['registration_is_strict_mathematical_movement']=='false' for e in r.events)
    assert not any(e['accepted_strict_full_main_reproof']=='true' for e in r.events if e['inventory_row_id'] in FIELD_IDS or not e['inventory_row_id'])
    counts={'prior_occurrence_events_preserved':438,'prior_physical_or_work_groups_preserved':323,
            'new_occurrence_events':55,'new_physical_or_work_event_groups':17,
            'combined_occurrence_events':493,'combined_event_groups':340,
            'newly_registered_accepted_strict_full_main_groups':1,'newly_registered_accepted_strict_full_main_occurrences':4,
            'combined_accepted_strict_full_main_groups':10,'combined_strict_full_main_occurrences':24,
            'accepted_strict_isolated_question_groups_preserved':1,'accepted_strict_isolated_question_occurrences_preserved':1,
            'combined_strict_full_main_and_question_groups':11,'combined_strict_full_main_and_question_occurrences':25,
            'new_adjudication_events_registered':4,'new_mathematical_verdicts_by_registrar':0,
            'new_unmapped_events':3,'new_strict_movement_by_registrar':0,
            'new_field_independent_proof_events':0,'new_SA12_strict_proof_events':0}
    stream=io.StringIO(newline='')
    writer=csv.DictWriter(stream,fieldnames=r.schema,delimiter='\t',lineterminator='\n')
    writer.writeheader(); writer.writerows(r.events)
    tsv=stream.getvalue().encode()
    assert list(csv.DictReader(io.StringIO(tsv.decode()),delimiter='\t'))==r.events
    groups=collections.defaultdict(list)
    for e in r.events: groups[e['event_group_id']].append(e)
    md='''# Deligne and SA12 current-run event supplement

This administrative supplement preserves the seven previous TSV ledgers byte for byte and adds **55 events in 17 groups**, giving **493 events in 340 groups**. It records existing work; it performs no new mathematical check and changes no verdict, provenance tier, inventory row, printed label or progress review.

The accepted strict full-main total is **10 groups covering24 occurrences**. The separate valuation question remains **1 group covering1 occurrence**. Together these categories contain11 groups and25 occurrences.

## What is counted

The full pro-Tor reconstruction is one workgroup covering four exact occurrences. Its initial snapshot, final freeze and later reversible typography are three stages of that one group; only the final stage carries accepted strict-proof flags. Two control programs, the root human-component reading, worker comparison, root comparison, approval metadata and four original adjudications retain their distinct actual stages. The four adjudications use their original event identifiers, once each.

The root field-classification work contributes three source-aware groups: derivation, controls and subsequent human-component reading. All four current statement variants have the exact same source-statement hash, verified against the actual registration cache. No historical Artinian-only variant receives a whole-row verdict. No fresh isolated field proof is registered here.

The SA12 historical reconstruction remains incomplete and later source-exposed. Its original exact freeze times were not recorded. The preservation event is dated by the later observed hash verification at 06:23:41 UTC, expressly not by an invented derivation time. The separate source-aware audit was complete and hashed by 06:27:23 UTC. The root completed the entire audit and exposure-receipt reading at 06:35:55.906057 UTC. None of these receipts supplies an exact inventory ID, so their three event mappings remain explicitly unresolved, as in the earlier ledger convention. The audit is not credited as a strict independent reconstruction and does not propagate an acceptance into the inventory.

## Scope and access limits

The first pro-Tor control's positive-variable block is illustrative only. The second control supplies actual sparse-polynomial multiplication. Neither finite program certifies the infinite theorem. The field control's two known cases are monic triangular lifts; they are not unperturbed zero-error cases. The original wording and the later correction are both retained.

The pro-Tor normalized proof was created after target and human-source exposure. Existing root verification establishes 240 reversible typography operations and zero mathematical changes. This registrar binds that evidence without pretending to perform the mathematical review again. Original scope and credit strings remain unchanged; new scope prose uses LaTeX delimiters.

The SA12 audit is locked to the target's second version. It retains the human-source access distinctions, earlier accidental target/AI snippets, and Claude Opus5.5 and GPT-6Astra credits. Its completion does not retroactively turn the earlier incomplete attempt into a successful reconstruction.

## Group register

| Group | Events | Strict proof occurrences |
| --- | ---: | ---: |
'''
    for g,es in sorted(groups.items()):
        md+='| '+g+' | '+str(len(es))+' | '+str(sum(e['accepted_strict_full_main_reproof']=='true' for e in es))+' |\n'
    md+='''
## Preservation and reproducibility

All earlier ledger files, previous receipts and their hash-bound frozen evidence are verified without mutation. The inherited missing initial network bytes, unresolved mappings/actors, and undated composition boundaries remain in the previous receipts and are carried forward in this receipt. Source captures already excluded from ZIP remain excluded; this registrar copies no target or human source text.

The final printed-label CHECK_EVENTS.tsv is not created. The current combined register is the ordered union of the eight immutable TSV files listed in the receipt. Run this script with --check-only to validate without creating outputs. Normal mode exclusively creates and freezes its TSV, Markdown and receipt. --verify-frozen reproduces these bytes with their recorded registration timestamp while the bound input snapshots remain unchanged. No mathematical control is rerun.
'''
    md+='\nRegistration UTC: '+r.registration+'.\n\nRegistrar: '+REGISTRAR+'.\n'
    md_bytes=md.encode()
    paths=[RECORDS/(PREFIX+s) for s in ['.tsv','.md','.receipt.json']]
    omitted=[
        {'source':'DELIGNE_FIELDS_ISOLATED_*','reason':'Fresh isolated field work is outside this assignment until separately authorized; no files were opened or proof event emitted.'},
        {'source':'SA12_GLOBAL_RESTART_ISOLATED_01_INITIAL_DERIVATION.md; stages02–03','reason':'No original exact event times or inventory IDs are supplied. Retained via dated later preservation event and hash-bound originals, not fabricated original-time events.'},
        {'source':'DELIGNE_PRO_TOR_ISOLATED_POSTFREEZE_EXPOSURES.jsonl','reason':'Per-open exposure rows are retained inside the completed comparison group; they are not separately counted as new proofs.'},
        {'source':'HUMAN_DELIGNE_VARIANTS_01_*; HUMAN_COHEN_VARIANTS_01_*','reason':'Separate provenance-placement work is outside this mathematical-event registration. No source-tier decision or event was inferred.'},
        {'source':'SA12_GLOBAL_RESTART_ISOLATED_05_AUDIT_EXPOSURE_RECEIPT.md','reason':'No separately observed own receipt-freeze timestamp; the explicit06:27:23 audit hash boundary is used only for the completed audit.'},
    ]
    receipt={'kind':'immutable_deligne_sa12_current_run_check_event_supplement',
        'registered_at_utc':r.registration,'registered_by':REGISTRAR,'exact_schema':r.schema,'counts':counts,
        'combined_register_components':[{'path':n,'event_count':c,'sha256':sha(r.raw(n))} for n,c in PRIOR_LEDGERS]+[{'path':'records/'+paths[0].name,'event_count':len(r.events),'sha256':sha(tsv)}],
        'new_physical_group_summary':[{'event_group_id':g,'occurrence_events':len(es),'exact_rows':sorted({e['inventory_row_id'] for e in es if e['inventory_row_id']}),'event_utc_values':sorted({e['event_utc'] for e in es}),'accepted_strict_proof_events':sum(e['accepted_strict_full_main_reproof']=='true' for e in es)} for g,es in sorted(groups.items())],
        'original_event_times':[{k:e[k] for k in ['event_id','event_group_id','source_time_value','event_utc','event_time_basis','accepted_at_utc']} for e in r.events],
        'pro_tor_exact_rows':tor_ids,'pro_tor_independence':post['independence'],
        'pro_tor_exposure_log':post['exposure_log'],'pro_tor_root_read_boundary':root['root_read_scope'],
        'pro_tor_normalization':post['latex_normalization'],'pro_tor_source_typo_boundary':post['stacks_0EGU_local_proof_defect'],
        'pro_tor_frozen_artifacts_hash_verified':new_artifacts,
        'field_exact_current_variant_bindings':field_bindings,
        'field_binding_cache':{'path':cache_name,'sha256':sha(r.raw(cache_name))},
        'field_original_receipts':{'derivation':f,'human_reading':fh},
        'finite_control_records':controls+[{'receipt':'records/DELIGNE_FIELDS_CONTROL.json','program':'code/check_deligne_fields_controls.py','data':fc}],
        'finite_control_programs_rerun':False,'finite_controls_are_infinite_proofs':False,
        'SA12_frozen_artifacts_hash_verified':sa_artifacts,
        'SA12_root_audit_receipt':sa_root,
        'new_unresolved_mapping_items':[{'event_id':e['event_id'],'source':e['source_record_locator'],'issue':'No exact inventory occurrence bound by source receipt; no propagation inferred.'} for e in r.events if not e['inventory_row_id']],
        'new_undated_composition_boundaries':[{'source':n,'sha256':h,'issue':'Original exact composition/freeze time is not recorded; later hash-observation time is not substituted.','original_creation_event_emitted':False} for n,h in sa_artifacts.items() if '_04_' not in n],
        'inherited_unresolved_metadata_items_preserved':prev['inherited_unresolved_metadata_items_preserved'],
        'inherited_undated_composition_boundaries_preserved':prev['inherited_undated_composition_boundaries_preserved']+prev['new_undated_root_composition_boundaries'],
        'inherited_network_main_initial_bytes_unavailable':prev['inherited_network_main_initial_bytes_unavailable'],
        'prior_exact_mapping_resolution_preserved':prev['prior_exact_mapping_resolution_preserved'],
        'prior_uniform_pending_resolution_preserved':prev['prior_uniform_pending_resolution_preserved'],
        'valuation_question_classification_preserved':prev['valuation_question_classification_preserved'],
        'preserved_prior_files_sha256':preserved,'earlier_hash_bound_frozen_evidence_preserved':earlier,
        'inherited_check_registry_observed_sha256':inherited['observed_sha256'],
        'files_not_separately_registered_and_reasons':omitted,
        'input_evidence_sha256':{r.short(p):sha(b) for p,b in sorted(r.cache.items(),key=lambda x:str(x[0]))},
        'script_path':str(Path(__file__).resolve()),'script_sha256':sha(Path(__file__).read_bytes()),
        'output_sha256':{paths[0].name:sha(tsv),paths[1].name:sha(md_bytes)},
        'frozen_inputs_modified':False,'central_registries_modified':False,'census_modified':False,
        'all_printed_statement_ids_empty':True,'new_mathematical_reviews_performed_by_registration':0,
        'new_strict_mathematical_movement_by_registration':0,'B_access_performed':False,
        'uploads_archives_or_checkpoints_created':False,'raw_source_copies_created':False,
        'administrative_exposure_boundary':'Read existing event schemas, relevant receipt and approval metadata, original SA12 history/exposure text, root human-reading records, and exact field statement/cache crosswalks. Full receipt JSON parsed and hashed; large repetitive per-case arrays and historical-check arrays validated structurally rather than rereviewed as mathematics. Other proof bodies hash-bound only. No primary-human page or target proof freshly opened, no mathematical verdict.'}
    rb=(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode()
    r.unchanged()
    return r,counts,paths,[tsv,md_bytes,rb]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--check-only',action='store_true')
    mode.add_argument('--verify-frozen',action='store_true')
    args=parser.parse_args()
    registration=(json.loads((RECORDS/(PREFIX+'.receipt.json')).read_text())['registered_at_utc']
                  if args.verify_frozen else datetime.now(timezone.utc).isoformat())
    r,counts,paths,payloads=build(registration)
    if args.check_only:
        print(json.dumps({'check_only':True,'counts':counts,'outputs_written':False},indent=2));return
    if args.verify_frozen:
        for p,b in zip(paths,payloads): assert p.read_bytes()==b, 'Frozen output mismatch: '+str(p)
        r.unchanged()
        print(json.dumps({'verified_frozen':True,'counts':counts,'outputs_written':False},indent=2));return
    assert all(not p.exists() for p in paths), 'Refusing to overwrite an existing supplement'
    for p,b in zip(paths,payloads):
        fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o444)
        with os.fdopen(fd,'wb') as f: f.write(b);f.flush();os.fsync(f.fileno())
    r.unchanged()
    for p,b in zip(paths,payloads): assert p.read_bytes()==b
    Path(__file__).chmod(0o444)
    print(json.dumps({'registered_at_utc':r.registration,'counts':counts,
                      'outputs':{str(p):sha(p.read_bytes()) for p in paths},
                      'script_sha256':sha(Path(__file__).read_bytes())},indent=2))


if __name__=='__main__':
    main()
