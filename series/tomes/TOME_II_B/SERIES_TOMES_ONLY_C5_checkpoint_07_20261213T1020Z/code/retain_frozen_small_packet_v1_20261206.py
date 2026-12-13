"""Copy only explicitly censused packet files, with exact byte/mode readback."""
from pathlib import Path
import argparse,datetime,hashlib,json,shutil
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
a=argparse.ArgumentParser();a.add_argument('--source',type=Path,required=True);a.add_argument('--destination',type=Path,required=True);a.add_argument('--census',required=True);a.add_argument('--sha256',required=True);args=a.parse_args()
src=args.source;dst=args.destination;c=src/args.census;assert sha(c)==args.sha256 and not dst.exists()
j=json.loads(c.read_text());entries=j.get('files',j.get('files_excluding_this_census',j.get('files_excluding_this_receipt')));assert isinstance(entries,list)
items=[{'path':x.get('path',x.get('relative_path')),'bytes':x['bytes'],'sha256':x['sha256']} for x in entries]
if args.census not in {x['path'] for x in items}:items.append({'path':args.census,'bytes':c.stat().st_size,'sha256':args.sha256})
assert len({x['path'] for x in items})==len(items)
for x in items:
 rel=Path(x['path']);assert not rel.is_absolute() and '..' not in rel.parts
 p=src/rel;assert p.is_file() and not p.is_symlink() and p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
for x in items:
 p=src/x['path'];q=dst/x['path'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 assert q.stat().st_size==x['bytes'] and sha(q)==x['sha256'] and q.stat().st_mode==p.stat().st_mode
receipt={'status':'PASS','actual_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(src),'retained':str(dst),'census':args.census,'census_sha256':args.sha256,'retained_files':len(items),'retained_bytes':sum(x['bytes'] for x in items),'scope':'Every file explicitly listed in the frozen census and the census itself; exact bytes and modes. No unlisted later work is silently counted.'}
with (dst/'ROOT_RETENTION_RECEIPT.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
