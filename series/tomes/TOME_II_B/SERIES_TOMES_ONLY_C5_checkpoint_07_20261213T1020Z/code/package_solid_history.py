"""One ZIP with all original work, using solid lossless historical-asset storage."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json,lzma,tarfile,zipfile

def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()

def main():
 p=argparse.ArgumentParser();p.add_argument('snapshot',type=Path);p.add_argument('source',type=Path);p.add_argument('archive',type=Path)
 p.add_argument('--source-overlay',type=Path,action='append',default=[]);p.add_argument('--checkpoint',type=int,required=True)
 a=p.parse_args();root=a.snapshot.resolve();dest=a.archive.resolve();assert not dest.exists()
 source_hashes={sha(f):str(f) for tree in [a.source]+a.source_overlay for f in tree.rglob('*') if f.is_file()}
 files=[];empty=[]
 for f in sorted(root.rglob('*')):
  if not f.is_file() or '__pycache__' in f.parts:continue
  if f.suffix.lower()=='.zip':raise RuntimeError('Nested checkpoint ZIP: '+str(f))
  if any(f.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk')):continue
  rel=str(f.relative_to(root));h=sha(f);size=f.stat().st_size
  if size==0:
   empty.append({'path':rel,'bytes':0,'sha256':h,'reason':'Empty generated work file is fully represented by metadata and restored by the supplied program; no source content is copied.'});continue
  if h in source_hashes:raise RuntimeError('Unchanged attached source: '+rel+' matches '+source_hashes[h])
  storage='historical_asset_bundle' if rel.startswith(('records/layout/','records/history/')) else 'zip_member'
  files.append({'path':rel,'bytes':size,'sha256':h,'storage':storage})
 dest.parent.mkdir(parents=True,exist_ok=True)
 bundle_path=dest.with_name(dest.stem+'_historical_assets.tar.xz');assert not bundle_path.exists()
 historical=[r for r in files if r['storage']=='historical_asset_bundle']
 # Equal byte streams are adjacent; solid LZMA can share their dictionaries.
 ordered=sorted(historical,key=lambda r:(Path(r['path']).suffix,r['sha256'],r['path']))
 with bundle_path.open('xb') as raw:
  with lzma.LZMAFile(raw,'w',preset=3) as compressed:
   with tarfile.open(fileobj=compressed,mode='w|',format=tarfile.PAX_FORMAT) as tar:
    for i,r in enumerate(ordered):
     f=root/r['path'];assert sha(f)==r['sha256'],'Snapshot changed: '+r['path']
     member=tarfile.TarInfo(r['path']);member.size=r['bytes'];member.mode=0o644;member.mtime=0
     with f.open('rb') as data:tar.addfile(member,data)
     if i%250==0:print(json.dumps({'historical_files_encoded':i,'total':len(ordered)}),flush=True)
 bundle={'path':'records/HISTORICAL_ASSETS.tar.xz','bytes':bundle_path.stat().st_size,'sha256':sha(bundle_path),
  'files':len(historical),'original_bytes':sum(r['bytes'] for r in historical),'compression':'tar with regular-file members; solid XZ/LZMA preset3; every member byte unchanged'}
 manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'source_root_required':True,
  'completion_status':(root/'REPORT.md').read_text().splitlines()[0],'checkpoint':a.checkpoint,
  'compression':'Direct current work uses ZIP_LZMA; historical layout/build assets use one solid lossless tar.xz inside the same ZIP.',
  'snapshot_policy':'Complete paused working tree; every original member listed with original path, size and SHA256, checked before and after archive construction. Writers remain paused until construction completes.',
  'restoration':'python code/restore_historical_assets.py after extracting the ZIP; current PDFs, chapters, masters and audit prose are immediately available.',
  'historical_asset_bundle':bundle,'empty_generated_auxiliaries_represented_by_metadata':empty,'files':files}
 with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_LZMA) as z:
  for r in files:
   if r['storage']!='zip_member':continue
   f=root/r['path'];assert sha(f)==r['sha256'],'Snapshot changed: '+r['path']
   z.write(f,arcname='TOME_II_B/'+r['path'])
  z.write(bundle_path,arcname='TOME_II_B/'+bundle['path'],compress_type=zipfile.ZIP_STORED)
  z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
 for r in files:assert sha(root/r['path'])==r['sha256'],'Frozen member changed during packaging: '+r['path']
 result={'archive':str(dest),'bytes':dest.stat().st_size,'files':len(files),'sha256':sha(dest),
  'completion_status':manifest['completion_status'],'historical_asset_bundle':bundle,
  'within_library_limit':dest.stat().st_size<=536870912}
 with dest.with_name(dest.stem+'_package_result.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':main()
