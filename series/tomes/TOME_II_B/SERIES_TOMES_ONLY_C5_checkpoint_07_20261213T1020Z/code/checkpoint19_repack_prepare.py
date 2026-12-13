"""Record the actual oversized candidate and freeze the lossless replacement."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

root=Path(__file__).resolve().parents[1]
prior=Path('/dev/shm/tome_ii_b_checkpoint19_20261206')
result=json.loads((prior/'TOME_II_B_checkpoint_19_package_result.json').read_text())
assert result['bytes']==537959841 and not result['within_library_limit']
assert result['all_frozen_file_sizes_and_hashes_rechecked'] and result['frozen_file_set_rechecked']
for suffix in ['job','bundle_result','package_result']:
    p=prior/f'TOME_II_B_checkpoint_19_{suffix}.json'
    q=root/f'records/TOME_II_B_checkpoint_19_candidate1_{suffix}.json'
    assert not q.exists();q.write_bytes(p.read_bytes())
now=datetime.now(timezone.utc).isoformat()
receipt={'at_utc':now,'candidate1':result,
         'excess_over_limit_bytes':result['bytes']-536870912,
         'decision':'Keep candidate1 immutable and unsaved. Re-encode direct ZIP members with standard ZIP/LZMA, retaining every original byte and the identical historical bundle. The complete current working-tree census includes this new code, decision and candidate receipts. All workers remain on write hold. No archive is deleted, renamed, overwritten or nested.',
         'new_archive':'/dev/shm/tome_ii_b_checkpoint19_lzma_20261206/TOME_II_B_checkpoint_19.zip',
         'new_writer_sha256':hashlib.sha256((root/'code/checkpoint19_repack_lzma.py').read_bytes()).hexdigest(),
         'independent_verification_required':'The unchanged fullstream verifier must validate every direct file, historical file, ZIP CRC and complete XZ footer before one save.'}
with (root/'OPEN_DECISIONS.md').open('a') as f:
    f.write(f'\n## {now} - Lossless outer recompression for checkpoint 19\n\nThe complete first candidate is 537,959,841 bytes, 1,088,929 above the upload limit. It is preserved immutable and was not submitted for saving. The direct members are re-encoded with standard ZIP/LZMA; the already constructed historical stream is copied unchanged and fully rehashed. Every file remains in the full new manifest, including the candidate receipts and this replacement program. The independent fullstream verifier is still required. No earlier checkpoint or unique work artifact is removed.\n')
with (root/'REPORT.md').open('a') as f:
    f.write(f'\n## {now} - Checkpoint 19 compression correction\n\nThe first complete, posthash-verified candidate exceeded the upload limit by 1,088,929 bytes. It was not saved and remains immutable. The new complete candidate uses standard ZIP/LZMA for direct files and copies the identical historical XZ stream. This is a lossless packaging change; all mathematical, source and typesetting states remain as recorded. Every byte must pass independent final verification before the one save.\n')
out=root/'records/CHECKPOINT19_REPACK_FROZEN_STREAM.json';assert not out.exists()
out.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'at_utc':now,'excess_over_limit_bytes':receipt['excess_over_limit_bytes'],'new_archive':receipt['new_archive']},indent=2))
