"""Record the already observed successful17 save; this program never uploads."""
from datetime import datetime,timezone,timedelta
from pathlib import Path
import json,os

root=Path(__file__).resolve().parents[1]
base=Path('/dev/shm/tome_ii_b_checkpoint17_retry');stem='TOME_II_B_checkpoint_17'
out=root/'records'/f'{stem}_save_receipt.json';assert not out.exists()
r=json.loads((root/'records'/f'{stem}_library_response.json').read_text())['structuredContent']
assert r['status']=='succeeded' and r['file_size_bytes']==499272185
p=base/f'{stem}.zip';assert p.stat().st_size==499272185
for a in r.get('xattrs',[]):os.setxattr(p,a['name'],a['value'].encode())
os.setxattr(p,'user.library-file-id',r['library_file_id'].encode())
attrs={n:os.getxattr(p,n).decode() for n in os.listxattr(p) if n.startswith('user.library')}
now=datetime.now(timezone.utc)
record={'saved_response_recorded_at_utc':now.isoformat(),'archive':str(p),
 'bytes':499272185,'sha256':'fb956aa07f598de5689ffcfe35f76c72e0362d49d4591a0cd6c05679094d47a7',
 'library_file_id':r['library_file_id'],'file_id':r['file_id'],'xattrs_verified':attrs,
 'next_checkpoint_not_before_utc':(now+timedelta(minutes=45)).isoformat(),
 'status':'INCOMPLETE; continuing work','compression':'ZIP_LZMA',
 'snapshot_at_utc':'2026-12-06T00:24:25.961873+00:00','manifest_files':3510,
 'initial_failed_candidate':'records/TOME_II_B_checkpoint_17_initial_upload_failure.json',
 'retry_decision':'records/CHECKPOINT_17_RETRY_DECISION.json',
 'note':'One successful save of outstanding scheduled17. Earlier rejected candidate was never uploaded. No duplicate successful upload.'}
with out.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
for suffix in ('package_result','verification'):
 src=base/f'{stem}_{suffix}.json'
 with (root/'records'/src.name).open('xb') as f:f.write(src.read_bytes())
with (root/'records/CHECKPOINT_17_RETRY_SNAPSHOT_COMPLETED.json').open('xb') as f:f.write((base/'snapshot_completed.json').read_bytes())
print(json.dumps(record,indent=2))
