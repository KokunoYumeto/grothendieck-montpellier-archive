"""Root's actual stable freeze after the scoped publication and independent readback."""
from pathlib import Path
import datetime,hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
DEST=Path('/dev/shm/tome_checkpoint27_v30_20261206T2233Z')
F=R/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V30_20261206.json'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def ident(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)}
assert not F.exists() and not DEST.exists()
assert datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime.fromisoformat('2026-12-06T22:03:06+00:00')
audit=R/'records/CH04_GEOMETRIC_TELEGRAM004_POSTPUBLICATION_AUDIT_V1_20261206/FINAL_POSTPUBLICATION_AUDIT_RECEIPT_V1.json'
assert sha(audit)=='65d708daa76b81c41342cea226cfaf60b9daabafd4fdcf766ee6e2b5a71f9fcd'
state=json.loads((R/'records/CHECKPOINT27_ACTUAL_PREFREEZE_STATE_V1_20261206.json').read_text())
for item in state['current_master_identities']+state['current_pdfs']:
 p=R/item['path'];assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
sources={
 'code/checkpoint27_text_bundle_prepare_v30_20261206.py':'73a299ba2779fd5cad3ab17834ec3725a87831068406278a344eb1364eec370c',
 'code/checkpoint27_lossless_reuse_writer_v30_20261206.py':'73903d1668e6c6dedcfec5c374f38fd5f756e2bc92df725e191625458aa82bc9',
 'code/checkpoint27_lossless_verify_v30_20261206.py':'88698d1336bfb831790874f032afed558585215d6681320f3f0df4af5b81c3c7',
 'code/checkpoint27_archive_only_cold_replay_v30_20261206.py':'25c52818e02f9578c64ca6896d368dd30fa3e1b5d5fe79f679ef7a1bc0291ea7',
}
for name,digest in sources.items():assert sha(R/name)==digest
assert sha(R/'PACKAGE_MANIFEST.json')=='21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9'
assert sha(R/'records/history/CHECKPOINT27_CP26_BASELINE_V30_20261206/PACKAGE_MANIFEST_CHECKPOINT26.json')==sha(R/'PACKAGE_MANIFEST.json')
DEST.mkdir()
j={'checkpoint':27,'created_utc':now(),'authorized_by':'root','workers_paused':True,'pause_scope':'All owned package and staging writes stopped after explicit worker handoffs; no build process active. Only declared generated text index and canonical package manifest may change during this freeze.','not_before_utc':'2026-12-06T22:03:06+00:00','authorize_text_bundle_preparation':True,'text_bundle_outputs':['records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V30_20261206.json'],'archive':str(DEST/'TOME_II_B_checkpoint_27.zip'),'external_text_bundle_path':str(DEST/'TEXT_ASSETS_CP27_V30.tar.xz'),'transport_only_archive_path':'records/TEXT_ASSETS_CP27_V30.tar.xz','external_direct_base_bundle_path':str(DEST/'DIRECT_BASE_ASSETS_CP27_V30.tar.xz'),'direct_base_transport_only_archive_path':'records/DIRECT_BASE_ASSETS_CP27_V30.tar.xz','reviewed_sources':[ident(R/name) for name in sources],'current_masters':state['current_master_identities'],'current_pdfs':state['current_pdfs'],'postpublication_audit':ident(audit),'actual_destination_free_bytes':shutil.disk_usage(DEST).free,'actual_workspace_free_bytes':shutil.disk_usage(R).free,'latest_review':33,'no_movement_counter':0,'next_review_utc':'2026-12-06T23:15:00+00:00','mathematical_status':'INCOMPLETE; Chapter4 active and unadmitted','due_time_delay':'Checkpoint was due after22:03:06; actual build stability, required visual inspection and scoped statement/credit/event preservation gates were completed before this freeze. No early extra checkpoint was created.','runtime_success_not_yet_claimed':True}
with F.open('x') as f:json.dump(j,f,indent=2);f.write('\n')
print(json.dumps(j,indent=2))
