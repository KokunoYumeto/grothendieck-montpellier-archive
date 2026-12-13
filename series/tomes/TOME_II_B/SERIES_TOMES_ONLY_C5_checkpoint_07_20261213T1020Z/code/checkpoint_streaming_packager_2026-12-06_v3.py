"""Stream a full frozen checkpoint without temporary duplicate snapshots/bundles.

Workers and builds must be paused. Every included byte is hashed before and
after construction; a changed file prevents publication. Earlier ZIPs are
never opened for writing, replaced, renamed, or nested.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,io,json,lzma,tarfile,zipfile

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
class CountedSink:
    def __init__(self,target):
        self.target=target;self.digest=hashlib.sha256();self.count=0
    def write(self,data):
        n=self.target.write(data)
        assert n==len(data)
        self.digest.update(data);self.count+=n
        return n
    def flush(self): self.target.flush()
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path);ap.add_argument('source',type=Path)
    ap.add_argument('archive',type=Path);ap.add_argument('--checkpoint',type=int,required=True)
    ap.add_argument('--source-overlay',type=Path,action='append',default=[])
    a=ap.parse_args();root=a.root.resolve();dest=a.archive.resolve()
    assert root.name=='TOME_II_B'
    assert root not in dest.parents, 'Archive must be outside the frozen deliverable tree'
    assert dest.name==f'TOME_II_B_checkpoint_{a.checkpoint:02d}.zip', 'Checkpoint/name mismatch'
    assert not (root/'PACKAGE_MANIFEST.json').exists(), 'Existing manifest must be reviewed before packaging; duplicate ZIP members are forbidden'
    dest.parent.mkdir(parents=True,exist_ok=True)
    assert not dest.exists()
    started=datetime.now(timezone.utc).isoformat()
    source_hashes=set()
    for tree in [a.source]+a.source_overlay:
        for p in tree.rglob('*'):
            if p.is_file():source_hashes.add(sha(p))
    files=[];empty=[]
    for p in sorted(root.rglob('*')):
        assert not p.is_symlink(),'Deliverable symlink: '+str(p)
        if not p.is_file() or '__pycache__' in p.parts:continue
        if any(p.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk')):continue
        assert p.suffix.lower()!='.zip','Nested ZIP: '+str(p)
        rel=str(p.relative_to(root));size=p.stat().st_size;h=sha(p)
        if size==0:
            empty.append({'path':rel,'bytes':0,'sha256':h,'reason':'Empty generated work file retained exactly by restoration metadata.'})
            continue
        assert h not in source_hashes,'Unchanged supplied source: '+rel
        files.append({'path':rel,'bytes':size,'sha256':h,
          'storage':'historical_asset_bundle' if rel.startswith(('records/layout/','records/history/')) else 'zip_member'})
    historical=[r for r in files if r['storage']=='historical_asset_bundle']
    direct=[r for r in files if r['storage']=='zip_member']
    job={'prepared_utc':datetime.now(timezone.utc).isoformat(),'snapshot':str(root),
         'snapshot_mode':'frozen working tree, streamed; pre/post hashes verify every included file',
         'checkpoint':a.checkpoint,'files':files,'empty':empty,
         'completion_status':(root/'REPORT.md').read_text().splitlines()[0],
         'attached_source_hashes_checked':len(source_hashes)}
    jobpath=dest.with_name(dest.stem+'_job.json')
    with jobpath.open('x') as f:json.dump(job,f,indent=2);f.write('\n')
    assert job['completion_status']=='INCOMPLETE'
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9,allowZip64=True) as z:
        for r in direct:
            p=root/r['path'];assert sha(p)==r['sha256']
            z.write(p,arcname='TOME_II_B/'+r['path'])
        info=zipfile.ZipInfo('TOME_II_B/records/HISTORICAL_ASSETS.tar.xz')
        info.compress_type=zipfile.ZIP_STORED;info.external_attr=0o644<<16
        with z.open(info,'w',force_zip64=True) as raw:
            sink=CountedSink(raw)
            with lzma.LZMAFile(sink,'w',preset=6) as compressed:
                with tarfile.open(fileobj=compressed,mode='w|',format=tarfile.PAX_FORMAT) as tar:
                    for i,r in enumerate(sorted(historical,key=lambda x:(Path(x['path']).suffix,x['sha256'],x['path'])),1):
                        p=root/r['path'];assert sha(p)==r['sha256'] and p.stat().st_size==r['bytes']
                        member=tarfile.TarInfo(r['path']);member.size=r['bytes'];member.mode=0o644;member.mtime=0
                        with p.open('rb') as data:tar.addfile(member,data)
                        if i%250==0:print(json.dumps({'phase':'historical bundle','encoded':i,'total':len(historical)}),flush=True)
            bundle={'closed_utc':datetime.now(timezone.utc).isoformat(),
                    'path':'records/HISTORICAL_ASSETS.tar.xz','bytes':sink.count,
                    'sha256':sink.digest.hexdigest(),'files':len(historical),
                    'original_bytes':sum(r['bytes'] for r in historical),
                    'compression':'Solid XZ/LZMA preset6 streamed directly into the complete ZIP; every original path and byte retained'}
        manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'source_root_required':True,
          'checkpoint':a.checkpoint,'completion_status':job['completion_status'],
          'compression':'Current work: ZIP_DEFLATED9. Historical renders and build copies: one lossless solid tar.xz, ZIP_STORED.',
          'snapshot_policy':'Workers/builds paused; full frozen-tree census, per-member prehash and complete posthash. No separate RAM snapshot or intermediate compressed bundle is required.',
          'restoration':'python code/restore_historical_assets.py after extracting the ZIP; current PDFs, chapters, masters and audit prose are immediately available.',
          'historical_asset_bundle':bundle,'empty_generated_auxiliaries_represented_by_metadata':empty,'files':files}
        z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
    for r in files:
        p=root/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],'Frozen tree changed: '+r['path']
    for r in empty:assert (root/r['path']).is_file() and (root/r['path']).stat().st_size==0
    # File-set stability is also checked; a newly written artifact cannot vanish silently.
    finalpaths={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not any(p.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk'))}
    assert finalpaths=={r['path'] for r in files+empty},'Frozen file set changed'
    result={'construction_started_utc':started,'construction_completed_utc':datetime.now(timezone.utc).isoformat(),
      'archive':str(dest),'bytes':dest.stat().st_size,'sha256':sha(dest),'files':len(files),
      'completion_status':job['completion_status'],'historical_asset_bundle':bundle,
      'within_library_limit':dest.stat().st_size<=536870912,
      'all_frozen_file_sizes_and_hashes_rechecked':True,'frozen_file_set_rechecked':True}
    with dest.with_name(dest.stem+'_bundle_result.json').open('x') as f:json.dump(bundle,f,indent=2);f.write('\n')
    with dest.with_name(dest.stem+'_package_result.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps(result,indent=2),flush=True)
if __name__=='__main__':main()
