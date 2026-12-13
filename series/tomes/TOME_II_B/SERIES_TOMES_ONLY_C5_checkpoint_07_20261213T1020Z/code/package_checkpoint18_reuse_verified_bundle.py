"""Finish the outstanding18 archive using its completed, independently verified asset bundle."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,lzma,tarfile,zipfile
root=Path(__file__).resolve().parents[1]
bundle_path=Path('/dev/shm/tome_ii_b_checkpoint18/TOME_II_B_checkpoint_18_historical_assets.tar.xz')
base=Path('/dev/shm/tome_ii_b_checkpoint18_retry');base.mkdir(exist_ok=True)
dest=base/'TOME_II_B_checkpoint_18.zip';assert not dest.exists()
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
source_hashes={sha(f):str(f) for tree in [root.parent/'source',root.parent/'source_updates/TOME_II_B_in_001/extracted'] for f in tree.rglob('*') if f.is_file()}
files=[];empty=[]
for f in sorted(root.rglob('*')):
 if not f.is_file() or '__pycache__' in f.parts:continue
 if f.suffix.lower()=='.zip':raise RuntimeError('Nested ZIP: '+str(f))
 if any(f.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk')):continue
 rel=str(f.relative_to(root));size=f.stat().st_size;h=sha(f)
 if not size:empty.append({'path':rel,'bytes':0,'sha256':h,'reason':'Empty generated work file represented completely by metadata and restored exactly.'});continue
 assert h not in source_hashes,'Unchanged source: '+rel
 files.append({'path':rel,'bytes':size,'sha256':h,'storage':'historical_asset_bundle' if rel.startswith(('records/layout/','records/history/')) else 'zip_member'})
historical={r['path']:r for r in files if r['storage']=='historical_asset_bundle'};seen=set()
with lzma.open(bundle_path,'rb') as decoded:
 with tarfile.open(fileobj=decoded,mode='r|') as t:
  for m in t:
   assert m.isfile() and m.name in historical and m.name not in seen;seen.add(m.name)
   r=historical[m.name];assert m.size==r['bytes'];h=hashlib.sha256();size=0
   with t.extractfile(m) as f:
    for b in iter(lambda:f.read(1024*1024),b''):h.update(b);size+=len(b)
   assert size==r['bytes'] and h.hexdigest()==r['sha256'],m.name
 # Exhaust the decompressor to check the complete XZ stream and footer.
 while decoded.read(1024*1024):pass
assert seen==set(historical),'Historical asset set differs from closed bundle'
bundle={'path':'records/HISTORICAL_ASSETS.tar.xz','bytes':bundle_path.stat().st_size,'sha256':sha(bundle_path),
 'files':len(historical),'original_bytes':sum(r['bytes'] for r in historical.values()),'compression':'Solid XZ/LZMA preset3; all original paths and member bytes retained',
 'prepackage_verification':'Every original member SHA256/size and complete XZ decompression including footer passed.'}
manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'source_root_required':True,'completion_status':(root/'REPORT.md').read_text().splitlines()[0],
 'checkpoint':18,'compression':'Direct current files use ZIP_DEFLATED level9; historical assets use the verified solid tar.xz stored in the same ZIP.',
 'snapshot_policy':'All three workers and root held the work tree paused during packaging, except disclosed root-only repairs. All final included members are checked before and after archive construction.',
 'restoration':'python code/restore_historical_assets.py after extracting the ZIP; current PDFs, chapters, masters and audit prose are immediately available.',
 'historical_asset_bundle':bundle,'empty_generated_auxiliaries_represented_by_metadata':empty,'files':files}
with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9,allowZip64=True) as z:
 for r in files:
  if r['storage']=='zip_member':
   assert sha(root/r['path'])==r['sha256'];z.write(root/r['path'],arcname='TOME_II_B/'+r['path'])
 z.write(bundle_path,arcname='TOME_II_B/'+bundle['path'],compress_type=zipfile.ZIP_STORED)
 z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
for r in files:assert sha(root/r['path'])==r['sha256'],'Frozen member changed: '+r['path']
result={'archive':str(dest),'bytes':dest.stat().st_size,'files':len(files),'sha256':sha(dest),'completion_status':manifest['completion_status'],
 'historical_asset_bundle':bundle,'within_library_limit':dest.stat().st_size<=536870912,'construction_completed_utc':datetime.now(timezone.utc).isoformat(),
 'prior_incomplete_zip':'/dev/shm/tome_ii_b_checkpoint18/TOME_II_B_checkpoint_18.zip retained unchanged; never uploaded'}
(base/'TOME_II_B_checkpoint_18_package_result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
