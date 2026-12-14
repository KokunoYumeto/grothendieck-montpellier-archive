from pathlib import Path
import hashlib,json,urllib.request,datetime
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');F=B/'records/kan22';F.mkdir(exist_ok=True)
q=json.loads(Path('/tmp/rigid_insp/separation_tree.json').read_text())
entries={v['path']:v['sha'] for v in q['tree']}
base='https://raw.githubusercontent.com/KokunoYumeto/grothendieck-derivateurs/'+q['sha']+'/'
root='raw/pro_returns/DER_FOLLOWUP_checkpoint_03_20261117T0414Z/DER_FOLLOWUP/sections/'
res={}
for name in ('A.tex','A_general_kan.tex'):
 p=root+name
 d=H/'exact_match18/tmp'/('DER_FOLLOWUP_'+name)
 b=d.read_bytes() if d.exists() else urllib.request.urlopen(base+p,timeout=18).read()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()==entries[p]
 if not d.exists():d.write_bytes(b)
 res[name]=dict(sha256=hashlib.sha256(b).hexdigest(),url=base+p,blob_sha1=entries[p],bytes=len(b),lines=len(b.splitlines()),checked=datetime.datetime.now(datetime.timezone.utc).isoformat())
print(res)
(F/'originals.json').write_text(json.dumps(res,indent=2)+'\n')

