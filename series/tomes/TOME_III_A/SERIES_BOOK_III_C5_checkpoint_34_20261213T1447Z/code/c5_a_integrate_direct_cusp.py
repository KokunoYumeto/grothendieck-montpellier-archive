#!/usr/bin/env python3
"""Root-owned exact integration of the additional IV proof. Prepare, then apply."""
from pathlib import Path
import csv, io, json, hashlib, datetime, collections, sys
A=Path('/workspace/scratch/6473b117b331/SERIES_BOOK_III_C5/TOME_III_A')
S=A.parent
P=A/'records/C5_workers/h17_direct_cusp_integration_proposal'
V=A/'records/C5_workers/h17_direct_cusp_peer_review'
D=A/'records/C5_root/h17_reconstruction_review_20261212'
R=A/'records/C5_root/h17_direct_cusp_integration_20261212'
ID='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def jread(p): return json.loads(p.read_text())
def writejson(p,o):
    p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),str(p)
    p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def table(p):
    r=csv.DictReader(io.StringIO(p.read_text()),delimiter='\t')
    return r.fieldnames,list(r)
def tbytes(fields,rows):
    b=io.StringIO()
    w=csv.DictWriter(b,fieldnames=fields,delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(rows)
    return b.getvalue().encode()
def event(cid,date,kind,outcome,scope,record,who=ID):
    return dict(statement_id='thm:iv-full',date=date,who=who,type=kind,
                outcome=outcome,scope=scope,record=record,check_id=cid)
if sys.argv[1:] == ['--prepare']:
    assert not (R/'MANIFEST.json').exists()
    for folder,seal in [(P,'FINAL_EDITORIAL_SEAL.json'),(V,'FINAL_PEER_REVIEW_SEAL_01.json')]:
        o=jread(folder/seal)
        fs=o.get('files',o.get('payloads'))
        pairs=[(folder/name,v) for name,v in fs.items()] if isinstance(fs,dict) else [(Path(v['path']),v) for v in fs]
        for p,v in pairs:
            assert p.is_file(),str(p)
            assert sha(p.read_bytes())==v['sha256'],str(p)
    assert sha((P/'additional_proof.tex').read_bytes())=='9792efafae90a294aaa82480137f924eb13c87c41a1a737f00a93ad7a601c604'
    assert sha((V/'DIRECT_CUSP_TARGETED_REVIEW_01.tex').read_bytes())=='a8104eb19489fabaaff1c3ae7594216003b8c2fe370d0898a18495e2bf4e4321'
    stamp=now()
    acceptance={
      'actual_acceptance_utc':stamp,'actor':ID,'decision':'ACCEPT additional direct coloured-cusp proof at exact reviewed scope',
      'fragment_sha256':sha((P/'additional_proof.tex').read_bytes()),
      'mathematical_review':'ROOT_DIRECT_CUSP_REVIEW_15.json',
      'mathematical_review_sha256':sha((D/'ROOT_DIRECT_CUSP_REVIEW_15.json').read_bytes()),
      'peer_report_sha256':sha((V/'DIRECT_CUSP_TARGETED_REVIEW_01.tex').read_bytes()),
      'peer_seal_sha256':sha((V/'FINAL_PEER_REVIEW_SEAL_01.json').read_bytes()),
      'reading':'Root fully read the original proof and ledger, the complete editorial diff and metadata increments, and all 224 lines of the targeted peer report. Exact diff plus unchanged-base hash covers the editorial copy.',
      'registry_correction':'Do not apply the proposed AI-only idea row. Merge its exact method credit into the existing theorem uses-row new_and_whose field; preserve its human names, sources, locators, and original human-reading scope.',
      'root_review15_timestamp_precision_correction':'The ledger-reading event was observed in the resumption batch with clock display 20:48:48 UTC. Its exact full-read completion timestamp was not recorded. The safe upper bound is the actual Review15 receipt time 20:52:23.095284 UTC, not the second-resolution clock display. This does not change exposure order or any control date.',
      'tool_failure_retained':'An initial attempt to write this driver failed at JavaScript parsing because of an unescaped template delimiter; no call or filesystem write executed.',
      'extra_independent_main_procedures':0,'new_native_results':0,
      'scope_limits':['Native IV only.','No relative arithmetic vanishing.','No chapter, PDF or tome admission.'],
      'all_proposal_and_peer_payload_hashes_verified':True}
    writejson(D/'ROOT_DIRECT_CUSP_FINAL_ACCEPTANCE_16.json',acceptance)
    events_fields,worker_events=table(P/'CHECK_EVENTS.append.tsv')
    peer_id='GPT-6 Astra (OpenAI), ChatGPT Pro mode; actual actor /root/chapter3_fresh; documentary alias a_fresh denotes this same actor.'
    extra=[
      event('C5-A-H17-VFOUR-PEER-FINAL','2026-12-12T20:35:31.654818+00:00','targeted proof check',
            'Bounded source-aware peer review passed; exact actor clarification retained.',
            'Unramified quotient, actual full topology, finite label correction, same marked action and comparison on the common parameter. Zero new independent main procedures.',
            'records/C5_workers/h17_vfour_peer_review/TARGETED_PEER_REVIEW_01.tex; records/C5_workers/h17_vfour_peer_review/ACTUAL_ACTOR_IDENTITY_CLARIFICATION_01.json',peer_id),
      event('C5-A-H17-CUSP-ROOT-CONTROL','2026-12-12T20:51:28.330011+00:00','computation or formal certificate',
            'Twenty-nine exact positive checks and nine separating negative controls passed.',
            'Root code written from definitions before any worker program was opened. Coordinate identities, ordered projective tuples and finite label residues only; not a formal certificate or universal profinite proof.',
            'records/C5_root/h17_reconstruction_review_20261212/root_direct_cusp_control_15.py; records/C5_root/h17_reconstruction_review_20261212/ROOT_DIRECT_CUSP_CONTROL_15_RESULT.json'),
      event('C5-A-H17-CUSP-ROOT-MATH','2026-12-12T20:52:23.095284+00:00','targeted proof check',
            'Complete source-aware mathematical review passed, with explicit ordered tuples and exact editorial credit required before application.',
            'Both positive cusp markings, exact based exchange, actual centralizer quotient and full topology, surjective forgetting maps, pure comparison conjugators, and absence of circular full-IV use. Zero new main procedures.',
            'records/C5_root/h17_reconstruction_review_20261212/ROOT_DIRECT_CUSP_CHECK_15.tex; records/C5_root/h17_reconstruction_review_20261212/ROOT_DIRECT_CUSP_REVIEW_15.json'),
      event('C5-A-H17-CUSP-PEER-FINAL','2026-12-12T21:00:50.858614+00:00','targeted proof check',
            'Targeted source-aware peer review of the exact editorial fragment passed; 38 own precomparison assertions included six separating negative controls.',
            'Actual based braid markings and quotient maps, pure comparison conjugators, algebraic implication without circularity. Worker control programs were not read or replayed. Zero new main procedures.',
            'records/C5_workers/h17_direct_cusp_peer_review/DIRECT_CUSP_TARGETED_REVIEW_01.tex; records/C5_workers/h17_direct_cusp_peer_review/FINAL_PEER_REVIEW_SEAL_01.json',peer_id),
      event('C5-A-H17-CUSP-ROOT-FINAL',stamp,'targeted proof check',
            'Exact additional proof and all metadata increments accepted after complete root reading and peer-report comparison.',
            'Preserved source-aware distinct method for the already proved native IV statement. AI method attribution confined to new_and_whose in provenance; no new native proved count, procedure, chapter admission or relative vanishing.',
            'records/C5_root/h17_reconstruction_review_20261212/ROOT_DIRECT_CUSP_FINAL_ACCEPTANCE_16.json')]
    events=worker_events+extra
    data={}
    chapter=A/'chapters/02_relation_IV_outer_reduction.tex'
    assert sha(chapter.read_bytes())=='eedf78d4b14efc35543ab82da50f60900a708bd515f1f9a08c0e95498f998263'
    old=chapter.read_text()
    marker='\\begin{corollary}[The modular identity at zero Schreier coordinate]'
    assert old.count(marker)==1 and 'thm:iv-full:proof-cusps' not in old
    fragment=(P/'additional_proof.tex').read_text()
    new=old.replace(marker,fragment+'\n\n'+marker)
    assert new.replace(fragment+'\n\n','',1)==old
    data[str(chapter.relative_to(A))]=new.encode()
    bib=A/'TOME_references.bib'
    before=(P/'bibliography.before_entry.bib').read_text()
    after=(P/'bibliography.after_entry.bib').read_text()
    assert bib.read_text().count(before)==1
    data['TOME_references.bib']=bib.read_text().replace(before,after,1).encode()
    fields,rows=table(A/'INVENTORY.tsv')
    original_rows=json.loads(json.dumps(rows))
    patch=jread(P/'INVENTORY.native.patch.json')
    assert sha((A/'INVENTORY.tsv').read_bytes())==patch['canonical_sha256_at_preparation']
    targets=[r for r in rows if r['row_id']==patch['row_id']]
    assert len(targets)==1
    target=targets[0]
    for k,v in patch['field_replacements'].items():
        assert target[k]==v['before'],k
        target[k]=v['after']
    checks=json.loads(target['checks'])
    existing={r['check_id'] for r in checks['this_run']}
    for e in extra:
        assert e['check_id'] not in existing
        checks['this_run'].append(e);existing.add(e['check_id'])
    target['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
    for before_row,after_row in zip(original_rows,rows):
        if before_row['row_id']!=patch['row_id']: assert before_row==after_row
        else:
            for k in set(fields)-set(patch['field_replacements']): assert before_row[k]==after_row[k],k
            b=json.loads(before_row['checks']);a=json.loads(after_row['checks'])
            for k in set(b)-{'this_run'}: assert a[k]==b[k],k
            assert a['this_run'][:len(b['this_run'])]==b['this_run']
    data['INVENTORY.tsv']=tbytes(fields,rows)
    pf,pr=table(A/'PROVENANCE.tsv')
    airow=table(P/'PROVENANCE.additional.append.tsv')[1][0]
    found=[r for r in pr if r['statement']=='Theorem [thm:iv-full]' and r['role']=='uses']
    assert len(found)==1
    pr0=found[0].copy()
    found[0]['new_and_whose'] += (' Additional proof at thm:iv-full:proof-cusps: '
      +airow['names']+'; AI source '+airow['sources']+'; '+airow['locators']+' '
      +airow['new_and_whose']+' Actual AI-source reading: '+airow['read']
      +' Root and peer checks are recorded in the native inventory and CHECK_EVENTS.tsv.')
    for k in set(pf)-{'new_and_whose'}: assert found[0][k]==pr0[k],k
    data['PROVENANCE.tsv']=tbytes(pf,pr)
    lf,lr=table(A/'LITERATURE.tsv')
    lpatch=jread(P/'LITERATURE.current_scope.patch.json')
    assert sha((A/'LITERATURE.tsv').read_bytes())==lpatch['canonical_sha256_at_read']
    key=lf[0]
    for u in lpatch['updates']:
        hits=[r for r in lr if r[key]==u['identifier']]
        assert len(hits)==1
        for k,v in u['field_replacements'].items():
            assert hits[0][k]==v['before'],(u['identifier'],k)
            hits[0][k]=v['after']
    data['LITERATURE.tsv']=tbytes(lf,lr)
    ef,er=table(A/'CHECK_EVENTS.tsv')
    assert ef==events_fields
    seen={r['check_id'] for r in er}
    assert len({e['check_id'] for e in events})==len(events)
    assert not seen.intersection(e['check_id'] for e in events)
    data['CHECK_EVENTS.tsv']=tbytes(ef,er+events)
    report=('\n\n## Additional direct proof of relation IV — '+stamp+'\n\n'
      'The distinct coloured-cusp proof is incorporated immediately after the principal proof of thm:iv-full, at thm:iv-full:proof-cusps. Both ordered retained tuples, their positive braid markings, the common based quotient, full topology and simultaneous pure correction are explicit. The original AI method is cited at point of use and credited in new_and_whose; the existing human provenance columns are preserved. Root and the same-model peer independently wrote their bounded coordinate controls before reading any worker program. The complete root review and peer report support source-aware acceptance, with no new main-procedure credit.\n\n'
      'The inventory retains 43 proved and seven known, cited rows. There is one additional proof environment and no new numbered statement or native result. The bibliography now explicitly records n.d. for the author-hosted Boileau–Friedl notes while preserving the unverified-publication-year qualification. Both editions still require the new build and actual rendering checks; attempt17 remains canonical until a separately recorded promotion. The arithmetic chapter remains active, and its remaining reported results and relative quotient are undecided at their existing scopes.\n')
    data['REPORT.md']=(A/'REPORT.md').read_bytes()+report.encode()
    decisive=('\n\n## Full relation IV and its second geometric proof — '+stamp+'\n\n'
      'For thm:iv-full, the principal proof depends decisively on comparing the same standard action on the actual finite-index marked subgroup, after the full-topology and finite-subgroup interfaces have been established. The final binding records/C5_root/h17_reconstruction_review_20261212/ROOT_FULL_IV_FINAL_ACCEPTANCE_14.json retains the exact root source scopes and controls. The written proof identifies the same parameter and labels; it does not infer a comparison from abstract free-group rank. The source-aware V4 peer report and its actor clarification are recorded as one reviewer in CHECK_EVENTS.tsv.\n\n'
      'The additional proof at thm:iv-full:proof-cusps stands or falls on the exact based equality \\(q_a=S q_b\\), with \\(d=u\\) and \\(z=v^2\\), and on the comparison conjugators lying in \\(R\\). The tuples \\((D_1,D_b,0,\\infty)\\) and \\((D_a,D_1,1,-1)\\) normalize to the same ordered quartet. The identity \\(q\\circ T=-q\\) exchanges the two chosen positive meridians. Actual finite-index domains and their deck kernels justify the two maps from the completed centralizer quotient. The final cancellation is \\(S\\Phi_R S=\\operatorname{Ad}(S(k_b)^{-1}k_a)\\Phi_R\\). The algebraic equivalence then supplies the exact braid relation without using its conclusion as an input.\n\n'
      'Root code records/C5_root/h17_reconstruction_review_20261212/root_direct_cusp_control_15.py passed 29 positive checks and nine separating negative controls. The controls reject wrong parameter maps, reversed ordered tuples, wrong orientation and retained exceptional flips; they cover exact coordinates and finite permutations only. The peer independently froze 38 assertions, including six rejecting controls, before its candidate reading. The report and final acceptance are ROOT_DIRECT_CUSP_CHECK_15.tex and ROOT_DIRECT_CUSP_FINAL_ACCEPTANCE_16.json in the same root review folder, together with records/C5_workers/h17_direct_cusp_peer_review/DIRECT_CUSP_TARGETED_REVIEW_01.tex. The universal topology and action arguments are justified in prose from their checked human inputs, not by these finite calculations. This adds no independent main procedure or assertion \\(B_{\\mathrm{rel}}=0\\).\n')
    data['DECISIVE_STEPS.md']=(A/'DECISIVE_STEPS.md').read_bytes()+decisive.encode()
    (R/'candidate').mkdir(parents=True,exist_ok=True)
    items=[]
    for name,b in data.items():
        dest=R/'candidate'/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
        items.append({'path':name,'before_sha256':sha((A/name).read_bytes()),
                      'after_sha256':sha(b),'bytes':len(b)})
    writejson(R/'EVENTS_ADDED.json',events)
    writejson(R/'REGISTRY_CORRECTION.json',{'actual_utc':stamp,'rejected_proposed_row_sha256':sha((P/'PROVENANCE.additional.append.tsv').read_bytes()),
      'reason':'AI names/source/locator cannot occupy human-provenance columns; role idea is not used. All AI credit merged into the existing theorem uses-row new_and_whose.',
      'existing_human_columns_byte_value_preserved':True,'provenance_row_count_delta':0})
    writejson(R/'MANIFEST.json',{'actual_preparation_utc':stamp,'actor':ID,'targets':items,
      'acceptance_sha256':sha((D/'ROOT_DIRECT_CUSP_FINAL_ACCEPTANCE_16.json').read_bytes()),
      'inventory_counts':dict(collections.Counter(r['status'] for r in rows)),
      'new_events':len(events),'event_count_after':len(er)+len(events),'provenance_count_after':len(pr),
      'all_other_inventory_rows_preserved':True,'new_main_procedures':0,'new_native_results':0,
      'new_proof_environments':1,'canonical_mutations':False})
    print(json.dumps(jread(R/'MANIFEST.json'),indent=2))
elif sys.argv[1:] == ['--apply']:
    m=jread(R/'MANIFEST.json')
    assert not (R/'INTEGRATION.json').exists()
    assert sha((D/'ROOT_DIRECT_CUSP_FINAL_ACCEPTANCE_16.json').read_bytes())==m['acceptance_sha256']
    session=(S/'C5_SESSION_STATE.json').read_bytes()
    for t in m['targets']:
        assert sha((A/t['path']).read_bytes())==t['before_sha256'],t['path']
        assert sha((R/'candidate'/t['path']).read_bytes())==t['after_sha256'],t['path']
    started=now()
    for t in m['targets']:
        old=A/t['path']; backup=R/'before'/t['path'];backup.parent.mkdir(parents=True,exist_ok=True)
        assert not backup.exists();backup.write_bytes(old.read_bytes())
    for t in m['targets']:
        old=A/t['path']; tmp=old.with_name(old.name+'.cusp-stage')
        tmp.write_bytes((R/'candidate'/t['path']).read_bytes());tmp.replace(old)
    assert (S/'C5_SESSION_STATE.json').read_bytes()==session
    for t in m['targets']: assert sha((A/t['path']).read_bytes())==t['after_sha256']
    result={'actual_started_utc':started,'actual_completed_utc':now(),'actor':ID,
            'manifest_sha256':sha((R/'MANIFEST.json').read_bytes()),'targets':m['targets'],
            'session_state_unchanged':True,'all_targets_byte_verified':True,
            'new_native_results':0,'new_independent_main_procedures':0,'new_proof_environments':1,
            'pdf_promotion':False,'chapter_admission':False}
    writejson(R/'INTEGRATION.json',result)
    print(json.dumps(result,indent=2))
else:
    raise SystemExit('Use --prepare or --apply.')
