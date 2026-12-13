"""Split a completed immutable checkpoint into transport parts for Drive."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys,zipfile
R=Path(__file__).resolve().parents[2]
n=int(sys.argv[1]);name=f'SERIES_BOOK_IV_checkpoint_{n:02d}'
p=R/(name+'.zip');record=json.loads((R/'TOME_IV/records'/(name+'_receipt.json')).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert p.stat().st_size==record['bytes'] and sha(p)==record['sha256']
out=R/'work_analysis/checkpoint_uploads'/name;assert not out.exists();out.mkdir(parents=True)
parts=[]
with p.open('rb') as stream:
 i=0
 while True:
  data=stream.read(80_000_000)
  if not data:break
  i+=1;q=out/f'{name}.zip.part{i:03d}';q.write_bytes(data)
  parts.append({'name':q.name,'path':str(q),'bytes':len(data),'sha256':sha(q)})
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 names=z.namelist()
 assert len(names)==record['file_count']
 assert not any(x.endswith('.zip') for x in names)
 assert not any(x.startswith(('source_tome/','upload/','work_analysis/human_source')) for x in names)
 assert not any('/candidate_history/' in x or '/source_history/' in x for x in names)
manifest={'checkpoint':name,'prepared_at':datetime.now(timezone.utc).isoformat(),
 'whole_file':p.name,'whole_bytes':record['bytes'],'whole_sha256':record['sha256'],
 'parts':parts,'reconstruction':'Concatenate the numbered parts in ascending order as raw bytes, then verify the whole SHA256. Each part is a binary slice, not a standalone ZIP.',
 'archive_test':'All ZIP CRCs verified; file count matches snapshot receipt; original source trees, earlier candidate copies and nested ZIPs absent.'}
m=out/(name+'_parts_manifest.json');m.write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'manifest':str(m),'whole':str(p),'parts':parts},indent=2))
