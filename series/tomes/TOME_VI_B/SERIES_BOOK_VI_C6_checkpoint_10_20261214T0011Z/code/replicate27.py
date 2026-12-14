"""Re-run the sealed act controls from their own definitions in an empty working directory."""
import subprocess,sys,hashlib,json,tempfile
from pathlib import Path
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
out={}
tests=[('acts27','controls','controls'),('acts27','replicate','replicate'),('actsblind27','checks','checks'),('endpoint27','path_fast','path_fast')]
for name,task,tgt in tests:
 D=B/'records'/('independent_'+name if name.startswith('acts') else name)
 with tempfile.TemporaryDirectory() as td:
  r=subprocess.run([sys.executable,str(D/(task+'.py'))],cwd=td,text=True,capture_output=True,check=True)
  f=Path(td)/(tgt+'.json')
  data=json.loads(f.read_text() if f.exists() else r.stdout)
  old=json.loads((D/(tgt+'.json')).read_text())
  assert data==old,(name,task)
  out[task]=dict(run_at=datetime.now(timezone.utc).isoformat(),program_sha256=hashlib.sha256((D/(task+'.py')).read_bytes()).hexdigest(),matches=str((D/(tgt+'.json')).relative_to(B)),full_equality=True)
  print(name,task,'PASS')
(B/'records/acts27/REPLICATION.json').write_text(json.dumps(out,indent=2))

