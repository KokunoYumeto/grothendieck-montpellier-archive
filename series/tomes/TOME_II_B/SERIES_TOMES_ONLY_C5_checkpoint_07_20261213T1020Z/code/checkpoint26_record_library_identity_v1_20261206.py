import datetime as dt,hashlib,json,os
from pathlib import Path
R=Path(__file__).resolve().parents[1]
p=Path('/tmp/tome_checkpoint26_v29_20261206T2050Z/TOME_II_B_checkpoint_26.zip')
raw=json.loads((R/'records/CHECKPOINT26_LIBRARY_SAVE_ACTUAL_20261206.json').read_text())
result=raw['result']['structuredContent']
assert result['status']=='succeeded' and result['file_size_bytes']==534199749
with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
assert h=='a232edcd585681b6235655b9ad437b6b98afd75d1fd7453d83b4c55467d42b31'
before={n:os.getxattr(p,n).decode() for n in os.listxattr(p)}
attrs={a['name']:a['value'] for a in result['xattrs']}
attrs['user.library-file-id']=result['library_file_id']
for n,v in attrs.items():
    assert n not in before or before[n]==v,(n,before.get(n),v)
    os.setxattr(p,n,v.encode())
after={n:os.getxattr(p,n).decode() for n in os.listxattr(p)}
assert all(after[n]==v for n,v in attrs.items())
with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
record={'verified_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'archive_path':str(p),'bytes':p.stat().st_size,'sha256':h,
 'library_file_id':result['library_file_id'],'file_id':result['file_id'],'version':result['current_version_number'],
 'actual_success_clock':raw['actual_success_clock'],'xattrs_before':before,'xattrs_after':after,
 'next_checkpoint_not_before_utc':'2026-12-06T22:03:06+00:00','snapshot_scope':'Save receipts postdate the sealed CP26 snapshot and are retained for CP27.'}
q=R/'records/CHECKPOINT26_LIBRARY_LOCAL_IDENTITY_VERIFIED_20261206.json'
with q.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
for n in ['REPORT.md','PROGRESS_LEDGER.md']:
    with (R/n).open('a') as f:f.write('\nCP26 durable save actually succeeded at21:18:06 UTC; its534,199,749 bytes and SHA256a232edcd585681b6235655b9ad437b6b98afd75d1fd7453d83b4c55467d42b31 remain exact. The returned identity/version attributes were installed and read back. The next checkpoint is not before22:03:06 UTC. No mathematical admission is inferred.\n')
print(json.dumps(record,indent=2))
