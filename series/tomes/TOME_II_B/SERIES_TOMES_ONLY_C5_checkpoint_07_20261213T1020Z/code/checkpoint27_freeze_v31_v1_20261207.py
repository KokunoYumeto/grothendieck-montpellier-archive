"""Root-only v31 freeze: check fresh state and reviewed sources, never run packaging."""
from pathlib import Path,PurePosixPath
import argparse,datetime,hashlib,json,os,shutil,stat

CORE={
 'code/checkpoint27_text_bundle_prepare_v31_20261207.py':'e337833e950b7e53ae211573c86e75006d2f991d952a92218f6bb3e1632c9e4d',
 'code/checkpoint27_lossless_reuse_writer_v31_20261207.py':'7a183b01fd04f59bc532bdd385bf1c264f50dde913b7a0939f121ceefda5c3b6',
 'code/checkpoint27_lossless_verify_v31_20261207.py':'c6c3a56842da2236f235e4f0890673865fe397d74439e55700cb06c844b59525',
 'code/checkpoint27_archive_only_cold_replay_v31_20261207.py':'5d2e0b2e46c6d96eb03d7b7713b37fd31a6c3182c350d03b607f0a7207196354',
}
HELPERS={
 'code/checkpoint27_run_external_gate_v31_v1_20261207.py':'07f29c6dec1744a99b817d95e8a6ef97eee0b4b69085b11996401705dc697b77',
 'code/checkpoint27_writer_with_size_receipt_v31_v1_20261207.py':'3a79f0851d1db0e8f805b5012ef4d9d94ff6f9fdbdb766c08f4b6d96b1e1f2e8',
}
# The four exact predecessor source identities remain separate from the new review.
OLD_CORE={
 'code/checkpoint27_text_bundle_prepare_v30_20261206.py':'73a299ba2779fd5cad3ab17834ec3725a87831068406278a344eb1364eec370c',
 'code/checkpoint27_lossless_reuse_writer_v30_20261206.py':'73903d1668e6c6dedcfec5c374f38fd5f756e2bc92df725e191625458aa82bc9',
 'code/checkpoint27_lossless_verify_v30_20261206.py':'88698d1336bfb831790874f032afed558585215d6681320f3f0df4af5b81c3c7',
 'code/checkpoint27_archive_only_cold_replay_v30_20261206.py':'25c52818e02f9578c64ca6896d368dd30fa3e1b5d5fe79f679ef7a1bc0291ea7',
}
MASTER_PATHS={'INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv',
 'records/INVENTORY_AMENDMENTS.jsonl','records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv','NEW_FINDINGS.md'}
PDF_PATHS={'TOME.pdf','TOME.aux','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.aux'}
CHECKER_PATH='records/CH04_SURFACE_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
CHECKER_SHA='4a0d13c37233edaff69cacc5ab8911ff55fbe97b1783c48f63f98374d73fa37b'
CP26_SHA='21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9'
CP26_HISTORY='records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json'
RELEASE_PATH='records/CHECKPOINT27_V30_RETRY1_ACTUAL_SIZE_FAILURE_20261206/FREEZE_RELEASE_AND_REJECTED_COUNT.json'
RELEASE_SHA='0d0ffa276ff86f3e9c721a2d010af78b05225369559cb000a3f35fcc9a0b4f1b'
INDEX_PATH='records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V31_20261207.json'
FREEZE_PATH='records/CHECKPOINT27_ROOT_STABLE_FREEZE_V31_20261207.json'
RECODED={'bytes':31430420,'sha256':'01b083e33d1447439904b8e555fd79b1963188a9d52ad987f930ece2a3359ec7','mode':0o644}
MAX_ARCHIVE_BYTES=535822336
NOT_BEFORE='2026-12-06T22:03:06+00:00'
SOURCE_ROOTS=[
 Path('/tmp/tome_supplied_source_20261206T2114Z'),
 Path('/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted'),
 Path('/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_004'),
]
def require(condition,message):
 if not condition:raise RuntimeError(message)
def now():return datetime.datetime.now(datetime.timezone.utc)
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def identity(path,root=None):
 require(path.is_file() and not path.is_symlink() and stat.S_ISREG(path.lstat().st_mode),
         'A regular non-symlink file is required: '+str(path))
 return {'path':path.relative_to(root).as_posix() if root else str(path),
         'bytes':path.stat().st_size,'sha256':sha(path),'mode':stat.S_IMODE(path.stat().st_mode)}
def safe_relative(value):
 require(isinstance(value,str) and value and '\x00' not in value and '\\' not in value,
         'Invalid relative path')
 p=PurePosixPath(value)
 require(not p.is_absolute() and '..' not in p.parts and '.' not in p.parts
         and p.as_posix()==value,'A canonical relative path is required')
 return p
def verify_rows(root,rows,expected_paths=None):
 require(isinstance(rows,list),'Identity rows must be a list')
 found={}
 for row in rows:
  require(isinstance(row,dict),'Identity row must be an object')
  name=str(safe_relative(row.get('path')))
  require(name not in found,'Duplicate identity path: '+name)
  p=root/name
  require(p.resolve()==p and p.is_relative_to(root),'Identity path must be physically inside root')
  require(type(row.get('bytes')) is int and row['bytes']>=0
          and type(row.get('mode')) is int and 0<=row['mode']<=0o7777
          and isinstance(row.get('sha256'),str) and len(row['sha256'])==64
          and all(c in '0123456789abcdef' for c in row['sha256']),'Invalid identity tuple')
  actual=identity(p,root)
  require(all(actual[k]==row[k] for k in ('path','bytes','sha256','mode')),
          'Fresh identity differs: '+name)
  found[name]=actual
 if expected_paths is not None:require(set(found)==set(expected_paths),'Exact identity scope differs')
 return found
def validate_state(root,state,checker):
 require(state.get('checkpoint')==27 and state.get('authorized_by')=='root'
         and state.get('root_work_complete_for_checkpoint') is True,'Fresh root state attestation required')
 timestamp=datetime.datetime.fromisoformat(state['created_utc'])
 completed=datetime.datetime.fromisoformat(checker['actual_completed_utc'])
 require(timestamp.tzinfo is not None and completed.tzinfo is not None
         and completed<=timestamp<=now(),'Fresh state timestamp must follow the actual final checker')
 masters=verify_rows(root,state['current_master_identities'],MASTER_PATHS)
 printed=verify_rows(root,state['current_pdfs'],PDF_PATHS)
 extra=verify_rows(root,state['final_metadata_identities'])
 require(not (set(extra)&(set(masters)|set(printed))),'Final metadata duplicates protected paths')
 protected=checker['protected_files_before_and_after']
 require(set(protected)==MASTER_PATHS|PDF_PATHS,'Exact final checker scope differs')
 for name,row in {**masters,**printed}.items():
  require(all(row[k]==protected[name][k] for k in ('bytes','sha256')),
          'Fresh state no longer matches final mechanical checker: '+name)
 return masters,printed,extra
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--root-final-pause-confirmed',action='store_true',required=True)
 a.add_argument('--runtime',type=Path,required=True)
 a.add_argument('--identity-state',type=Path,required=True)
 a.add_argument('--source-review-receipt',type=Path,required=True)
 a.add_argument('--reencoded-cp24',type=Path,required=True)
 args=a.parse_args()
 require(args.root_final_pause_confirmed,'Root must explicitly attest the final pause')
 root=Path(__file__).resolve().parents[1]
 require(root.name=='TOME_II_B','Run only the installed root-reviewed freezer')
 created=now()
 require(created>=datetime.datetime.fromisoformat(NOT_BEFORE),'Checkpoint is too early')
 output=root/FREEZE_PATH
 require(not output.exists() and not output.is_symlink()
         and not (root/INDEX_PATH).exists() and not (root/INDEX_PATH).is_symlink(),
         'Refuse to replace an earlier v31 freeze or generated index')
 for rel in ['records/TEXT_ASSETS_CP27_V31.tar.xz','records/DIRECT_BASE_ASSETS_CP27_V31.tar.xz',
             'records/REENCODED_CP24_ASSETS_CP27_V31.tar.xz','records/TEXT_ASSETS_CP25_V26.tar.xz']:
  require(not (root/rel).exists() and not (root/rel).is_symlink(),
          'Nonlogical transport collides with retained logical tree: '+rel)
 for name,digest in {**CORE,**HELPERS,**OLD_CORE}.items():
  require(identity(root/name,root)['sha256']==digest,'Reviewed or preserved source changed: '+name)
 state_path=args.identity_state.resolve();review_path=args.source_review_receipt.resolve()
 require(state_path.is_relative_to(root) and review_path.is_relative_to(root)
         and state_path!=review_path and state_path!=output and review_path!=output,
         'Distinct existing in-tree state/review records required')
 state_identity=identity(state_path,root);review_identity=identity(review_path,root)
 state=json.loads(state_path.read_bytes());review=json.loads(review_path.read_bytes())
 self_name=Path(__file__).resolve().relative_to(root).as_posix()
 require(self_name=='code/checkpoint27_freeze_v31_v1_20261207.py','Unexpected freezer source name')
 require(review.get('checkpoint')==27 and review.get('reviewer')=='root'
         and review.get('approved_for_execution') is True,'Actual root source approval required')
 reviewed=verify_rows(root,review['reviewed_sources'],set(CORE)|set(HELPERS)|{self_name})
 for name,digest in {**CORE,**HELPERS}.items():
  require(reviewed[name]['sha256']==digest,'Root review/source guard mismatch')
 checker_path=root/CHECKER_PATH
 require(checker_path.stat().st_size==2734 and sha(checker_path)==CHECKER_SHA,
         'Exact final mechanical checker receipt differs')
 checker=json.loads(checker_path.read_bytes())
 require(checker.get('exit_code')==0 and checker.get('last_stdout_line')=='complete'
         and checker.get('all_protected_files_unchanged') is True
         and checker.get('chapter4_admitted') is False,'Final mechanical scope differs')
 masters,printed,extra=validate_state(root,state,checker)
 canonical=identity(root/'PACKAGE_MANIFEST.json',root)
 history=identity(root/CP26_HISTORY,root)
 require(canonical['sha256']==history['sha256']==CP26_SHA
         and canonical['bytes']==history['bytes']==2411404 and canonical['mode']==history['mode'],
         'Actual immediate-prior CP26 canonical/history bytes or modes differ')
 release_path=root/RELEASE_PATH
 require(release_path.stat().st_size==11056 and sha(release_path)==RELEASE_SHA,
         'Exact failed-v30 release record differs')
 release=json.loads(release_path.read_bytes())
 require(release['decision'].startswith('RELEASE_AFTER_ACTUAL_PRE_ZIP_SIZE_REJECTION;')
         and release['actual_size_plan']['archive_exists_at_failure'] is False
         and release['actual_size_plan']['required_maximum_bytes']==MAX_ARCHIVE_BYTES,
         'Prior attempt was not explicitly released after pre-ZIP rejection')
 old_freeze=root/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V30_RETRY1_20261206.json'
 require(sha(old_freeze)==release['freeze']['sha256'],'Prior freeze bytes changed')
 old_index=root/'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V30_20261206.json'
 require(old_index.stat().st_size==1564815
         and sha(old_index)=='ae1614faa499fce603327a8c29eccb8ddcd3c2058b0adcd42c1073a94553bb5a',
         'Rejected v30 index must remain exact')
 fallback=root/'records/CHECKPOINT27_READ_ONLY_FALLBACK_AUDIT_V1_20261206'
 fallback_census=fallback/'FINAL_CENSUS_V1.json'
 require(sha(fallback_census)=='c4700a713152052ecfa9326ebee81dec70869f033212f92df3495085e59ebe1f',
         'Earlier fallback retention census differs')
 fc=json.loads(fallback_census.read_bytes())
 require(fc['files_excluding_this_census']==9 and len(fc['entries'])==9
         and fc['total_bytes_excluding_this_census']==24540,'Fallback retention scope differs')
 for row in fc['entries']:
  p=fallback/str(safe_relative(row['path']))
  require(p.resolve()==p and p.is_relative_to(fallback) and p.is_file() and not p.is_symlink()
          and p.stat().st_size==row['bytes'] and sha(p)==row['sha256'],'Fallback body changed')
 require(all(p.is_dir() and p.resolve()==p for p in SOURCE_ROOTS),'All three physical source roots required')
 runtime=args.runtime.resolve();recoded_path=args.reencoded_cp24.resolve()
 require(args.runtime.is_absolute() and str(args.runtime)==str(runtime)
         and runtime.parent.is_dir() and not runtime.exists() and not runtime.is_symlink()
         and not runtime.is_relative_to(root) and 'TOME_II_B' not in runtime.parts
         and all(not runtime.is_relative_to(p) for p in SOURCE_ROOTS),
         'Fresh canonical external runtime path required')
 require(args.reencoded_cp24.is_absolute() and str(args.reencoded_cp24)==str(recoded_path)
         and not recoded_path.is_relative_to(root)
         and all(not recoded_path.is_relative_to(p) for p in SOURCE_ROOTS),
         'Canonical external immutable CP24 input required')
 recoded_identity=identity(recoded_path)
 require(all(recoded_identity[k]==RECODED[k] for k in RECODED),'Measured CP24 input differs')
 # This necessary floor is not the final capacity proof. The actual producer and
 # verifier independently calculate their complete selected-data phase bounds.
 minimum_floor=MAX_ARCHIVE_BYTES+2*44817076+5819464+32*1048576
 actual_free=shutil.disk_usage(runtime.parent).free
 require(actual_free>=minimum_floor,'Insufficient runtime space even for archive and original-container floor')
 runtime.mkdir()
 j={
  'checkpoint':27,'attempt':'v31 after actual v30 retry1 size failure and exact fixed-TAR measurements',
  'created_utc':now().isoformat(),'authorized_by':'root','workers_paused':True,
  'root_final_scope_attestation':'Root explicitly invoked final-pause confirmation after retaining all current work and pausing all writers.',
  'pause_scope':'All canonical and owned staging writes paused; preparer may add only its declared index. Runtime outputs stay external.',
  'not_before_utc':NOT_BEFORE,'authorize_text_bundle_preparation':True,
  'text_bundle_outputs':[INDEX_PATH],
  'archive':str(runtime/'TOME_II_B_checkpoint_27.zip'),
  'external_text_bundle_path':str(runtime/'TEXT_ASSETS_CP27_V31.tar.xz'),
  'transport_only_archive_path':'records/TEXT_ASSETS_CP27_V31.tar.xz',
  'external_direct_base_bundle_path':str(runtime/'DIRECT_BASE_ASSETS_CP27_V31.tar.xz'),
  'direct_base_transport_only_archive_path':'records/DIRECT_BASE_ASSETS_CP27_V31.tar.xz',
  'external_reencoded_cp24_bundle_path':str(recoded_path),
  'reencoded_cp24_transport_only_archive_path':'records/REENCODED_CP24_ASSETS_CP27_V31.tar.xz',
  'immutable_reencoded_cp24_input':RECODED,
  'reviewed_sources':[reviewed[n] for n in CORE],
  'reviewed_execution_helpers':[reviewed[n] for n in HELPERS],
  'freezer_source':reviewed[self_name],
  'source_review_receipt':review_identity,'identity_snapshot_reference':state_identity,
  'current_masters':[masters[n] for n in sorted(masters)],
  'current_pdfs':[printed[n] for n in sorted(printed)],
  'final_metadata_identities':[extra[n] for n in sorted(extra)],
  'last_mechanical_check':identity(checker_path,root),
  'identity_snapshot_scope':'All eleven protected tuples and declared final metadata were freshly read and compared. No stale counts or review schedule are inferred.',
  'immediate_prior_canonical':canonical,'immediate_prior_history':history,
  'prior_attempt_release':identity(release_path,root),'prior_freeze_preserved':identity(old_freeze,root),
  'rejected_v30_index_preserved':identity(old_index,root),
  'fallback_retention':{'census':identity(fallback_census,root),'payloads_freshly_hash_verified':9},
  'source_roots':[str(p) for p in SOURCE_ROOTS],
  'source_gate_scope':'Physical roots checked here; complete source-byte censuses and exclusions remain mandatory independent gates.',
  'python_interpreter':'/usr/bin/python3',
  'external_child_address_space_caps_mib':{'prepare':192,'writer':192,'verify':192,'cold':192},
  'actual_destination_free_bytes':actual_free,'actual_workspace_free_bytes':shutil.disk_usage(root).free,
  'necessary_external_capacity_floor_bytes':minimum_floor,
  'capacity_scope':'Necessary floor only. Exact selected-data/recipe bounds and actual size-plan limit remain mandatory; no fit or successful execution is claimed.',
  'mathematical_status':'INCOMPLETE; Chapter4 active and unadmitted','runtime_success_not_yet_claimed':True,
 }
 with output.open('x',encoding='utf-8') as f:
  json.dump(j,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 output.chmod(0o644)
 print(json.dumps(j,ensure_ascii=False,indent=2),flush=True)
if __name__=='__main__':main()
