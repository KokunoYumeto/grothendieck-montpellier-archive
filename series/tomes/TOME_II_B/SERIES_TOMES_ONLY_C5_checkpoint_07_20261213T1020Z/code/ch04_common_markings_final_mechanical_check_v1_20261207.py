#!/usr/bin/env python3
"""Run the unchanged supplied checker after actual common-markings readback."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess

ROOT=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
REC=ROOT/'records/CH04_COMMON_MARKINGS_FINAL_MECHANICAL_CHECK_V1_20261207'
CHECKER=ROOT.parent/'source/tools/tome_done.py'
CHECKER_SHA='ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
APPLICATION=ROOT/'records/CH04_COMMON_MARKINGS_MASTER_APPLICATION_V1_20261207/ACTUAL_APPLICATION_RECEIPT_V1.json'
READBACK=ROOT/'records/CH04_COMMON_MARKINGS_POSTVERIFIER_V2_ROOT_20261207/POSTAPPLICATION_EXACT_READBACK_V2.json'
PATHS=['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv',
       'records/INVENTORY_AMENDMENTS.jsonl','records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv',
       'NEW_FINDINGS.md','TOME.pdf','TOME.aux','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.aux']


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def fp(path,mode=False):
    h=hashlib.sha256();n=0
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):
            h.update(b);n+=len(b)
    x={'bytes':n,'sha256':h.hexdigest()}
    if mode:x['mode']=stat.S_IMODE(path.stat().st_mode)
    return x


def write(path,data):
    with path.open('x') as f:
        json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')


def main():
    assert not REC.exists()
    assert fp(CHECKER)=={'bytes':14929,'sha256':CHECKER_SHA}
    assert fp(APPLICATION)=={'bytes':2816,'sha256':'3ffb8277d33577d27fdf08c066b8b197515112f27a1a90cfc2d963a454fbe497'}
    assert fp(READBACK)=={'bytes':2706,'sha256':'a7c928094d27c1932526fb23e51dd1704f3243d444e03f6b19d96398385ffd31'}
    applied=json.loads(APPLICATION.read_bytes());verified=json.loads(READBACK.read_bytes())
    assert applied['status']=='APPLIED' and verified['status']=='PASS_EXACT_POSTAPPLICATION_READBACK'
    before={n:fp(ROOT/n,True) for n in PATHS}
    for row in applied['outputs']:
        assert {k:before[row['path']][k] for k in ('bytes','sha256')}=={k:row[k] for k in ('bytes','sha256')}
    for row in verified['canonical_outputs']:
        path=Path(row['path']);assert fp(path)=={k:row[k] for k in ('bytes','sha256')}
    assert (ROOT/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
    REC.mkdir()
    quote=ROOT/'QUOTE_CANDIDATES.tsv'
    quote_before=None
    if quote.exists():
        quote_before=fp(quote)
        with (REC/'QUOTE_CANDIDATES_BEFORE_CHECKER.tsv').open('xb') as f:f.write(quote.read_bytes())
    command=['/usr/bin/python3',str(CHECKER),str(ROOT.parent/'source')]
    started=now()
    write(REC/'PRE_EXECUTION.json',{'actual_started_utc':started,'command':command,'cwd':str(ROOT),
          'checker':fp(CHECKER),'protected_before':before,'quote_candidates_before':quote_before,
          'chapter4_admitted':False})
    with (REC/'STDOUT.txt').open('xb') as out,(REC/'STDERR.txt').open('xb') as err:
        proc=subprocess.Popen(command,cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONMALLOC='malloc'),stdout=out,stderr=err)
        pid,status,usage=os.wait4(proc.pid,0);proc.returncode=os.waitstatus_to_exitcode(status)
    completed=now();after={n:fp(ROOT/n,True) for n in PATHS}
    stdout=(REC/'STDOUT.txt').read_text();last=stdout.strip().splitlines()[-1] if stdout.strip() else ''
    receipt={'actual_started_utc':started,'actual_completed_utc':completed,'command':command,'cwd':str(ROOT),
             'exit_code':proc.returncode,'actual_wait_status':status,'last_stdout_line':last,
             'actual_child_max_rss_kib':usage.ru_maxrss,'unmodified_checker_before_sha256':CHECKER_SHA,
             'unmodified_checker_after':fp(CHECKER),'protected_files_before':before,'protected_files_after':after,
             'protected_files_before_and_after':before if before==after else None,
             'all_protected_files_unchanged':before==after,'actual_application_receipt':fp(APPLICATION),
             'actual_exact_postapplication_readback':fp(READBACK),'stdout':fp(REC/'STDOUT.txt'),'stderr':fp(REC/'STDERR.txt'),
             'quote_candidates_before':quote_before,'quote_candidates_after':fp(quote) if quote.exists() else None,
             'scope':'Mechanical validation after the actually applied common-markings metadata and exact independent V2 readback. The complete eleven protected identities include modes. This does not constitute a mathematical proof, chapter admission, or whole-tome completion.',
             'chapter4_admitted':False,'whole_tome_complete':False}
    write(REC/'ACTUAL_CHECKER_RECEIPT.json',receipt)
    print(json.dumps({k:receipt[k] for k in ['actual_started_utc','actual_completed_utc','exit_code','last_stdout_line','actual_child_max_rss_kib','all_protected_files_unchanged','chapter4_admitted']},indent=2))
    assert before==after and fp(CHECKER)['sha256']==CHECKER_SHA
    assert proc.returncode==0 and last=='complete','Actual checker result retained; resolve its specific report.'


if __name__=='__main__':main()
