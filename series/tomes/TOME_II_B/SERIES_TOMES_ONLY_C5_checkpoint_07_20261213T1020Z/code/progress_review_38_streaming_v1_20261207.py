"""Actual hourly review with every inventory row streamed and preserved in a snapshot."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,os,resource
R=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
def now():return datetime.now(timezone.utc).isoformat()
def fp(p):
 h=hashlib.sha256();n=0
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b);n+=len(b)
 return {'bytes':n,'sha256':h.hexdigest()}
def main():
 start=now();assert datetime.now(timezone.utc)>=datetime(2026,12,7,3,15,tzinfo=timezone.utc)
 csv.field_size_limit(16*1024*1024)
 limits=resource.getrlimit(resource.RLIMIT_AS);cap=min([128*1024*1024]+[x for x in limits if x!=resource.RLIM_INFINITY]);resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
 before_fp=fp(R/'INVENTORY.tsv')
 with (R.parent/'source/index/ENTRIES_TOME.tsv').open(newline='') as f:original=[x['eid']for x in csv.DictReader(f,delimiter='\t')]
 assert len(original)==8436
 with (R/'records/PROGRESS_STATE_37.tsv').open(newline='') as f:old={x['row_id']:x for x in csv.DictReader(f,delimiter='\t')}
 names=['row_id','source','source_id','printed_label','status']
 snapshot=R/'records/PROGRESS_STATE_38.tsv';seen=set();delta=[];added=[];count=0;indexed=0;pending=0;unprinted=0
 with snapshot.open('x',newline='') as out,(R/'INVENTORY.tsv').open(newline='') as f:
  w=csv.DictWriter(out,fieldnames=names,delimiter='\t',lineterminator='\n');w.writeheader()
  for row in csv.DictReader(f,delimiter='\t'):
   rid=row['row_id'];assert rid not in seen;seen.add(rid);count+=1
   if rid.startswith('IDX-'):
    indexed+=1;assert rid==f'IDX-{indexed:05d}' and row['source_id']==original[indexed-1]
   pending+=row['status'].lower().startswith('pending');unprinted+=row['printed_label']=='not printed'
   w.writerow({k:row[k]for k in names})
   if rid not in old:added.append({k:row[k]for k in ('row_id','source_id','printed_label','status')})
   elif any(row[k]!=old[rid][k]for k in ('status','printed_label')):
    delta.append({'row_id':rid,'before_status':old[rid]['status'],'after_status':row['status'],'before_label':old[rid]['printed_label'],'after_label':row['printed_label']})
  out.flush();os.fsync(out.fileno())
 assert indexed==8436 and set(old)<=seen and fp(R/'INVENTORY.tsv')==before_fp
 proofs=['records/CH04_CENTRED_SURFACE_ROOT_FIRST_TARGET_DERIVATION_V1_20261207/ROOT_TARGET_STATEMENT_DERIVATION_V1.md','records/CH04_CENTRED_SURFACE_ROOT_EXPOSED_COMPLETION_V1_20261207/ROOT_EXPOSED_CENTRED_NEF_COMPLETION_V1.md','records/CH04_CENTRED_SURFACE_FIRST_INDEPENDENT_PACKET_REVIEW_V1_20261207/ROOT_MATHEMATICAL_SCOPE_REVIEW_V1.json','records/CH04_CENTRED_SURFACE_FIRST_INDEPENDENT_PACKET_REVIEW_V1_20261207/literal_worker_packet/derivation.md','records/CH04_CENTRED_SURFACE_FIRST_INDEPENDENT_PACKET_REVIEW_V1_20261207/literal_worker_packet/comparison_audit.md']
 result={'number':38,'actual_started_utc':start,'actual_full_inventory_read_utc':now(),'inventory':before_fp,'rows_read':count,'original_index_rows_checked_in_order':indexed,'pending_status_prefix_count':pending,'not_pending_does_not_mean_admitted':True,'unprinted_label_count':unprinted,'deterministic_progress_snapshot':{'path':str(snapshot.relative_to(R)),'columns':names,**fp(snapshot)},'exact_status_or_label_deltas_since_review37':delta,'new_rows_since_review37':added,
 'decision':'MOVEMENT: the previously unclosed centred-nef mechanism now has an explicit exact exterior presentation, complete residual cohomology sector argument, and root-checked exposed finite-number-field/actual-cycle completion. A separately frozen statement-only proof independently reconstructed its structural mechanism. Its initially implicit real-comparison step is retained candidly; a fresh complete parameter reproof remains pending. This closes a genuine method gap without promoting the whole source theorem or Chapter4.',
 'distinct_progress':[{'target':'IDX-07871','before_gate':'The geometric concordance still required the distinct centred-surface/nef mechanism; a later root partial explicitly stopped at an isotropic identity and did not infer surface nefness.','after_gate':'The exact cubic trace quotient, all residual K-perp tensor sectors, degree shifts, ambient strict-positive interior, actual-cycle determinant-root bridge and primitive signature transport are now derived and root checked at the accepted foundational scope. The first independent freeze confirms the structural construction; its parameter precision limit and subsequent exposed refinement are preserved. A new complete statement-only parameter proof is still required before full independent admission.'}],
 'no_additional_count_for':['Pointed-fibration publication, final checker, or status/label changes by themselves','Common-model/rank-one typesetting and metadata preparation','Finite arithmetic tests alone or the optional rank-two example','Compression, immutable-byte reconstruction, transfer, implementation changes, failed build retention or repeated source openings alone'],
 'remaining_main_gates':['Chapter4 is the sole active forward chapter and remains unadmitted. The pointed-fibration public gates, streamed actual metadata publication and unchanged checker have completed at their recorded scope.','Common-real-model/rank-one public sources are installed; both-edition build/visual acceptance and streamed master publication remain. The centred criterion requires its complete independent parameter gate and later public integration.','Other geometric concordance clauses retain structural, Tate, family and distinct-method obligations. Intrinsic projectors/rational envelopes, C4b Picard/Jacobian scope, universal-zero-cycle statements and associated bounds remain.','The already accepted arbitrary-later-boundary quaternionic theorem is not reopened as an unresolved main gate.','All later chapters and whole-tome referee/two final readings remain required; all original indexed/nonindexed results,337 ideas and116 inherited findings remain in the task.'],
 'evidence_identities':[{'path':p,**fp(R/p)}for p in proofs],'consecutive_no_movement':0,'next_nominal_review_utc':'2026-12-07T04:15:00Z','no_chapter_admission':True,'review_process_max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'ledger_scope':'Every actual current inventory row was streamed to EOF and snapshotted. Every original source identity and order was checked against ENTRIES_TOME.tsv. The precise proof-gate decisions use the fully read retained proofs, not a claim of semantic rereading of every long inventory statement.'}
 out=R/'records/PROGRESS_REVIEW_38.json'
 with out.open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 entry='\n\n## Review 38 — '+result['actual_full_inventory_read_utc']+'\n\nMovement: yes. We streamed all '+str(count)+' current inventory rows and verified all8,436 original source identities in order. '+str(len(delta))+' existing status/label records changed and '+str(len(added))+' rows were added since review37; these metadata changes are not themselves mathematical progress. The centred-nef method now has an exact exterior construction and complete residual-cohomology argument, independently reconstructed before source exposure, plus an explicitly exposed actual-cycle and algebraic-parameter completion checked by root. The first independent freeze leaves its real-comparison choice implicit; that limit is preserved and a separate complete parameter reproof is pending. No new proof independence, source-method completeness or chapter admission is inferred from typesetting, computation or packaging. Consecutive reviews without movement:0. Next nominal review04:15UTC. Chapter4 remains unadmitted. Exact evidence and residual gates are recorded in records/PROGRESS_REVIEW_38.json; every row state is in records/PROGRESS_STATE_38.tsv.\n'
 with (R/'PROGRESS_LEDGER.md').open('a')as f:f.write(entry);f.flush();os.fsync(f.fileno())
 print(json.dumps({k:result[k]for k in ('number','actual_full_inventory_read_utc','rows_read','original_index_rows_checked_in_order','pending_status_prefix_count','unprinted_label_count','consecutive_no_movement','next_nominal_review_utc')},indent=2))
if __name__=='__main__':main()
