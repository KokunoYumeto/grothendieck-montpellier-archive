"""Retain truncated generated reader auxiliaries, then let LuaLaTeX regenerate them."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
root=Path(__file__).resolve().parents[1]
out=root/'records/history/ch04_reader_truncated_aux_20261206_0410';out.mkdir(exist_ok=False)
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'reason':'Reader aux ends inside newlabel eq:ch03-component-chow; the interrupted bookmark file also ends inside a command. LuaLaTeX reported a runaway argument before output. Only generated aux/out/toc are moved aside for regeneration.','files':[]}
for name in ['TOME_WITH_HIS_TEXT.aux','TOME_WITH_HIS_TEXT.out','TOME_WITH_HIS_TEXT.toc']:
    p=root/name
    if p.exists():
        receipt['files'].append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'operation':'moved to retained history'})
        p.rename(out/name)
for name in ['TOME_WITH_HIS_TEXT.log','logs/TOME_WITH_HIS_TEXT_pass1.txt']:
    p=root/name;q=out/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
(out/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
