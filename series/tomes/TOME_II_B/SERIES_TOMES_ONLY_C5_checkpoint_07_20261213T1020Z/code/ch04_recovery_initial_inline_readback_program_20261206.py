from pathlib import Path
import hashlib,json,datetime
root=Path('/workspace/scratch/5bf771930fc0/memory_recovery_20261206_1233/TOME_II_B')
items=[('records/reproofs/CH04_EXACT_MEMORY_RECOVERY_20261206/RECOVERY_PACKET_V3.json',97530,'69680842bfd787f6d9eb2d3215f7b436be60332c4621f098b25e782a888fec78'),('code/ch04_materialize_recovered_literals_v2_20261206.py',4349,'011ec67fb5e41d390f50a4b3aac4f8fd6b7c8e54715437bbf05d6c50d742acfd')]
out=[]
for rel,n,h in items:
 p=root/rel;b=p.read_bytes();s=hashlib.sha256(b).hexdigest();assert len(b)==n and s==h,(rel,len(b),s);out.append({'path':str(p),'bytes':len(b),'sha256':s})
r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exact_packet_and_materializer_physical_readback':out,'production_link_touched':False,'master_mutated':False,'stage_authorized_by_root':True}
p=root/'records/reproofs/CH04_EXACT_MEMORY_RECOVERY_20261206/PACKET_MATERIALIZER_PHYSICAL_READBACK.json';b=(json.dumps(r,ensure_ascii=False,indent=2)+'\n').encode();p.write_bytes(b);assert p.read_bytes()==b
print(json.dumps({'receipt':str(p),'sha256':hashlib.sha256(b).hexdigest(),'files_verified':len(out)},ensure_ascii=False))
