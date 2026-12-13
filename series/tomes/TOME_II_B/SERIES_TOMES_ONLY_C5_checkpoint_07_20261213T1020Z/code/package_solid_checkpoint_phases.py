"""Package a complete immutable snapshot in separate, bounded-memory phases."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json,lzma,tarfile,zipfile

def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()

def save(path,data):
 with path.open('x') as f:json.dump(data,f,indent=2);f.write('\n')

def eligible(root):
 for p in sorted(root.rglob('*')):
  assert not p.is_symlink(),'Snapshot symlink: '+str(p)
  if not p.is_file() or '__pycache__' in p.parts:continue
  if any(p.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk')):continue
  assert p.suffix.lower()!='.zip','Nested checkpoint ZIP: '+str(p)
  yield p

def main():
 p=argparse.ArgumentParser()
 p.add_argument('phase',choices=['prepare','bundle','archive'])
 p.add_argument('snapshot',type=Path);p.add_argument('source',type=Path)
 p.add_argument('archive',type=Path)
 p.add_argument('--source-overlay',type=Path,action='append',default=[])
 p.add_argument('--checkpoint',type=int,required=True)
 a=p.parse_args();root=a.snapshot.resolve();dest=a.archive.resolve()
 dest.parent.mkdir(parents=True,exist_ok=True)
 jobpath=dest.with_name(dest.stem+'_job.json')
 bundlepath=dest.with_name(dest.stem+'_historical_assets.tar.xz')
 bundlereceipt=dest.with_name(dest.stem+'_bundle_result.json')
 if a.phase=='prepare':
  assert not jobpath.exists() and not dest.exists() and not bundlepath.exists()
  source_hashes={sha(f):str(f) for tree in [a.source]+a.source_overlay for f in tree.rglob('*') if f.is_file()}
  files=[];empty=[]
  for f in eligible(root):
   rel=str(f.relative_to(root));size=f.stat().st_size;h=sha(f)
   if not size:
    empty.append({'path':rel,'bytes':0,'sha256':h,'reason':'Empty generated work file represented completely by metadata and restored exactly.'})
    continue
   assert h not in source_hashes,'Unchanged attached source: '+rel
   files.append({'path':rel,'bytes':size,'sha256':h,'storage':'historical_asset_bundle' if rel.startswith(('records/layout/','records/history/')) else 'zip_member'})
  job={'prepared_utc':datetime.now(timezone.utc).isoformat(),'snapshot':str(root),
       'checkpoint':a.checkpoint,'files':files,'empty':empty,
       'completion_status':(root/'REPORT.md').read_text().splitlines()[0],
       'attached_source_hashes_checked':len(source_hashes)}
  save(jobpath,job)
  print(json.dumps({'phase':'prepare','files':len(files),'empty_files':len(empty),'original_bytes':sum(r['bytes'] for r in files),'job_sha256':sha(jobpath)}),flush=True)
  return
 job=json.loads(jobpath.read_text())
 assert job['snapshot']==str(root) and job['checkpoint']==a.checkpoint
 files=job['files'];historical=[r for r in files if r['storage']=='historical_asset_bundle']
 if a.phase=='bundle':
  assert not bundlepath.exists() and not bundlereceipt.exists()
  ordered=sorted(historical,key=lambda r:(Path(r['path']).suffix,r['sha256'],r['path']))
  with bundlepath.open('xb') as raw:
   with lzma.LZMAFile(raw,'w',preset=3) as compressed:
    with tarfile.open(fileobj=compressed,mode='w|',format=tarfile.PAX_FORMAT) as tar:
     for i,r in enumerate(ordered,1):
      f=root/r['path'];assert sha(f)==r['sha256'] and f.stat().st_size==r['bytes']
      member=tarfile.TarInfo(r['path']);member.size=r['bytes'];member.mode=0o644;member.mtime=0
      with f.open('rb') as data:tar.addfile(member,data)
      if i%250==0:print(json.dumps({'phase':'bundle','files_encoded':i,'total':len(ordered)}),flush=True)
  result={'closed_utc':datetime.now(timezone.utc).isoformat(),'path':'records/HISTORICAL_ASSETS.tar.xz',
          'bytes':bundlepath.stat().st_size,'sha256':sha(bundlepath),'files':len(historical),
          'original_bytes':sum(r['bytes'] for r in historical),
          'compression':'Solid XZ/LZMA preset3; all original paths and member bytes retained'}
  save(bundlereceipt,result);print(json.dumps(result,indent=2),flush=True);return
 assert not dest.exists()
 bundle=json.loads(bundlereceipt.read_text())
 assert bundlepath.stat().st_size==bundle['bytes'] and sha(bundlepath)==bundle['sha256']
 manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'source_root_required':True,
           'checkpoint':a.checkpoint,'completion_status':job['completion_status'],
           'compression':'Direct current work uses ZIP_DEFLATED level9. Historical assets use one lossless solid tar.xz stored in the same ZIP.',
           'snapshot_policy':'Complete immutable copy of the working tree; every original path, byte count and SHA256 retained. Each included member is checked against the copy before and after archive construction.',
           'restoration':'python code/restore_historical_assets.py after extracting the ZIP; current PDFs, chapters, masters and audit prose are immediately available.',
           'historical_asset_bundle':bundle,'empty_generated_auxiliaries_represented_by_metadata':job['empty'],'files':files}
 with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9,allowZip64=True) as z:
  for r in files:
   if r['storage']=='zip_member':
    f=root/r['path'];assert sha(f)==r['sha256'];z.write(f,arcname='TOME_II_B/'+r['path'])
  z.write(bundlepath,arcname='TOME_II_B/'+bundle['path'],compress_type=zipfile.ZIP_STORED)
  z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
 for r in files:assert sha(root/r['path'])==r['sha256'],'Immutable snapshot changed: '+r['path']
 result={'construction_completed_utc':datetime.now(timezone.utc).isoformat(),'archive':str(dest),
         'bytes':dest.stat().st_size,'sha256':sha(dest),'files':len(files),
         'completion_status':manifest['completion_status'],'historical_asset_bundle':bundle,
         'within_library_limit':dest.stat().st_size<=536870912}
 save(dest.with_name(dest.stem+'_package_result.json'),result)
 print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':main()
