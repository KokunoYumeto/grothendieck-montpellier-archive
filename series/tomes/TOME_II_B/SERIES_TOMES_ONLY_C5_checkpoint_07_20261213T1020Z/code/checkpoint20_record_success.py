"""Record the one successful, independently verified checkpoint-20 save."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, json, os

root=Path(__file__).resolve().parents[1]
stage=Path('/dev/shm/tome_ii_b_checkpoint20_preset9_20261206')
archive=stage/'TOME_II_B_checkpoint_20.zip'
response=json.loads((root/'records/TOME_II_B_checkpoint_20_library_response.json').read_text())
s=response['structuredContent']
assert s['status']=='succeeded' and s['file_size_bytes']==archive.stat().st_size==503536370
verification=json.loads((stage/'TOME_II_B_checkpoint_20_verification.json').read_text())
assert verification['sha256']=='7c32d5551ebcf54d709dafc17b3556e2a9a72f1331d8f8bc62955b71789e2017'
h=hashlib.sha256()
with archive.open('rb') as f:
    for data in iter(lambda:f.read(4*1024*1024),b''):h.update(data)
assert h.hexdigest()==verification['sha256']
attrs=s['xattrs']+[{'name':'user.library-file-id','value':s['library_file_id']}]
for a in attrs:
    if a['name'] in os.listxattr(archive):
        assert os.getxattr(archive,a['name']).decode()==a['value']
    os.setxattr(archive,a['name'],a['value'].encode())
    assert os.getxattr(archive,a['name']).decode()==a['value']
copied=[]
for p in sorted(stage.glob('TOME_II_B_checkpoint_20_*.json')):
    q=root/'records'/p.name;data=p.read_bytes()
    if q.exists():assert q.read_bytes()==data
    else:q.write_bytes(data)
    copied.append({'path':str(q.relative_to(root)),'bytes':len(data),
                   'sha256':hashlib.sha256(data).hexdigest()})
observed=datetime.now(timezone.utc)
receipt={'successful_save_observed_utc':observed.isoformat(),
         'server_completion_timestamp':'Not returned. This later receipt time is used conservatively for the next checkpoint.',
         'archive':str(archive),'bytes':archive.stat().st_size,'sha256':h.hexdigest(),
         'library_file_id':s['library_file_id'],'file_id':s['file_id'],
         'xattrs_verified':attrs,'copied_receipts':copied,
         'next_checkpoint_not_before_utc':(observed+timedelta(minutes=45)).isoformat(),
         'completion_status':'INCOMPLETE','save_attempts':1,
         'earlier_candidate':'Preserved immutable and unsaved in its separate staging directory; never nested.'}
out=root/'records/TOME_II_B_checkpoint_20_save_receipt.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n')
with (root/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## {observed.isoformat()} - Checkpoint 20 saved once\n\nThe complete independently verified ZIP was saved successfully once. It contains 4,794 nonempty deliverable files and metadata restoring 56 empty generated files, with no omitted or unlisted member and no nested checkpoint ZIP. Every original member, outer CRC and full XZ footer passed verification. The exact archive and persistent identity are in records/TOME_II_B_checkpoint_20_save_receipt.json. Work has resumed. The next checkpoint must not precede {receipt["next_checkpoint_not_before_utc"]}; the next substantive review remains 07:15 UTC. The tome is INCOMPLETE.\n')
print(json.dumps(receipt,indent=2))
