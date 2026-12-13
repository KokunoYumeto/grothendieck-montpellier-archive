#!/usr/bin/env python3
"""Preserve the accepted pre-Chapter4 PDF pair for exact later comparison."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,shutil
root=Path(__file__).resolve().parents[1]
out=root/'records/layout/ch04_initial_sections'
out.mkdir(exist_ok=False)
base=root/'records/history/ch04_before_first_build'
base.mkdir(exist_ok=False)
expected={'TOME':'4c28224bdfb1ec9f09dfb9e999e7366ca61314291b137f7938e90d388da00bc8','TOME_WITH_HIS_TEXT':'b7aed184b3f13a5d7ec1560495b40608704bdb77f8e42c8aea373262e356250e'}
receipt={'utc':datetime.now(timezone.utc).isoformat(),'editions':{}}
for name,want in expected.items():
    pdf=root/(name+'.pdf'); digest=hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert digest==want,(name,digest)
    for extension in ['pdf','aux','log','bbl']:
        path=root/(name+'.'+extension)
        shutil.copy2(path,base/path.name)
    receipt['editions'][name]={'sha256':digest,'baseline_pdf':str((base/pdf.name).relative_to(root))}
shutil.copy2(root/'records/BUILD_REPORT.json',out/'PREVIOUS_BUILD_REPORT.json')
(out/'BASELINE.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
