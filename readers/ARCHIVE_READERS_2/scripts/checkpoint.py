#!/usr/bin/env python3
"""Create a numbered checkpoint only when another 45-minute interval is due.

The caller persists the resulting ZIP through the Library upload helper.
No input archive, runtime package, prior checkpoint, or disposable probe is copied.
"""
from pathlib import Path
import datetime, hashlib, json, zipfile

root=Path(__file__).resolve().parents[1]
state=root/'reports/CHECKPOINTS.json'
start=datetime.datetime.fromisoformat(json.loads((root/'reports/RUN_START.json').read_text())['utc'])
now=datetime.datetime.now(datetime.timezone.utc)
records=json.loads(state.read_text()) if state.exists() else []
number=len(records)+1
if (now-start).total_seconds()<number*45*60:
    raise SystemExit('The next 45-minute checkpoint is not due yet.')
name=f'ARCHIVE_READERS_2_checkpoint_{number:02d}.zip'
dest=root.parent/name
if dest.exists():raise SystemExit('Never overwrite an existing checkpoint.')
entry={'number':number,'created_utc':now.isoformat(),'filename':name,'persistence':'upload pending'}
records.append(entry)
state.write_text(json.dumps(records,indent=2)+'\n')
excluded_suffixes={'.aux','.toc','.out','.synctex.gz','.pyc'}
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(root.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:continue
        rel=p.relative_to(root)
        if rel.parts[0].startswith('probe'):continue
        if p.suffix in excluded_suffixes or p.suffix=='.zip':continue
        z.write(p,rel.as_posix())
print(json.dumps({'path':str(dest),'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}))
