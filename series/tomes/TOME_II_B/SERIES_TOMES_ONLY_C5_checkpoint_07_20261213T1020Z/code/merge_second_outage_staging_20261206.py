"""Merge the frozen post-checkpoint staging tree without replacing different bytes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, shutil, tempfile

STAGE=Path('/workspace/scratch/5bf771930fc0/memory_recovery_20261206_1233/TOME_II_B')
ROOT=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
RECEIPT=ROOT/'records/SECOND_OUTAGE_STAGING_MERGE_20261206.json'

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def utc():return datetime.now(timezone.utc).isoformat()
def require(c,m):
    if not c:raise RuntimeError(m)

started=utc()
require((ROOT/'records/CHECKPOINT21_SECOND_ACTUAL_RESTORATION_20261206.json').is_file(),
        'Verified baseline receipt missing')
require(not RECEIPT.exists(),'Choose a new immutable merge receipt')
plan=[]
for p in sorted(STAGE.rglob('*')):
    require(not p.is_symlink(),'Staging symlink is not allowed: '+str(p))
    if not p.is_file():continue
    name=p.relative_to(STAGE).as_posix()
    require(name not in {'INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','REPORT.md',
                         'PACKAGE_MANIFEST.json','TOME.tex','TOME_WITH_HIS_TEXT.tex'},
            'Unexpected canonical-file mutation in staging: '+name)
    require(not name.lower().endswith('.zip'),'Nested checkpoint is forbidden')
    target=ROOT/name
    size=p.stat().st_size;digest=sha(p)
    if target.exists():
        require(target.is_file() and not target.is_symlink()
                and target.stat().st_size==size and sha(target)==digest,
                'Conflicting existing bytes: '+name)
        disposition='identical-existing'
    else:disposition='new'
    plan.append({'path':name,'bytes':size,'sha256':digest,'disposition':disposition})
for row in plan:
    source=STAGE/row['path'];target=ROOT/row['path']
    require(source.stat().st_size==row['bytes'] and sha(source)==row['sha256'],
            'Staging bytes changed before copy: '+row['path'])
    if row['disposition']=='new':
        target.parent.mkdir(parents=True,exist_ok=True)
        require(not target.exists(),'Concurrent target creation: '+row['path'])
        fd,tmp=tempfile.mkstemp(prefix=target.name+'.merge-',dir=target.parent)
        os.close(fd)
        try:
            shutil.copy2(source,tmp)
            require(Path(tmp).stat().st_size==row['bytes'] and sha(Path(tmp))==row['sha256'],
                    'Temporary readback mismatch')
            require(not target.exists(),'Concurrent target creation at install')
            os.link(tmp,target)
        finally:
            Path(tmp).unlink(missing_ok=True)
    require(target.stat().st_size==row['bytes'] and sha(target)==row['sha256'],
            'Final destination differs: '+row['path'])
actual=[p.relative_to(STAGE).as_posix() for p in sorted(STAGE.rglob('*')) if p.is_file()]
require(actual==[r['path'] for r in plan],'Staging census changed during merge')
for row in plan:
    require(sha(STAGE/row['path'])==row['sha256'],'Staging final hash differs')
receipt={'started_utc':started,'completed_and_full_readback_utc':utc(),
         'status':'ALL STAGED AUTHORING BYTES MERGED; NO DIFFERENT EXISTING FILE REPLACED',
         'stage':str(STAGE),'production_root':str(ROOT),'files':plan,
         'new_files':sum(r['disposition']=='new' for r in plan),
         'identical_existing_files':sum(r['disposition']=='identical-existing' for r in plan),
         'source_stage_retained':True,'master_mutations':False,
         'code_sha256':sha(Path(__file__)),
         'scope':'This merge does not recreate unavailable post-CP21 files or admit a theorem; missing old bytes remain explicitly historical-only until reconstructed under new versions.'}
RECEIPT.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
require(json.loads(RECEIPT.read_text())==receipt,'Receipt readback failed')
print(json.dumps({'receipt':str(RECEIPT),'sha256':sha(RECEIPT),'files':len(plan),
                  'new':receipt['new_files'],'identical':receipt['identical_existing_files'],
                  'completed_utc':receipt['completed_and_full_readback_utc']},indent=2))
