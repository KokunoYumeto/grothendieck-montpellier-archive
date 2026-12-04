"""Save a single full checkpoint at each scheduled time during this work session."""
import csv, datetime as dt, hashlib, json, os, subprocess, time, zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
work=root/'deliver'
source=root/'source'
archive_dir=root/'working/checkpoints'
first=dt.datetime.fromisoformat('2026-12-04T14:37:18+00:00').timestamp()
writer=Path('/home/agent/.codex/plugins/cache/openai-curated-remote/openai-library/0.1.88/skills/library/scripts/library_upload.py')
blocked={r['sha256 (16)'] for r in csv.DictReader((source/'MANIFEST.tsv').open(),delimiter='\t')}
blocked.add(hashlib.sha256(next((root/'upload').glob('*.md')).read_bytes()).hexdigest()[:16])
number=1
while not (root/'working/END').exists():
    remaining=first+(number-1)*2700-time.time()
    if remaining>0:
        time.sleep(min(remaining,15))
        continue
    name=f'HEXAGON_SERIES_III_LONG_MARCH_checkpoint_{number:02d}.zip'
    target=archive_dir/name
    subprocess.run(['python',str(work/'tools/merge_reading.py'),str(work),str(source)],check=True)
    with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED) as archive:
        for page in sorted(work.rglob('*')):
            if not page.is_file() or page.is_symlink():continue
            rel=page.relative_to(work)
            if 'his' in rel.parts or page.suffix.lower() in {'.zip','.new','.aux','.toc','.out','.pyc'}:continue
            data=page.read_bytes()
            if hashlib.sha256(data).hexdigest()[:16] in blocked:continue
            archive.writestr(str(rel),data)
        for p in (root/'working').glob('*.py'):
            archive.write(p,'workflow/'+p.name)
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
    request={'uploads':[{'local_path':str(target),'purpose':'create_library_file','library_artifact_type':'other'}]}
    result=subprocess.run(['python',str(writer)],input=json.dumps(request),text=True,capture_output=True)
    (archive_dir/(name+'.receipt')).write_text(result.stdout+'\n'+result.stderr)
    if result.returncode or 'prepare_uploads_unavailable' in result.stdout: break
    number+=1
