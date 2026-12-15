"""Run the untouched supplied checker on the actual deliverables and source tree."""
from pathlib import Path
import os,subprocess,sys,datetime,hashlib,json,shutil
R=Path(__file__).resolve().parents[1];S=R.parent/'source'
D=R/'records/CH04_GEOMETRIC_TELEGRAM004_UNMODIFIED_CHECKER_V1_20261206'
assert not D.exists();D.mkdir()
checker=S/'tools/tome_done.py'
identity={'bytes':checker.stat().st_size,'sha256':hashlib.sha256(checker.read_bytes()).hexdigest()}
assert identity['sha256']=='ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
shutil.copy2(R/'QUOTE_CANDIDATES.tsv',D/'QUOTE_CANDIDATES_BEFORE.tsv')
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
command=[sys.executable,str(checker),str(S)]
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONMALLOC='malloc')
with (D/'stdout.txt').open('xb') as out,(D/'stderr.txt').open('xb') as err:
    result=subprocess.run(command,cwd=R,env=env,stdout=out,stderr=err)
completed=datetime.datetime.now(datetime.timezone.utc).isoformat()
text=(D/'stdout.txt').read_text();last=text.strip().splitlines()[-1] if text.strip() else ''
receipt={'started_utc':started,'completed_utc':completed,'command':command,'cwd':str(R),'exit_code':result.returncode,'unmodified_checker':identity,'last_line':last,'scope':'Mechanical checker only; not a mathematical or chapter admission. REPORT remains INCOMPLETE.'}
(D/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(text);print(json.dumps(receipt,indent=2));sys.exit(result.returncode)
