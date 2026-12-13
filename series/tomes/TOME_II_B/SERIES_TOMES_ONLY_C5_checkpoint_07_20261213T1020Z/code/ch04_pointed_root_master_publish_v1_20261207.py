"""Apply the exact reviewed five-file candidate, then run separate streamed readback."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,resource,shutil,subprocess
B=Path('/workspace/scratch/5bf771930fc0');R=B/'TOME_II_B'
REVIEW=B/'offline_exact_20261206/root/pointed_master_stage_review_v4_20261207'
RUN=B/'offline_exact_20261206/root/pointed_master_stage_runtime_v4_20261207'
STAGE=Path('/dev/shm/tome_pointed_master_application_v4_20261207')
D=R/'records/CH04_POINTED_FIBRATION_MASTER_APPLICATION_V1_20261207'
VERIFY=B/'offline_exact_20261206/root/pointed_master_postapplication_v1_20261207'
def now():return datetime.now(timezone.utc).isoformat()
def fp(p):
 h=hashlib.sha256();n=0
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b);n+=len(b)
 return {'bytes':n,'sha256':h.hexdigest()}
def same(p,r):return fp(p)=={k:r[k]for k in('bytes','sha256')}
def put(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def syncdir(p):
 fd=os.open(p,os.O_RDONLY)
 try:os.fsync(fd)
 finally:os.close(fd)
def main():
 started=now();lim=resource.getrlimit(resource.RLIMIT_AS);cap=min([128*1024*1024]+[x for x in lim if x!=resource.RLIM_INFINITY]);resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
 mp=REVIEW/'STAGED_OUTPUT_MANIFEST_V1.json'
 assert fp(mp)=={'bytes':30410,'sha256':'65b0f79f0f6edd6dafb70c75d06a8f83e02435e2cfb448cd8838c3bc240f9ffd'}
 m=json.loads(mp.read_bytes());assert m['status']=='PASS_STAGED_ONLY' and m['canonical_writes']==0
 assert m['stage_directory']==str(STAGE) and m['review_directory']==str(REVIEW)
 assert m['counts']['source_EIDs']==8436 and m['counts']['added_events']==16 and m['counts']['after_inventory']==9784
 assert not D.exists() and not VERIFY.exists()
 gate=json.loads((REVIEW/'ACTUAL_GATES_USED_V1.json').read_bytes())
 stable=gate['installed_source_files']+[r for ed in gate['editions'].values()for r in(ed['pdf'],ed['aux'])]
 stable += [gate[k]['record']for k in('installation','mathematical','build','visual')]+[gate['source_review_record']]
 for x in stable:assert same(R/x['path'],x),x['path']
 for n,x in m['before']['masters'].items():assert same(R/n,x),n
 for x in m['outputs']:assert same(STAGE/x['path'],x),x['path']
 D.mkdir()
 shutil.copytree(REVIEW,D/'reviewed_candidate_records')
 shutil.copytree(RUN,D/'actual_staging_runtime')
 for p in REVIEW.rglob('*'):
  if p.is_file():assert fp(p)==fp(D/'reviewed_candidate_records'/p.relative_to(REVIEW))
 root_review={'status':'APPROVED_EXACT_SCOPED_MASTER_APPLICATION','actual_root_approved_utc':now(),'prepared_manifest':fp(mp),'read_scope':'Root fully read the exact actual preview including both complete proposed inventory records, all16 actual events and all8 literature rows in bounded untruncated outputs. The two amendments retain those exact current rows and original conditional objects; source specifications and their complete originals were already fully read. The exact baseline and five outputs are rechecked before application.','scope':'One existing source update IDX-07309, one new printed finite-extension lemma,16 events with actual printed labels/allowed taxonomy/TOME_II_B who,7 scoped literature-use updates plus Poonen addition,153 actual-aux backlinks with one500.14 addition,2 append-only amendments. No other inventory row is promoted and no chapter admission is made.','history_preservation':'All untouched raw inventory records and8436 original IDs/order, both full historical append-only prefixes, original conditional objects and old target record are preserved. No new complete-master backup is needed: the exact old changed records plus unchanged raw content remain reconstructible.','authorship':'root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B; no human verification.'}
 put(D/'ROOT_EXACT_CANDIDATE_REVIEW_V1.json',root_review)
 intent={'status':'READY_FOR_EXACT_APPLICATION','actual_started_utc':started,'prepared_manifest_sha256':fp(mp)['sha256'],'before':m['before']['masters'],'expected_after':m['outputs'],'canonical_master_publication':False}
 put(D/'APPLICATION_INTENT_V1.json',intent)
 applied=[]
 try:
  for x in m['outputs']:
   name=x['path'];target=R/name;assert same(target,m['before']['masters'][name]);assert same(STAGE/name,x)
   temp=target.with_name(target.name+'.pointed_v4_pending_replace');assert not temp.exists()
   with (STAGE/name).open('rb')as src,temp.open('xb')as dst:
    shutil.copyfileobj(src,dst,1024*1024);dst.flush();os.fsync(dst.fileno())
   os.chmod(temp,target.stat().st_mode&0o777);assert same(temp,x)
   os.replace(temp,target);syncdir(target.parent);assert same(target,x)
   row={'path':name,'actual_replaced_utc':now(),'before':m['before']['masters'][name],'after':fp(target)};applied.append(row)
   with (D/'ACTUAL_REPLACEMENTS.jsonl').open('a')as f:f.write(json.dumps(row)+'\n');f.flush();os.fsync(f.fileno())
  for n,x in m['protected_unchanged'].items():assert same(R/n,x)
  for x in stable:assert same(R/x['path'],x)
  receipt={'status':'APPLIED','canonical_master_publication':True,'actual_started_utc':started,'actual_applied_utc':now(),'prepared_manifest_sha256':fp(mp)['sha256'],'retained_manifest':'records/CH04_POINTED_FIBRATION_MASTER_APPLICATION_V1_20261207/reviewed_candidate_records/STAGED_OUTPUT_MANIFEST_V1.json','actual_replacements':applied,'protected_unchanged':m['protected_unchanged'],'source_and_pdf_guards_unchanged':True,'chapter4_admitted':False,'root_review':fp(D/'ROOT_EXACT_CANDIDATE_REVIEW_V1.json'),'publisher':fp(Path(__file__))}
  put(D/'ACTUAL_APPLICATION_RECEIPT_V1.json',receipt)
 except Exception as exc:
  put(D/'ACTUAL_APPLICATION_FAILURE_V1.json',{'status':'APPLICATION_INTERRUPTED_NOT_ACCEPTED','actual_utc':now(),'exception':repr(exc),'actual_completed_replacements':applied});raise
 verifier=R/'records/CH04_POINTED_FIBRATION_MASTER_TRANSACTION_V1_20261207/code/verify_pointed_publication_v3.py'
 assert fp(verifier)['sha256']=='d43a5fe296ae3a561863d1bf6b582e01845b7f1c192590cf8fe9530cbe598b54'
 command=['/usr/bin/python3',str(verifier),'--prepared-manifest',str(mp),'--application-receipt',str(D/'ACTUAL_APPLICATION_RECEIPT_V1.json'),'--output',str(VERIFY)]
 runtime={'actual_started_utc':now(),'command':command,'inherited_parent_address_space_bytes':cap}
 put(D/'POSTVERIFIER_PRE_EXECUTION.json',runtime)
 with (D/'postverifier.stdout.txt').open('xb')as out,(D/'postverifier.stderr.txt').open('xb')as err:
  child=subprocess.Popen(command,stdout=out,stderr=err,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
  pid,status,usage=os.wait4(child.pid,0);child.returncode=os.waitstatus_to_exitcode(status)
 runtime.update(actual_completed_utc=now(),exit_code=child.returncode,actual_max_rss_kib=usage.ru_maxrss,stdout=fp(D/'postverifier.stdout.txt'),stderr=fp(D/'postverifier.stderr.txt'))
 put(D/'ACTUAL_POSTVERIFIER_EXECUTION_V1.json',runtime)
 if child.returncode:
  print((D/'postverifier.stderr.txt').read_text());raise RuntimeError('Separate postapplication verification failed')
 shutil.copytree(VERIFY,D/'actual_postapplication_readback')
 print(json.dumps({'application_receipt':fp(D/'ACTUAL_APPLICATION_RECEIPT_V1.json'),'postverifier':runtime,'postapplication_report':fp(D/'actual_postapplication_readback/POSTAPPLICATION_EXACT_READBACK_V1.json')},indent=2))
if __name__=='__main__':main()
