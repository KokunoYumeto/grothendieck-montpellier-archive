"""Preserve the exact four mutable inputs before the next scoped master update."""
import datetime, difflib, hashlib, json, shutil, stat
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
H=ROOT/'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206'
OLD=H/'REPLAY_INPUT_MAP.json'
NEW=H/'REPLAY_INPUT_MAP_V2.json'
KEEP=H/'REPLAY_INPUTS_MASTERS_BEFORE_QUATERNIONIC_V2'
NAMES={'INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl'}

def ident(p):
 with p.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
 return p.stat().st_size,digest,stat.S_IMODE(p.stat().st_mode)

def main():
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 assert hashlib.sha256(OLD.read_bytes()).hexdigest()=='a0e44a19474230d41ae5a03b8c066db6e97fbd0c6d284f077e3a44b0b5334a63'
 assert not NEW.exists() and not KEEP.exists()
 m=json.loads(OLD.read_text()); rows={x['path']:x for x in m['files']}
 assert len(rows)==len(m['files'])==190 and NAMES<=rows.keys()
 for x in rows.values():
  assert ident(ROOT/x['retained_path'])==(x['bytes'],x['sha256'],x['mode']),x['path']
 KEEP.mkdir()
 copied=[]
 for name in sorted(NAMES):
  row=rows[name]; before=ROOT/row['retained_path']; after=KEEP/name
  after.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(before,after)
  assert ident(after)==ident(before)==(row['bytes'],row['sha256'],row['mode'])
  copied.append({'path':name,'retained_path':str(after.relative_to(ROOT)),'bytes':row['bytes'],'sha256':row['sha256'],'mode':row['mode']})
  row['retained_path']=str(after.relative_to(ROOT))
 m['format']='checkpoint25-failed-v25-replay-input-map-v2'
 m['recorded_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
 m['scope']='All 190 exact failed-v25 inputs remain available. Four current masters are now retained separately before the quaternionic update. The immutable earlier small-input copies remain unchanged. The v1 map is retained as its historical state, not represented as a map to future mutable current bytes.'
 m['prior_map_sha256']=hashlib.sha256(OLD.read_bytes()).hexdigest()
 with NEW.open('x') as f: json.dump(m,f,indent=2,ensure_ascii=False);f.write('\n')
 for x in rows.values():
  assert ident(ROOT/x['retained_path'])==(x['bytes'],x['sha256'],x['mode'])
 a=ROOT/'code/checkpoint25_failed_transport_replay_v1_20261206.py'
 b=ROOT/'code/checkpoint25_failed_transport_replay_v2_20261206.py'
 source=a.read_text()
 old="MAP = 'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206/REPLAY_INPUT_MAP.json'"
 new="MAP = 'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206/REPLAY_INPUT_MAP_V2.json'"
 assert source.count(old)==1 and source.count("format='checkpoint25-rejected-v25-exact-replay-v1'")==1
 revised=source.replace(old,new).replace("format='checkpoint25-rejected-v25-exact-replay-v1'","format='checkpoint25-rejected-v25-exact-replay-v2'")
 with b.open('x') as f:f.write(revised)
 diff=''.join(difflib.unified_diff(source.splitlines(True),revised.splitlines(True),fromfile=a.name,tofile=b.name))
 with (H/'REPLAY_HELPER_V1_TO_V2.diff').open('x') as f:f.write(diff)
 record={'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'all_190_inputs_verified_before_and_after':True,'exact_copies':copied,'copied_bytes':sum(x['bytes'] for x in copied),'prior_map_sha256':m['prior_map_sha256'],'new_map_sha256':hashlib.sha256(NEW.read_bytes()).hexdigest(),'helper_v1_sha256':ident(a)[1],'helper_v2_sha256':ident(b)[1],'helper_change_scope':'Only the explicit map filename and output schema version changed; no compression/ordering/metadata logic changed.','actual_encoding_replay':'pending separate execution'}
 with (H/'MASTERS_PRESERVED_FOR_REPLAY_V2.json').open('x') as f:json.dump(record,f,indent=2);f.write('\n')
 print(json.dumps(record,indent=2))

if __name__=='__main__':main()
