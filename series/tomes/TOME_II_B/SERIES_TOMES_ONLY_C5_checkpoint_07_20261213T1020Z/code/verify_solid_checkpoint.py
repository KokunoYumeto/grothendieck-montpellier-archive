"""Independently stream every direct and bundled member and compare its original SHA."""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone
import argparse,hashlib,json,tarfile,zipfile

def digest(f):
 h=hashlib.sha256();size=0
 for b in iter(lambda:f.read(1024*1024),b''):h.update(b);size+=len(b)
 return size,h.hexdigest()

p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
assert not a.output.exists()
with a.archive.open('rb') as f:archive_size,archive_sha=digest(f)
with zipfile.ZipFile(a.archive) as z:
 m=json.loads(z.read('TOME_II_B/PACKAGE_MANIFEST.json'));bundle=m['historical_asset_bundle']
 names=z.namelist();assert len(names)==len(set(names));assert not any(n.lower().endswith('.zip') for n in names)
 direct={r['path']:r for r in m['files'] if r['storage']=='zip_member'}
 historical={r['path']:r for r in m['files'] if r['storage']=='historical_asset_bundle'}
 expected={'TOME_II_B/'+n for n in direct}|{'TOME_II_B/PACKAGE_MANIFEST.json','TOME_II_B/'+bundle['path']}
 assert set(names)==expected
 for n,r in direct.items():
  with z.open('TOME_II_B/'+n) as f:result=digest(f)
  assert result==(r['bytes'],r['sha256']),n
 with z.open('TOME_II_B/'+bundle['path']) as f:result=digest(f)
 assert result==(bundle['bytes'],bundle['sha256'])
 seen=set()
 with z.open('TOME_II_B/'+bundle['path']) as f:
  with tarfile.open(fileobj=f,mode='r|xz') as tar:
   for member in tar:
    n=member.name;path=PurePosixPath(n)
    assert not path.is_absolute() and '..' not in path.parts
    assert member.isfile() and n in historical and n not in seen
    seen.add(n);r=historical[n];assert member.size==r['bytes']
    with tar.extractfile(member) as data:result=digest(data)
    assert result==(r['bytes'],r['sha256']),n
 assert seen==set(historical)
 assert len(direct)+len(historical)==len(m['files'])
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'archive':str(a.archive.resolve()),
 'bytes':archive_size,'sha256':archive_sha,'manifest_files':len(m['files']),
 'direct_files_verified':len(direct),'historical_files_verified':len(historical),
 'completion_status':m['completion_status'],'all_original_member_sizes_and_sha256':'passed',
 'outer_zip_crc':'passed by streaming every member to EOF','nested_checkpoint_zips':0,
 'unlisted_or_missing_members':0,'regular_historical_files_only':True,
 'method':'Independent ZIP and tar readers stream every original byte to a fresh SHA256, check exact names and sizes, and reject links or traversal paths.'}
with a.output.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
