"""Read-only actual hourly review during the checkpoint freeze; no files are written."""
from pathlib import Path
import collections,csv,datetime,hashlib,io,json
R=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
started=now()
csv.field_size_limit(100000000)
raw=(R/'INVENTORY.tsv').read_bytes()
rows=list(csv.DictReader(io.StringIO(raw.decode()),delimiter='\t'))
with (R.parent/'source/index/ENTRIES_TOME.tsv').open(newline='') as f: original=list(csv.DictReader(f,delimiter='\t'))
indexed=[x for x in rows if x['row_id'].startswith('IDX-')]
assert len(indexed)==len(original)==8436
assert [x['row_id'] for x in indexed]==[f'IDX-{i:05d}' for i in range(1,8437)]
assert [x['source_id'] for x in indexed]==[x['eid'] for x in original]
before=list(csv.DictReader((R/'records/PROGRESS_STATE_35.tsv').open(newline=''),delimiter='\t'))
old={x['row_id']:x for x in before}; current={x['row_id']:x for x in rows}
assert set(old)<=set(current)
delta=[{'row_id':x['row_id'],'before_status':old[x['row_id']]['status'],'after_status':x['status'],
        'before_label':old[x['row_id']]['printed_label'],'after_label':x['printed_label']}
       for x in rows if x['row_id'] in old and any(x[k]!=old[x['row_id']][k] for k in ('status','printed_label'))]
new=[{k:x[k] for k in ('row_id','source_id','printed_label','status')} for x in rows if x['row_id'] not in old]
names=['row_id','source','source_id','printed_label','status']
buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=names,delimiter='\t',lineterminator='\n');w.writeheader()
for x in rows:w.writerow({k:x[k] for k in names})
snapshot=buf.getvalue().encode()
pending=[x for x in rows if x['status'].lower().startswith('pending')]
proofs=[
 'records/CH04_POINTED_FIBRATION_FRESH_REPROOF_V1_20261207/SOURCE_CHECKED_PROOF.md',
 'records/CH04_POINTED_FIBRATION_EXTENSION_REPAIR_V1_20261207/POINTED_EXTENSION_TRANSFER_REPAIR_FULL_V2.md',
 'records/CH04_SURFACE_POSTPUBLICATION_STATE_V1_20261207/ROOT_POINTED_PROOF_AND_REPAIR_ACCEPTANCE.json',
 'records/CH04_POINTED_FIBRATION_PUBLIC_CANDIDATE_V1_20261207/ROOT_RETENTION_AND_PUBLIC_TEXT_REVIEW.json']
receipts=[]
for p in proofs:
 b=(R/p).read_bytes();receipts.append({'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
result={
 'number':36,'actual_started_utc':started,'actual_full_inventory_read_utc':now(),
 'inventory':{'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()},
 'rows_read':len(rows),'original_index_rows_checked_in_order':8436,
 'pending_status_prefix_count':len(pending),'not_pending_does_not_mean_admitted':True,
 'unprinted_label_count':sum(x['printed_label']=='not printed' for x in rows),
 'deterministic_progress_snapshot':{'columns':names,'bytes':len(snapshot),'sha256':hashlib.sha256(snapshot).hexdigest(),
   'status':'Computed in memory during the physical freeze; to be persisted after release against this exact inventory hash.'},
 'exact_status_or_label_deltas_since_review35':delta,'new_rows_since_review35':new,
 'decision':'MOVEMENT: IDX07309 now has a complete separate statement-only reproof, full root/exposed comparison, exact invariant controls, and a repaired finite-extension bridge. The independent proof and inherited field-preservation gap gates were open at review35 and are now closed. Public installation/build remain pending.',
 'distinct_progress':[{'target':'IDX-07309','gate':'Mathematical proof-content accepted with two distinct complete methods. Original-field transfer now retains the section, provides divisors over k before base change, and uses an explicit nonzero primitive projection coefficient.'}],
 'no_additional_count_for':['Surface and cover publication or metadata repair','Mechanical checker and typesetting','Archive source review, freeze, compression and packaging','Root first-draft real-model/rank-one reasoning not yet independently checked'],
 'remaining_main_gates':[
  'Chapter4 remains sole active forward chapter and unadmitted; printed pointed-fibration integration and precise metadata remain.',
  'Nine geometric concordance rows retain their distinct methods and structural/Tate/family obligations; rank-one membership and even-quaternionic-multiplicity model criterion are not settled by the broad all-ample sign result.',
  'Intrinsic projector/rational-envelope and mixed Lefschetz obligations, C4b Picard/Jacobian scope, universal-zero-cycle and associated bounds remain within current Chapter4 review.',
  'All later chapters and whole-tome referee/two final readings remain pending; original index, nonindexed results and all idea obligations remain preserved.'
 ],
 'evidence_identities':receipts,'consecutive_no_movement':0,'next_nominal_review_utc':'2026-12-07T02:15:00Z',
 'no_chapter_admission':True,'physical_writes_during_review':False,
 'ledger_scope':'Every current inventory record was reread by this actual program and every original index ID/order checked. The unresolved proof gates were reviewed from the retained current scope; no large truncated status dump is called a semantic full-text reading.'
}
print(json.dumps(result,indent=2))
