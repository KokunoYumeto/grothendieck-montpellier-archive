"""Record a successful durable-save response and apply its local version metadata."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import json
import os

parser=argparse.ArgumentParser()
parser.add_argument('archive',type=Path)
parser.add_argument('response',type=Path)
parser.add_argument('verification',type=Path)
parser.add_argument('receipt',type=Path)
args=parser.parse_args()
assert not args.receipt.exists(), 'Refusing to overwrite save history'
data=json.loads(args.response.read_text())
verify=json.loads(args.verification.read_text())
assert data['status']=='succeeded'
assert data['file_size_bytes']==args.archive.stat().st_size==verify['bytes']
for attr in data.get('xattrs',[]):
    os.setxattr(args.archive,attr['name'],attr['value'].encode())
    assert os.getxattr(args.archive,attr['name']).decode()==attr['value']
os.setxattr(args.archive,'user.library-file-id',data['library_file_id'].encode())
assert os.getxattr(args.archive,'user.library-file-id').decode()==data['library_file_id']
data.update({k:verify[k] for k in ['sha256','manifest_files','crc_and_manifest_verification']})
data['saved_record_utc']=datetime.now(timezone.utc).isoformat()
args.receipt.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
