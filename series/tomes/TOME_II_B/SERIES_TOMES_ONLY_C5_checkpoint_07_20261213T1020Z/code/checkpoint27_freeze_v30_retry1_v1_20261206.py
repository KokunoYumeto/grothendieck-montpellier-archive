"""Root's fresh v30 retry1 freeze; prepare only, never auto-run packaging."""
from pathlib import Path
import argparse,datetime,hashlib,json,shutil

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root-final-pause-confirmed',action='store_true',required=True,
 help='Root attests all new work is retained and all writers/workers are paused.')
args=parser.parse_args()
assert args.root_final_pause_confirmed
R=Path(__file__).resolve().parents[1]
assert R.name=='TOME_II_B'
DEST=Path('/tmp/tome_checkpoint27_v30_retry1_20261206T2325Z')
F=R/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V30_RETRY1_20261206.json'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def ident(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)}
assert not F.exists() and not DEST.exists()
assert not (R/'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V30_20261206.json').exists()
assert datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime.fromisoformat('2026-12-06T22:03:06+00:00')
old_freeze=R/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V30_20261206.json'
assert sha(old_freeze)=='389066e11b4d4dda9aa25d6c626aa792ca7bb003515b07314fae82b50af871ff'
release_path=R/'records/CHECKPOINT27_V30_INTERRUPTION_AND_RELEASE_V1_20261206.json'
release=json.loads(release_path.read_text())
assert release['original_freeze']['sha256']==sha(old_freeze)
assert release['decision'].startswith('ABORT_OLD_ATTEMPT_AND_RELEASE_FREEZE.')
assert release['archive_created_or_saved_by_this_attempt'] is False
fallback=R/'records/CHECKPOINT27_READ_ONLY_FALLBACK_AUDIT_V1_20261206'
fallback_census=fallback/'FINAL_CENSUS_V1.json'
assert sha(fallback_census)=='c4700a713152052ecfa9326ebee81dec70869f033212f92df3495085e59ebe1f'
fc=json.loads(fallback_census.read_text())
assert fc['files_excluding_this_census']==9 and len(fc['entries'])==9
assert fc['total_bytes_excluding_this_census']==24540
for item in fc['entries']:
 rel=Path(item['path'])
 assert not rel.is_absolute() and '..' not in rel.parts
 p=fallback/rel
 assert p.resolve().is_relative_to(fallback.resolve()) and not p.is_symlink() and p.is_file()
 assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
audit=R/'records/CH04_GEOMETRIC_TELEGRAM004_POSTPUBLICATION_AUDIT_V1_20261206/FINAL_POSTPUBLICATION_AUDIT_RECEIPT_V1.json'
assert sha(audit)=='65d708daa76b81c41342cea226cfaf60b9daabafd4fdcf766ee6e2b5a71f9fcd'
state_path=R/'records/CHECKPOINT27_ACTUAL_PREFREEZE_STATE_V1_20261206.json'
state=json.loads(state_path.read_text())
for item in state['current_master_identities']+state['current_pdfs']:
 p=R/item['path']
 assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
sources={
 'code/checkpoint27_text_bundle_prepare_v30_20261206.py':'73a299ba2779fd5cad3ab17834ec3725a87831068406278a344eb1364eec370c',
 'code/checkpoint27_lossless_reuse_writer_v30_20261206.py':'73903d1668e6c6dedcfec5c374f38fd5f756e2bc92df725e191625458aa82bc9',
 'code/checkpoint27_lossless_verify_v30_20261206.py':'88698d1336bfb831790874f032afed558585215d6681320f3f0df4af5b81c3c7',
 'code/checkpoint27_archive_only_cold_replay_v30_20261206.py':'25c52818e02f9578c64ca6896d368dd30fa3e1b5d5fe79f679ef7a1bc0291ea7',
}
helpers={
 'code/checkpoint27_run_external_gate_v1_20261206.py':'af8c77d913f43fe86f8777a7999860f71bf300de78f00c63e8be2d7e522817e3',
 'code/checkpoint27_writer_with_size_receipt_retry1_v1_20261206.py':'666cb546af16baea6a711ab29898d80c864e544f2263dfc9a83efcfeaa06c8ed',
}
for name,digest in {**sources,**helpers}.items():assert sha(R/name)==digest
assert sha(R/'PACKAGE_MANIFEST.json')=='21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9'
assert sha(R/'records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json')==sha(R/'PACKAGE_MANIFEST.json')
source_roots=[
 Path('/tmp/tome_supplied_source_20261206T2114Z'),
 Path('/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_001/extracted'),
 Path('/workspace/scratch/5bf771930fc0/source_updates/TOME_II_B_in_004'),
]
assert all(p.is_dir() and p.resolve()==p for p in source_roots)
DEST.mkdir()
j={
 'checkpoint':27,'attempt':'v30 retry1 after explicit interruption and release',
 'created_utc':now(),'authorized_by':'root','workers_paused':True,
 'root_final_scope_attestation':'Root explicitly invoked --root-final-pause-confirmed after retaining all new work and pausing every writer/worker.',
 'pause_scope':'All canonical and owned staging writes paused; only the declared generated index and later authorized canonical manifest may change.',
 'not_before_utc':'2026-12-06T22:03:06+00:00',
 'authorize_text_bundle_preparation':True,
 'text_bundle_outputs':['records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V30_20261206.json'],
 'archive':str(DEST/'TOME_II_B_checkpoint_27.zip'),
 'external_text_bundle_path':str(DEST/'TEXT_ASSETS_CP27_V30.tar.xz'),
 'transport_only_archive_path':'records/TEXT_ASSETS_CP27_V30.tar.xz',
 'external_direct_base_bundle_path':str(DEST/'DIRECT_BASE_ASSETS_CP27_V30.tar.xz'),
 'direct_base_transport_only_archive_path':'records/DIRECT_BASE_ASSETS_CP27_V30.tar.xz',
 'reviewed_sources':[ident(R/name) for name in sources],
 'reviewed_execution_helpers':[ident(R/name) for name in helpers],
 'retry_freezer_source':ident(Path(__file__).resolve()),
 'current_masters':state['current_master_identities'],'current_pdfs':state['current_pdfs'],
 'identity_snapshot_reference':ident(state_path),
 'identity_snapshot_scope':'Named earlier snapshot supplies expected identities; all masters/PDFs were freshly compared now. No stale review schedule is asserted.',
 'postpublication_audit':ident(audit),
 'interrupted_freeze_preserved':ident(old_freeze),'prior_attempt_release':ident(release_path),
 'fallback_retention':{'census':ident(fallback_census),'payloads_freshly_hash_verified':9,'total_files_including_census':10},
 'source_roots':[str(p) for p in source_roots],
 'source_gate_scope':'Presence and physical paths checked here; full source-byte censuses remain mandatory writer/verifier gates.',
 'actual_destination_free_bytes':shutil.disk_usage(DEST).free,
 'actual_workspace_free_bytes':shutil.disk_usage(R).free,
 'external_child_address_space_caps_mib':{'prepare':128,'writer':192},
 'mathematical_status':'INCOMPLETE; Chapter4 active and unadmitted',
 'runtime_success_not_yet_claimed':True,
}
with F.open('x') as f:json.dump(j,f,indent=2);f.write('\n')
print(json.dumps(j,indent=2))
