"""Root-only v32 freeze: check fresh state and reviewed sources, never run packaging."""
from pathlib import Path,PurePosixPath
import argparse,datetime,hashlib,json,os,shutil,stat

CORE={
 'code/checkpoint27_text_bundle_prepare_v32_20261207.py':'c86089c6d501ca282de09f9428cbc2bdc3869c5791fea5efa2e29364bbda8c2b',
 'code/checkpoint27_lossless_reuse_writer_v32_20261207.py':'41f6b90d81f199b7a397e7b3c512e5e91232fd5b17252a96a9ed079ac5873308',
 'code/checkpoint27_lossless_verify_v32_20261207.py':'61620a6e6dbfcf72bd565f86675a1f0a3f334fc03fcf87fb3ccc208643302273',
 'code/checkpoint27_archive_only_cold_replay_v32_20261207.py':'b80e63088203f6ae333135ccaacb72e76637237b80c6617a0f2938b7f609a03f',
}
HELPERS={
 'code/checkpoint27_run_external_gate_v32_v1_20261207.py':'ca06c5da0818ad027e9b1ac38c8b67ef94b7f3cef093877dfa23a7e2f11967cd',
 'code/checkpoint27_writer_with_size_receipt_v32_v1_20261207.py':'7c1115f1e290b14b462e2da79520e2760349b5516daeab34c5268f93262574eb',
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
CP26_SHA='21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9'
CP26_HISTORY='records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json'
RELEASE_PATH='records/CHECKPOINT27_V30_RETRY1_ACTUAL_SIZE_FAILURE_20261206/FREEZE_RELEASE_AND_REJECTED_COUNT.json'
RELEASE_SHA='0d0ffa276ff86f3e9c721a2d010af78b05225369559cb000a3f35fcc9a0b4f1b'
INDEX_PATH='records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V32_20261207.json'
FREEZE_PATH='records/CHECKPOINT27_ROOT_STABLE_FREEZE_V32_20261207.json'
COMPACT={'bytes':23153448,'sha256':'60ad52ab35997f969331232ec2dbce36a0d175f4a1891db97352d7a09b471286','mode':0o644}
COMPACT_BINDING={
 'path':'records/CHECKPOINT27_CP24_FRESH_ACTUAL_ACCEPTANCE_V1_20261207/PRODUCTION_REPRESENTATION_BINDING_V1.json',
 'bytes':6481,'sha256':'2dc1a126390d88436ed8410ba9a34aa8e02c4e7d3099b5b7c735e32db24e5ea6','mode':0o644}
V31_RELEASE={
 'path':'records/CHECKPOINT27_V31_ACTUAL_SIZE_FAILURE_20261207/FREEZE_RELEASE_AND_REJECTED_COUNT.json',
 'bytes':14636,'sha256':'67b5d7696f47fb81135bd8b6e7b47ce3539a0ff5ac8bd834d7e044723399d2bd','mode':0o644}
PREVIOUS_V31_CORE={
 'code/checkpoint27_text_bundle_prepare_v31_20261207.py':'e337833e950b7e53ae211573c86e75006d2f991d952a92218f6bb3e1632c9e4d',
 'code/checkpoint27_lossless_reuse_writer_v31_20261207.py':'7a183b01fd04f59bc532bdd385bf1c264f50dde913b7a0939f121ceefda5c3b6',
 'code/checkpoint27_lossless_verify_v31_20261207.py':'c6c3a56842da2236f235e4f0890673865fe397d74439e55700cb06c844b59525',
 'code/checkpoint27_archive_only_cold_replay_v31_20261207.py':'5d2e0b2e46c6d96eb03d7b7713b37fd31a6c3182c350d03b607f0a7207196354',
}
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
 require(state.get('format')=='tome-cp27-v32-final-state-v1'
         and state.get('checkpoint')==27 and state.get('authorized_by')=='root'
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
  require(all(row[k]==protected[name][k] for k in ('bytes','sha256','mode')),
          'Fresh state no longer matches final mechanical checker: '+name)
 return masters,printed,extra
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--root-final-pause-confirmed',action='store_true',required=True)
 a.add_argument('--runtime',type=Path,required=True)
 a.add_argument('--identity-state',type=Path,required=True)
 a.add_argument('--source-review-receipt',type=Path,required=True)
 a.add_argument('--compact-cp24',type=Path,required=True)
 args=a.parse_args()
 require(args.root_final_pause_confirmed,'Root must explicitly attest the final pause')
 root=Path(__file__).resolve().parents[1]
 require(root.name=='TOME_II_B','Run only the installed root-reviewed freezer')
 created=now()
 require(created>=datetime.datetime.fromisoformat(NOT_BEFORE),'Checkpoint is too early')
 output=root/FREEZE_PATH
 require(not output.exists() and not output.is_symlink()
         and not (root/INDEX_PATH).exists() and not (root/INDEX_PATH).is_symlink(),
         'Refuse to replace an earlier v32 freeze or generated index')
 for rel in ['records/TEXT_ASSETS_CP27_V32.tar.xz','records/DIRECT_BASE_ASSETS_CP27_V32.tar.xz',
             'records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz','records/TEXT_ASSETS_CP25_V26.tar.xz']:
  require(not (root/rel).exists() and not (root/rel).is_symlink(),
          'Nonlogical transport collides with retained logical tree: '+rel)
 for name,digest in {**CORE,**HELPERS,**OLD_CORE,**PREVIOUS_V31_CORE}.items():
  require(identity(root/name,root)['sha256']==digest,'Reviewed or preserved source changed: '+name)
 state_path=args.identity_state.resolve();review_path=args.source_review_receipt.resolve()
 require(state_path.is_relative_to(root) and review_path.is_relative_to(root)
         and state_path!=review_path and state_path!=output and review_path!=output,
         'Distinct existing in-tree state/review records required')
 state_identity=identity(state_path,root);review_identity=identity(review_path,root)
 state=json.loads(state_path.read_bytes());review=json.loads(review_path.read_bytes())
 self_name=Path(__file__).resolve().relative_to(root).as_posix()
 require(self_name=='code/checkpoint27_freeze_v32_v1_20261207.py','Unexpected freezer source name')
 require(review.get('checkpoint')==27 and review.get('reviewer')=='root'
         and review.get('approved_for_execution') is True
         and review.get('identity_state_reference')==state_identity,
         'Actual root source approval must bind this exact fresh state')
 reviewed=verify_rows(root,review['reviewed_sources'],set(CORE)|set(HELPERS)|{self_name})
 for name,digest in {**CORE,**HELPERS}.items():
  require(reviewed[name]['sha256']==digest,'Root review/source guard mismatch')
 checker_row=state.get('final_mechanical_check')
 require(isinstance(checker_row,dict),'Fresh state must bind an exact final mechanical checker')
 checker_identity=next(iter(verify_rows(root,[checker_row]).values()))
 checker_path=root/checker_identity['path']
 require(checker_path not in (state_path,review_path,output),'Checker must precede state/review/freeze')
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
 v31_release_identity=next(iter(verify_rows(root,[V31_RELEASE]).values()))
 v31_release=json.loads((root/V31_RELEASE['path']).read_bytes())
 require(v31_release['decision'].startswith('RELEASE_AFTER_ACTUAL_PRE_ZIP_SIZE_REJECTION;')
         and v31_release['actual_size_plan']['archive_exists_at_failure'] is False
         and v31_release['actual_size_plan']['required_maximum_bytes']==MAX_ARCHIVE_BYTES
         and v31_release['actual_size_plan']['predicted_archive_bytes']==540872252,
         'Exact failed-v31 attempt was not explicitly released before this successor')
 preserved_v31=verify_rows(root,[v31_release['freeze'],v31_release['preserved_index']])
 binding_identity=next(iter(verify_rows(root,[COMPACT_BINDING]).values()))
 binding=json.loads((root/COMPACT_BINDING['path']).read_bytes())
 require(binding.get('format')=='tome-cp27-v32-actual-compact-cp24-production-binding-v1'
         and binding.get('status')=='EXACT_REPRESENTATION_ADMITTED_PRODUCTION_GATES_REMAIN'
         and binding.get('compact_reconstruction_admitted') is True
         and binding.get('historical_provider_count')==17
         and binding.get('historical_provider_bytes')==96849748
         and binding.get('replay_disk_phase_bytes')==465179144
         and binding.get('minimum_additional_reserve_bytes')==32*1048576,
         'Actual compact reconstruction acceptance scope differs')
 compact_receipts=verify_rows(root,binding['measurement_receipts'])
 require(len(compact_receipts)==3,'Exact three accepted compact measurement/root receipts required')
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
 runtime=args.runtime.resolve();compact_path=args.compact_cp24.resolve()
 require(args.runtime.is_absolute() and str(args.runtime)==str(runtime)
         and runtime.parent==Path('/tmp') and runtime.parent.is_dir()
         and not runtime.exists() and not runtime.is_symlink()
         and not runtime.is_relative_to(root) and 'TOME_II_B' not in runtime.parts
         and all(not runtime.is_relative_to(p) for p in SOURCE_ROOTS),
         'Fresh canonical external runtime path required')
 require(args.compact_cp24.is_absolute() and str(args.compact_cp24)==str(compact_path)
         and not compact_path.is_relative_to(root)
         and all(not compact_path.is_relative_to(p) for p in SOURCE_ROOTS),
         'Canonical external immutable CP24 input required')
 compact_identity=identity(compact_path)
 require(all(compact_identity[k]==COMPACT[k] for k in COMPACT)
         and compact_identity==binding['runtime_candidate'],
         'Exact actually accepted compact CP24 input path/identity differs')
 # This necessary floor is not the final capacity proof. The actual producer and
 # verifier independently calculate their complete selected-data phase bounds.
 minimum_floor=MAX_ARCHIVE_BYTES+binding['replay_disk_phase_bytes']+32*1048576
 actual_free=shutil.disk_usage(runtime.parent).free
 require(actual_free>=minimum_floor,'Insufficient runtime space even for archive and original-container floor')
 runtime.mkdir()
 j={
  'checkpoint':27,'attempt':'v32 after actual v31 pre-ZIP rejection and seven-phase exact compact CP24 acceptance',
  'created_utc':now().isoformat(),'authorized_by':'root','workers_paused':True,
  'root_final_scope_attestation':'Root explicitly invoked final-pause confirmation after retaining all current work and pausing all writers.',
  'pause_scope':'All canonical and owned staging writes paused; preparer may add only its declared index. Runtime outputs stay external.',
  'not_before_utc':NOT_BEFORE,'authorize_text_bundle_preparation':True,
  'text_bundle_outputs':[INDEX_PATH],
  'archive':str(runtime/'TOME_II_B_checkpoint_27.zip'),
  'external_text_bundle_path':str(runtime/'TEXT_ASSETS_CP27_V32.tar.xz'),
  'transport_only_archive_path':'records/TEXT_ASSETS_CP27_V32.tar.xz',
  'external_direct_base_bundle_path':str(runtime/'DIRECT_BASE_ASSETS_CP27_V32.tar.xz'),
  'direct_base_transport_only_archive_path':'records/DIRECT_BASE_ASSETS_CP27_V32.tar.xz',
  'external_compact_cp24_bundle_path':str(compact_path),
  'compact_cp24_transport_only_archive_path':'records/COMPACT_CP24_ASSETS_CP27_V32.tar.xz',
  'immutable_compact_cp24_input':COMPACT,
  'reviewed_sources':[reviewed[n] for n in CORE],
  'reviewed_execution_helpers':[reviewed[n] for n in HELPERS],
  'freezer_source':reviewed[self_name],
  'source_review_receipt':review_identity,'identity_snapshot_reference':state_identity,
  'current_masters':[masters[n] for n in sorted(masters)],
  'current_pdfs':[printed[n] for n in sorted(printed)],
  'final_metadata_identities':[extra[n] for n in sorted(extra)],
  'last_mechanical_check':checker_identity,
  'root_checkpoint_readiness_scope':'The root_work_complete_for_checkpoint attestation concerns finalized checkpoint inputs only; mathematical and monograph work continues.',
  'identity_snapshot_scope':'All eleven protected tuples and declared final metadata were freshly read and compared. No stale counts or review schedule are inferred.',
  'immediate_prior_canonical':canonical,'immediate_prior_history':history,
  'prior_attempt_release':v31_release_identity,
  'prior_v31_preserved_records':[preserved_v31[n] for n in sorted(preserved_v31)],
  'earlier_v30_release':identity(release_path,root),'prior_freeze_preserved':identity(old_freeze,root),
  'compact_production_binding':binding_identity,
  'compact_measurement_receipts':[compact_receipts[n] for n in sorted(compact_receipts)],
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
