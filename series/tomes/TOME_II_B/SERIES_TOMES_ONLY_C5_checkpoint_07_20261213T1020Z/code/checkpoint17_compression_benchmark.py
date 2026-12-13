"""Measure lossless ZIP encodings on representative current checkpoint members."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, io, json, zipfile

root=Path(__file__).resolve().parents[1]
out=root/'records/CHECKPOINT_17_COMPRESSION_BENCHMARK.json'
assert not out.exists()
rows=[]
for suffix in ('.png','.tsv','.jsonl'):
 candidates=sorted((p for p in root.rglob('*') if p.is_file() and p.suffix==suffix),key=lambda p:p.stat().st_size,reverse=True)
 picks=list(dict.fromkeys(candidates[:2]+[candidates[len(candidates)//2],candidates[-1]]))
 for p in picks:
  data=p.read_bytes(); sizes={}
  for name,method in [('deflate',zipfile.ZIP_DEFLATED),('lzma',zipfile.ZIP_LZMA),('bzip2',zipfile.ZIP_BZIP2)]:
   b=io.BytesIO()
   with zipfile.ZipFile(b,'w',compression=method,compresslevel=7 if name=='deflate' else None) as z:z.writestr('x',data)
   sizes[name]=len(b.getvalue())
  row={'path':str(p.relative_to(root)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'zip_sizes':sizes}
  rows.append(row);print(json.dumps(row),flush=True)
result={'recorded_utc':datetime.now(timezone.utc).isoformat(),'purpose':'Choose a lossless encoding below the536870912-byte upload limit without changing any member bytes. This is not a checkpoint.','samples':rows}
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
