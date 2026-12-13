"""Retain four explicitly frozen mathematical packets with their distinct manifest schemas."""
from pathlib import Path, PurePosixPath
import datetime, hashlib, json, shutil
R=Path(__file__).resolve().parents[1]; W=R.parent
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''): h.update(b)
 return h.hexdigest()
def safe(s):
 p=PurePosixPath(s); assert s and not p.is_absolute() and '..' not in p.parts and str(p)==s; return s
specs=[
 ('offline_exact_20261206/s2','ALL_STAGING_MANIFEST_POST_GEOMETRIC_PUBLIC_AND_EULER_V1_20261206.json','81ef7751aedb25a64564896c822e7540c831321b709157e414f02270e94e074f','records/THIRD_OUTAGE_RETAINED_20261206/s2'),
 ('offline_exact_20261206/guard/telegram004_statement_extensions_before_incoming_v1_20261206','FINAL_CENSUS_V1.json','880d2d7c3bcd43f7bd40bbb445bf6126f33725515ce24fe430f9068a4160a749','records/TELEGRAM004_CH03_EXTENSION_REPROOF_V1_20261206'),
 ('offline_exact_20261206/s1/post_checkpoint26/geometric_public_exposed_review_v3_20261206','MANIFEST_V3.json','93d308e7b774d45fd325f89af4e64d2927207739682aabf11f6d2267ebfe38c2','records/CH04_GEOMETRIC_S1_EXPOSED_REVIEW_V3_20261206'),
 ('offline_exact_20261206/s1/post_checkpoint26/geometric_narrow_master_proposal_v1_20261206','MANIFEST_V1.json','d30ddb9cfbe68534f3706ca48566687582a9728fdec152b7bc644d1f7e7848c4','records/CH04_GEOMETRIC_NARROW_MASTER_PROPOSAL_V1_20261206')]
receipt=R/'records/POSTCP26_MATHEMATICAL_PACKET_RETENTION_V2_20261206.json'; assert not receipt.exists()
results=[]
for src,m,expected,dest in specs:
 S=W/src; M=S/m; assert sha(M)==expected; data=json.loads(M.read_bytes())
 entries=data.get('files',data.get('entries')); assert isinstance(entries,list)
 rows=[dict(path=x.get('path',x.get('relative_path')),bytes=x['bytes'],sha256=x['sha256']) for x in entries]
 for x in rows: safe(x['path'])
 assert len({x['path'] for x in rows})==len(rows) and m not in {x['path'] for x in rows}
 if 'file_count_excluding_this_manifest' in data:
  assert len(rows)==data['file_count_excluding_this_manifest'] and sum(x['bytes'] for x in rows)==data['bytes_excluding_this_manifest']
 if 'files_excluding_this_census' in data:
  assert len(rows)==data['files_excluding_this_census'] and sum(x['bytes'] for x in rows)==data['total_bytes_excluding_this_census']
 rows.append(dict(path=m,bytes=M.stat().st_size,sha256=expected)); D=R/dest; D.mkdir(parents=True,exist_ok=True)
 wanted={x['path'] for x in rows}; extra=[]
 for p in D.rglob('*'):
  if p.is_file() and str(p.relative_to(D)) not in wanted: extra.append(dict(path=str(p.relative_to(D)),bytes=p.stat().st_size,sha256=sha(p)))
 copied=existing=0
 for x in rows:
  p=S/x['path']; q=D/x['path']; assert p.is_file() and not p.is_symlink() and p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
  if q.exists(): assert q.is_file() and q.stat().st_size==x['bytes'] and sha(q)==x['sha256']; existing+=1
  else: q.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,q); copied+=1
  assert q.stat().st_size==x['bytes'] and sha(q)==x['sha256']
 for x in extra:
  q=D/x['path']; assert q.stat().st_size==x['bytes'] and sha(q)==x['sha256']
 results.append(dict(source=src,destination=dest,manifest=m,manifest_sha256=expected,verified_files=len(rows),verified_bytes=sum(x['bytes'] for x in rows),new_files=copied,already_identical=existing,previous_root_additions_preserved=extra))
result=dict(actual_completed_utc=now(),packets=results,scope='Exact retention of frozen payloads and manifests, with later unlisted staging files not claimed.',prior_failed_retainer={'program':'code/retain_incremental_frozen_packet_v2_20261206.py','outcome':'Unsupported exact manifest schema; failed before destination creation or copying for this call. The S2 census uses bytes_excluding_this_manifest and scope, and lacks root. No data loss.','corrective_change':'Accept and validate the four observed explicit manifest shapes; original program unchanged.'})
receipt.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
