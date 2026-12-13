"""Relocate reproducible external caches with SHA verification and stable symlinks.

No deliverable, attached file, proof freeze or checkpoint is changed or removed.
Only fetched/extracted primary-source cache files outside the deliverable move.
"""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, shutil

R=Path(__file__).resolve().parents[1]
source=R.parent/'tmp_sources'
dest=Path('/tmp/tome_ii_b_external_cache_relocation_20261205/remaining')
dest.mkdir(parents=True,exist_ok=True)
out=R/'records/EXTERNAL_CACHE_RELOCATION_POST14_SECOND.json'
assert not out.exists()
rows=[]
for p in sorted(source.rglob('*')):
    if not p.is_file() or p.is_symlink() or p.suffix.lower() not in {'.pdf','.txt'} or p.stat().st_size<262144:
        continue
    target=dest/p.relative_to(source)
    target.parent.mkdir(parents=True,exist_ok=True)
    digest=hashlib.sha256(p.read_bytes()).hexdigest()
    assert not target.exists()
    shutil.copy2(p,target)
    assert hashlib.sha256(target.read_bytes()).hexdigest()==digest
    size=p.stat().st_size
    p.unlink();p.symlink_to(target)
    assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==digest
    rows.append({'source':str(p),'relocated':str(target),'sha256':digest,'bytes':size})
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'files':rows,
 'total_bytes':sum(x['bytes'] for x in rows),
 'scope':'Only reproducible external PDFs/text extractions; sources remain available at old paths via symlinks. No deliverable, attachment, frozen proof, or checkpoint touched.',
 'volatility':'If temporary storage is lost, reacquire from the primary URLs/hash/page receipts. These external sources are excluded from checkpoints by the user rule.'}
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'files':len(rows),'bytes':receipt['total_bytes'],'receipt':str(out)},indent=2))
