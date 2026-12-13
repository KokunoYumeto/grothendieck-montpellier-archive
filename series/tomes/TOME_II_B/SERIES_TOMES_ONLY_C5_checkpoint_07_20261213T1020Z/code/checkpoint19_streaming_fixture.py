"""Exercise the new streaming writer against the existing independent verifier/restorer."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,subprocess,sys,zipfile,shutil
project=Path(__file__).resolve().parents[1]
base=Path('/tmp/tome_ii_b_checkpoint19_stream_fixture')
assert not base.exists()
root=base/'input/TOME_II_B';source=base/'source';output=base/'output'
root.mkdir(parents=True);source.mkdir();output.mkdir()
content={
 'REPORT.md':b'INCOMPLETE\nFixture only; never a deliverable.\n',
 'chapter.txt':b'current generated work\n'*17,
 'records/layout/sample.bin':bytes(range(256))*257,
 'records/history/older.txt':b'previous generated work\n'*317,
 'records/empty.aux':b'',
 'code/restore_historical_assets.py':(project/'code/restore_historical_assets.py').read_bytes()
}
for name,data in content.items():
    p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
(source/'supplied.txt').write_text('Distinct supplied content, excluded from the generated archive.\n')
archive=output/'TOME_II_B_checkpoint_19.zip'
commands=[]
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    commands.append({'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
    assert r.returncode==0, r.stderr+r.stdout
run([sys.executable,str(project/'code/checkpoint_streaming_packager_2026-12-06_v2.py'),str(root),str(source),str(archive),'--checkpoint','19'])
run([sys.executable,str(project/'code/verify_solid_checkpoint_fullstream.py'),str(archive),'--output',str(output/'verification.json')])
restored=base/'restored'
with zipfile.ZipFile(archive) as z:z.extractall(restored)
run([sys.executable,str(restored/'TOME_II_B/code/restore_historical_assets.py')])
run([sys.executable,str(restored/'TOME_II_B/code/restore_historical_assets.py')])
for name,data in content.items():assert (restored/'TOME_II_B'/name).read_bytes()==data,name
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'passed','scope':'Complete writer-to-independent-verifier-to-restorer integration, including binary historical members, empty-file metadata, exact byte reconstruction and idempotent restoration.','original_files':len(content),'commands':commands,'verification':json.loads((output/'verification.json').read_text())}
out=project/'records/CHECKPOINT19_STREAMING_FIXTURE_RECEIPT.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='commands'},indent=2))
