"""Keep exact small failed-attempt evidence; never infer a successful publication."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
B=Path('/workspace/scratch/5bf771930fc0');R=B/'TOME_II_B'
S=B/'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_bounded_solid_actual_review_v1_20261207'
D=R/'records/CHECKPOINT27_BOUNDED_SOLID_ACTUAL_REVIEW_V1_20261207'
T=B/'offline_exact_20261206/root/pointed_master_stage_runtime_v1_20261207'
U=R/'records/CH04_POINTED_FIBRATION_MASTER_STAGE_FIRST_FAILURE_V1_20261207'
def fp(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
c=S/'FINAL_ACTUAL_REVIEW_PACKET_CENSUS_V1.json'
assert fp(c)['sha256']=='ed170977bb3e9be9f5998359e919cc1a7428a677f5784be39611bbc3b8400ac2'
rows=json.loads(c.read_bytes())['files'];rows=rows+[{'path':c.name,**fp(c)}]
assert {p.relative_to(S).as_posix() for p in S.rglob('*') if p.is_file()}=={x['path'] for x in rows}
assert not D.exists() and not U.exists()
for x in rows:
 assert not (S/x['path']).is_symlink()
 assert fp(S/x['path'])=={k:x[k] for k in ('bytes','sha256')}
 assert x['bytes']<1024*1024
shutil.copytree(S,D)
for x in rows:assert fp(D/x['path'])=={k:x[k] for k in ('bytes','sha256')}
put(D/'ROOT_ACTUAL_RECEIPT_REVIEW_V1.json',{'actual_root_recorded_utc':datetime.now(timezone.utc).isoformat(),'status':'PARTIAL_MEASUREMENT_RESULTS_ACCEPTED_AS_SCOPED_NOT_WHOLE_RUN_SUCCESS','verified_retained_files':len(rows),'review':'Root read the entire qualified arithmetic note and actual execution results. Original fresh reproduction and both combined encodes/independent full decodes passed. The later original CP24 reproduction returned -9; cause unknown; no HC4 data trial. Even the conditional combined12 forecast lacks useful reserve, so root deferred that trial and requested structural immutable CP24 recipes. No binary/raw payload or source paper was copied.','no_archive_or_publication_claim':True})
shutil.copytree(T,U)
rec=json.loads((U/'ACTUAL_RUNTIME_RECEIPT.json').read_bytes())
assert rec['exit_code']==-9
assert not (B/'offline_exact_20261206/root/pointed_master_stage_review_v1_20261207').exists()
assert not Path('/dev/shm/tome_pointed_master_application_v1_20261207').exists()
put(U/'ROOT_FAILURE_SCOPE_V1.json',{'actual_root_recorded_utc':datetime.now(timezone.utc).isoformat(),'status':'NO_CANDIDATE_OR_CANONICAL_PUBLICATION','actual_runtime':fp(U/'ACTUAL_RUNTIME_RECEIPT.json'),'observed_exit_code':-9,'cause':'Unestablished; no memory-failure attribution is made.','observed_output_directories_created':False,'canonical_master_changes':False,'next_action':'A separate streaming stager/verifier is being written for root review; old programs and all completed mathematical/build/visual gates remain retained.'})
print(json.dumps({'measurement_files':len(rows),'retained_pointed_stage_status':rec['exit_code'],'canonical_master_publication':False}))
