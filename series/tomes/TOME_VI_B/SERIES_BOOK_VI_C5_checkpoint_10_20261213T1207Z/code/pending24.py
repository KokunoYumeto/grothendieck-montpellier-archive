from pathlib import Path
from datetime import datetime,timezone
import json,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');V=B/'records/work_before24'
data={}
for k in ['vector23','averaging23','reachability23']:
 for f in sorted((H/k).iterdir()):
  if f.is_file() and (f.suffix in ('.sha256','.py','.sh','.tex','.md','.tsv','.out','.in','.log','.json') or f.name.startswith('FREEZE') or f.name=='vector_weights.tsv.gz'):
   if k=='vector23' and f.name in ('compile.tex','check.log'): continue
   dest=V/k/f.name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,dest)
   data[str(dest.relative_to(V))]=hashlib.sha256(dest.read_bytes()).hexdigest()
(V/'AT_CAPTURE.json').write_text(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),note='Research in progress; no original status claims. The compact table is a mathematical recoding, not a copy of the archived file; its source hashes and attribution are in vector23/certificate_sources.tsv.',sha256=data),indent=2)+'\n')
print(len(data))
