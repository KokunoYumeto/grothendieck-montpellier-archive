#!/usr/bin/env python3
"""Bind every Chapter4 scope occurrence to its exact reviewed witness, append only.

No proof text is displayed. The heading/title availability audit is metadata only.
It does not fill unavailable mathematical statements from a heading or shared label.
"""
from pathlib import Path
import csv,datetime,hashlib,json,re,subprocess
from collections import Counter,defaultdict

B=Path(__file__).resolve().parents[1]
W=B.parent
D=B/'records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05'
I=B/'records/CH04_STATEMENT_INTAKE_2026-12-05'
O=B/'records/CH04_OCCURRENCE_SCOPE_FREEZE_2026-12-06'

def sha(s):return hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()
def fs(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def tsv(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def wt(p,rows,fields):
    with p.open('x',newline='') as f:
        z=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(rows)
def wj(p,x):
    with p.open('x') as f:f.write(json.dumps(x,ensure_ascii=False,indent=2)+'\n')

def main():
    if O.exists():raise SystemExit('Append-only packet directory already exists; inspect before retrying.')
    units={r['unit_id']:r for r in tsv(D/'STATEMENT_UNITS.tsv')}
    reviews={};batchfiles=[]
    for p in sorted(D.glob('UNIT_REVIEW_*.json')):
        x=json.loads(p.read_text());batchfiles.append({'path':str(p.relative_to(B)),'sha256':fs(p),'units':len(x['reviews'])})
        for r in x['reviews']:
            uid=r['unit_id'];assert uid not in reviews
            assert r['exact_statement_sha256']==units[uid]['statement_sha256']
            reviews[uid]={**r,'review_file':str(p.relative_to(B)),'review_file_sha256':fs(p)}
    assert set(reviews)==set(units) and len(units)==1151
    pools={'master_boundary':tsv(D/'MASTER_BOUNDARY_OCCURRENCES.tsv'),
           'structural':tsv(D/'STRUCTURAL_OCCURRENCES.tsv')}
    exceptions=json.loads((B/'records/CH04_EXCEPTIONAL_SCOPE_RECOVERY_2026-12-06.json').read_text())
    ex={r['occurrence_id']:r for r in exceptions['rows']}
    transfers=tsv(B/'records/CH04_INCOMING_TRANSFER_ADJUDICATION_2026-12-05.tsv')
    transferclar=json.loads((B/'records/CH04_INCOMING_TRANSFER_WITNESS_CLARIFICATION_2026-12-05.json').read_text())
    boundary={r['row_id']:r for r in pools['master_boundary']}
    current={}
    with (B/'INVENTORY.tsv').open(newline='') as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['row_id'] in boundary:current[r['row_id']]=r
    assert set(current)==set(boundary)
    for k,r in current.items():
        assert sha(r['statement'])==boundary[k]['source_statement_sha256'],k
        assert r['source_id']==boundary[k]['source_id'],k
    occurrence_links=defaultdict(list)
    for r in tsv(D/'UNIT_OCCURRENCES.tsv'):
        assert r['statement_sha256']==units[r['unit_id']]['statement_sha256']
        occurrence_links[(r['pool'],r['occurrence_id'])].append(r)

    # File availability only: no body, proof or inferred mathematical statement.
    proc=subprocess.run(['rg','--files',str(W/'source'),str(W/'source_updates')],check=True,text=True,capture_output=True)
    allsource=[Path(s) for s in proc.stdout.splitlines()]
    bybase=defaultdict(list)
    for p in allsource:bybase[p.name].append(p)
    available=[]
    for uid,u in units.items():
        if u['isolation_method'] not in ['heading only','title only']:continue
        old=boundary[u['first_occurrence']]
        loc=old['statement_locator'];origin=re.sub(r':\d+(?:-\d+)?$','',loc)
        explicit=[]
        for s in old['statement_paths'].split(' ; '):
            if s:explicit.append(W/'source'/s)
        if origin:
            explicit += [W/'source'/origin,W/'source/runs'/origin]
        suffix=[p for p in allsource if origin and p.as_posix().endswith('/'+origin)]
        candidates=sorted(set(p for p in explicit+suffix if p.is_file()))
        samebase=bybase.get(Path(origin).name,[]) if origin else []
        av=[{'path':str(p.relative_to(W)),'sha256':fs(p),'bytes':p.stat().st_size} for p in candidates]
        role='bibliographic title only' if u['isolation_method']=='title only' else 'mathematical heading only'
        available.append({'unit_id':uid,'occurrence_id':u['first_occurrence'],'role':role,
          'exact_heading_or_title':u['statement_only'],'statement_sha256':u['statement_sha256'],
          'declared_locator':loc,'declared_paths':old['statement_paths'],
          'exact_origin_available':bool(av),'exact_origin_files':av,
          'same_basename_other_candidates':[str(p.relative_to(W)) for p in samebase if p not in candidates],
          'same_basename_limit':'A basename match is not a same-version witness or mathematical equality.',
          'retained_raw_characters':int(old['source_statement_characters']),
          'retained_raw_sha256':old['source_statement_sha256'],
          'current_disposition':reviews[uid]['home'],
          'unresolved_scope':'No mathematical body isolated/read in this unit; full-origin availability does not count as a body reading. Retained raw master tail and omitted proof remain outside the claim of reading.',
          'mathematical_admission':False})
    assert len(available)==59
    avby={r['unit_id']:r for r in available}
    output={};rowdetails={};unresolved=[]
    for pool,rs in pools.items():
        tab=[];detail=[]
        for r in rs:
            oid=r['row_id'] if pool=='master_boundary' else r['candidate_id']
            ids=json.loads(r['unit_ids'])
            if ids:
                assert {q['unit_id'] for q in occurrence_links[(pool,oid)]}==set(ids)
                rr=[reviews[x] for x in ids]
                home=' | '.join(dict.fromkeys(x['home'] for x in rr))
                reasons=[{'unit_id':x['unit_id'],'home':x['home'],'role':x['role'],'reason':x['reason'],
                          'statement_sha256':x['exact_statement_sha256'],'review_file':x['review_file'],
                          'review_file_sha256':x['review_file_sha256'],
                          'witness_limit':x['inherited_witness_limit']} for x in rr]
                onlyheading=all(x in avby for x in ids)
                state='heading/title-only; substantive witness unresolved' if onlyheading else 'all isolated exact text units reviewed; individual witness limits retained'
                links=[x['review_file']+'#'+x['unit_id'] for x in rr]
                gate=' | '.join(dict.fromkeys(x['inherited_witness_limit'] for x in rr if x['inherited_witness_limit']))
                witnesskind=' ; '.join(dict.fromkeys(units[x]['isolation_method'] for x in ids))
            else:
                assert oid in ex
                x=ex[oid];home=x['home'];state=x['disposition'];gate=x['remaining_gate'];witnesskind=x['witness']['kind']
                reasons=[{'scope_reason':x['scope_reason'],'remaining_gate':gate}]
                links=['records/CH04_EXCEPTIONAL_SCOPE_RECOVERY_2026-12-06.json#'+oid]
                onlyheading=False
            srcid=r.get('source_id',r.get('source_label',''))
            row={'pool':pool,'occurrence_id':oid,'source_id':srcid,'unit_ids':canon(ids),
                 'proposed_home':home,'documentary_disposition':state,
                 'individual_scope_reasons':canon(reasons),'witness_kind':witnesskind,
                 'remaining_witness_limits':gate,'review_links':canon(links),
                 'original_occurrence_sha256':r['original_row_sha256'],
                 'raw_or_structural_statement_sha256':r.get('source_statement_sha256',r.get('statement_sha256','')),
                 'original_metadata_locator':str((D/('MASTER_BOUNDARY_OCCURRENCES.tsv' if pool=='master_boundary' else 'STRUCTURAL_OCCURRENCES.tsv')).relative_to(B))+'#'+oid,
                 'current_place':current[oid]['place'] if pool=='master_boundary' else '',
                 'current_label':current[oid]['printed_label'] if pool=='master_boundary' else r.get('source_label',''),
                 'ownership':current[oid].get('credited_to','') if pool=='master_boundary' else 'Source/version and mapped ownership retained in exact structural occurrence; no novelty inference.',
                 'current_status_sha256':sha(current[oid].get('status','')) if pool=='master_boundary' else '',
                 'current_checks_sha256':sha(current[oid].get('checks','')) if pool=='master_boundary' else '',
                 'mathematical_admission':'none','future_admission_rule':'Bind a checked exact statement and its proof event to this occurrence/version; documentary review alone is not an admission.'}
            tab.append(row)
            detail.append({'occurrence_id':oid,'original_occurrence':r,'exact_unit_links':occurrence_links[(pool,oid)],
                           'scope_row':row,'heading_availability':[avby[x] for x in ids if x in avby]})
            if onlyheading:unresolved.append({'pool':pool,'occurrence_id':oid,'unit_ids':ids,'reason':state})
        output[pool]=tab;rowdetails[pool]=detail
    assert len(output['master_boundary'])==775 and len(output['structural'])==840
    assert len(transfers)==86
    O.mkdir()
    fields=list(output['master_boundary'][0])
    wt(O/'MASTER_BOUNDARY_DISPOSITIONS.tsv',output['master_boundary'],fields)
    wt(O/'STRUCTURAL_DISPOSITIONS.tsv',output['structural'],fields)
    wj(O/'OCCURRENCE_BINDINGS.json',rowdetails)
    wj(O/'HEADING_TITLE_AVAILABILITY.json',{'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'rows':available,'counts':{'total':59,'headings':57,'bibliographic_titles':2,
        'exact_origins_available':sum(x['exact_origin_available'] for x in available)},
        'search_method':'rg --files over source and source_updates; exact mapped origin, direct/runs-prefixed paths and exact relative suffix checked. Other basename matches recorded but not equated.',
        'read_limit':'Only paths, hashes, sizes and previously read heading/title fields; no newly displayed source body or proof.'})
    # Incoming rows retain their prior individually written reasons, hashes and corrections.
    wt(O/'INCOMING_TRANSFERS_PRESERVED.tsv',transfers,list(transfers[0]))
    wj(O/'INCOMING_TRANSFER_CLARIFICATION_PRESERVED.json',transferclar)
    layer=[]
    for name in ['CANONICAL_SOURCE_OCCURRENCES.tsv','FORMAL_STATEMENT_OCCURRENCES.tsv','INTENDED_KNOWN_INPUT_OCCURRENCES.tsv','IDEA_OCCURRENCE_METADATA.tsv']:
        rs=tsv(I/name)
        layer.append({'path':str((I/name).relative_to(B)),'sha256':fs(I/name),'occurrences':len(rs),
          'stage':{'CANONICAL_SOURCE_OCCURRENCES.tsv':'Canonical statements were separately read in original intake; metadata preserves key-step omission and inherited statuses. No candidate-proof event is inferred.',
                   'FORMAL_STATEMENT_OCCURRENCES.tsv':'Formal occurrences and quarantined examples retained; current001 bodies were read in original intake. No whole-file proof reading.',
                   'INTENDED_KNOWN_INPUT_OCCURRENCES.tsv':'191 intended known-input occurrences preserved as source statement/access metadata. This census does not newly verify their primary proofs.',
                   'IDEA_OCCURRENCE_METADATA.tsv':'58 method/IDEA occurrences remain staged metadata with text hashes. Do not claim all method texts read or novelty closed; separately recovered IDEA examples are in the exceptional receipt.'}[name]})
    newexposure={'inline_argument_units':['U0812','U0813','U0814','U0815'],
      'description':'The four retained units contain inline calculations or a short inherited marks-proof route despite extractor type frozen pure statement witness. All were displayed and read in the final batch; they are source exposure, not a clean statement-only reproof.',
      'prior_mixed_exposure_receipts':['records/CH04_S6_S7_STANDALONE_PROVENANCE_2026-12-05.json','records/CH04_SCOPE_RECOVERY_PENDING_EXPOSURE_2026-12-06.json','records/CH04_EXCEPTIONAL_SCOPE_RECOVERY_2026-12-06.json'],
      'C1c_original_accidental_exposure':'Preserved in original intake receipt; not retroactively removed.',
      'new_primary_source_reading':False,'other_workers_derivations_read_for_this_task':False,
      'strict_main_surface_attempt_status':'Still unsuccessful; no retrospective promotion.'}
    wj(O/'COVERAGE_AND_EXPOSURE.json',{'coverage_layers':layer,'new_exposure':newexposure,
        'novelty':'Source-owned declaration is a documentary role, not a novelty/priority determination. Prior primary/independent checks and credits remain unchanged.',
        'proof':'This task classifies statements and exact versions. Proof validation remains a separate event for each proposed mathematical scope.',
        'source001_precedence':'Authoritative current001 overlay governs matching source paths; superseded occurrences are preserved, not silently overwritten.'})
    artifacts={str(p.relative_to(B)):fs(p) for p in O.iterdir() if p.is_file()}
    protected={
      'records/CH04_S6_INCIDENCE_STANDALONE_TARGET_2026-12-05.md':'bb24339355799009dc364d4cfa5e587486f0d3ef545e487d95cd3550bfa84019',
      'records/CH04_S7_AXES_TRANSFER_STANDALONE_TARGET_2026-12-05.md':'1db17bdac5e6ba6e610abb8fb20bdc120542db345c91289b59d9cb54b72af744',
      'records/derivations/ch03_blind_surface_final_first_attempt.md':'86871f7c1764b23f300ba1e93ee76e274a4b76de13436ec82f7ff60400d2346c'}
    for rel,h in protected.items():assert fs(B/rel)==h,rel
    receipt={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'actor':'/root/blind_surface_final','model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','reasoning_effort':'not separately exposed','human_check':False,
      'purpose':'Complete occurrence-level documentary scope binding, with explicit unresolved witnesses; not chapter admission.',
      'counts':{'reviewed_text_units':1151,'unreviewed_isolated_units':0,'master_boundary_occurrences':775,'master_with_units':729,'master_exception_recoveries':46,'structural_occurrences':840,'structural_with_units':834,'structural_exception_recoveries':6,'incoming_transfers':86,'heading_title_units':59,'heading_title_occurrences':len(unresolved)},
      'headings_available_origins':sum(x['exact_origin_available'] for x in available),
      'source_coverage_limit':'Full retained isolated text read, not every source proof or truncated raw tail. Exact per-unit and per-exception limits remain binding. Available heading bodies are not treated as read.',
      'equality_rule':'Only exact literal statement hash equality reuses a unit review. Source IDs, labels, family names, basename matches and mapped_eids are not equality evidence.',
      'review_batches':batchfiles,'artifacts':artifacts,
      'current_master_readonly_snapshot':{'path':'INVENTORY.tsv','sha256':fs(B/'INVENTORY.tsv'),'retained_source_statements_unchanged':True},
      'reproduction_script':{'path':str(Path(__file__).relative_to(B)),'sha256':fs(Path(__file__))},
      'protected_hashes_rechecked':protected,
      'append_only_prior_clarifications':['records/CH04_SCOPE_ADJUDICATION_STATUS_CP17_2026-12-06.json: U0246 refers to U0247/C-SA06-204 and U0248/C-SA06-249, not C-SA06-203.','records/CH04_EXCEPTIONAL_SCOPE_RECOVERY_2026-12-06.json: eleven short prefixes, correcting earlier ten without rewriting it.','records/CH04_INCOMING_TRANSFER_WITNESS_CLARIFICATION_2026-12-05.json: exact C1c companion correction remains.'],
      'masters_modified':False,'production_modified':False,'prior_frozen_files_modified':False,
      'fresh_proof_packets_modified':False,'main_surface_failure_unchanged':True}
    wj(O/'RECEIPT.json',receipt)
    print(json.dumps({'receipt':str(O/'RECEIPT.json'),'sha256':fs(O/'RECEIPT.json'),'counts':receipt['counts'],'heading_origins_available':receipt['headings_available_origins']},indent=2))

if __name__=='__main__':main()
