"""Package the complete current deliverables, excluding source copies and prior archives."""
from pathlib import Path
import hashlib,json,zipfile,datetime,sys,csv
root=Path(__file__).resolve().parents[1]
base=root.parent
n=int(sys.argv[1])
for kind,name in [('reading_rows','READING.tsv'),('flags','READING_FLAGS.tsv')]:
 files=sorted((root/kind).glob('*.tsv'))
 rows=[]; header=None
 for p in files:
  with p.open(newline='') as f:
   data=list(csv.reader(f,delimiter='\t'))
  if data:
   if header is None: header=data[0]
   if data[0]!=header: raise ValueError(f'Inconsistent header: {p}')
   rows.extend(data[1:])
 if header:
  with (root/name).open('w',newline='') as f:
   w=csv.writer(f,delimiter='\t');w.writerow(header);w.writerows(rows)
paths=sorted(p for p in root.rglob('*') if p.is_file() and p.suffix!='.zip' and '__pycache__' not in p.parts and 'his' not in p.relative_to(root).parts)
manifest=[{'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths]
mp=root/'logs'/f'CHECKPOINT_{n:02}_FILELIST.json'
mp.write_text(json.dumps({'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':manifest},indent=2)+'\n')
paths.append(mp)
out=base/f'HEXAGON_SERIES_V_TAME_checkpoint_{n:02}.zip'
if out.exists():raise FileExistsError(out)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for p in paths:z.write(p,p.relative_to(root))
print(json.dumps({'path':str(out),'bytes':out.stat().st_size,'files':len(paths),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()}))
