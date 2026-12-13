"""Run one root-frozen v32 phase with external logs and non-increasing AS limits."""
from pathlib import Path
import argparse,datetime,hashlib,json,os,resource,stat,subprocess,sys

CAP_MIB=192
PHASE_SCRIPTS={
 'prepare':('code/checkpoint27_text_bundle_prepare_v32_20261207.py','c86089c6d501ca282de09f9428cbc2bdc3869c5791fea5efa2e29364bbda8c2b'),
 'writer':('code/checkpoint27_writer_with_size_receipt_v32_v1_20261207.py','7c1115f1e290b14b462e2da79520e2760349b5516daeab34c5268f93262574eb'),
 'verify':('code/checkpoint27_lossless_verify_v32_20261207.py','61620a6e6dbfcf72bd565f86675a1f0a3f334fc03fcf87fb3ccc208643302273'),
 'cold':('code/checkpoint27_archive_only_cold_replay_v32_20261207.py','b80e63088203f6ae333135ccaacb72e76637237b80c6617a0f2938b7f609a03f'),
}
def require(condition,message):
 if not condition:raise RuntimeError(message)
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def write_json(path,value):
 with path.open('x',encoding='utf-8') as f:
  json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def cap_is_non_increasing(requested,inherited):
 return all(value==resource.RLIM_INFINITY or requested<=value for value in inherited)
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--runtime',type=Path,required=True)
 a.add_argument('--phase',choices=tuple(PHASE_SCRIPTS),required=True)
 a.add_argument('--limit-mib',type=int,required=True)
 a.add_argument('--freeze-receipt',type=Path,required=True)
 a.add_argument('command',nargs=argparse.REMAINDER)
 v=a.parse_args()
 command=v.command[1:] if v.command and v.command[0]=='--' else v.command
 R=Path(__file__).resolve().parents[1]
 require(R.name=='TOME_II_B','Run only the installed root-reviewed helper')
 rt=v.runtime.resolve()
 require(v.runtime.is_absolute() and str(v.runtime)==str(rt) and rt.is_dir()
         and rt.parent==Path('/tmp')
         and not rt.is_relative_to(R) and 'TOME_II_B' not in rt.parts,'Fresh /tmp canonical runtime required')
 fp=v.freeze_receipt.resolve()
 require(fp.is_relative_to(R) and fp.is_file() and not fp.is_symlink(),'Existing in-tree root freeze required')
 freeze=json.loads(fp.read_bytes())
 require(freeze.get('checkpoint')==27 and freeze.get('authorized_by')=='root'
         and freeze.get('workers_paused') is True
         and Path(freeze['archive']).parent==rt
         and freeze.get('external_child_address_space_caps_mib',{}).get(v.phase)==CAP_MIB,
         'Phase is not bound by the exact root freeze')
 require(v.limit_mib==CAP_MIB,'The reviewed phase cap is exactly 192 MiB')
 require(len(command)>=3 and command[0]=='/usr/bin/python3' and command[1]=='-u',
         'Explicit physical-extension /usr/bin/python3 -u invocation required')
 name,expected=PHASE_SCRIPTS[v.phase];target=R/name
 require(command[2]==str(target) and target.is_file() and not target.is_symlink()
         and sha(target)==expected,'Exact reviewed phase source differs')
 declared=freeze.get('reviewed_sources',[])+freeze.get('reviewed_execution_helpers',[])
 require(any(row.get('path')==name and row.get('sha256')==expected for row in declared),
         'Called source absent from reviewed freeze identities')
 requested=v.limit_mib*1048576
 inherited=resource.getrlimit(resource.RLIMIT_AS)
 require(cap_is_non_increasing(requested,inherited),
         'Refuse to raise either finite inherited address-space limit')
 d=rt/v.phase
 require(not d.exists() and not d.is_symlink(),'Refuse to reuse a runtime phase')
 d.mkdir()
 def cap():
  current=resource.getrlimit(resource.RLIMIT_AS)
  if not cap_is_non_increasing(requested,current):
   raise RuntimeError('Inherited AS limit became lower before child execution')
  resource.setrlimit(resource.RLIMIT_AS,(requested,requested))
 env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONMALLOC='malloc',TMPDIR=str(rt))
 record={'actual_started_utc':now(),'command':command,'cwd':os.getcwd(),
         'external_address_space_cap_mib':v.limit_mib,
         'inherited_address_space_limits_bytes':list(inherited),
         'non_increasing_cap_check_passed':True,'python_no_bytecode':True,
         'freeze_receipt':str(fp),'freeze_receipt_sha256':sha(fp),
         'phase_source':{'path':name,'bytes':target.stat().st_size,'sha256':expected},
         'environment_before_meminfo':Path('/proc/meminfo').read_text()}
 write_json(d/'PRE_EXECUTION.json',record)
 code=1
 try:
  with (d/'stdout.txt').open('xb') as out,(d/'stderr.txt').open('xb') as err:
   result=subprocess.run(command,stdout=out,stderr=err,env=env,preexec_fn=cap)
   code=result.returncode
 except Exception as error:
  record['launch_exception']={'type':type(error).__name__,'message':str(error)}
 record.update(actual_completed_utc=now(),exit_code=code,
               observed_children_maxrss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
               environment_after_meminfo=Path('/proc/meminfo').read_text(),outputs=[])
 for path in [d/'stdout.txt',d/'stderr.txt']:
  if path.is_file():
   record['outputs'].append({'path':str(path),'bytes':path.stat().st_size,'sha256':sha(path)})
 write_json(d/'ACTUAL_EXECUTION.json',record)
 print(json.dumps({k:record[k] for k in ['actual_started_utc','actual_completed_utc','exit_code',
       'observed_children_maxrss_kib','outputs']},indent=2),flush=True)
 sys.exit(code if code>=0 else 128-code)
if __name__=='__main__':main()
