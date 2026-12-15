"""Run one scheduled checkpoint build and preserve its actual observations."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, subprocess, sys, time

B=Path('/workspace/scratch/349383e0536a')
T=B/'SERIES_BOOK_IV_C7/TOME_IV'
number=int(sys.argv[1])
stem=f'cp{number:02d}'
mp=B/f'{stem}_run_metadata.json'
meta=json.loads(mp.read_text())
due=datetime.fromisoformat(meta['checkpoint_due_utc'])
while True:
    remaining=(due-datetime.now(timezone.utc)).total_seconds()
    if remaining<=0:
        break
    time.sleep(min(20,remaining))
meta=json.loads(mp.read_text())
assert meta['integration_complete']
with (T/'INVENTORY.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==meta['expected_inventory']
last=max(int(r['row_id'].rsplit('-',1)[1]) for r in rows
         if r['row_id'].startswith('IV-P-'))
assert last==meta['expected_last_formal']
started=datetime.now(timezone.utc)
meta.update(build_started_utc=started.isoformat(),
            preparation_only=False,
            build_start_note=f'The scheduled two-edition invocation began at {started.isoformat()}, through Original{meta["integrated_through"]}/formal{last}.')
mp.write_text(json.dumps(meta,indent=2)+'\n')
command=['python',str(T/'code/build.py'),str(B/'runtime_inputs_c7/TOME_IV')]
result=subprocess.run(command,cwd=B,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
ended=datetime.now(timezone.utc)
output=B/f'{stem}_build_stdout.txt'
output.write_text(result.stdout)
observation={'checkpoint':f'CP{number:02d}','command':command,
             'started_at_utc':started.isoformat(),
             'ended_at_utc':ended.isoformat(),
             'elapsed_seconds':(ended-started).total_seconds(),
             'return_code':result.returncode,
             'included_through':meta['integrated_through'],
             'last_formal':last,
             'stdout_path':str(output),
             'stdout_sha256':hashlib.sha256(output.read_bytes()).hexdigest()}
check=T/'records/build/BUILD_CHECK.json'
if check.exists():
    observation['build_check_sha256']=hashlib.sha256(check.read_bytes()).hexdigest()
    observation['build_check']=json.loads(check.read_text())
(B/f'{stem}_build_observation.json').write_text(json.dumps(observation,indent=2)+'\n')
meta=json.loads(mp.read_text())
meta['build_completed_observed_utc']=ended.isoformat()
meta.setdefault('additional_review_evidence',{}).update({
    f'{stem}_build_observation.json':'scheduled_build_observation.json',
    f'{stem}_build_stdout.txt':'scheduled_build_stdout.txt'})
mp.write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({k:v for k,v in observation.items() if k!='build_check'},indent=2))
print(result.stdout)
sys.exit(result.returncode)
