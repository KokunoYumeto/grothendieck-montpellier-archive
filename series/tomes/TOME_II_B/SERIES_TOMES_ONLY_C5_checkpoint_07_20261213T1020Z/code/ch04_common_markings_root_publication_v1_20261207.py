#!/usr/bin/env python3
"""Apply the root-reviewed five-file transaction and run its separate readback."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import stat
import subprocess

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE / 'TOME_II_B'
PACKET = BASE / 'offline_exact_20261206/s2/post_return_20261206T2319Z/common_markings_master_streaming_v1_20261207'
REVIEW = BASE / 'offline_exact_20261206/root_common_markings_application_v1_20261207/review'
STAGE = Path('/dev/shm/tome_common_markings_master_stage_v1_20261207')
OUT = ROOT / 'records/CH04_COMMON_MARKINGS_MASTER_APPLICATION_V1_20261207'
VERIFY_OUT = REVIEW.parent / 'independent_readback'
OUTPUTS = ['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def ident(path):
    h = hashlib.sha256(); n = 0
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b); n += len(b)
    return {'bytes': n, 'sha256': h.hexdigest()}


def require(path, expected):
    assert ident(path) == {k: expected[k] for k in ('bytes','sha256')}, str(path)


def write(path, data):
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2); f.write('\n')


def record(path):
    return {'path': str(path), **ident(path)}


def main():
    resource.setrlimit(resource.RLIMIT_AS, (192 << 20, 192 << 20))
    assert not OUT.exists() and not VERIFY_OUT.exists()
    c = json.loads((PACKET/'APPLICATION_CONTRACT_V1.json').read_bytes())
    assert ident(PACKET/'APPLICATION_CONTRACT_V1.json') == {'bytes':27830,'sha256':'d29d8dddf930bc5b2025d0d5ea34d41bd396a671584c034fd3970cc060d81b9f'}
    manifest_path = REVIEW/'STAGED_OUTPUT_MANIFEST_V1.json'
    m = json.loads(manifest_path.read_bytes())
    assert m['status'] == 'PASS_STAGED_ONLY' and m['canonical_writes'] == 0
    assert m['counts'] == c['expected_counts']
    expected = {x['path']: x for x in m['outputs']}
    assert list(expected) == OUTPUTS and len(expected) == 5
    assert m['review_directory'] == str(REVIEW) and m['stage_directory'] == str(STAGE)
    assert m['before']['masters'] == c['baseline_masters']
    require(Path(m['approval']['path']), m['approval'])
    require(Path(m['reviewed_driver']['path']), m['reviewed_driver'])
    verifier = PACKET/'code/verify_common_markings_publication_v1.py'
    require(verifier, {'bytes':23835,'sha256':'db64c26c99190986e4604b8efddb00b1699122f9af11460011769aec38962008'})
    for path, identity in c['baseline_masters'].items():
        require(ROOT/path, identity)
    for row in c['current_source_files']:
        require(ROOT/row['path'], row)
    visual = json.loads((ROOT/c['evidence']['visual']['path']).read_bytes())
    pdf_guards = {ed+'.'+ext: data[ext] for ed,data in visual['editions'].items() for ext in ('pdf','aux')}
    for name, identity in pdf_guards.items():
        require(ROOT/name, identity)
    for name, identity in expected.items():
        require(STAGE/name, identity)
    capacity = os.statvfs(ROOT)
    assert capacity.f_bavail*capacity.f_frsize > sum(x['bytes'] for x in expected.values()) + 8*1048576
    OUT.mkdir()
    retained = []
    for src in sorted(REVIEW.rglob('*')):
        if not src.is_file():
            continue
        assert not src.is_symlink()
        dst = OUT/'staged_review'/src.relative_to(REVIEW)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src,dst); os.chmod(dst,stat.S_IMODE(src.stat().st_mode))
        require(dst,ident(src)); retained.append(record(dst))
    approval = {
        'status':'APPROVED_EXACT_SCOPED_FIVE_MASTER_PUBLICATION',
        'actual_root_preview_review_completed_utc':now(),
        'prepared_manifest':record(manifest_path),
        'root_read_scope':'Root read all four actual current row statements, status/credit/reason fields, live check scope and event references; all 29 event identity/date/type/outcome/source fields; six complete literature rows; full manifest semantics and all five output identities. Large historical nested prior objects were retained exactly and checked by the reviewed stager, not falsely described as newly read in full.',
        'scope':{'two_source_updates':['IDX-07607','IDX-07599'],'two_own_insertions':c['targets'][1::2],
                 'added_events':29,'appended_amendments':4,'literature_after':241,'backlinks_after':155},
        'historical_originals_and_checks_preserved':True,
        'source_rows_8436_order_unchanged':True,
        'pending_07869_and_07287_unchanged':True,
        'chapter4_admitted':False,
        'retained_small_review_files':retained,
        'publication_requires_fresh_candidate_baseline_and_pdf_guards':True,
    }
    write(OUT/'ROOT_ACTUAL_PREVIEW_APPROVAL_V1.json',approval)
    # All temporary complete files are prepared and authenticated before any
    # replace. Each is then moved to its final canonical name, leaving no extra
    # full-master backup in the deliverable.
    temp = OUT/'complete_candidates_before_replace'
    temp.mkdir()
    for index,name in enumerate(OUTPUTS):
        dst = temp/str(index)
        with (STAGE/name).open('rb') as src, dst.open('xb') as f:
            shutil.copyfileobj(src,f,1048576)
            f.flush(); os.fsync(f.fileno())
        os.chmod(dst,stat.S_IMODE((ROOT/name).stat().st_mode))
        require(dst,expected[name])
    for path, identity in c['baseline_masters'].items():
        require(ROOT/path,identity)
    for name,identity in pdf_guards.items():
        require(ROOT/name,identity)
    started = now()
    write(OUT/'PRE_APPLICATION_V1.json',{'actual_started_utc':started,'prepared_manifest':record(manifest_path),
          'before':c['baseline_masters'],'pdf_guards':pdf_guards,'candidate_outputs':m['outputs'],
          'scope':'Only the five explicitly reviewed masters; complete candidates already checked; protected files remain unchanged.'})
    replaced = []
    try:
        for index,name in enumerate(OUTPUTS):
            os.replace(temp/str(index), ROOT/name)
            replaced.append(name)
        for name,identity in expected.items():
            require(ROOT/name,identity)
        for name,identity in m['protected_unchanged'].items():
            require(ROOT/name,identity)
        for name,identity in pdf_guards.items():
            require(ROOT/name,identity)
    except BaseException as exc:
        write(OUT/'APPLICATION_INTERRUPTION_V1.json',{'actual_utc':now(),'replaced':replaced,
              'exception_type':type(exc).__name__,'message':str(exc),'full_application_claimed':False})
        raise
    temp.rmdir()
    receipt = {'status':'APPLIED','canonical_master_publication':True,'actual_started_utc':started,
               'actual_applied_utc':now(),'prepared_manifest_sha256':ident(manifest_path)['sha256'],
               'prepared_manifest':record(manifest_path),'outputs':m['outputs'],'counts':m['counts'],
               'protected_unchanged':m['protected_unchanged'],'pdf_guards_unchanged':pdf_guards,
               'originals_history_retained_via_exact_prefixes_and_changed_row_beforeimages':True,
               'no_complete_master_backups_added':True,'chapter4_admitted':False,
               'independent_postapplication_readback_pending_at_this_receipt':True}
    application_path=OUT/'ACTUAL_APPLICATION_RECEIPT_V1.json'
    write(application_path,receipt)
    command=['/usr/bin/python3','-u',str(verifier),'--prepared-manifest',str(manifest_path),
             '--application-receipt',str(application_path),'--output',str(VERIFY_OUT)]
    execution={'actual_started_utc':now(),'command':command,'application_receipt':record(application_path)}
    write(OUT/'PRE_INDEPENDENT_READBACK_EXECUTION_V1.json',execution)
    with (OUT/'readback_stdout.txt').open('xb') as stdout,(OUT/'readback_stderr.txt').open('xb') as stderr:
        proc=subprocess.Popen(command,stdout=stdout,stderr=stderr)
        pid,status,usage=os.wait4(proc.pid,0);proc.returncode=os.waitstatus_to_exitcode(status)
    execution.update({'actual_completed_utc':now(),'exit_code':proc.returncode,'actual_wait_status':status,
                      'actual_child_maxrss_kib':usage.ru_maxrss,'stdout':ident(OUT/'readback_stdout.txt'),
                      'stderr':ident(OUT/'readback_stderr.txt')})
    write(OUT/'ACTUAL_INDEPENDENT_READBACK_EXECUTION_V1.json',execution)
    assert proc.returncode==0
    src=VERIFY_OUT/'POSTAPPLICATION_EXACT_READBACK_V1.json'
    report=json.loads(src.read_bytes());assert report['status']=='PASS_EXACT_POSTAPPLICATION_READBACK'
    dst=OUT/src.name;shutil.copyfile(src,dst);require(dst,ident(src))
    print(json.dumps({'status':'APPLIED_AND_INDEPENDENT_READBACK_PASSED','actual_completed_utc':now(),
                      'application':record(application_path),'readback':record(dst),'execution':execution},indent=2))


if __name__=='__main__':
    main()
