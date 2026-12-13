"""Repack the complete frozen tree, reusing its byte-verified historical stream.

The first candidate is immutable. Per-file standard ZIP/LZMA replaces DEFLATE
for direct files; every historical and current byte remains represented.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, zipfile

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path)
    ap.add_argument('source',type=Path)
    ap.add_argument('prior',type=Path)
    ap.add_argument('archive',type=Path)
    ap.add_argument('--source-overlay',type=Path,action='append',default=[])
    a=ap.parse_args();root=a.root.resolve();dest=a.archive.resolve();prior=a.prior.resolve()
    assert root.name=='TOME_II_B' and root not in dest.parents
    assert prior!=dest and not dest.exists()
    assert dest.name=='TOME_II_B_checkpoint_19.zip'
    assert not (root/'PACKAGE_MANIFEST.json').exists()
    expected_prior='5a96d4898675999c054e715abb25876afed76fb37b4486d4744cd3a5aa01612c'
    assert sha(prior)==expected_prior
    dest.parent.mkdir(parents=True,exist_ok=True)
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
    historical={r['path']:r for r in files if r['storage']=='historical_asset_bundle'}
    direct=[r for r in files if r['storage']=='zip_member']
    job={'prepared_utc':datetime.now(timezone.utc).isoformat(),'snapshot':str(root),
         'snapshot_mode':'frozen working tree, streamed; pre/post hashes verify every included file',
         'checkpoint':19,'files':files,'empty':empty,
         'completion_status':(root/'REPORT.md').read_text().splitlines()[0],
         'attached_source_hashes_checked':len(source_hashes),
         'prior_candidate':str(prior),'prior_candidate_sha256':expected_prior}
    assert job['completion_status']=='INCOMPLETE'
    with dest.with_name(dest.stem+'_job.json').open('x') as f:json.dump(job,f,indent=2);f.write('\n')
    with zipfile.ZipFile(prior) as original:
        original_manifest=json.loads(original.read('TOME_II_B/PACKAGE_MANIFEST.json'))
        old_history={r['path']:r for r in original_manifest['files'] if r['storage']=='historical_asset_bundle'}
        assert historical==old_history,'A historical asset changed; reuse is not permitted'
        bundle=original_manifest['historical_asset_bundle']
        with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_LZMA,allowZip64=True) as z:
            for i,r in enumerate(direct,1):
                p=root/r['path'];assert sha(p)==r['sha256']
                z.write(p,arcname='TOME_II_B/'+r['path'])
                if i%500==0:print(json.dumps({'phase':'direct ZIP/LZMA','encoded':i,'total':len(direct)}),flush=True)
            info=zipfile.ZipInfo('TOME_II_B/'+bundle['path'])
            info.compress_type=zipfile.ZIP_STORED;info.external_attr=0o644<<16
            h=hashlib.sha256();size=0
            with original.open('TOME_II_B/'+bundle['path']) as src:
                with z.open(info,'w',force_zip64=True) as target:
                    for data in iter(lambda:src.read(1024*1024),b''):
                        assert target.write(data)==len(data)
                        h.update(data);size+=len(data)
            assert size==bundle['bytes'] and h.hexdigest()==bundle['sha256']
            manifest={'created_utc':datetime.now(timezone.utc).isoformat(),
                      'source_root_required':True,'checkpoint':19,
                      'completion_status':'INCOMPLETE',
                      'compression':'Current work: standard ZIP/LZMA per file. Historical renders and build copies: one lossless solid tar.xz, ZIP_STORED.',
                      'snapshot_policy':'Workers/builds paused; full frozen-tree census, per-member prehash and complete posthash. The unchanged historical stream is copied from the immutable first candidate and rehashed completely.',
                      'restoration':'python code/restore_historical_assets.py after extracting the ZIP; current PDFs, chapters, masters and audit prose are immediately available.',
                      'historical_asset_bundle':bundle,
                      'empty_generated_auxiliaries_represented_by_metadata':empty,
                      'files':files}
            z.writestr('TOME_II_B/PACKAGE_MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
    for r in files:
        p=root/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],'Frozen tree changed: '+r['path']
    for r in empty:assert (root/r['path']).is_file() and (root/r['path']).stat().st_size==0
    finalpaths={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not any(p.name.endswith(x) for x in ('.synctex.gz','.fls','.fdb_latexmk'))}
    assert finalpaths=={r['path'] for r in files+empty},'Frozen file set changed'
    result={'construction_started_utc':started,'construction_completed_utc':datetime.now(timezone.utc).isoformat(),
            'archive':str(dest),'bytes':dest.stat().st_size,'sha256':sha(dest),'files':len(files),
            'completion_status':'INCOMPLETE','historical_asset_bundle':bundle,
            'within_library_limit':dest.stat().st_size<=536870912,
            'all_frozen_file_sizes_and_hashes_rechecked':True,'frozen_file_set_rechecked':True,
            'immutable_prior_candidate':str(prior),'prior_candidate_sha256':expected_prior,
            'historical_stream_copied_with_full_crc_and_sha256_verification':True}
    with dest.with_name(dest.stem+'_bundle_result.json').open('x') as f:json.dump(bundle,f,indent=2);f.write('\n')
    with dest.with_name(dest.stem+'_package_result.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':main()
