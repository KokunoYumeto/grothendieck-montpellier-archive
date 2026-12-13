"""Use the validated streaming format with a larger lossless compression dictionary."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

root=Path(__file__).resolve().parents[1]
old=root/'code/checkpoint_streaming_packager_2026-12-06_v2.py'
assert hashlib.sha256(old.read_bytes()).hexdigest()=='876815801ae44c5bac5a71e1b0200d2c11e6808b4a4f3410d8c6c5f318d23957'
text=old.read_text()
assert text.count('preset=3')==1 and text.count('preset3')==1
new=root/'code/checkpoint_streaming_packager_2026-12-06_v3.py'
assert not new.exists()
new.write_text(text.replace('preset=3','preset=6').replace('preset3','preset6'))
compile(new.read_text(),str(new),'exec')
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),
         'previous_version':str(old.relative_to(root)),
         'previous_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),
         'current_version':str(new.relative_to(root)),
         'current_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),
         'changes':['Only the standard LZMA preset changes from 3 to 6, with its manifest description.'],
         'reason':'Checkpoint 18 was 518,513,882 bytes, only 18,357,030 below the upload limit. New inspected renders alone add 15,887,909 bytes, besides required records and preserved builds. A larger standard compression dictionary addresses this concrete size risk without omitting any artifact or making a second full working-tree snapshot.',
         'validation':'The unchanged writer format passed the v2 binary/text/empty/idempotent-restoration fixture. V3 is syntax-checked here; the actual complete archive must pass the independent full ZIP/XZ/tar member-size and SHA256 verification before one save.',
         'earlier_checkpoints_mutated':False}
(root/'records/CHECKPOINT19_STREAMING_PRESET6_DECISION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
