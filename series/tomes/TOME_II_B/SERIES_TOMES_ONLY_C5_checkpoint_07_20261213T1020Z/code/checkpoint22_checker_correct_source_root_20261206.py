"""Run the unchanged supplied checker with its actual source-package argument."""
from pathlib import Path
from datetime import datetime, timezone
import subprocess,sys,json,hashlib
root=Path(__file__).resolve().parents[1]
source=Path('/workspace/scratch/5bf771930fc0/source')
checker=source/'tools/tome_done.py'
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
expected='ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
assert digest(checker)==expected
started=datetime.now(timezone.utc).isoformat()
r=subprocess.run([sys.executable,str(checker),str(source)],cwd=root,text=True,capture_output=True)
log=root/'logs/tome_done_checkpoint22_correct_source_root_20261206.txt'
with log.open('x') as f:f.write(r.stdout+r.stderr)
receipt={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),
 'source_checker':str(checker),'source_checker_sha256':expected,
 'source_argument':str(source),'working_directory':str(root),
 'exit_code':r.returncode,'output':r.stdout+r.stderr,'log':str(log.relative_to(root)),'log_sha256':digest(log),
 'preceding_invocation_errors':['The checker was first sought under deliverable/tools, where unchanged supplied source files are intentionally absent.',
 'A subsequent invocation wrongly passed the deliverable folder as PKG. It therefore lacked the original KEY and manuscript pages and reported 70 current-check matches plus eight passage failures. No master change was made to satisfy that incorrect invocation.'],
 'meaning':'Mechanical predicates only. A complete output is not whole-tome admission; REPORT remains INCOMPLETE.'}
with (root/'records/CHECKPOINT22_CORRECT_SOURCE_CHECKER_RECEIPT_20261206.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
assert r.returncode==0 and r.stdout.strip()=='complete'
