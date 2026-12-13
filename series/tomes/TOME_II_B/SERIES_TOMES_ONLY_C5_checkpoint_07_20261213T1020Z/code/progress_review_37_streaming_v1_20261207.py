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
 start=now();assert datetime.now(timezone.utc)>=datetime(2026,12,7,2,15,tzinfo=timezone.utc)
 csv.field_size_limit(16*1024*1024)
 limits=resource.getrlimit(resource.RLIMIT_AS);cap=min([128*1024*1024]+[x for x in limits if x!=resource.RLIM_INFINITY]);resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
 before_fp=fp(R/'INVENTORY.tsv')
 with (R.parent/'source/index/ENTRIES_TOME.tsv').open(newline='') as f:original=[x['eid']for x in csv.DictReader(f,delimiter='\t')]
 assert len(original)==8436
 with (R/'records/PROGRESS_STATE_36.tsv').open(newline='') as f:old={x['row_id']:x for x in csv.DictReader(f,delimiter='\t')}
 names=['row_id','source','source_id','printed_label','status']
 snapshot=R/'records/PROGRESS_STATE_37.tsv';seen=set();delta=[];added=[];count=0;indexed=0;pending=0;unprinted=0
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
 proofs=['records/CH04_REAL_MODEL_AND_LOW_RANK_ROOT_ACCEPTANCE_V1_20261207/ROOT_MATHEMATICAL_ACCEPTANCE_V1.json','records/CH04_REAL_MODEL_AND_LOW_RANK_ROOT_ACCEPTANCE_V1_20261207/ROOT_CM_CENTER_SOURCE_COMPLETION_V1.json','records/CH04_REAL_MODEL_AND_LOW_RANK_ROOT_ACCEPTANCE_V1_20261207/independent_real_model/FIRST_FREEZE_PROOF.md','records/CH04_REAL_MODEL_AND_LOW_RANK_ROOT_ACCEPTANCE_V1_20261207/independent_low_rank/FIRST_FREEZE_PROOF.md','records/CH04_RANK_ONE_AND_REAL_MODEL_ROOT_CONTROLS_V2_20261207.json']
 result={'number':37,'actual_started_utc':start,'actual_full_inventory_read_utc':now(),'inventory':before_fp,'rows_read':count,'original_index_rows_checked_in_order':indexed,'pending_status_prefix_count':pending,'not_pending_does_not_mean_admitted':True,'unprinted_label_count':unprinted,'deterministic_progress_snapshot':{'path':str(snapshot.relative_to(R)),'columns':names,**fp(snapshot)},'exact_status_or_label_deltas_since_review36':delta,'new_rows_since_review36':added,
 'decision':'MOVEMENT: the prior open even-quaternionic-multiplicity real-model gate and rank-one-membership gate now have complete separately frozen same-model proofs, full root proof reads and exposed comparisons. The nonsupersingular CM-center source step and fixed-grading convexity applicability gate have also been discharged. These are required original indexed clauses, not optional side results.',
 'distinct_progress':[{'target':'IDX-07607','before_gate':'Even quaternionic multiplicity criterion and its nonsupersingular completion still required independent proof and exact source applicability.','after_gate':'Pure-linear equivalence fully proved and independently checked; explicit positive models and odd obstruction accepted; nonsupersingular scope follows from exact Tate1966/Milne2008 inputs. Public text and metadata gates remain.'},{'target':'IDX-07599','before_gate':'Off-diagonal rank-one and block rank-one realification remained unproved at current-run independent scope; the broad all-ample sign result alone did not discharge these mechanisms.','after_gate':'Separate statement-only quaternionic spectral/phase proof accepted for both rank-one forms, with zero/repeated/negative cases covered. Fixed graded polarizing convexity is precisely derived from the opened Kashiwara-Kawai proposition. Public text and metadata gates remain.'}],
 'no_additional_count_for':['Pointed-fibration typesetting, visual review and metadata staging','The optional rank-two example or finite arithmetic controls alone','Compression, packaging, implementation changes or attempt retention','Repeated primary-source opening without a new applicability closure'],
 'remaining_main_gates':['Chapter4 is the sole active forward chapter and remains unadmitted. The pointed public gates and exact streamed metadata candidate are complete; root actual publication and final checker remain separate.','Real-model/rank-one public candidate comparison, exact source-row/literature/backlink application and both-edition gates remain. Other geometric concordance clauses retain their structural, Tate, family and distinct-method obligations.','Intrinsic projector/rational-envelope and mixed Lefschetz obligations, C4b Picard/Jacobian scope, universal-zero-cycle and associated bounds remain within current Chapter4 review.','The already accepted arbitrary-later-boundary quaternionic theorem is not reopened as an unresolved main gate.','All later chapters and whole-tome referee/two final readings remain required; all original indexed/nonindexed results,337 ideas and116 inherited findings remain in the task.'],
 'evidence_identities':[{'path':p,**fp(R/p)}for p in proofs],'consecutive_no_movement':0,'next_nominal_review_utc':'2026-12-07T03:15:00Z','no_chapter_admission':True,'review_process_max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'ledger_scope':'Every actual current inventory row was streamed to EOF and snapshotted. Every original source identity and order was checked against ENTRIES_TOME.tsv. The precise proof-gate decisions use the fully read retained proofs, not a claim of semantic rereading of every long inventory statement.'}
 out=R/'records/PROGRESS_REVIEW_37.json'
 with out.open('x')as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 entry='\n\n## Review 37 — '+result['actual_full_inventory_read_utc']+'\n\nMovement: yes. We streamed all '+str(count)+' current inventory rows and verified all8,436 original source identities in order. '+str(len(delta))+' existing status/label records changed and '+str(len(added))+' rows were added since review36. The separate complete proofs of the even quaternionic-multiplicity criterion and the two rank-one realifications close the precise proof gates left open at review36; exact classical CM-center and convexity applicability are now checked. Public integration remains separate. The pointed publication/metadata work, optional rank-two example, finite controls and packaging are not additional mathematical movement. Consecutive reviews without movement:0. Next nominal review03:15UTC. Chapter4 remains unadmitted. Exact evidence and residual gates are recorded in records/PROGRESS_REVIEW_37.json; every row state is in records/PROGRESS_STATE_37.tsv.\n'
 with (R/'PROGRESS_LEDGER.md').open('a')as f:f.write(entry);f.flush();os.fsync(f.fileno())
 print(json.dumps({k:result[k]for k in ('number','actual_full_inventory_read_utc','rows_read','original_index_rows_checked_in_order','pending_status_prefix_count','unprinted_label_count','consecutive_no_movement','next_nominal_review_utc')},indent=2))
if __name__=='__main__':main()
