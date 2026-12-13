#!/usr/bin/env python3
"""Retain the actual rejected count and release the CP27 v30 retry1 snapshot."""
import datetime,hashlib,json,pathlib,shutil
R=pathlib.Path('/workspace/scratch/5bf771930fc0');T=R/'TOME_II_B'
E=pathlib.Path('/tmp/tome_checkpoint27_v30_retry1_20261206T2325Z')
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def ident(p):return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
def write(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
start=now()
prep=json.loads((E/'prepare/ACTUAL_EXECUTION.json').read_text())
wr=json.loads((E/'writer/ACTUAL_EXECUTION.json').read_text())
plan=json.loads((E/'writer/stdout.txt').read_text())
assert prep['exit_code']==0 and wr['exit_code']==1
assert plan['predicted_archive_bytes']==549572871
assert plan['required_maximum_bytes']==535822336
assert plan['excess_bytes']==13750535
assert plan['archive_exists_at_failure'] is False
assert not (E/'TOME_II_B_checkpoint_27.zip').exists()
assert sha(T/'PACKAGE_MANIFEST.json')=='21758b5eb6937f005f56b8cc1753801c8570a724666a28af26136572b5bb26c9'
freeze=T/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V30_RETRY1_20261206.json'
idx=T/'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V30_20261206.json'
assert sha(idx)=='ae1614faa499fce603327a8c29eccb8ddcd3c2058b0adcd42c1073a94553bb5a'
dest=T/'records/CHECKPOINT27_V30_RETRY1_ACTUAL_SIZE_FAILURE_20261206'
assert not dest.exists()
release={
 'started_utc':start,'released_utc':now(),'freeze':ident(freeze),
 'decision':'RELEASE_AFTER_ACTUAL_PRE_ZIP_SIZE_REJECTION; no archive was created or saved.',
 'actual_size_plan':plan,'prepare_execution':prep,'writer_execution':wr,
 'index_preserved_unchanged':ident(idx),
 'external_encodings_preserved':[ident(E/'TEXT_ASSETS_CP27_V30.tar.xz'),ident(E/'DIRECT_BASE_ASSETS_CP27_V30.tar.xz')],
 'encoding_scope':'These deterministic intermediate transports remain outside the logical deliverable tree. Their exact identities, full index, producing program and actual logs are retained; they are not duplicated as new logical payload.',
 'next_gate':'Review actual component counts and a bounded lossless recompression plan; do not prune any deliverable/history/PDF/screenshot or raise the limit.',
 'mathematical_state':'INCOMPLETE; Chapter4 active and unadmitted; review34 counter0.'
}
write(dest/'FREEZE_RELEASE_AND_REJECTED_COUNT.json',release)
# No input mutation occurred before the rejected writer completed.
items=[]
for phase in ['prepare','writer']:
 for p in sorted((E/phase).iterdir()):
  if p.is_file():
   q=dest/phase/p.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);assert sha(p)==sha(q);items.append(ident(q))
q=T/'code/checkpoint27_record_size_failure_and_release_v1_20261206.py'
assert not q.exists();shutil.copyfile(__file__,q)
before=[]
for n in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']:
 before.append({'relative_path':n,**ident(T/n),'reconstruction_rule':'Read this many initial bytes of the appended current file and verify this SHA256.'})
note=f"""
\n## {now()} — Actual v30 retry1 size gate

Preparation completed23:40:14 with exact pre/post census equality and only its declared index added;128MiB process cap, observed child RSS95044KiB. The unchanged writer, under192MiB, rejected its actual frozen plan at23:43:38:549572871bytes exceed535822336 by13750535. Its archive existence test was false; noZIP was opened or saved. The exact diagnostic re-raised the original gate exception. Full actual logs, receipts, index and encoding identities are retained; the external deterministic transports remain preserved outside the logical tree. The snapshot is released for a reviewed lossless correction. This is packaging, not mathematical movement; review34 counter remains0 and the tome remainsINCOMPLETE.
"""
for e in before:
 p=T/e['relative_path']
 with p.open('a') as f:f.write(note)
 with p.open('rb') as f:assert hashlib.sha256(f.read(e['bytes'])).hexdigest()==e['sha256']
write(dest/'APPENDED_INPUT_PREFIX_RECONSTRUCTION.json',{'actual_utc':now(),'original_freeze_input_beforeimages':before,'all_prefix_hashes_verified_after_append':True})
write(dest/'RETENTION_RECEIPT.json',{'actual_completed_utc':now(),'retained_phase_files':items,'index':ident(idx),'program':ident(q),'external_transports_unchanged':[ident(E/'TEXT_ASSETS_CP27_V30.tar.xz'),ident(E/'DIRECT_BASE_ASSETS_CP27_V30.tar.xz')],'no_zip_created':True})
print(json.dumps({'status':'PASS','released_utc':release['released_utc'],'predicted':549572871,'limit':535822336,'excess':13750535,'phase_files_retained':len(items),'archive_created':False}))

