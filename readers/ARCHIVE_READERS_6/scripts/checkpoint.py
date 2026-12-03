#!/usr/bin/env python3
"""Write one immutable full checkpoint when its scheduled UTC interval is due."""
from pathlib import Path
import datetime,json,zipfile,hashlib

ROOT=Path(__file__).resolve().parents[1];WORK=ROOT.parent/'work'
def main():
 statefile=WORK/'checkpoint_status.json'
 state=json.loads(statefile.read_text())
 now=datetime.datetime.now(datetime.timezone.utc)
 due=datetime.datetime.fromisoformat(state['next_due_utc'])
 if now<due:raise SystemExit('Checkpoint not due: '+due.isoformat())
 index=state['last_index']+1
 dest=ROOT.parent/f'ARCHIVE_READERS_6_checkpoint_{index:02d}.zip'
 with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for p in sorted(ROOT.rglob('*')):
   if not p.is_file():continue
   rel=p.relative_to(ROOT)
   if '__pycache__' in rel.parts or 'texcache' in rel.parts:continue
   if rel.parts[0]=='logs' and p.suffix in ['.pdf','.aux','.toc']:continue
   if p.name.endswith('.zip'):continue
   z.write(p,rel)
 while due<=now:due+=datetime.timedelta(minutes=45)
 state.update(last_index=index,last_created_utc=now.isoformat(),next_due_utc=due.isoformat(),pending_upload=str(dest),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size)
 statefile.write_text(json.dumps(state,indent=2));print(json.dumps(state,indent=2))

if __name__=='__main__':main()
