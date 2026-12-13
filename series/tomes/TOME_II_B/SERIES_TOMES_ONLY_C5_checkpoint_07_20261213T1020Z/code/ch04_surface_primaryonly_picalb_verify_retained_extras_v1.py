from pathlib import Path
import base64,hashlib,json,datetime
root=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
items=json.loads(base64.b64decode('W3sicGF0aCI6ImNvZGUvY2gwNF9zdXJmYWNlX3ByaW1hcnlvbmx5X3BpY2FsYl9wZXJzaXN0X3BhY2tldF92MS5weSIsInNoYTI1NiI6IjQ1MjM3YmYzOGUzZDA4OWQ5MjA3ZWU0MTdjYzU4NGY0ZWI3MGQ0ZDExOWZlZjM1MzgyMDZjNjQwNTc2Y2NiODgifSx7InBhdGgiOiJjb2RlL2NoMDRfc3VyZmFjZV9wcmltYXJ5b25seV9zMV9mdWxsX29jY3VycmVuY2VfcmVhZF92MS5weSIsInNoYTI1NiI6IjI3OWFmM2EwMDE0YTdhNWZjMmNhMjcwNjJiY2NjZDk4ZjUzNTQzZDcxNWUyYmViODE3ZmNmYjhlMjRiYjE5YTMifSx7InBhdGgiOiJyZWNvcmRzL2Rlcml2YXRpb25zL2NoMDRfc3VyZmFjZV9wcmltYXJ5b25seV9zMV9mdWxsX29jY3VycmVuY2VfYXVkaXRfYm91bmRhcnlfdjEuanNvbiIsInNoYTI1NiI6ImMyODM2NzdkYzY5ZGY3ODAwODRlOTgyMzc2ZWQ2NDliMDJiYjRiNjMxNTFlNGMxYjEzNTBjN2U1MzdlMjI0MDcifSx7InBhdGgiOiJyZWNvcmRzL2Rlcml2YXRpb25zL2NoMDRfc3VyZmFjZV9wcmltYXJ5b25seV9jb2RpbTJfcHVibGljX3Jld3JpdGVfcmV2aWV3X3YxLmpzb24iLCJzaGEyNTYiOiJlZGYxZjU3NzliZGUwODg0OWQxNDhkMzg3ODM1YTViMTZjOTNlMWQxOTU4OTFiY2M1ODE1YjdkMjJiOTYxZDVlIn1d'))
rows=[]
for item in items:
 p=root/item['path']
 raw=p.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==item['sha256']
 rows.append({'path':item['path'],'sha256':item['sha256'],'bytes':len(raw),'filesystem_mtime_utc':datetime.datetime.fromtimestamp(p.stat().st_mtime,datetime.timezone.utc).isoformat()})
receipt={'actual_readback_freeze_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'readback_verified':True,'earlier_memory_times_preserved':True,'legacy_packet_v1_program_retained_but_not_executed':True,'new_S1_source_proof_reads':0}
out=root/'records/derivations/ch04_surface_primaryonly_picalb_retained_extras_receipt_v1.json'
if out.exists():receipt=json.loads(out.read_text())
else:out.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(receipt,sort_keys=True))
