"""Use the already verified full streaming format with ZIP/LZMA direct members."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
old=R/'code/checkpoint_streaming_packager_2026-12-06_v3.py'
new=R/'code/checkpoint_streaming_packager_2026-12-06_v4.py'
assert not new.exists()
s=old.read_text()
needle='compression=zipfile.ZIP_DEFLATED,compresslevel=9,allowZip64=True'
assert s.count(needle)==1 and s.count('Current work: ZIP_DEFLATED9.')==1
s=s.replace(needle,'compression=zipfile.ZIP_LZMA,allowZip64=True').replace('Current work: ZIP_DEFLATED9.','Current work: standard ZIP/LZMA per file.')
compile(s,str(new),'exec');new.write_text(s)
record={'utc':datetime.now(timezone.utc).isoformat(),'predecessor':str(old.relative_to(R)),
 'predecessor_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'writer':str(new.relative_to(R)),
 'writer_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),
 'change':'Use ZIP/LZMA for direct members from the outset; historical stream remains lossless XZ preset6. These two components already passed the independent fullstream verifier in checkpoint19.',
 'reason':'The complete checkpoint19 required this lossless outer encoding to fit the 512MiB save limit. The current writer retains the complete frozen tree, original paths, hashes and historical restoration format.',
 'verification_gate':'The actual checkpoint20 must pass the unchanged independent ZIP/XZ/tar fullstream verifier and the save-size check before publication.',
 'earlier_archives_unchanged':True}
(R/'records/CHECKPOINT20_WRITER_DECISION.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
