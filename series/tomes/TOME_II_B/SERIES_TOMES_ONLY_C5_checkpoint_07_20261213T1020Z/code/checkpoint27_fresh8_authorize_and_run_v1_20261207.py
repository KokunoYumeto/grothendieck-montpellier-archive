"""Retain root-reviewed measurement sources and run the bounded external trial."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
B=Path('/workspace/scratch/5bf771930fc0')
R=B/'TOME_II_B'
S=B/'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_fresh8_continuation_measurement_v1_20261207'
D=R/'records/CHECKPOINT27_FRESH8_MEASUREMENT_ROOT_REVIEW_V1_20261207'
assert not D.exists()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def identity(p):
 data=p.read_bytes();return {'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
census=json.loads((S/'FINAL_CENSUS_V1.json').read_text())
for row in census['files']:
 assert identity(S/row['path'])=={k:row[k] for k in ('bytes','sha256')}
files=sorted(p for p in S.rglob('*') if p.is_file())
assert len(files)==6
D.mkdir()
for p in files:
 q=D/'reviewed_source'/p.relative_to(S);q.parent.mkdir(parents=True,exist_ok=True)
 shutil.copy2(p,q);assert identity(p)==identity(q)
command=['/usr/bin/python3','-u',str(S/'code/run_fresh8_continuation_measurement_v1_20261207.py'),
 '--measurement-engine',str(B/'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_fixed_tar_measurement_v1_20261207/code/measure_cp27_fixed_tar_recompression_v1_20261207.py'),
 '--output-root','/tmp/tome_checkpoint27_fresh8_continuation_measurement_v1_20261207']
receipt={'actual_root_authorized_utc':now(),'command':command,
 'review_scope':'Root read the entire 14855-byte runner,6331-byte plan,2052-byte source review and preparation/census. The unchanged20730-byte engine had been fully reviewed previously.',
 'authorization_scope':'One external fresh8 CLI-XZ trial with192MiB child AS,128MiB native no-adjust cap, followed by unchanged128MiB bounded complete decode. No production profile or archive changes.',
 'sequencing':'No dual PDF build runs concurrently with this measurement.',
 'prior_failure_preserved':'The fresh16 partial remains invalid and is hash-bound; the kill cause is not inferred.',
 'source_files':[{'path':str(p.relative_to(S)),**identity(p)} for p in files],
 'future_production_gates':'Actual frozen input size plan, reviewed provider schema, full verification and archive-only replay remain required.'}
(D/'ROOT_AUTHORIZATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'actual_started_utc':receipt['actual_root_authorized_utc'],'command':command}),flush=True)
with (D/'RUNNER_STDOUT_AND_STDERR.txt').open('w') as f:
 result=subprocess.run(command,stdout=f,stderr=subprocess.STDOUT)
(D/'ACTUAL_INVOCATION.json').write_text(json.dumps({'actual_started_utc':receipt['actual_root_authorized_utc'],'actual_completed_utc':now(),'exit_code':result.returncode,'runner_output':identity(D/'RUNNER_STDOUT_AND_STDERR.txt')},indent=2)+'\n')
print(json.dumps({'actual_completed_utc':now(),'exit_code':result.returncode}),flush=True)
raise SystemExit(result.returncode)
