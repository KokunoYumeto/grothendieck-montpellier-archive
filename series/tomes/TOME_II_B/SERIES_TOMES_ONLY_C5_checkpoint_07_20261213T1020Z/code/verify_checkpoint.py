"""Verify every archive member against the package manifest and its ZIP CRC."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import zipfile

parser=argparse.ArgumentParser()
parser.add_argument('archive',type=Path)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
assert not args.output.exists(), 'Refusing to overwrite an archive verification'
digest=hashlib.sha256()
with args.archive.open('rb') as f:
    for data in iter(lambda:f.read(1024*1024),b''):digest.update(data)
with zipfile.ZipFile(args.archive) as z:
    manifest=json.loads(z.read('TOME_II_B/PACKAGE_MANIFEST.json'))
    names=z.namelist()
    assert len(names)==len(set(names)), 'Duplicate ZIP members'
    expected={'TOME_II_B/'+row['path'] for row in manifest['files']}
    assert set(names)==expected|{'TOME_II_B/PACKAGE_MANIFEST.json'}
    assert not any(name.lower().endswith('.zip') for name in names)
    for row in manifest['files']:
        data=z.read('TOME_II_B/'+row['path'])  # read also validates the member CRC
        assert len(data)==row['bytes'], row['path']
        assert hashlib.sha256(data).hexdigest()==row['sha256'],row['path']
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),
        'archive':str(args.archive.resolve()),'bytes':args.archive.stat().st_size,
        'sha256':digest.hexdigest(),'manifest_files':len(manifest['files']),
        'completion_status':manifest['completion_status'],
        'crc_and_manifest_verification':'all passed',
        'nested_archives':0,'unlisted_or_missing_members':0}
args.output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
