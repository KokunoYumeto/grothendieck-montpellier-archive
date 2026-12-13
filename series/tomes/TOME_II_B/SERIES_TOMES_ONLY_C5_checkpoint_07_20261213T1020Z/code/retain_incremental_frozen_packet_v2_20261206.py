"""Retain every frozen listed file while preserving already present root-added audit files."""
from pathlib import Path,PurePosixPath
import argparse,datetime,hashlib,json,shutil,stat
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--manifest',required=True);p.add_argument('--manifest-sha256',required=True);p.add_argument('--destination',required=True);p.add_argument('--receipt',required=True);a=p.parse_args()
def sha(q):
 h=hashlib.sha256()
 with q.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def safe(s):
 q=PurePosixPath(s);assert not q.is_absolute() and '..' not in q.parts and s and str(q)==s
 return s
source=a.source.resolve();manifest=source/safe(a.manifest);assert sha(manifest)==a.manifest_sha256
d=json.loads(manifest.read_text())
if 'files' in d:
 rows=list(d['files'])
elif set(d)=={'actual_census_utc','root','file_count_excluding_this_manifest','total_bytes_excluding_this_manifest','entries'}:
 rows=[{**r,'path':r['relative_path']} for r in d['entries']]
 assert len(rows)==d['file_count_excluding_this_manifest'] and sum(r['bytes'] for r in rows)==d['total_bytes_excluding_this_manifest']
else:raise ValueError('Unsupported exact manifest schema')
wanted={r['path'] for r in rows}
assert len(wanted)==len(rows) and a.manifest not in wanted
rows.append({'path':a.manifest,'bytes':manifest.stat().st_size,'sha256':sha(manifest)})
wanted.add(a.manifest);dst=R/safe(a.destination);dst.mkdir(parents=True,exist_ok=True)
receipt=R/safe(a.receipt);assert not receipt.exists()
extra=[]
for q in dst.rglob('*'):
 if q.is_file() and str(q.relative_to(dst)) not in wanted:extra.append({'path':str(q.relative_to(dst)),'bytes':q.stat().st_size,'sha256':sha(q)})
copied=existing=total=0
for r in rows:
 f=source/safe(r['path']);g=dst/r['path'];assert f.is_file() and not f.is_symlink()
 assert f.stat().st_size==r['bytes'] and sha(f)==r['sha256']
 if g.exists():assert g.is_file() and g.stat().st_size==r['bytes'] and sha(g)==r['sha256'];existing+=1
 else:g.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,g);copied+=1
 assert g.stat().st_size==r['bytes'] and sha(g)==r['sha256']
 if 'mode' in r:assert stat.S_IMODE(g.stat().st_mode)==r['mode']
 total+=r['bytes']
for r in extra:
 q=dst/r['path'];assert q.stat().st_size==r['bytes'] and sha(q)==r['sha256']
assert {str(q.relative_to(dst)) for q in dst.rglob('*') if q.is_file()}==wanted|{r['path'] for r in extra}
result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(source),'destination':str(dst.relative_to(R)),'frozen_manifest_sha256':a.manifest_sha256,'verified_frozen_files':len(rows),'verified_frozen_bytes':total,'new_files':copied,'already_identical':existing,'previous_root_added_files_preserved':extra,'all_listed_sizes_hashes_verified':True,'unlisted_source_files_claimed':False,'scope':'Exact frozen retention only; no new proof acceptance or execution of proposed programs.'}
receipt.parent.mkdir(parents=True,exist_ok=True);receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
