"""Retain only exact small textual measurement receipts, never encoded stdout."""
from pathlib import Path
import datetime,hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
S=Path('/tmp/tome_checkpoint27_fresh8_continuation_measurement_v1_20261207')
D=R/'records/CHECKPOINT27_FRESH8_MEASUREMENT_ROOT_REVIEW_V1_20261207/runtime'
assert not D.exists()
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
a=json.loads((S/'SMALL_METADATA_RETENTION_ALLOWLIST.json').read_text())
rows=a['files'];assert all(x['path']!='encode_fresh8/stdout.txt' for x in rows)
for row in rows:
 p=S/row['path'];assert p.stat().st_size<=128*1024;p.read_text()
 assert ident(p)=={k:row[k] for k in ('bytes','sha256')}
D.mkdir()
for name in [x['path'] for x in rows]+['SMALL_METADATA_RETENTION_ALLOWLIST.json']:
 p=S/name;q=D/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 assert ident(p)==ident(q)
result=json.loads((D/'COMPLETE_FRESH8_MEASUREMENT.json').read_text())
assert result['candidate']['bytes']==12115652 and result['headroom_before_new_production_metadata']==4456865
receipt={'actual_retained_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'retained_files':len(rows)+1,
 'binary_candidate_not_copied':True,'actual_candidate':result['candidate'],
 'qualification':'Complete fixed-input measurement and decode only; production schema, new input size, full and cold verification remain pending.'}
(D/'RETENTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
