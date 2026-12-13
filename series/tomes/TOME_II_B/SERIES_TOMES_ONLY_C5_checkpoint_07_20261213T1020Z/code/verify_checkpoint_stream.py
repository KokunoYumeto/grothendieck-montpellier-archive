"""Bounded-memory verification of every ZIP member, size, SHA and CRC."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, zipfile
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
assert not a.output.exists(),'Refusing to overwrite an archive verification'
digest=hashlib.sha256()
with a.archive.open('rb') as f:
 for b in iter(lambda:f.read(1024*1024),b''):digest.update(b)
with zipfile.ZipFile(a.archive) as z:
 manifest=json.loads(z.read('TOME_II_B/PACKAGE_MANIFEST.json'))
 names=z.namelist();assert len(names)==len(set(names))
 expected={'TOME_II_B/'+r['path'] for r in manifest['files']}
 assert set(names)==expected|{'TOME_II_B/PACKAGE_MANIFEST.json'}
 assert not any(n.lower().endswith('.zip') for n in names)
 for r in manifest['files']:
  h=hashlib.sha256();size=0
  with z.open('TOME_II_B/'+r['path']) as f:
   for b in iter(lambda:f.read(1024*1024),b''):h.update(b);size+=len(b)
  assert size==r['bytes'],r['path']
  assert h.hexdigest()==r['sha256'],r['path']
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'archive':str(a.archive.resolve()),
 'bytes':a.archive.stat().st_size,'sha256':digest.hexdigest(),'manifest_files':len(manifest['files']),
 'completion_status':manifest['completion_status'],'crc_and_manifest_verification':'all passed',
 'nested_archives':0,'unlisted_or_missing_members':0,'method':'Every member streamed to EOF in1MiB chunks; ZIP reader checks CRC; independent SHA256 and size compared to manifest.'}
a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
