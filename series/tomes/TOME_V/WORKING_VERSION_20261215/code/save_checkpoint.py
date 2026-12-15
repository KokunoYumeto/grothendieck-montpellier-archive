"""Stream the complete current tome tree to one verified checkpoint ZIP.

Usage: python code/save_checkpoint.py WORK_ROOT OUTPUT_DIRECTORY ARCHIVE.zip
The output directory receives only the ZIP. A short _out.md message may be
written there by the caller after the final archive size and hash are known.
Current sources, useful mathematical work and named records are retained.
Rebuild products, runtime dependencies, input archives and rendering copies
are omitted. The attached input sources stay outside WORK_ROOT.
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

BLOCK = 1024 * 1024
MAX_BYTES = 1_000_000_000
AUXILIARY = {'.aux','.toc','.bbl','.blg','.lof','.lot','.fls','.fdb_latexmk',
             '.synctex','.fmt','.out','.pyc','.nav','.snm','.vrb','.idx','.ind',
             '.ilg','.bcf','.run.xml','.xdv','.dvi'}
ARCHIVES = {'.zip','.tar','.tgz','.gz','.bz2','.xz','.7z','.rar'}

def useful_checkpoint_file(path: Path, root: Path) -> bool:
    rel = path.relative_to(root)
    parts = rel.parts
    if any(x in {'__pycache__','.git','texmf-var','texlive_runtime','cache'} for x in parts):
        return False
    if path.suffix.lower() in AUXILIARY | ARCHIVES:
        return False
    if path.suffix.lower() == '.pdf':
        return path.name in {'TOME.pdf','TOME_WITH_HIS_TEXT.pdf'} and len(parts) <= 2
    if 'records' in parts and 'build' in parts:
        pos=parts.index('records')
        if parts[pos:pos+2] == ('records','build'):
            return parts[pos+2:] in {('BUILD_RESULT.json',),('tome_done_current.txt',),
                                    ('worklist_check_current.txt',), ('COMPATIBILITY_RESULT.json',),
                                    ('PDFLATEX_COMPATIBILITY.txt',)}
    if path.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.ppm'}:
        return 'figures' in parts
    if path.suffix == '.log':
        return path.name in {'TOME.log','TOME_WITH_HIS_TEXT.log'} and len(parts) <= 2
    return True

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('work_root',type=Path);p.add_argument('output_directory',type=Path)
    p.add_argument('archive_name');args=p.parse_args()
    root=args.work_root.resolve();out=args.output_directory.resolve()
    assert root.is_dir() and root!=out and root not in out.parents
    assert args.archive_name.endswith('.zip') and Path(args.archive_name).name==args.archive_name
    out.mkdir(parents=True,exist_ok=True)
    target=out/args.archive_name
    assert not target.exists(), 'A checkpoint is never overwritten.'
    all_files=sorted(x for x in root.rglob('*') if x.is_file())
    files=[x for x in all_files if useful_checkpoint_file(x,root)]
    assert all(not x.is_symlink() for x in files)
    logical_bytes=sum(x.stat().st_size for x in files)
    capacity=shutil.disk_usage(out)
    assert capacity.free>logical_bytes+100_000_000
    assert logical_bytes<MAX_BYTES, 'Review capacity and create a few independent ZIPs for a tree over 1 GB.'
    started=datetime.now(timezone.utc).isoformat();members=[]
    with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as archive:
        for path in files:
            before=path.stat();digest=hashlib.sha256();count=0
            name=path.relative_to(root).as_posix()
            with path.open('rb') as source,archive.open(name,'w',force_zip64=True) as dest:
                while data:=source.read(BLOCK):
                    dest.write(data);digest.update(data);count+=len(data)
            after=path.stat()
            assert (before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns), name
            members.append({'path':name,'bytes':count,'sha256':digest.hexdigest()})
        archive.writestr('CHECKPOINT_MANIFEST.json',json.dumps({
            'started_utc':started,'files':members,'logical_bytes':logical_bytes,
            'retention':'Current tome sources, current PDF/log pair, named records and useful mathematical WIP. No input archives, source scans, rendering copies or build auxiliaries.'
        },ensure_ascii=False,indent=2)+'\n')
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
        for item in members:
            digest=hashlib.sha256();count=0
            with archive.open(item['path']) as source:
                while data:=source.read(BLOCK):digest.update(data);count+=len(data)
            assert count==item['bytes'] and digest.hexdigest()==item['sha256'],item['path']
        assert sum(x.filename.lower().endswith('.pdf') for x in archive.infolist())==2
    digest=hashlib.sha256()
    with target.open('rb') as f:
        while data:=f.read(BLOCK):digest.update(data)
    result={'path':str(target),'bytes':target.stat().st_size,'sha256':digest.hexdigest(),
            'members':len(members)+1,'logical_bytes':logical_bytes,
            'omitted_rebuild_files':len(all_files)-len(files),
            'capacity_free_bytes_before':capacity.free,
            'verified_utc':datetime.now(timezone.utc).isoformat(),
            'verification':'Every member CRC and every listed member size/SHA256 passed.'}
    print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':main()
