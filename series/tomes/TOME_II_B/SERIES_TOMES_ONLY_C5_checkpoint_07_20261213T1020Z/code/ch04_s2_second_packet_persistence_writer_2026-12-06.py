import json,sys,hashlib,datetime,os
from pathlib import Path
payload=json.load(sys.stdin)
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records')
rows=[]
for item in payload:
 name=item['name']
 if not name.startswith('CH04_S2_SECOND_') or '/' in name: raise ValueError('scope')
 path=root/name
 data=item['body'].encode('utf-8')
 digest=hashlib.sha256(data).hexdigest()
 if item.get('expected_sha256') and digest!=item['expected_sha256']: raise ValueError('retained digest mismatch '+name)
 existed=path.exists()
 if existed:
  if path.read_bytes()!=data: raise ValueError('existing content differs '+name)
 else:
  with path.open('xb') as f:
   f.write(data); f.flush(); os.fsync(f.fileno())
 actual=path.read_bytes()
 if actual!=data: raise ValueError('write verification mismatch '+name)
 rows.append({'path':'records/'+name,'bytes':len(actual),'sha256':hashlib.sha256(actual).hexdigest(),'actual_verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'write_status':'existing_exact_reverified' if existed else 'new_exclusive_write_verified'})
print(json.dumps(rows))
