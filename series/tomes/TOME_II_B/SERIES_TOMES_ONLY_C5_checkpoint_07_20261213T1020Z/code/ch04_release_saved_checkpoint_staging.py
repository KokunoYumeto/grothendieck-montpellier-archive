"""Release only the redundant staging snapshot of a verified, saved checkpoint.

The immutable checkpoint ZIP is verified again and is never removed, renamed,
or changed. All current deliverable files remain in the working tree.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil
R=Path(__file__).resolve().parents[1]
receipt=R/'records/CH04_CHECKPOINT17_STAGING_RELEASE_2026-12-06.json'
assert not receipt.exists()
saved=json.loads((R/'records/TOME_II_B_checkpoint_17_save_receipt.json').read_text())
checked=json.loads((R/'records/TOME_II_B_checkpoint_17_verification.json').read_text())
archive=Path(saved['archive'])
assert saved['library_file_id'] and checked['crc_and_manifest_verification']=='all passed'
assert hashlib.sha256(archive.read_bytes()).hexdigest()==saved['sha256']==checked['sha256']
staging=archive.parent/'snapshot'
assert str(staging)=='/dev/shm/tome_ii_b_checkpoint17_retry/snapshot'
assert staging.is_dir() and not list(staging.rglob('*.zip'))
files=[p for p in staging.rglob('*') if p.is_file()]
count,total=len(files),sum(p.stat().st_size for p in files)
shutil.rmtree(staging)
assert archive.is_file() and archive.stat().st_size==saved['bytes']
out={'utc':datetime.now(timezone.utc).isoformat(),'removed_only_temporary_duplicate_staging':str(staging),
     'staging_files':count,'staging_bytes':total,'retained_checkpoint_zip':str(archive),
     'retained_checkpoint_sha256':saved['sha256'],'durable_library_file_id':saved['library_file_id'],
     'reason':'The duplicate temporary snapshot was already archived, fully verified and saved. Release RAM before the next build and scheduled checkpoint. No checkpoint ZIP or current work was removed.'}
receipt.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
