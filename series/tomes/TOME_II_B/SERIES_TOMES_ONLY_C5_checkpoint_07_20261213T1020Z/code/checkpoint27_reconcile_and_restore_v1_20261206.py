#!/usr/bin/env python3
"""Close the interrupted, ineligible CP27 attempt; retain performed audit; restore missing supplied bytes."""
import datetime, hashlib, json, os, pathlib, shutil, stat, zipfile
R=pathlib.Path('/workspace/scratch/5bf771930fc0')
T=R/'TOME_II_B'
ME=pathlib.Path(__file__)
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def ident(p): return {'bytes':p.stat().st_size,'sha256':sha(p)}
def write_new(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f: json.dump(obj,f,indent=2,ensure_ascii=False);f.write('\n')
start=now()
old=T/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V30_20261206.json'
f=json.loads(old.read_text())
checks=[]
for e in f['reviewed_sources']+f['current_masters']+f['current_pdfs']+[f['postpublication_audit']]:
    got=ident(T/e['path'])
    assert got=={'bytes':e['bytes'],'sha256':e['sha256']}, (e['path'],got)
    checks.append({'path':e['path'],**got})
runtime=pathlib.Path('/dev/shm/tome_checkpoint27_v30_20261206T2233Z')
generated=T/'records/CHECKPOINT27_TEXT_ASSET_BUNDLE_INDEX_V30_20261206.json'
assert not runtime.exists()
assert not generated.exists()
release={
 'schema':'checkpoint27-interrupted-v30-release-v1','started_utc':start,'released_utc':now(),
 'original_freeze':{'path':str(old),**ident(old)},'verified_surviving_inputs':checks,
 'observed_missing_declared_outputs':[str(runtime),str(generated)],
 'old_process_collection':'Session 94820 collection returned the retained exec-server transport-disconnected/recovery-timeout error; no final preparer process status or size-gate result is available.',
 'eligibility':'The original attempt was already ineligible for publication: root continued after a failed guard-packet retainer, before that performed work was retained.',
 'failure_chronology':'The guard census payload list is entries; files_excluding_this_census is integer 9. The old generic retainer could not parse it. Its failure preceded the 22:34:46.641918 freeze. Do not silently substitute a successful retention in that chronology.',
 'scope_of_absence':'Declared runtime/index paths only; no unrestricted whole-host absence claim.',
 'new_staging_exception':'After executor return, root authorized new agent memory materialization only outside canonical TOME and old source/archives. No new staging byte is claimed as part of the old freeze.',
 'decision':'ABORT_OLD_ATTEMPT_AND_RELEASE_FREEZE. Retain actual work and failures; restore missing supplied bytes; use a fresh reviewed freeze for a new v30 preparation and actual size gate.',
 'archive_created_or_saved_by_this_attempt':False,'mathematical_status':'INCOMPLETE; Chapter4 remains active and unadmitted.'
}
release_path=T/'records/CHECKPOINT27_V30_INTERRUPTION_AND_RELEASE_V1_20261206.json'
write_new(release_path,release)
code_dest=T/'code/checkpoint27_reconcile_and_restore_v1_20261206.py'
assert not code_dest.exists()
shutil.copyfile(ME,code_dest)
g=R/'offline_exact_20261206/guard/checkpoint27_read_only_fallback_audit_v1_20261206'
cp=g/'FINAL_CENSUS_V1.json'
assert ident(cp)=={'bytes':2375,'sha256':'c4700a713152052ecfa9326ebee81dec70869f033212f92df3495085e59ebe1f'}
gc=json.loads(cp.read_text())
assert len(gc['entries'])==gc['files_excluding_this_census']==9
dest=T/'records/CHECKPOINT27_READ_ONLY_FALLBACK_AUDIT_V1_20261206'
assert not dest.exists(),str(dest)
for e in gc['entries']:
    p=g/e['path']
    assert ident(p)=={'bytes':e['bytes'],'sha256':e['sha256']},str(p)
    q=dest/e['path'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
    assert ident(q)==ident(p)
shutil.copyfile(cp,dest/cp.name)
assert ident(dest/cp.name)==ident(cp)
write_new(dest/'ROOT_RETENTION_RECEIPT_V1.json',{'actual_completed_utc':now(),'source':str(g),'source_census':ident(cp),'retained_payload_files':9,'retained_census_files':1,'all_hashes_exact':True,'previous_failed_retention_preserved_in':str(release_path)})
srczip=R/'upload/TOME_II_B.zip'
expected='45b76425c1f2802d7c3029837faa782d73c5ad110223defd7ca3556f4af8e29c'
assert sha(srczip)==expected
source=pathlib.Path('/tmp/tome_supplied_source_20261206T2114Z')
assert not source.exists(),str(source)
source.mkdir()
source_started=now(); entries=[]
with zipfile.ZipFile(srczip) as z:
    infos=z.infolist()
    assert len(infos)==8998 and all(not i.is_dir() for i in infos)
    assert sum(i.file_size for i in infos)==368845536
    assert shutil.disk_usage(source).free>368845536+128*1024*1024
    for i in infos:
        rel=pathlib.PurePosixPath(i.filename)
        assert not rel.is_absolute() and '..' not in rel.parts
        mode=i.external_attr>>16
        assert not stat.S_ISLNK(mode)
        q=source.joinpath(*rel.parts);q.parent.mkdir(parents=True,exist_ok=True)
        with z.open(i) as a,q.open('xb') as b: shutil.copyfileobj(a,b,1024*1024)
        assert q.stat().st_size==i.file_size
        entries.append({'path':i.filename,**ident(q)})
assert (R/'source').is_symlink() and (R/'source').resolve()==source
rec=T/'records/POST_RETURN_SOURCE_RESTORATION_20261206T2325Z'
write_new(rec/'SOURCE_CENSUS.json',{'actual_started_utc':source_started,'actual_completed_utc':now(),'source_archive':{'path':str(srczip),**ident(srczip)},'physical_root':str(source),'file_count':len(entries),'regular_bytes':sum(x['bytes'] for x in entries),'entries':entries,'restoration':'Exact local attached ZIP only; CRC checked by full ZipExtFile reads and every output hashed; no source content retained in deliverable.'})
write_new(rec/'ROOT_RECONCILIATION_RECEIPT.json',{'actual_started_utc':start,'actual_completed_utc':now(),'release':ident(release_path),'program':{'path':str(code_dest),**ident(code_dest)},'guard_retention':str(dest),'source_census':ident(rec/'SOURCE_CENSUS.json'),'restored_files':len(entries),'canonical_master_and_pdf_identities_unchanged':True})
print(json.dumps({'status':'PASS','completed_utc':now(),'release':str(release_path),'guard_retained':str(dest),'source_root':str(source),'restored_files':len(entries),'restored_regular_bytes':sum(x['bytes'] for x in entries),'masters_and_pdfs_exact':True}))

