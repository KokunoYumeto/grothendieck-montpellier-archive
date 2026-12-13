"""Retain the actual rejected size plan, preserve all bytes, and release the failed freeze."""
from pathlib import Path
import datetime,hashlib,json,os,shutil,stat
R=Path(__file__).resolve().parents[1]
RT=Path('/tmp/tome_checkpoint27_v31_20261207T0111Z')
D=R/'records/CHECKPOINT27_V31_ACTUAL_SIZE_FAILURE_20261207'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'bytes':p.stat().st_size,'sha256':h.hexdigest(),'mode':stat.S_IMODE(p.stat().st_mode)}
started=now()
assert not D.exists()
prep=json.loads((RT/'prepare/ACTUAL_EXECUTION.json').read_bytes())
run=json.loads((RT/'writer/ACTUAL_EXECUTION.json').read_bytes())
plan=json.loads((RT/'writer/stdout.txt').read_bytes())
assert prep['exit_code']==0 and run['exit_code']==1
assert plan['phase']=='exact rejected frozen size plan'
assert (plan['predicted_archive_bytes'],plan['required_maximum_bytes'],plan['excess_bytes'])==(540872252,535822336,5049916)
assert plan['archive_exists_at_failure'] is False
assert not (RT/'TOME_II_B_checkpoint_27.zip').exists()
freeze=R/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V31_20261207.json'
frozen=json.loads(freeze.read_bytes())
for row in frozen['current_masters']+frozen['current_pdfs']+frozen['final_metadata_identities']:
 assert all(ident(R/row['path'])[k]==row[k] for k in ('bytes','sha256','mode'))
index=R/'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V31_20261207.json'
assert ident(index)['sha256']=='96e7a3ed765fd0b00cc8acf2d4c96d7a96b060278358b0541742e8110d55a8c8'
D.mkdir()
copies=[]
for stage in ('prepare','writer'):
 for p in sorted((RT/stage).iterdir()):
  assert p.is_file() and not p.is_symlink() and p.stat().st_size<1000000
  q=D/'runtime'/stage/p.name;q.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(p,q);assert ident(p)==ident(q)
  copies.append({'path':q.relative_to(R).as_posix(),**ident(q)})
for suffix in ('stdout.json','stderr.txt'):
 p=Path('/tmp/tome_checkpoint27_v31_freeze_launch_20261207T0111Z.'+suffix)
 q=D/('freezer.'+suffix);shutil.copy2(p,q);assert ident(p)==ident(q)
 copies.append({'path':q.relative_to(R).as_posix(),**ident(q)})
external=[]
for name in ('TEXT_ASSETS_CP27_V31.tar.xz','DIRECT_BASE_ASSETS_CP27_V31.tar.xz'):
 p=RT/name;external.append({'path':str(p),**ident(p)})
receipt={'actual_started_utc':started,'actual_release_utc':now(),
 'decision':'RELEASE_AFTER_ACTUAL_PRE_ZIP_SIZE_REJECTION; no archive was created. All previous encodings, sources, reviews, indices and failed-runtime bytes remain unchanged.',
 'freeze':{'path':freeze.relative_to(R).as_posix(),**ident(freeze)},
 'preserved_index':{'path':index.relative_to(R).as_posix(),**ident(index)},
 'actual_size_plan':plan,'actual_prepare':prep,'actual_writer':run,
 'retained_small_files':copies,'unchanged_external_encodings':external,
 'all_frozen_protected_and_final_metadata_identities_still_match':True,
 'verification_or_cold_replay_executed':False,
 'scope':'The complete new snapshot is 5,049,916 bytes over the unchanged gate. Earlier measurements were conditional on their old snapshot and did not authorize this one. This is a storage-representation failure, not mathematical progress or evidence of content loss.',
 'next_step':'Read and measure a concrete lossless representation with adequate headroom before any successor production attempt. No logical item or prior checkpoint may be omitted.'}
p=D/'FREEZE_RELEASE_AND_REJECTED_COUNT.json'
with p.open('x') as out:
 json.dump(receipt,out,indent=2);out.write('\n');out.flush();os.fsync(out.fileno())
print(json.dumps({'actual_release_utc':receipt['actual_release_utc'],'receipt':ident(p),
 'retained_small_files':len(copies),'archive_created':False,'writers_released':True},indent=2))
