"""Retain an already frozen, hash-enumerated staging packet without changed overwrites."""
from pathlib import Path,PurePosixPath
import argparse,datetime,hashlib,json,shutil,stat
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--manifest',required=True);p.add_argument('--manifest-sha256',required=True);p.add_argument('--destination',required=True);a=p.parse_args()
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
def safe(s):
    q=PurePosixPath(s);assert not q.is_absolute() and '..' not in q.parts and s and str(q)==s
    return s
source=a.source.resolve();manifest=source/safe(a.manifest)
assert sha(manifest)==a.manifest_sha256
d=json.loads(manifest.read_text());rows=list(d['files']);assert len({r['path'] for r in rows})==len(rows)
assert a.manifest not in {r['path'] for r in rows}
rows.append({'path':a.manifest,'bytes':manifest.stat().st_size,'sha256':sha(manifest),'mode':stat.S_IMODE(manifest.stat().st_mode)})
dst=R/safe(a.destination);dst.mkdir(parents=True,exist_ok=True)
assert not (dst/'ROOT_RETENTION_RECEIPT.json').exists()
copied=0;existing=0;total=0
for r in rows:
    f=source/safe(r['path']);g=dst/r['path'];assert f.is_file() and not f.is_symlink()
    assert f.stat().st_size==r['bytes'] and sha(f)==r['sha256']
    if g.exists():assert g.is_file() and sha(g)==r['sha256'];existing+=1
    else:g.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,g);copied+=1
    assert g.stat().st_size==r['bytes'] and sha(g)==r['sha256']
    if 'mode' in r:assert stat.S_IMODE(g.stat().st_mode)==r['mode']
    total+=r['bytes']
actual={f.relative_to(dst).as_posix() for f in dst.rglob('*') if f.is_file()}
assert actual=={r['path'] for r in rows}
receipt={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(source),'destination':str(dst.relative_to(R)),'frozen_manifest_sha256':a.manifest_sha256,'files':len(rows),'bytes':total,'new_files':copied,'already_identical':existing,'all_frozen_file_sizes_hashes_modes_verified':True,'scope':'Retention only; does not execute proposed programs or admit their outcomes.'}
(dst/'ROOT_RETENTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
