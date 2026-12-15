"""Add installed Euler font mappings to this run's private TeX font map.

No font bytes are bundled with the deliverable. This repairs an incomplete
private runtime map, retaining the mathematical notation unchanged.
"""
from pathlib import Path
import datetime, hashlib, json, shutil
B=Path(__file__).resolve().parents[1]
source=Path('/usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts/euler.map')
target=Path('/tmp/SERIES_BOOK_VI/tex-extra/maps/pdftex.map')
before=target.read_bytes()
lines=[s for s in source.read_text().splitlines() if s.strip() and not s.lstrip().startswith('%')]
keys={s.split()[0] for s in target.read_text().splitlines() if s.strip() and not s.lstrip().startswith('%')}
added=[s for s in lines if s.split()[0] not in keys]
record=B/'records/EULER_RUNTIME_MAP_REPAIR.json'
if added:
    for name in ['TOME.log','build/TOME_pass1.stdout']:
        p=B/name
        if p.exists():shutil.copy2(p,B/'records'/('FONT_FAILURE_'+p.name))
    target.write_text(target.read_text()+'\n'+'\n'.join(added)+'\n')
    record.write_text(json.dumps(dict(at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        failure='The new continuum symbol used Euler Fraktur eufm10; the installed font existed, but its private runtime map entry was missing.',
        source_map=str(source),private_map=str(target),added_font_names=[s.split()[0] for s in added],
        before_sha256=hashlib.sha256(before).hexdigest(),after_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        mathematical_source_changed=False,successful_rebuild='pending'),indent=2)+'\n')
print(json.dumps({'added_font_names':[s.split()[0] for s in added],'record':str(record)}))
