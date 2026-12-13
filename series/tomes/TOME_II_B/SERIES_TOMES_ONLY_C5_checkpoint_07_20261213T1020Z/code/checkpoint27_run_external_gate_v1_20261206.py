"""Run one declared checkpoint command with external logs and an actual receipt."""
from pathlib import Path
import argparse,datetime,hashlib,json,os,resource,subprocess,sys
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
a=argparse.ArgumentParser();a.add_argument('--runtime',type=Path,required=True);a.add_argument('--phase',required=True);a.add_argument('--limit-mib',type=int,required=True);a.add_argument('command',nargs=argparse.REMAINDER);v=a.parse_args()
command=v.command[1:] if v.command and v.command[0]=='--' else v.command
assert command and v.runtime.is_dir();d=v.runtime/v.phase;assert not d.exists();d.mkdir()
def cap():resource.setrlimit(resource.RLIMIT_AS,(v.limit_mib*1048576,v.limit_mib*1048576))
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONMALLOC='malloc')
record={'actual_started_utc':now(),'command':command,'cwd':os.getcwd(),'external_address_space_cap_mib':v.limit_mib,'python_no_bytecode':True,'environment_before_meminfo':Path('/proc/meminfo').read_text()}
with (d/'PRE_EXECUTION.json').open('x') as f:json.dump(record,f,indent=2);f.write('\n')
with (d/'stdout.txt').open('xb') as out,(d/'stderr.txt').open('xb') as err:
 p=subprocess.run(command,stdout=out,stderr=err,env=env,preexec_fn=cap)
record.update(actual_completed_utc=now(),exit_code=p.returncode,observed_children_maxrss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,environment_after_meminfo=Path('/proc/meminfo').read_text(),outputs=[])
for path in [d/'stdout.txt',d/'stderr.txt']:
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 record['outputs'].append({'path':str(path),'bytes':path.stat().st_size,'sha256':h.hexdigest()})
with (d/'ACTUAL_EXECUTION.json').open('x') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps({k:record[k] for k in ['actual_started_utc','actual_completed_utc','exit_code','observed_children_maxrss_kib','outputs']},indent=2))
sys.exit(p.returncode if p.returncode>=0 else 128-p.returncode)
