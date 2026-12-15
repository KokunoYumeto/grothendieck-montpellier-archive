#!/usr/bin/env python3
"""Build/verify immutable Picard09 provenance metadata only. No central writes."""
from __future__ import annotations
import argparse
import collections
import copy
import csv
import hashlib
import importlib.util
import io
import json
import re
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ROOT=Path(__file__).resolve().parents[3]
B=ROOT/'SERIES_BOOK_I/TOME_I_B'; R=B/'records'
V=ROOT/'inputs/TOME_I_B/volumes/VOL_III_C_PICARD'
def module(name,path):
    sp=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
H=module('picard09_immutable_helpers',B/'code/picard_human_08.py')
D=module('picard09_own_data',B/'code/picard_human_09_data.py')
P=D.PREFIX
SUFFIXES=['SELECTION_RECOVERY.json','SCOPE_INVENTORY.json','HISTORICAL_BINDINGS.json',
 'ENTRY_MAP.json','SOURCE_RECEIPTS.json','SEARCH_RECORDS.json','AI_EXPOSURE.json',
 'SCOPE_COMPARISON.md','ENTRY_MAP.tsv','VALIDATION.json','FREEZE.json']
CACHE=ROOT/'work/tome_b_picard_provenance/cache09/PAPER_STATEMENTS.jsonl'
MANIFEST=R/'PAPER_STATEMENTS.jsonl'
READER=H.READER

def recover_target_cache():
    ms=[json.loads(t) for t in MANIFEST.read_text().splitlines() if t.strip()]
    ms=[x for x in ms if x['whole_file_sha256']==D.PAPER_SHA]
    assert len(ms)==19
    out=[]
    for x0 in ms:
        x=copy.deepcopy(x0)
        for p in x['source_paths']:
            assert H.sha(ROOT/'inputs/TOME_I_B'/p)==x['whole_file_sha256']
        p=ROOT/'inputs/TOME_I_B'/x['source_paths'][0]
        raw='\n'.join(p.read_text().splitlines()[x['line_start']-1:x['line_end']]).strip()
        assert hashlib.sha256(raw.encode()).hexdigest()==x['statement_sha256']
        assert len(raw)==x['source_fields_omitted']['raw_statement']['characters_if_string']
        x['raw_statement']=raw
        match=re.match(r'\\begin\{[^}]+\}(?:\[([^\]]*)\])?',raw)
        assert match
        x['title']=match.group(1) or ''
        x['recovery_note']='Reconstructed from verified restored input bytes and the preserved canonical manifest; not a recovered lost cache file.'
        out.append(x)
    payload=('\n'.join(json.dumps(x,ensure_ascii=False,sort_keys=True) for x in out)+'\n').encode()
    CACHE.parent.mkdir(parents=True,exist_ok=True)
    if CACHE.exists():assert CACHE.read_bytes()==payload,'Different existing own recovery cache'
    else:H.new(CACHE,payload)
    return {eid:x for x in out for eid in x['row_ids']}

def sources(moment):
    ans=[]
    for s0 in D.SOURCES:
        s=copy.deepcopy(s0)
        s['local_files']=[H.bind(ROOT/q) for q in s.pop('files')]
        s['viewed_image_bindings']=[H.bind(ROOT/q) for q in s.pop('images')]
        s['held_source_read_bindings']=[H.span(ROOT/q,a,z) for q,a,z in s.pop('held_spans')]
        s.update(actual_reader=READER,human_source=True,reading_confirmed_as_of_utc=moment,
            fresh_current_task_read=True,recursive_all_references_read=False,
            clock_boundary='Actual confirmation after the bounded readings; no per-page start/end clocks are invented.',
            recovery_boundary='Readings before and during the outage are retained as current-task readings. New captures have actual hashes; historical hashes are compared only when an observation survived. MP was freshly reread because its bytes differ.')
        s['capture_records']=[D.FETCH_BY_KEY[k] for k in s['current_capture_keys']]
        ans.append(s)
    assert len(ans)==23 and len({s['source_key'] for s in ans})==23
    return ans

def build():
    assert not any((R/(P+'_'+s)).exists() for s in SUFFIXES),'Packet09 already exists; immutable files must not be rewritten'
    assert (R/'HUMAN_PICARD_08_REPRESENTABILITY_FREEZE.json').exists() or any(R.glob('HUMAN_PICARD_08_*FREEZE.json'))
    moment=H.now(); prior=H.old_bindings(9); approved,approval_bindings=H.approvals()
    cache=recover_target_cache(); ids=[e['eid'] for e in D.CASES]
    assert len(ids)==len(set(ids))==19 and set(ids)==set(cache)
    assert not set(ids)&set(approved)
    assert all(c['environment'] not in {'question','conjecture'} for c in cache.values())
    ss=sources(moment); keys={s['source_key'] for s in ss}
    cross=H.rows(V/'CROSSWALK.tsv'); events=H.rows(V/'CHECK_EVENTS.tsv'); ours=H.rows(V/'OUR_EARLIER_WORK.tsv')
    selected_cross=[x for x in cross if x['raw_payload']['paper']==D.PAPER_KEY]
    assert len(selected_cross)==19
    event_by_id={x['raw_payload']['event_id']:x for x in events}
    assert len(event_by_id)==len(events)
    contextual=[x for x in events if any(k in json.dumps(x['raw_payload']).lower() for k in ['paper12','paper_12','p12-'])]
    assert len(contextual)==23
    proof_receipt=V/'records/paper12_continuation_final_receipt_20261202.json'
    historic_proofs={tuple(x['source_lines']):x for x in H.read(proof_receipt)['proofs']}
    assert len(historic_proofs)==19
    entries=[]; used_events=set(); proof_hash_comparisons=[]
    for e0 in D.CASES:
        e=copy.deepcopy(e0); c=cache[e['eid']]
        assert e['proposed_human_tier'] in {'a','d'} and set(e['source_keys'])<=keys
        q=ROOT/'inputs/TOME_I_B'/c['source_paths'][0]
        e['raw_statement_binding']=dict(eid=e['eid'],label=c['label'],environment=c['environment'],title=c['title'],
            source_paths=c['source_paths'],source_file_bindings=[H.bind(ROOT/'inputs/TOME_I_B'/p) for p in c['source_paths']],
            whole_file_sha256=c['whole_file_sha256'],cache_statement_sha256=c['statement_sha256'],
            cache_byte_rule='UTF-8 joined one-based inclusive statement lines, strip(), no terminal newline',
            exact_file_span=H.span(q,c['line_start'],c['line_end']))
        e['argument_bindings']=[H.span(ROOT/p,a,z) for p,a,z in e.pop('proof_spans')]
        for pb in e['argument_bindings']:
            hp=historic_proofs[(pb['line_start'],pb['line_end'])]
            raw=b''.join((ROOT/pb['path']).read_bytes().splitlines(keepends=True)[pb['line_start']-1:pb['line_end']])
            h=hashlib.sha256(raw.rstrip(b'\n')).hexdigest()
            assert h==hp['sha256']
            proof_hash_comparisons.append(dict(eid=e['eid'],line_start=pb['line_start'],line_end=pb['line_end'],
                current_exact_span_sha256=pb['sha256'],original_receipt_sha256=hp['sha256'],current_recomputed_original_rule_sha256=h,
                original_rule='same complete proof bytes with terminal LF removed',match=True,
                original_historical_status=hp['expert_read'],status_boundary='Historical status retained, not adopted as a current verdict.'))
        matches=[x for x in selected_cross if x['raw_payload']['paper_label']==c['label']]
        assert len(matches)==1
        e['inherited_crosswalk_rows']=matches
        terms=[s.strip() for s in matches[0]['raw_payload']['check'].split(';') if s.strip()]
        ce=[s for s in terms if s.startswith('CE-')]
        assert ce and all(k in event_by_id for k in ce)
        e['inherited_check_events']=[event_by_id[k] for k in ce]
        e['inherited_other_check_locators']=[s for s in terms if not s.startswith('CE-')]
        e['inherited_event_binding_rule']='Exact CE identifiers printed in this paper_12 CROSSWALK row; E antecedents are relations, not canonical identities. No new check is performed.'
        e.update(root_approved=False,current_mathematical_status='review unfinished; no new verdict from this provenance packet',
            new_independent_credit=False,strict_movement=False,printed_in_current_tome=False,reader=READER)
        used_events.update(ce);entries.append(e)
    assert len(used_events)==20
    inherited=[event_by_id[k] for k in sorted(used_events)]
    context_only=[x for x in contextual if x['raw_payload']['event_id'] not in used_events]
    assert len(context_only)==3 and all(x['raw_payload']['statement_id'].startswith('LOCAL-04:') for x in context_only)
    # Validate original event payloads from their exact cited table row. Parsing
    # the table is mechanical; only the selected payloads are read/proposed.
    original_rows=H.rows(V/'records/publication_check_events_extra.tsv')
    original_by_id={x['raw_payload']['event_id']:x for x in original_rows}
    original_selected=[]
    for x in inherited+context_only:
        y=x['raw_payload']; o=original_by_id[y['original_event_id']]
        assert json.loads(y['original_record_json'])==o['raw_payload']
        original_selected.append(o)
    earlier=[x for x in ours if x['raw_payload']['paper']==D.PAPER_KEY]
    assert len(earlier)==14
    history_files=[dict(binding=H.bind(ROOT/p),read_boundary=b) for p,b in D.HISTORY_READINGS]
    complete_paths={p for p,_ in D.HISTORY_READINGS}
    other_refs=sorted({s for e in entries for s in e['inherited_other_check_locators']})
    referenced=[]
    for s in other_refs:
        q=V/s
        referenced.append(dict(original_locator=s,exists=q.is_file(),binding=H.bind(q) if q.is_file() else None,
            reading_boundary=('Complete reading listed separately.' if H.rel(q) in complete_paths else 'Locator and byte identity only; body not newly read or accepted in this provenance audit.')))
    count=dict(collections.Counter(e['proposed_human_tier'] for e in entries));assert count=={'d':17,'a':2}
    recovery_bindings=[H.bind(ROOT/D.RECOVERY_JSON),H.bind(ROOT/D.RECOVERY_MD)]
    selection=dict(packet=P,recorded_at_utc=moment,reader=READER,recovery_not_original_selection=True,
        initial_selection_observation_utc='2026-12-10T11:58:41+00:00',initial_observation_precision='seconds, retained in Page',
        initial_approved_union_count=146,later_known_approved_union_count=159,current_approved_union_count=len(approved),
        lost_selection_observation=dict(path='SERIES_BOOK_I/TOME_I_B/records/'+P+'_SELECTION.json',bytes=5627,
            sha256='ac306513205c8748061640e581bdf2b11d634242375bd682f4eacec13cb918b4',
            status='Historical observation only. Original bytes were lost after CP15 and are not recreated or asserted present.'),
        selected_ids=ids,all_currently_unapproved=True,page_exports=recovery_bindings,
        input_manifest=H.bind(MANIFEST),target_recovery_cache=H.bind(CACHE),
        input_archive_identity=H.read(ROOT/'work/tome_b_picard_provenance/RECOVERY_INPUT_TOME_I_B_01.json'),
        no_lost_individual_hashes_invented=True)
    inv=dict(packet=P,recorded_at_utc=moment,reader=READER,paper_key=D.PAPER_KEY,total_paper_occurrences=19,
        already_approved_occurrences=0,selected_occurrences=19,excluded_questions=[],selected_ids=ids,
        all_selected_were_unapproved=True,all_other_nonquestion_occurrences_accounted_for=True,
        current_approval_bindings=approval_bindings,approved_union_count=len(approved),
        input_manifest_binding=H.bind(MANIFEST),raw_cache_binding=H.bind(CACHE),
        own_read_boundaries=[H.span(ROOT/p,a,z) for p,a,z in D.LOCAL_READS],
        preserved_previous_bindings=prior,scope_note=D.INVENTORY_NOTE,
        original_proof_receipt_binding=H.bind(proof_receipt),actual_original_proof_hash_comparisons=proof_hash_comparisons)
    history=dict(packet=P,recorded_at_utc=moment,reader=READER,
        source_tables=[H.bind(V/s) for s in ['CROSSWALK.tsv','CHECK_EVENTS.tsv','OUR_EARLIER_WORK.tsv','records/publication_check_events_extra.tsv']],
        selected_crosswalk_rows=selected_cross,inherited_events=inherited,
        contextual_search_results=contextual,context_events_not_bound_to_selected_crosswalk=context_only,
        original_event_rows=original_selected,original_payloads_match_normalized_payloads=True,
        other_earlier_work_rows=earlier,history_files=history_files,other_referenced_history=referenced,
        interpretation=D.HISTORY_NOTE,new_check_events=0,new_independent_credit=0)
    sr=dict(packet=P,recorded_at_utc=moment,reader=READER,sources=ss,source_count=len(ss),
        capture_receipt_bindings=[H.bind(ROOT/p) for p in D.CAPTURE_LOGS],
        source_body_policy='Human bodies and images remain in work; supplied originals remain in inputs. Deliverable contains own comparisons and metadata only.',
        raw_source_copies_in_deliverable=False,new_mathematical_verdicts=0,
        current_fetch_successes=31,current_fetch_failures=0,
        differing_historical_hashes=[x for x in D.FETCH['fetches'] if x.get('matches_historical_observation') is False])
    em=dict(packet=P,recorded_at_utc=moment,reader=READER,root_approved=False,entries=entries,
        proposed_occurrence_count=19,proposed_tiers=count,accepted_placements=0,mathematical_verdicts=0,independent_proofs=0,strict_movement=False)
    search=dict(packet=P,recorded_at_utc=moment,reader=READER,searches=D.SEARCHES,access_failures=D.ACCESS_FAILURES,
        rejected_source_categories=D.REJECTED_SOURCES,no_tier_c_from_search_failure=True,
        source_search_clock_boundary='Queries and failures retained from current-task Page observations; no invented per-query timestamps.')
    exposure=dict(packet=P,recorded_at_utc=moment,reader=READER,exposures=D.EXPOSURES,earlier_model_credits_preserved=True,
        current_audit_type='source-aware human-provenance comparison; not independent',new_independent_credit=0,
        prohibited_isolated_packets_read=False,no_new_subagents=True,external_uploads=0,
        presentation_transform=dict(applied_once=True,scope='Only own case prose from the preserved draft objects',
            operation='Each doubled actual backslash becomes one actual backslash once.',
            raw_sources_and_statements_and_history_and_page_exports_changed=False))
    objects={'SELECTION_RECOVERY.json':selection,'SCOPE_INVENTORY.json':inv,'HISTORICAL_BINDINGS.json':history,
        'ENTRY_MAP.json':em,'SOURCE_RECEIPTS.json':sr,'SEARCH_RECORDS.json':search,'AI_EXPOSURE.json':exposure}
    md=[f'# {P} — proposition de provenance humaine',f'\nConfirmation réelle : {moment}.\n\nLecteur : {READER}.\n',D.INTRO,
        '\n## Périmètre et statut\n',D.INVENTORY_NOTE,
        '\nAucune approbation racine, aucun verdict mathématique, aucun nouvel événement de preuve, aucun crédit indépendant, aucun mouvement strict, aucun chapitre.\n',
        '\n## Reprise après CP15\n',
        'La sélection initiale de 146 placements et son ancien hash sont des observations conservées. Le contrôle courant porte sur '+str(len(approved))+' placements approuvés et ne trouve aucun chevauchement. Les deux exports de Page sont préservés ; les nouvelles empreintes sont calculées à partir des matériaux réellement restaurés. La nouvelle capture Mehidi–Poiret diffère et a été relue. Les échecs antérieurs de screenshots sont distingués des vues locales réussies.\n']
    for e in entries:
        b=e['raw_statement_binding'];md += [f"\n## {b['label']}\n",f"Identité exacte : `{e['eid']}`. Proposition : **({e['proposed_human_tier']})**, en attente de racine.\n",
            f"Énoncé : SHA256 `{b['cache_statement_sha256']}` ; fichier entier `{b['whole_file_sha256']}` ; lignes {b['exact_file_span']['line_start']}–{b['exact_file_span']['line_end']}.\n"]
        for k,t in [('checked_scope_latex','Portée exacte'),('human_credits','Crédits humains'),('scope_comparison','Comparaison de portée'),('proof_route','Argument local lu et imports'),('access_reason','Motif du tier'),('limits','Limites')]:
            md += [f'\n### {t}\n',e[k]+'\n']
        md += ['\nSources : '+', '.join('`'+s+'`' for s in e['source_keys'])+'.\n']
        for pb in e['argument_bindings']:
            md += [f"Argument complet : `{pb['path']}`, lignes {pb['line_start']}–{pb['line_end']}, SHA256 exact avec fin de ligne `{pb['sha256']}`.\n"]
    md += ['\n## Cartes des sources\n']
    for s in ss:
        md += [f"\n### {s['source_key']}\n",s['full_source']+'\n','URL primaire : '+s['primary_url']+'\n',
            'Lecture et localisateurs : '+s['exact_locator']+'\n','Limites : '+s['access_and_scope_boundary']+'\n']
        for x in s['local_files']:md += [f"Fichier : `{x['path']}` ; SHA256 `{x['sha256']}`.\n"]
    md += ['\n## Historique, recherches et exposition\n',D.HISTORY_NOTE,'\n',D.SEARCH_NARRATIVE,'\n',D.EXPOSURE_NARRATIVE,'\n',
        '\nLes bornes et les hashes constituent une validation administrative de ce dossier. Ils ne certifient pas ses mathématiques. La phase de provenance humaine du volume entier reste inachevée.\n']
    objects['SCOPE_COMPARISON.md']='\n'.join(md).encode()
    out=io.StringIO();wr=csv.writer(out,delimiter='\t',lineterminator='\n')
    wr.writerow(['eid','label','proposed_human_tier','statement_sha256','source_keys','root_approved','mathematical_status'])
    for e in entries:wr.writerow([e['eid'],e['label'],e['proposed_human_tier'],e['raw_statement_binding']['cache_statement_sha256'],';'.join(e['source_keys']),'false',e['current_mathematical_status']])
    objects['ENTRY_MAP.tsv']=out.getvalue().encode()
    for x in prior+approval_bindings+recovery_bindings:H.check(x)
    own=[e[k] for e in entries for k in ['checked_scope_latex','human_credits','scope_comparison','proof_route','access_reason','limits']]
    assert not any('\\\\(' in s or '\\\\)' in s for s in own),'Doubled actual LaTeX delimiter'
    assert all(s.count('\\(')==s.count('\\)') for s in own),'Unbalanced own inline LaTeX'
    code_bindings=[H.bind(Path(__file__)),H.bind(B/'code/picard_human_09_data.py'),H.bind(B/'code/picard_human_08.py'),H.bind(B/'code/picard_human_09_recover_sources.py')]
    counts=dict(selected_occurrences=19,proposed_tiers=count,source_cards=23,argument_spans=19,
        inherited_selected_events=20,inherited_context_events_not_selected=3,raw_original_event_rows=23,
        earlier_work_rows=14,new_accepted_placements=0,new_mathematical_verdicts=0,new_independent_proofs=0,new_current_check_events=0)
    val=dict(packet=P,validated_at_utc=H.now(),administrative_only=True,counts=counts,code_bindings=code_bindings,
        checks=dict(exact_restored_source_and_all_copies=True,preserved_canonical_statement_hashes=True,
            exact_complete_proof_spans=True,all_19_original_proof_hashes_recomputed=True,
            selected_ids_disjoint_all_current_approvals=True,whole_paper_complete=True,
            exact_crosswalk_CE_links=True,all_selected_original_event_payloads_match=True,
            old_frozen_bytes_unchanged=True,page_exports_unchanged=True,
            no_lost_postCP15_hashes_invented=True,proper_single_latex_delimiters=True,
            no_central_mutations_by_code=True,no_source_body_copy=True))
    objects['VALIDATION.json']=val
    artifact_bindings=[H.new(R/(P+'_'+s),objects[s]) for s in SUFFIXES[:-1]]
    extra_refs=[x['binding'] for x in referenced if x['binding']]
    frozen=dict(packet=P,frozen_at_utc=H.now(),root_approved=False,administrative_only=True,artifact_bindings=artifact_bindings,
        code_bindings=code_bindings,prior_bindings=prior,current_approval_bindings=approval_bindings,
        source_bindings=[x for s in ss for x in s['local_files']+s['viewed_image_bindings']]+sr['capture_receipt_bindings']+history['source_tables']+[x['binding'] for x in history_files]+extra_refs+recovery_bindings+[H.bind(MANIFEST),H.bind(CACHE)],
        input_span_bindings=[e['raw_statement_binding']['exact_file_span'] for e in entries]+[p for e in entries for p in e['argument_bindings']]+inv['own_read_boundaries']+[x['raw_row_binding'] for x in selected_cross+contextual+original_selected+earlier]+[x for s in ss for x in s['held_source_read_bindings']],
        no_central_mutations=True,counts=counts)
    result=H.new(R/(P+'_FREEZE.json'),frozen)
    print(json.dumps(dict(freeze=result,frozen_at_utc=frozen['frozen_at_utc'],counts=counts,current_approved_union=len(approved)),ensure_ascii=False,indent=2))

def verify():
    p=R/(P+'_FREEZE.json');f=H.read(p)
    n=0
    for k in ['artifact_bindings','code_bindings','prior_bindings','current_approval_bindings','source_bindings']:
        for x in f[k]:H.check(x);n+=1
    for x in f['input_span_bindings']:H.checkspan(x)
    print(json.dumps(dict(packet=P,verified_at_utc=H.now(),freeze=H.bind(p),status='PASS: immutable administrative bindings only',
        file_binding_checks=n,span_binding_checks=len(f['input_span_bindings']),counts=f['counts']),ensure_ascii=False,indent=2))

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--verify-frozen',action='store_true');ns=a.parse_args()
    verify() if ns.verify_frozen else build()
