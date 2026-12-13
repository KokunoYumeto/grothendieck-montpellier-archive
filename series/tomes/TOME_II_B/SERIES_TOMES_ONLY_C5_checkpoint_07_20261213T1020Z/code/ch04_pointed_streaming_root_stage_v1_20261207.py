"""Retain reviewed bounded successors, approve exact staging, and record its run."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,shutil,subprocess
B=Path('/workspace/scratch/5bf771930fc0');R=B/'TOME_II_B'
S=B/'offline_exact_20261206/s2/post_return_20261206T2319Z/pointed_master_streaming_v4_20261207T0208Z'
D=R/'records/CH04_POINTED_FIBRATION_MASTER_STREAMING_V4_20261207'
P=R/'records/CH04_POINTED_FIBRATION_MASTER_TRANSACTION_V1_20261207'
G=R/'records/CH04_POINTED_FIBRATION_ROOT_PUBLIC_GATES_V3_20261207'
RUN=B/'offline_exact_20261206/root/pointed_master_stage_runtime_v4_20261207'
REVIEW=B/'offline_exact_20261206/root/pointed_master_stage_review_v4_20261207'
STAGE=Path('/dev/shm/tome_pointed_master_application_v4_20261207')
def now():return datetime.now(timezone.utc).isoformat()
def fp(p,base=None):
 h=hashlib.sha256();n=0
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b);n+=len(b)
 x={'bytes':n,'sha256':h.hexdigest()}
 return {'path':p.relative_to(base).as_posix(),**x} if base is not None else x
def put(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 started=now();c=S/'FINAL_STREAMING_PACKET_CENSUS_V1.json'
 assert fp(c)['sha256']=='720f9decbe0633da0c453c07cb64c89692c2f5ba6bf43fdcf63a4fcda9dc504c'
 rows=json.loads(c.read_bytes())['files_excluding_this_census']
 assert {p.relative_to(S).as_posix() for p in S.rglob('*') if p.is_file()}=={x['path'] for x in rows}|{c.name}
 assert not D.exists() and not RUN.exists() and not REVIEW.exists() and not STAGE.exists()
 for x in rows:
  p=S/x['path'];assert not p.is_symlink();assert fp(p)=={k:x[k] for k in ('bytes','sha256')};assert oct(p.stat().st_mode&0o777)==x['mode']
 shutil.copytree(S,D)
 for x in rows:assert fp(D/x['path'])=={k:x[k] for k in ('bytes','sha256')}
 assert fp(D/c.name)==fp(c)
 codefiles=['prepare_pointed_master_application_v4.py','verify_pointed_publication_v3.py','raw_records_streaming_v1.py']
 for name in codefiles:
  dest=P/'code'/name;assert not dest.exists();shutil.copy2(D/'code'/name,dest);assert fp(dest)==fp(D/'code'/name)
 approval=json.loads((G/'ROOT_SOURCE_REVIEW_APPROVAL_V1.json').read_bytes())
 approval.update(actual_utc=now(),reviewed_driver=fp(P/'code/prepare_pointed_master_application_v4.py',P),reviewed_verifier=fp(P/'code/verify_pointed_publication_v3.py',P))
 approval['reviewed_streaming_helper']=fp(P/'code/raw_records_streaming_v1.py',P)
 approval['note']='Root fully read every line of V4 in three bounded outputs, the complete new streaming helper, the complete verifier successor diff against the previously fully read verifier, the entire control source and full guide. Full original statement/source/gate/identity/provenance checks remain. One-record TSV iteration, exact incremental source-order digest, full EOF, before/after fingerprints, bounded history prefix/tails and192MiB nonraising address-space ceiling are accepted. Root read the actual bounded-control scope:18979 checks,13 adverse controls, actual complete read-only inventory/events scans,19892KiB RSS; no full candidate stage or postpublication success is inferred from those controls.'
 approval['predecessor_source_review']=fp(G/'ROOT_SOURCE_REVIEW_APPROVAL_V1.json',R)
 approval['retained_complete_successor_packet_census']=fp(D/c.name,R)
 ap=G/'ROOT_SOURCE_REVIEW_APPROVAL_STREAMING_V4.json';put(ap,approval)
 gate=json.loads((G/'ACTUAL_PUBLICATION_GATES_V3.json').read_bytes())
 gate.update(reviewed_driver=approval['reviewed_driver'],source_review_record=fp(ap,R),actual_accepted_utc=now())
 gate['previous_complete_gate']=fp(G/'ACTUAL_PUBLICATION_GATES_V3.json',R)
 gate['note']='The actual mathematical, source, successful fifth build and two-edition visual gates are unchanged. This successor binds only the newly reviewed bounded streaming driver. The previous staging runtime returned-9 before any output directory, cause unestablished; no canonical publication has yet occurred.'
 gp=G/'ACTUAL_PUBLICATION_GATES_V3_STREAMING_V4.json';put(gp,gate)
 put(D/'ROOT_REVIEWED_RETENTION_AND_APPROVAL_V1.json',{'actual_started_utc':started,'actual_completed_utc':now(),'packet_files':len(rows)+1,'census':fp(c),'source_approval':fp(ap,R),'gate':fp(gp,R),'copied_new_code':[fp(P/'code'/n,R)for n in codefiles],'canonical_master_publication':False})
 RUN.mkdir(parents=True)
 command=['/usr/bin/python3',str(P/'code/prepare_pointed_master_application_v4.py'),'--gates',str(gp),'--review',str(REVIEW),'--stage',str(STAGE)]
 runtime={'actual_started_utc':now(),'command':command,'driver':fp(P/'code/prepare_pointed_master_application_v4.py',R)}
 put(RUN/'PRE_EXECUTION.json',runtime)
 with (RUN/'stdout.txt').open('xb') as out,(RUN/'stderr.txt').open('xb') as err:
  child=subprocess.Popen(command,stdout=out,stderr=err,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
  pid,status,usage=os.wait4(child.pid,0);child.returncode=os.waitstatus_to_exitcode(status)
 runtime.update(actual_completed_utc=now(),exit_code=child.returncode,actual_max_rss_kib=usage.ru_maxrss,stdout=fp(RUN/'stdout.txt'),stderr=fp(RUN/'stderr.txt'))
 put(RUN/'ACTUAL_RUNTIME_RECEIPT.json',runtime)
 print(json.dumps(runtime,indent=2))
 if child.returncode:print((RUN/'stderr.txt').read_text())
if __name__=='__main__':main()
