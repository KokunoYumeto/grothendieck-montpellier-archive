"""Relocate a reproducible local runtime without changing its public path.

No deliverable, attached source, or checkpoint archive is removed. Every
regular file and symlink is checked before the old runtime copy is replaced
by a symlink to the new location.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, shutil
R=Path(__file__).resolve().parents[1]
source=R.parent/'tex-runtime'
dest=Path('/tmp/tome_local_tex_runtime')
receipt=R/'records/CH04_TEX_RUNTIME_RELOCATION_2026-12-06.json'
assert source.is_dir() and not source.is_symlink()
assert not dest.exists() and not receipt.exists()
assert not list(source.rglob('TOME_II_B_checkpoint_*.zip'))
def manifest(root):
    result={}
    for path in sorted(root.rglob('*')):
        key=str(path.relative_to(root))
        if path.is_symlink():
            result[key]={'symlink':os.readlink(path)}
        elif path.is_file():
            result[key]={'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    return result
before=manifest(source)
shutil.copytree(source,dest,symlinks=True)
after=manifest(dest)
assert before==after
shutil.rmtree(source)
source.symlink_to(dest,target_is_directory=True)
assert manifest(source)==before
result={'utc':datetime.now(timezone.utc).isoformat(),'original_public_path':str(source),
        'destination':str(dest),'files_and_links':len(before),
        'bytes':sum(x.get('bytes',0) for x in before.values()),
        'verified':True,'manifest':before,
        'scope':'Only the reproducible local TeX runtime was relocated. Deliverables, sources and checkpoint ZIPs are untouched.'}
receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='manifest'},indent=2))
