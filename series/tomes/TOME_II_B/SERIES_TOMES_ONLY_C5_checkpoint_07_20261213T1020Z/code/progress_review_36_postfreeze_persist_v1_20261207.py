"""Persist the actual read-only review after release; do not redate that review."""
from pathlib import Path
import csv,datetime,hashlib,io,json,os
R=Path(__file__).resolve().parents[1]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
release=R/'records/CHECKPOINT27_V31_ACTUAL_SIZE_FAILURE_20261207/FREEZE_RELEASE_AND_REJECTED_COUNT.json'
assert json.loads(release.read_bytes())['decision'].startswith('RELEASE_AFTER_ACTUAL_PRE_ZIP_SIZE_REJECTION;')
review=json.loads((R/'records/PROGRESS_REVIEW_36.json').read_bytes())
assert ident(R/'INVENTORY.tsv')==review['inventory']
csv.field_size_limit(100000000)
with (R/'INVENTORY.tsv').open(newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
buf=io.StringIO();names=review['deterministic_progress_snapshot']['columns']
w=csv.DictWriter(buf,fieldnames=names,delimiter='\t',lineterminator='\n');w.writeheader()
for row in rows:w.writerow({k:row[k] for k in names})
raw=buf.getvalue().encode();expected=review['deterministic_progress_snapshot']
assert len(raw)==expected['bytes'] and hashlib.sha256(raw).hexdigest()==expected['sha256']
p=R/'records/PROGRESS_STATE_36.tsv'
with p.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
note='\n\n## Actual progress review36 — '+review['actual_full_inventory_read_utc']+'\n\nWe reread all 9,783 current inventory records and verified every original index identifier in its original order. IDX-07309 now has a completed separate statement-only reproof, full root and exposed comparisons, exact invariant controls, and an explicit repair of the inherited finite-extension preservation gap. These mathematical gates were open at review35 and are now closed. The two complete methods are accepted as public proof content, while installation, final exact-statement metadata and the new dual build remain pending. The 8,584 statuses beginning with pending, the 8,631 unprinted labels and all other unresolved scopes remain explicit; neither count alone determines mathematical validity. Surface publication, mechanical checking and packaging are not counted again. Consecutive no-movement count:0. Chapter4 remains the sole active forward chapter and remains unadmitted. Next nominal review:2026-12-07T02:15:00Z. This review was actually performed read-only during the physical freeze and is persisted after its explicit release; its original time is not changed.\n'
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
before=[]
D=R/'records/PROGRESS_REVIEW_36_POSTFREEZE_PERSISTENCE';D.mkdir()
for name in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']:
 q=R/name;b=q.read_bytes();(D/(name+'.before')).write_bytes(b);before.append({'path':name,**ident(q)})
 with q.open('a') as f:f.write(note)
receipt={'actual_persisted_utc':now(),'original_actual_review_utc':review['actual_full_inventory_read_utc'],
 'review':ident(R/'records/PROGRESS_REVIEW_36.json'),'snapshot':ident(p),'document_before':before,
 'release':ident(release),'current_first_derivation':ident(R/'records/CH04_COMMON_REAL_MODEL_ROOT_FIRST_DERIVATION_V1_20261207.json'),
 'scope':'Persistence after release; no new proof acceptance, row promotion, or retiming of the read-only review.'}
with (D/'PERSISTENCE_RECEIPT.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
