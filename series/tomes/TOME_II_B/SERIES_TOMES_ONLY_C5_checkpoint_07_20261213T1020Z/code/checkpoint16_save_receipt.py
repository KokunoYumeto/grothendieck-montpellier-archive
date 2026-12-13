"""Record the already successful CP16 save and returned xattrs; never uploads."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import json, os

base = Path('/dev/shm/tome_ii_b_checkpoints')
root = Path(__file__).resolve().parents[1]
stem = 'TOME_II_B_checkpoint_16'
result = json.loads((base / (stem + '_library_response.json')).read_text())
saved = result['structuredContent']
assert saved['status'] == 'succeeded'
archive = base / (stem + '.zip')
assert archive.stat().st_size == saved['file_size_bytes'] == 527152547
for attr in saved.get('xattrs', []):
    os.setxattr(archive, attr['name'], attr['value'].encode())
os.setxattr(archive, 'user.library-file-id', saved['library_file_id'].encode())
attrs = {n: os.getxattr(archive, n).decode() for n in os.listxattr(archive) if n.startswith('user.library')}
now = datetime.now(timezone.utc)
receipt = {'saved_response_recorded_at_utc': now.isoformat(), 'archive': str(archive),
           'bytes': saved['file_size_bytes'],
           'sha256': '013ed3c09f6967a61e7fbbfb9fc1fcaff1ebdb281f9668d16b88582d1186a89a',
           'library_file_id': saved['library_file_id'], 'file_id': saved['file_id'],
           'xattrs_verified': attrs,
           'next_checkpoint_not_before_utc': (now + timedelta(minutes=45)).isoformat(),
           'status': 'INCOMPLETE; continuing work',
           'note': 'Successful save was observed before this receipt; no duplicate upload was made.'}
with (base / (stem + '_save_receipt.json')).open('x') as f:
    json.dump(receipt, f, indent=2); f.write('\n')
for suffix in ['package_result', 'verification', 'library_response', 'save_receipt']:
    src = base / (stem + '_' + suffix + '.json')
    with (root / 'records' / src.name).open('xb') as f: f.write(src.read_bytes())
print(json.dumps(receipt, indent=2))
