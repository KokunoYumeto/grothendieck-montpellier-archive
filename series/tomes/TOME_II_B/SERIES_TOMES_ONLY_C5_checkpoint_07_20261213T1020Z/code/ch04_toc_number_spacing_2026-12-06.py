"""Reserve enough contents space for subsection numbers such as 3.16.14."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

root=Path(__file__).resolve().parents[1]
out=root/'records/history/ch04_toc_before_number_spacing_20261206'
out.mkdir(exist_ok=False)
copies={}
for rel in ['PREAMBLE.tex','TOME.pdf','TOME.log','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.log','records/BUILD_REPORT.json']:
    p=root/rel;q=out/rel;q.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(p,q);assert p.read_bytes()==q.read_bytes()
    copies[rel]={'path':str(q.relative_to(root)),'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
p=root/'PREAMBLE.tex';text=p.read_text()
anchor=r'\renewcommand{\@tocrmarg}{4em}'
assert text.count(anchor)==1
p.write_text(text.replace(anchor,anchor+'\n'+r'\renewcommand*\l@subsection{\@dottedtocline{2}{3.8em}{4.2em}}'))
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'preserved':copies,
         'actual_visual_finding':'The right-hand page-number spacing now passes. Actual inspection of both complete contents contacts also finds that subsection identifiers such as 3.16.10 crowd the start of their title. The subsection number box is widened from the book-class 3.2em to 4.2em; its indentation is retained.',
         'status':'Final visual acceptance withheld until this second visible issue is checked.'}
(root/'records/CH04_TOC_NUMBER_SPACING_2026-12-06.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'at_utc':receipt['at_utc'],'new_preamble_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2))
