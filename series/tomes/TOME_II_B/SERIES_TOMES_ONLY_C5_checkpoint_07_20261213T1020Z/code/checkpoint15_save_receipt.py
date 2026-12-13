"""Record the already successful CP15 upload; never uploads or overwrites."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import json, os, shutil, hashlib
base=Path('/tmp/tome_ii_b_checkpoints')
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
stem='TOME_II_B_checkpoint_15'
r=json.loads((base/(stem+'_library_response.json')).read_text())
s=r['structuredContent']
assert s['status']=='succeeded'
archive=base/(stem+'.zip')
assert archive.stat().st_size==s['file_size_bytes']==505515828
for a in s.get('xattrs',[]): os.setxattr(archive,a['name'],a['value'].encode())
os.setxattr(archive,'user.library-file-id',s['library_file_id'].encode())
attrs={n:os.getxattr(archive,n).decode() for n in os.listxattr(archive) if n.startswith('user.library')}
now=datetime.now(timezone.utc)
receipt={'saved_response_recorded_at_utc':now.isoformat(),'archive':str(archive),'bytes':s['file_size_bytes'],'sha256':'c34a1602d8e72224a8f5d93e7f8169d5ffd39231ce4c79d04caf29a5379fe10d','library_file_id':s['library_file_id'],'file_id':s['file_id'],'xattrs_verified':attrs,'next_checkpoint_not_before_utc':(now+timedelta(minutes=45)).isoformat(),'status':'INCOMPLETE; continuing work','note':'Successful save was observed before this receipt; no second upload was made.'}
with (base/(stem+'_save_receipt.json')).open('x') as f: json.dump(receipt,f,indent=2);f.write('\n')
for suffix in ['package_result','verification','library_response','save_receipt']:
 src=base/(stem+'_'+suffix+'.json');dst=root/'records'/src.name
 with dst.open('xb') as f:f.write(src.read_bytes())
print(json.dumps(receipt,indent=2))
