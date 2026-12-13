"""Record the one successful, independently verified checkpoint-18 save."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, json, os, shutil
R=Path(__file__).resolve().parents[1]
P=Path('/dev/shm/tome_ii_b_checkpoint18_rebuilt_20261206')
archive=P/'TOME_II_B_checkpoint_18.zip'
response=json.loads((R/'records/TOME_II_B_checkpoint_18_library_response.json').read_text())
s=response['structuredContent']
assert s['status']=='succeeded' and s['file_size_bytes']==archive.stat().st_size
verification=json.loads((P/'TOME_II_B_checkpoint_18_verification.json').read_text())
assert verification['sha256']=='78d61b766e740f97944464f63b4bc06f623e5e6eefaef60312f74642f25075de'
h=hashlib.sha256()
with archive.open('rb') as f:
    for b in iter(lambda:f.read(4*1024*1024),b''): h.update(b)
assert h.hexdigest()==verification['sha256']
attrs=s['xattrs']+[{'name':'user.library-file-id','value':s['library_file_id']}]
for a in attrs:
    os.setxattr(archive,a['name'],a['value'].encode())
    assert os.getxattr(archive,a['name']).decode()==a['value']
copied=[]
for src in sorted(P.glob('*.json')):
    if src.name.startswith('TOME_II_B_checkpoint_18'):
        dest=R/'records'/src.name
        data=src.read_bytes()
        if dest.exists(): assert dest.read_bytes()==data
        else: dest.write_bytes(data)
        copied.append({'path':str(dest.relative_to(R)),'bytes':len(data),
                       'sha256':hashlib.sha256(data).hexdigest()})
observed=datetime.fromisoformat('2026-12-06T02:30:53+00:00')
record={'successful_save_observed_utc':observed.isoformat(),
        'receipt_written_utc':datetime.now(timezone.utc).isoformat(),
        'archive':str(archive),'bytes':archive.stat().st_size,
        'sha256':h.hexdigest(),'library_file_id':s['library_file_id'],
        'file_id':s['file_id'],'xattrs_verified':attrs,
        'copied_receipts':copied,
        'next_checkpoint_not_before_utc':(observed+timedelta(minutes=45)).isoformat(),
        'server_completion_timestamp':'Not returned; observed time is used conservatively.',
        'completion_status':'INCOMPLETE','save_attempts':1}
dest=R/'records/TOME_II_B_checkpoint_18_save_receipt.json'
assert not dest.exists()
dest.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
