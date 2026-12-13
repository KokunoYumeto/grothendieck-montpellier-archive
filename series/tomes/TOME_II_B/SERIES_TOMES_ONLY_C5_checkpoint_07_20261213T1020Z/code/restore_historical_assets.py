"""Restore every historical asset byte from a checkpoint's solid archive.

Run after extracting the outer ZIP: python code/restore_historical_assets.py
Existing identical files are retained; different existing files are never replaced.
"""
from pathlib import Path, PurePosixPath
import hashlib, json, os, tarfile

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def main():
    root=Path(__file__).resolve().parents[1]
    manifest=json.loads((root/'PACKAGE_MANIFEST.json').read_text())
    bundle=manifest['historical_asset_bundle']
    archive=root/bundle['path']
    assert archive.stat().st_size==bundle['bytes'] and sha(archive)==bundle['sha256']
    expected={r['path']:r for r in manifest['files'] if r['storage']=='historical_asset_bundle'}
    seen=set();created=0;retained=0
    with tarfile.open(archive,mode='r|xz') as t:
        for member in t:
            name=PurePosixPath(member.name)
            assert not name.is_absolute() and '..' not in name.parts
            assert member.isfile() and member.name in expected and member.name not in seen
            seen.add(member.name);r=expected[member.name]
            assert member.size==r['bytes']
            target=root/member.name
            assert target.resolve().is_relative_to(root)
            target.parent.mkdir(parents=True,exist_ok=True)
            if target.exists():
                assert target.is_file() and target.stat().st_size==r['bytes'] and sha(target)==r['sha256'], 'Existing different file: '+member.name
                output=None;retained+=1
            else:
                temp=target.with_name(target.name+'.restore.tmp')
                output=temp.open('xb');created+=1
            h=hashlib.sha256();size=0
            try:
                with t.extractfile(member) as f:
                    for b in iter(lambda:f.read(1024*1024),b''):
                        h.update(b);size+=len(b)
                        if output is not None:output.write(b)
            finally:
                if output is not None:output.close()
            assert size==r['bytes'] and h.hexdigest()==r['sha256'],member.name
            if output is not None:os.replace(temp,target)
    assert seen==set(expected)
    for r in manifest.get('empty_generated_auxiliaries_represented_by_metadata',[]):
        target=root/r['path'];assert target.resolve().is_relative_to(root)
        target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():assert target.is_file() and target.stat().st_size==0
        else:target.touch(exist_ok=False)
    print(json.dumps({'historical_files_verified':len(seen),'created':created,'already_identical':retained,'all_original_paths_restored':True},indent=2))

if __name__=='__main__':main()
