"""Exact source of the inline identity-recording program executed at 19:30:47 UTC.

Preserved after that actual execution; do not rerun against the existing exclusive receipt.
"""
import json,os,hashlib,datetime
from pathlib import Path
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
p=Path('/workspace/scratch/5bf771930fc0/checkpoint25_v26_20261206T1920Z/TOME_II_B_checkpoint_25.zip')
r=json.loads((root/'records/CHECKPOINT25_LIBRARY_SAVE_ACTUAL_20261206.json').read_text())
s=r['tool_result']['structuredContent']
attrs={x['name']:str(x['value']) for x in s['xattrs']}
attrs['user.library-file-id']=s['library_file_id']
attrs['user.library-file-version']=str(s['current_version_number'])
for k,v in attrs.items():
 try: existing=os.getxattr(p,k).decode()
 except OSError as e:
  if e.errno not in (61,93): raise
  existing=None
 if existing is not None and existing!=v: raise RuntimeError('Conflicting existing identity: '+k)
 os.setxattr(p,k,v.encode())
actual={k:os.getxattr(p,k).decode() for k in attrs}
assert actual==attrs
with p.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
assert digest==r['archive_sha256'] and p.stat().st_size==r['archive_bytes']
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
out={'actual_local_identity_verified_utc':now,'archive':str(p),'bytes':p.stat().st_size,'sha256':digest,'xattrs':actual,'library_file_id':s['library_file_id'],'backing_file_id':s['file_id'],'version':s['current_version_number'],'durable_save_success_observed_utc':r['success_observed_utc'],'next_checkpoint_not_before_utc':r['next_checkpoint_not_before_utc']}
q=root/'records/CHECKPOINT25_LIBRARY_LOCAL_IDENTITY_VERIFIED_20261206.json'
with q.open('x') as f: json.dump(out,f,indent=2);f.write('\n')
for q in (root/'REPORT.md',root/'PROGRESS_LEDGER.md'):
 with q.open('a') as f:
  f.write('\n\n### CP25 actual durable save\n\nSuccess was observed at 2026-12-06 19:29:53 UTC (one-second clock resolution): TOME_II_B_checkpoint_25.zip, 532,838,638 bytes, SHA-256 '+digest+'. The returned local identity/version attributes were applied and read back at '+now+'. The next checkpoint is not due before 20:14:53 UTC. The hourly mathematical review remains due at 20:15 UTC. Packaging does not change the review movement counter or Chapter 4 admission.\n')
print(json.dumps(out,indent=2))
