"""Preserve failed I/O evidence, then regenerate only transient TeX auxiliaries."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, shutil
R=Path(__file__).resolve().parents[1]
h=R/'records/history/ch03_build_space_failure_post14';assert not h.exists();h.mkdir()
rows=[]
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    for rel in [name+ext for ext in ['.aux','.log','.toc','.out','.blg','.bbl']]+['logs/'+name+'_full_parallel_1.txt']:
        p=R/rel
        if p.exists():
            q=h/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
            rows.append({'path':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
    for ext in ['.aux','.toc','.out']:
        p=R/(name+ext)
        if p.exists():p.unlink()
d={'created_utc':datetime.now(timezone.utc).isoformat(),
 'failure':'Shared workspace storage was exhausted during parallel LuaLaTeX output; reader fflush failed, main aux was partially overwritten. This is I/O corruption, not a proof or TeX-source error.',
 'action':'All failed logs and generated auxiliary/bibliographic files preserved in permanent history; only aux/toc/out removed after copying so the full build can regenerate them.',
 'preserved':rows,'source_or_master_edits':False,
 'no_checkpoint_removed':True,'next':'Fresh full dual build and final visual review.'}
(R/'records/CH03_BUILD_SPACE_FAILURE_RECOVERY.json').write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps(d,indent=2))
