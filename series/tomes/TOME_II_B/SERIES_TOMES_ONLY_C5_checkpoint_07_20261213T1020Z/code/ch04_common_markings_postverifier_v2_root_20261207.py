#!/usr/bin/env python3
"""Retain the narrowly corrected consumer and verify already-applied masters."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import stat
import subprocess

BASE=Path('/workspace/scratch/5bf771930fc0')
ROOT=BASE/'TOME_II_B'
PACKET=BASE/'offline_exact_20261206/s2/post_return_20261206T2319Z/common_markings_postverifier_v2_20261207'
OUT=ROOT/'records/CH04_COMMON_MARKINGS_POSTVERIFIER_V2_ROOT_20261207'
REVIEW=BASE/'offline_exact_20261206/root_common_markings_application_v1_20261207/review'
READBACK=REVIEW.parent/'independent_readback_v2'
APPLICATION=ROOT/'records/CH04_COMMON_MARKINGS_MASTER_APPLICATION_V1_20261207/ACTUAL_APPLICATION_RECEIPT_V1.json'


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def ident(path):
    h=hashlib.sha256();n=0
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):
            h.update(b);n+=len(b)
    return {'bytes':n,'sha256':h.hexdigest()}


def require(path,row):
    assert ident(path)=={k:row[k] for k in ('bytes','sha256')},str(path)


def write(path,data):
    with path.open('x') as f:
        json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')


def main():
    resource.setrlimit(resource.RLIMIT_AS,(192<<20,192<<20))
    assert not OUT.exists() and not READBACK.exists()
    census_path=PACKET/'FINAL_CENSUS_V2.json'
    assert ident(census_path)['sha256']=='f8b0205f2e6c7103348421675fb0acac11946a887d6e3ece47e78c86f76a89ca'
    census=json.loads(census_path.read_bytes())
    assert census['payload_files']==4 and census['payload_bytes']==30751
    for row in census['files']:
        src=Path(row['path']);assert src.is_relative_to(PACKET) and not src.is_symlink();require(src,row)
    source=PACKET/'code/verify_common_markings_publication_v2.py'
    require(source,{'bytes':24457,'sha256':'1280cfeac3c5936b5856c5a61732b74fab91cdbf19fadb5200f29e79f8ac2bf1'})
    require(APPLICATION,{'bytes':2816,'sha256':'3ffb8277d33577d27fdf08c066b8b197515112f27a1a90cfc2d963a454fbe497'})
    application=json.loads(APPLICATION.read_bytes())
    guards={x['path']:{k:x[k] for k in ('bytes','sha256')} for x in application['outputs']}
    guards.update(application['protected_unchanged']);guards.update(application['pdf_guards_unchanged'])
    for name,row in guards.items():require(ROOT/name,row)
    manifest=REVIEW/'STAGED_OUTPUT_MANIFEST_V1.json'
    assert ident(manifest)['sha256']==application['prepared_manifest_sha256']
    OUT.mkdir()
    for src in [Path(x['path']) for x in census['files']]+[census_path]:
        dst=OUT/'source_packet'/src.relative_to(PACKET)
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src,dst);os.chmod(dst,stat.S_IMODE(src.stat().st_mode));require(dst,ident(src))
    approval={'status':'NARROW_SUCCESSOR_SOURCE_APPROVED_FOR_READ_ONLY_EXECUTION',
              'actual_root_review_completed_utc':now(),'source':{'path':str(source),**ident(source)},
              'complete_diff_read':{'path':str(PACKET/'VERIFIER_V1_TO_V2.diff'),**ident(PACKET/'VERIFIER_V1_TO_V2.diff')},
              'review_scope':'Root previously read every line of V1 and both exact helpers; now read the complete V2 diff, review, source receipt and census. Only canonical historical packet binding, full tuple/EID-multiset validation, and result basename change.',
              'concrete_failure':'V1 incorrectly required 155 unique EIDs. The old153 full link identities legitimately contain137 distinct EIDs; the actual155 identities contain139 EIDs. All old153 identity tuples and order were already preserved.',
              'corrected_invariant':'All155 complete identity tuples unique; the exact inherited EID multiset plus precisely two distinct absent new EIDs; all155 actual-aux checks remain.',
              'v1_failure_retained':True,'master_reapplication':False,'canonical_master_changes_authorized':False,
              'protected_before':guards}
    write(OUT/'ROOT_SOURCE_APPROVAL_V2.json',approval)
    command=['/usr/bin/python3','-u',str(source),'--prepared-manifest',str(manifest),
             '--application-receipt',str(APPLICATION),'--output',str(READBACK)]
    execution={'actual_started_utc':now(),'command':command,'source':ident(source)}
    write(OUT/'PRE_EXECUTION_V2.json',execution)
    with (OUT/'stdout.txt').open('xb') as stdout,(OUT/'stderr.txt').open('xb') as stderr:
        proc=subprocess.Popen(command,stdout=stdout,stderr=stderr)
        pid,status,usage=os.wait4(proc.pid,0);proc.returncode=os.waitstatus_to_exitcode(status)
    after={name:ident(ROOT/name) for name in guards}
    execution.update({'actual_completed_utc':now(),'exit_code':proc.returncode,'actual_wait_status':status,
                      'actual_child_maxrss_kib':usage.ru_maxrss,'stdout':ident(OUT/'stdout.txt'),
                      'stderr':ident(OUT/'stderr.txt'),'all_eleven_protected_files_unchanged':after==guards})
    write(OUT/'ACTUAL_EXECUTION_V2.json',execution)
    assert proc.returncode==0 and after==guards
    src=READBACK/'POSTAPPLICATION_EXACT_READBACK_V2.json'
    report=json.loads(src.read_bytes());assert report['status']=='PASS_EXACT_POSTAPPLICATION_READBACK'
    dst=OUT/'POSTAPPLICATION_EXACT_READBACK_V2.json';shutil.copyfile(src,dst);require(dst,ident(src))
    print(json.dumps({'status':'PASS_EXACT_POSTAPPLICATION_READBACK','actual_execution':execution,
                      'retained_readback':{'path':str(dst),**ident(dst)},'assertions':report['assertions_passed']},indent=2))


if __name__=='__main__':main()
