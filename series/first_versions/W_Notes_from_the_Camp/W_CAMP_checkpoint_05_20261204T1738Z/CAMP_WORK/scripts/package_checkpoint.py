#!/usr/bin/env python3
"""Package authored work only; generated passages and all source caches stay out."""
from pathlib import Path
import argparse,zipfile,hashlib,datetime
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('name');args=p.parse_args()
if '/' in args.name or not args.name.endswith('.zip'):raise ValueError('Use one ZIP basename')
output=root.parent/args.name
if output.exists():raise FileExistsError(output)
exclude_dirs={'literature_cache','his','__pycache__','runtime_setup','rendered_pages'}
exclude_names={'135_image.png','lualatex.fmt'}
# Generated images of source scans, downloaded papers and third-party binary dependencies
# are reproducible from the supplied source bundle and recorded fetched URLs.
files=[]
for f in sorted(root.rglob('*')):
    rel=f.relative_to(root)
    if not f.is_file() or any(x in exclude_dirs for x in rel.parts):continue
    if f.name in exclude_names or f.suffix in {'.zip','.pyc','.fmt'}:continue
    files.append((f,rel))
manifest=[]
with zipfile.ZipFile(output,'x',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
    for f,rel in files:
        data=f.read_bytes();z.writestr(str(Path('CAMP_WORK')/rel),data)
        manifest.append(f'CAMP_WORK/{rel}\t{len(data)}\t{hashlib.sha256(data).hexdigest()}\n')
    z.writestr('CONTENTS.tsv','path\tbytes\tsha256\n'+''.join(manifest))
with zipfile.ZipFile(output) as z:
    assert z.testzip() is None
print(str(output),len(files),output.stat().st_size,hashlib.sha256(output.read_bytes()).hexdigest())
