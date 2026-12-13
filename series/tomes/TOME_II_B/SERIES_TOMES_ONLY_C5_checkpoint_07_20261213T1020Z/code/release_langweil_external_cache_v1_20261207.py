"""Release two reproducible external source-cache PDFs; preserve their identities and receipts."""
from pathlib import Path
import datetime,hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
D=R/'records/LANG_WEIL_EXTERNAL_SOURCE_CACHE_RELEASE_V1_20261207'
assert not D.exists();D.mkdir()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def identity(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
records=[]
for name in ['tome_langweil_primary_20261206T2355Z','tome_langweil_primary_v2_20261206T2358Z']:
 folder=Path('/tmp')/name;p=folder/'AJM_1954_76_original.pdf'
 assert p.is_file() and not p.is_symlink()
 q=D/name;q.mkdir()
 for receipt in folder.glob('*RECEIPT*.json'):
  shutil.copy2(receipt,q/receipt.name);assert identity(receipt)==identity(q/receipt.name)
 row={'path':str(p),**identity(p),'released_utc':now()}
 if 'v2_' in name:
  assert row['bytes']==160541708 and row['sha256']=='554f3a88e0d2e1932e08e7801c65c2b4374c3b1c3a333c35fc0c5c6802960f49'
  row['scope']='Complete externally fetched journal PDF; cited pages already read and their source identity retained. Re-fetch exact URL and verify hash for any later full-file use.'
 else:row['scope']='Incomplete failed source download; this is not a primary-source proof receipt.'
 p.unlink();records.append(row)
out={'actual_completed_utc':now(),'released_source_cache_files':records,
 'recovery_url':'https://archive.org/download/sim_american-journal-of-mathematics_1954_76/sim_american-journal-of-mathematics_1954_76.pdf',
 'unchanged_scope':'No checkpoint, logical deliverable, proof, computation output, original attachment, canonical file or encoding-attempt output is removed. Source-cache PDFs are excluded from returned ZIPs by the task; original fetch/read receipts and selected page images remain.',
 'reason':'Reduce temporary-memory occupancy before retrying the dual build. The prior lualatex -9 is recorded; its cause has not been established by a memory-event receipt.'}
(D/'ACTUAL_RELEASE_RECEIPT.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
