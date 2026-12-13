"""Preserve interrupted auxiliaries and restore the last accepted reference state for rebuilding."""
from pathlib import Path
import datetime,hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
D=R/'records/CH04_POINTED_INTERRUPTED_AUXILIARY_RESTORE_V1_20261207';assert not D.exists();D.mkdir()
S=R/'records/CH04_POINTED_FIBRATION_DUAL_BUILD_FIRST_20261207/before'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
changes=[]
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 for ext in ('aux','toc','out'):
  name=stem+'.'+ext;target=R/name;source=S/name
  before=ident(target);shutil.copy2(target,D/(name+'.interrupted'))
  shutil.copy2(source,target);assert ident(target)==ident(source)
  changes.append({'path':name,'interrupted':before,'restored':ident(target),'source':source.relative_to(R).as_posix()})
record={'actual_completed_utc':now(),'changes':changes,
 'observed_failures':[
  'First dual build ended at lualatex signal -9; partial PDFs and auxiliaries are retained in the SECOND before packet.',
  'Second build stopped while reading interrupted auxiliaries: undefined control sequence and incomplete newlabel. Its logs and actual runtime receipt are retained.',
  'The AFTER_BUILD_REPORT copies in both failed attempts are the unchanged previous surface report, not evidence that either failed pointed build passed.'],
 'scope':'Only six generated auxiliary files restored from accepted before-images. No public source, bibliography, master, old PDF or retained failure is erased. A new complete build remains required.'}
(D/'RESTORE_RECEIPT.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
