#!/usr/bin/env python3
"""Append field proof stages and source-aware quotient checks to immutable ledgers."""
from pathlib import Path
import argparse,collections,csv,datetime,hashlib,io,json,os
import create_deligne_sa12_check_events_supplement as base

R=Path(__file__).resolve().parents[1]
D=R/'records'
P='CURRENT_RUN_CHECK_EVENTS_FIELDS_SUPPLEMENT'
REG='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root; administrative registration'
base.REGISTRAR=REG
def sha(b):return hashlib.sha256(b).hexdigest()
def build(stamp):
 r=base.Registrar(stamp)
 previous='records/CURRENT_RUN_CHECK_EVENTS_DELIGNE_SA12_SUPPLEMENT.receipt.json'
 prev=r.obj(previous)
 r.evidence(previous,'95ccdd206157fac19e18baca08cde254fd1a2e43fdadba42807927f3d47ec2fd')
 r.schema=prev['exact_schema'];old=[]
 for c in prev['combined_register_components']:
  r.evidence(c['path'],c['sha256']);fields,rs=r.tab(c['path'])
  assert fields==r.schema and len(rs)==c['event_count'];old.extend(rs)
 assert len(old)==493 and len({x['event_group_id'] for x in old})==340
 _,inv=r.tab('INVENTORY.tsv');_,adj=r.tab('records/ADJUDICATIONS.tsv')
 r.inventory={x['row_id']:x for x in inv};r.adjudications={x['row_id']:x for x in adj}
 rootpath='records/independent/DELIGNE_FIELDS_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
 apppath='records/APPROVED_DELIGNE_FIELDS_ISOLATED.json'
 finalpath='records/independent/DELIGNE_FIELDS_ISOLATED_FINAL_RECEIPT_20261210T062140Z.json'
 initialpath='records/independent/DELIGNE_FIELDS_ISOLATED_INITIAL_RECEIPT_20261210T062140Z.json'
 postpath='records/independent/DELIGNE_FIELDS_ISOLATED_COMPARISON_RECEIPT_20261210T063640Z.json'
 root=r.obj(rootpath);app=r.obj(apppath);final=r.obj(finalpath);initial=r.obj(initialpath);post=r.obj(postpath)
 r.evidence(rootpath,'bb5f41719736650c0c951ccf8b9f390c8bcd5c35242b3abe1c63e34c00bf9bdc')
 r.evidence(apppath,'25203a1964adf92bc4b339644ae2200644b886410512d55e9c161719b5807c72')
 ids=root['exact_rows'];assert set(ids)=={x['row_id'] for x in app['approved_rows']}
 assert not root['strict_progress_review_movement']
 assert final['human_source_lookups']==final['web_searches_or_snippets']==final['target_proof_exposures']==[]
 assert base.utc(root['first_target_exposure_utc'])>base.utc(final['final_freeze_clock_utc'])
 proofs=[r.evidence(initial['proof_path'],initial['proof_sha256']),r.evidence(final['final_proof_path'],final['final_proof_sha256'])]
 for a in post['new_frozen_artifacts']:
  r.evidence(a['path'],a['sha256'])
 r.evidence(root['comparison_record'],root['comparison_sha256'])
 boundary='Only the exact statement packet before the initial and final freezes; no source, target, snippet or other-agent mathematics. First source-aware comparison clock 2026-12-10T06:36:40Z. Later incidental exposures are retained in the comparison exposure record.'
 worker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_fields_isolated'
 for rid in ids:
  a=next(x for x in app['approved_rows'] if x['row_id']==rid);scope=a['checked_scope']
  r.add(rid=rid,source=initialpath,pointer='#/freeze_clock_utc',when=initial['freeze_clock_utc'],who=worker,kind='administrative metadata supplement',phase='separately preserved complete initial derivation',group='STRICT_FREEZE:DELIGNE_FIELDS_FULL',outcome='Original complete proof bytes preserved; not a second accepted main proof.',scope=scope,boundary=boundary,evidence=[proofs[0]])
  r.add(rid=rid,source=finalpath,pointer='#/final_freeze_clock_utc',when=final['final_freeze_clock_utc'],who=worker,kind='independent re-proof',phase='final statement-only complete reconstruction',group='STRICT_FREEZE:DELIGNE_FIELDS_FULL',outcome='Same-model full reconstruction accepted later by root at the exact scope. Mathematical Sections 1–9 unchanged from the initial proof.',scope=scope,boundary=boundary,evidence=proofs+[r.evidence(rootpath)],strict=True,accepted=root['checked_at'])
  r.add(rid=rid,source=postpath,pointer='#/new_frozen_artifacts/0/freeze_clock_utc',when=post['new_frozen_artifacts'][0]['freeze_clock_utc'],who=worker,kind='targeted proof check',phase='source-aware complete worker comparison',group='WORKER_POSTFREEZE_COMPARISON:DELIGNE_FIELDS_FULL',outcome=post['mathematical_verdict'],scope=scope,boundary=post['exposure_limitations'],evidence=[r.evidence(root['worker_comparison_receipt'],root['worker_comparison_receipt_sha256'])])
  r.add(rid=rid,source=rootpath,pointer='#/checked_at',when=root['checked_at'],who=root['who'],kind='targeted proof check',phase='root complete source-aware comparison and acceptance',group='ROOT_COMPARISON:DELIGNE_FIELDS_FULL',outcome='Complete modern classification and both distinct older Artinian specializations accepted; historical proof-body access limits preserved.',scope=scope,boundary=root['root_read_scope'],evidence=[r.evidence(root['comparison_record'],root['comparison_sha256'])])
  r.add(rid=rid,source=apppath,pointer='#/root_approved_at;#/approved_rows[row_id='+rid+']',when=app['root_approved_at'],who=root['who'],kind='administrative metadata supplement',phase='exact occurrence and credit approval',group='ROOT_METADATA:DELIGNE_FIELDS_FULL',outcome='Four exact occurrences approved with individual reasons. Human variant census already approved separately; no printed admission.',scope=scope,boundary='Existing completed root approval. Original Deligne Artinian assertion credited separately from later universal classifications.')
  aj=r.adjudications[rid]
  assert aj['event_id'] not in {e['event_id'] for e in old}
  assert aj['proof_sha256']==root['proof_sha256'] and aj['comparison_sha256']==root['comparison_sha256']
  r.add(rid=rid,source='records/ADJUDICATIONS.tsv',pointer='[row_id='+rid+';event_id='+aj['event_id']+']',when=aj['recorded_at'],who=aj['who'],kind='targeted proof check',phase='existing accepted adjudication: proof review/use',group=aj['event_id'],outcome='Original accepted adjudication event registered once. No new mathematical check performed by registration.',scope=scope,boundary='Root source-aware acceptance; isolated main proof registered as a separate stage.',event_id=aj['event_id'])
 strict_deriv='records/independent/DELIGNE_STRICT_ROOT_SOURCE_AWARE_QUOTIENT_ARGUMENT_RECEIPT.json'
 strict_comp='records/independent/DELIGNE_STRICT_ROOT_SOURCE_AWARE_QUOTIENT_COMPARISON.json'
 sd=r.obj(strict_deriv);sc=r.obj(strict_comp)
 ev=r.evidence(sd['path'],sd['sha256'])
 cache='work/input_registration_cache/SOURCE_RECORDS.jsonl';bindings=[]
 for n,l in enumerate(r.raw(cache).decode().splitlines(),1):
  x=json.loads(l)
  if x.get('raw_text_sha256')=='f0aaf5d2909184f84669c8eaa0e7511ed1773b4b2b2b41705b606a2090f608e8':
   assert sha(x['raw_text'].encode())==x['raw_text_sha256']
   bindings.append({'row_id':x['row_id'],'cache_line':n,'raw_text_sha256':x['raw_text_sha256'],'locators':x['locators']})
 assert len(bindings)==4
 scope=r'Only the strict free-quotient consequence from already assumed formal projectivity: for each \(q\ge r\ge1\), an open \(A\)-submodule \(W\) with \(\mathfrak m^qM\subseteq W\subseteq\mathfrak n^rM\) and \(M/W\) free over \(A/\mathfrak m^q\). This note does not supply the flatness/formal-projectivity equivalence or a whole-row verdict.'
 for b in bindings:
  rid=b['row_id']
  r.add(rid=rid,source=strict_deriv,pointer='#/recorded_at_utc',when=sd['recorded_at_utc'],who=sd['who'],kind='targeted proof check',phase='source-aware direct strict-quotient derivation',group='SOURCE_AWARE_DERIVATION:DELIGNE_STRICT_QUOTIENT',outcome='Direct minimal-free-cover lifting argument recorded for the current variant only. No full theorem acceptance.',scope=scope,boundary=sd['prior_target_exposure'],evidence=[ev],status='',notes='The historical 4000-character truncated E:DOSSIER_EGA_SGA:C-SA23-ega-060 variant remains unresolved; only its complete current paper variant is bound here.')
  r.add(rid=rid,source=strict_comp,pointer='#/recorded_at_utc',when=sc['recorded_at_utc'],who=sc['who'],kind='targeted proof check',phase='source-aware strict-quotient target comparison',group='ROOT_COMPARISON:DELIGNE_STRICT_QUOTIENT',outcome=sc['comparison'],scope=scope,boundary=sc['later_target_read_scope'],evidence=[ev],status='',notes='Not a strict independent proof, not a mathematical status decision, and not a new progress movement.')
 allrows=old+r.events
 assert len(allrows)==len({x['event_id'] for x in allrows})
 strict=collections.defaultdict(set)
 for e in allrows:
  if e['accepted_strict_full_main_reproof']=='true':strict[e['event_group_id']].add(e['inventory_row_id'])
 counts={'prior_occurrence_events_preserved':len(old),'prior_physical_or_work_groups_preserved':len({e['event_group_id'] for e in old}),'new_occurrence_events':len(r.events),'new_physical_or_work_event_groups':len({e['event_group_id'] for e in r.events}),'combined_occurrence_events':len(allrows),'combined_event_groups':len({e['event_group_id'] for e in allrows}),'combined_accepted_strict_full_main_groups':len(strict),'combined_strict_full_main_occurrences':sum(len(v) for v in strict.values()),'accepted_strict_isolated_question_groups_preserved':prev['counts']['accepted_strict_isolated_question_groups_preserved'],'accepted_strict_isolated_question_occurrences_preserved':prev['counts']['accepted_strict_isolated_question_occurrences_preserved'],'new_adjudication_events_registered':4,'new_mathematical_verdicts_by_registration':0,'new_strict_movement_by_registration':0}
 assert counts['new_occurrence_events']==32 and counts['combined_accepted_strict_full_main_groups']==11 and counts['combined_strict_full_main_occurrences']==28
 stream=io.StringIO(newline='');w=csv.DictWriter(stream,fieldnames=r.schema,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(r.events);tb=stream.getvalue().encode()
 md=f'''# Field-lifting proof stages and strict-quotient comparison

This additive administrative register preserves all eight earlier ledgers and adds {len(r.events)} events in {counts['new_physical_or_work_event_groups']} groups. The ordered union now has {len(allrows)} occurrence-events in {counts['combined_event_groups']} groups. Accepted strict full-main reconstructions number {len(strict)} groups covering {sum(len(v) for v in strict.values())} occurrences. The separately classified valuation question remains one group covering one occurrence.

The field theorem's original initial and final proof are stages of one independent same-model group. Only the final stage carries the accepted strict-full-main flag. Its subsequent comparison, the root comparison, the exact credit approval and four original adjudications retain their actual clocks and distinct meanings. The root's earlier field derivation, controls and human reading were already registered and are not counted again. The preserved controls' zero-flag cases are monic triangular lifts, not unperturbed zero-error lifts.

The root's direct strict free-quotient note and its later target comparison are source-aware partial checks only. Each is bound to four complete current paper variants by the actual raw-statement hash. The older truncated dossier variant remains a hold. Neither event proves the whole formal-projectivity equivalence or admits an inventory row. These events have no independent-proof flag.

Registration makes no new mathematical verdict, provenance decision, printed label or progress movement. It copies no human source or target proof. The frozen source/exposure receipts retain the original read limits, older inaccessible proof files, and Deligne's Artinian assertion credit. The inherited missing bytes and unresolved event mappings remain in the preceding receipts; no repair is invented here.

Actual registration UTC: {r.registration}. Registrar: {REG}.

Run this script with --verify-frozen for integrity verification without outputs. The printed-label CHECK_EVENTS.tsv remains deferred until statements are printed.
'''.encode()
 rp='records/'+P+'.tsv'
 receipt={'kind':'immutable_field_and_strict_quotient_event_supplement','registered_at_utc':r.registration,'registered_by':REG,'exact_schema':r.schema,'counts':counts,'combined_register_components':prev['combined_register_components']+[{'path':rp,'event_count':len(r.events),'sha256':sha(tb)}],'previous_receipt':{'path':previous,'sha256':sha(r.raw(previous))},'strict_main_groups_recomputed':{g:sorted(v) for g,v in strict.items()},'field_root_acceptance':root,'strict_current_variant_bindings':bindings,'strict_older_truncated_variant_adjudicated':False,'input_evidence_sha256':{r.short(p):sha(b) for p,b in sorted(r.cache.items(),key=lambda x:str(x[0]))},'output_sha256':{P+'.tsv':sha(tb),P+'.md':sha(md)},'script_sha256':sha(Path(__file__).read_bytes()),'protected_inputs_modified':False,'central_registries_modified':False,'new_mathematical_reviews_by_registration':0,'new_strict_mathematical_movement':0,'B_opened':False,'prior_unresolved_metadata_preserved_by_reference':previous}
 rb=(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode();r.unchanged()
 return r,counts,[(D/(P+'.tsv'),tb),(D/(P+'.md'),md),(D/(P+'.receipt.json'),rb)]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--verify-frozen',action='store_true');args=ap.parse_args()
 if args.verify_frozen:
  rr=json.loads((D/(P+'.receipt.json')).read_text())
  for name,h in rr['output_sha256'].items():assert sha((D/name).read_bytes())==h
  assert sha(Path(__file__).read_bytes())==rr['script_sha256']
  for comp in rr['combined_register_components']:assert sha((R/comp['path']).read_bytes())==comp['sha256']
  for p,h in rr['input_evidence_sha256'].items():
   if p in ['INVENTORY.tsv','records/ADJUDICATIONS.tsv']:continue
   path=R.parents[1]/p if p.startswith(('work/','SERIES_BOOK_I/')) else R/p
   assert sha(path.read_bytes())==h,p
  print(json.dumps({'verified_frozen':True,'counts':rr['counts'],'outputs_written':False},indent=2));return
 r,counts,outputs=build(datetime.datetime.now(datetime.timezone.utc).isoformat())
 assert all(not p.exists() for p,b in outputs)
 for p,b in outputs:
  fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o444)
  with os.fdopen(fd,'wb') as f:f.write(b);f.flush();os.fsync(f.fileno())
 r.unchanged();Path(__file__).chmod(0o444)
 print(json.dumps({'registered_at_utc':r.registration,'counts':counts,'outputs':{str(p):sha(b) for p,b in outputs}},indent=2))
if __name__=='__main__':main()
