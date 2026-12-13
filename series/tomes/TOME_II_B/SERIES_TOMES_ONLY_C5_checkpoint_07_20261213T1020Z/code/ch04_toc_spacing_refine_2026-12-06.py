"""Retain the first spacing trial and remove its single contents overflow."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

root=Path(__file__).resolve().parents[1]
out=root/'records/history/ch04_toc_first_spacing_20261206'
out.mkdir(exist_ok=False)
files=['PREAMBLE.tex','TOME.pdf','TOME.log','TOME_WITH_HIS_TEXT.pdf',
       'TOME_WITH_HIS_TEXT.log','records/BUILD_REPORT.json']
copies={}
for rel in files:
    p=root/rel;q=out/rel;q.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(p,q)
    assert p.read_bytes()==q.read_bytes()
    copies[rel]={'path':str(q.relative_to(root)),'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
p=root/'PREAMBLE.tex';text=p.read_text()
assert text.count(r'\renewcommand{\@tocrmarg}{4.5em}')==1
p.write_text(text.replace(r'\renewcommand{\@tocrmarg}{4.5em}',r'\renewcommand{\@tocrmarg}{4em}'))
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),
         'retained_trial':copies,
         'reason':'The first trial left one 3.87451pt contents-line overflow in each edition at subsection 4.7.1. Reducing the right margin by 0.5em still reserves 1em between the entry and the 3em page-number box.',
         'new_preamble_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
(root/'records/CH04_TOC_SPACING_REFINEMENT_2026-12-06.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
