"""Retain complete frozen small proposal/audit packets; no redundant full masters."""
from pathlib import Path
import datetime,hashlib,json,shutil
R=Path(__file__).resolve().parents[1];B=R.parent
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
specs=[
 ('offline_exact_20261206/s2/post_checkpoint26/geometric_telegram_master_application_v1','FINAL_PACKET_CENSUS_V1.json','d41c42d8b3a84707bfbba6139ca337ff22ae6b72fe9c22807ee2b99a6e62d008','records/THIRD_OUTAGE_RETAINED_20261206/s2/post_checkpoint26/geometric_telegram_master_application_v1'),
 ('offline_exact_20261206/s2/post_checkpoint26/geometric_telegram_master_application_v2','FINAL_PACKET_CENSUS_V2.json','81a687ea967750ede8c70630197af2a37fdf62eac2e2bce8cdf04e98733018d1','records/THIRD_OUTAGE_RETAINED_20261206/s2/post_checkpoint26/geometric_telegram_master_application_v2'),
]
results=[]
for source,name,expected,dest in specs:
 src=B/source;dst=R/dest;assert not dst.exists();census=src/name;assert sha(census)==expected
 obj=json.loads(census.read_text());items=obj['files_excluding_this_census']+[{'path':name,'bytes':census.stat().st_size,'sha256':expected}]
 assert {x['path'] for x in items}=={str(p.relative_to(src)) for p in src.rglob('*') if p.is_file()}
 for x in items:
  p=src/x['path'];q=dst/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
  q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  assert q.stat().st_size==x['bytes'] and sha(q)==x['sha256'] and q.stat().st_mode==p.stat().st_mode
 results.append({'source':str(src),'retained':dest,'files':len(items),'bytes':sum(x['bytes'] for x in items),'census_sha256':expected})
receipt={'status':'PASS','actual_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'packets':results,'scope':'Every frozen V1/V2 small packet file, including failed attempts, preserved verbatim. Full staged master files are redundant candidates; exact proposals, complete programs, original CP26 hashes, inverse-splice and event-prefix preservation suffice to reconstruct them. No complete source copy or external-source extraction is included.'}
p=R/'records/GEOMETRIC_TELEGRAM004_MASTER_PROPOSAL_RETENTION_V1_20261206.json'
with p.open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
