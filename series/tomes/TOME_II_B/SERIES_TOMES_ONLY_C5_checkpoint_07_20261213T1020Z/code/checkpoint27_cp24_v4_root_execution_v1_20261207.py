"""Observe the reviewed seven-phase exact recovery with separate actual records."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, resource, shutil, subprocess

R = Path(__file__).resolve().parents[1]
P = R.parent / 'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_cp24_loss_recovery_v4_20261207/code/recover_and_verify_cp24_compact_v4_20261207.py'
D = R / 'records/CHECKPOINT27_CP24_V4_ROOT_ACTUAL_EXECUTION_20261207'
OUT = Path('/tmp/tome_checkpoint27_cp24_exact_recovery_v4_20261207')

def now(): return datetime.now(timezone.utc).isoformat()
def fp(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
def put(p,x):p.write_text(json.dumps(x,indent=2)+'\n')

assert fp(P)=={'bytes':36592,'sha256':'601ea0aee7d353eab0e087531f0c9b129addb9f1195a6a41a5f1c56d8069bce9'}
review=R/'records/CHECKPOINT27_CP24_FRESH_RECOVERY_V4_SOURCE_REVIEW_20261207/ROOT_SOURCE_REVIEW_AND_EXECUTION_BOUNDARY_V1.json'
assert fp(review)['sha256']=='3e86a5711404985d06a2c33072e42f4d93ed9ba5dc23183ca35260e24dc8cd06'
build=R/'records/CH04_COMMON_MARKINGS_DUAL_BUILD_SIXTH_GC_20261207/ACTUAL_RUNTIME_RECEIPT.json'
assert json.loads(build.read_bytes())['status']=='BUILD_COMPLETED_VISUAL_REVIEW_PENDING'
assert not D.exists() and not OUT.exists()
assert shutil.disk_usage('/tmp').free>=1644246489
D.mkdir()
masters=['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv',
         'records/INVENTORY_AMENDMENTS.jsonl','NEW_FINDINGS.md',
         'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv']
guards={n:fp(R/n) for n in masters}
command=['/usr/bin/python3','-u',str(P),'run','--output-root',str(OUT)]
receipt={'actual_started_utc':now(),'status':'RUNNING','command':command,'review':fp(review),
         'program':fp(P),'completed_dual_build':fp(build),
         'actual_available_bytes_before_start':shutil.disk_usage('/tmp').free,
         'protected_master_guards':guards,'recovery_is_not_production_checkpoint':True}
put(D/'ACTUAL_ROOT_EXECUTION_V1.json',receipt)
print(json.dumps({'actual_started_utc':receipt['actual_started_utc'],'status':'RUNNING','runtime':str(OUT)}),flush=True)
def cap():
    old=resource.getrlimit(resource.RLIMIT_AS)
    value=192*1048576
    assert all(x==resource.RLIM_INFINITY or value<=x for x in old)
    resource.setrlimit(resource.RLIMIT_AS,(value,value))
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',LC_ALL='C')
with (D/'root_stdout.txt').open('x') as out,(D/'root_stderr.txt').open('x') as err:
    child=subprocess.Popen(command,cwd=R,env=env,stdout=out,stderr=err,preexec_fn=cap)
    pid,status,usage=os.wait4(child.pid,0);assert pid==child.pid
    child.returncode=os.waitstatus_to_exitcode(status)
receipt.update(actual_completed_utc=now(),exit_code=child.returncode,wait_status=status,
               actual_child_maxrss_kib=usage.ru_maxrss,stdout=fp(D/'root_stdout.txt'),
               stderr=fp(D/'root_stderr.txt'),program_unchanged=fp(P)==receipt['program'],
               master_guards_unchanged=all(fp(R/n)==x for n,x in guards.items()))
receipt['status']='RECOVERY_PROCESS_COMPLETED_FULL_RECEIPT_REVIEW_PENDING' if child.returncode==0 else 'RECOVERY_PROCESS_FAILED_ACTUAL_EVIDENCE_RETAINED'
put(D/'ACTUAL_ROOT_EXECUTION_V1.json',receipt)
print(json.dumps({k:receipt[k] for k in ('actual_completed_utc','status','exit_code','actual_child_maxrss_kib','master_guards_unchanged')}),flush=True)
assert child.returncode==0
assert receipt['program_unchanged'] and receipt['master_guards_unchanged']
