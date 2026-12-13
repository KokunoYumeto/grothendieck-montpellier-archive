"""Lossless ZIP-LZMA packaging of an immutable work snapshot, with source exclusion."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, zipfile

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()

def main():
 p=argparse.ArgumentParser()
 p.add_argument('snapshot',type=Path);p.add_argument('source',type=Path);p.add_argument('archive',type=Path)
 p.add_argument('--source-overlay',type=Path,action='append',default=[])
 p.add_argument('--checkpoint',type=int,required=True)
 a=p.parse_args();root=a.snapshot.resolve();dest=a.archive.resolve()
 assert not dest.exists(),'Never overwrite a checkpoint candidate'
 sources={sha(f):str(f) for tree in [a.source]+a.source_overlay for f in tree.rglob('*') if f.is_file()}
 files=[];empty=[]
 for f in sorted(root.rglob('*')):
  if not f.is_file() or '__pycache__' in f.parts:continue
  if f.suffix.lower()=='.zip':raise RuntimeError('Nested ZIP: '+str(f))
  if any(f.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk')):continue
  h=sha(f);rel=str(f.relative_to(root));size=f.stat().st_size
  if size==0 and f.name.endswith('.toc') and 'history' in f.parts:
   empty.append({'path':rel,'bytes':0,'sha256':h,'reason':'Empty generated failed-build auxiliary represented completely by metadata; recreate as an empty file.'});continue
  if h in sources:raise RuntimeError('Unchanged attached source: '+rel+' matches '+sources[h])
  files.append({'path':rel,'bytes':size,'sha256':h})
 manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'source_root_required':True,
  'completion_status':(root/'REPORT.md').read_text().splitlines()[0],
  'checkpoint':a.checkpoint,'compression':'ZIP_LZMA (method14); member bytes unchanged',
  'snapshot_policy':'Immutable copy of the complete current work, taken while writers were paused.',
  'empty_generated_auxiliaries_represented_by_metadata':empty,'files':files}
 dest.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_LZMA) as z:
  for i,r in enumerate(files):
   f=root/r['path'];assert sha(f)==r['sha256'],'Snapshot changed: '+r['path']
   z.write(f,arcname='TOME_II_B/'+r['path'])
   if i%500==0:print(json.dumps({'members_written':i,'total':len(files)}),flush=True)
  z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
 result={'archive':str(dest),'bytes':dest.stat().st_size,'files':len(files),'sha256':sha(dest),
  'completion_status':manifest['completion_status'],'compression':'ZIP_LZMA',
  'within_library_limit':dest.stat().st_size<=536870912}
 receipt=dest.with_name(dest.stem+'_package_result.json')
 with receipt.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':main()
