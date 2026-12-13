"""Keep the wider number box without narrowing the existing title column."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

root=Path(__file__).resolve().parents[1]
out=root/'records/history/ch04_toc_wider_number_trial_20261206'
out.mkdir(exist_ok=False)
copies={}
for rel in ['PREAMBLE.tex','TOME.pdf','TOME.log','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.log','records/BUILD_REPORT.json']:
    p=root/rel;q=out/rel;q.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(p,q);assert p.read_bytes()==q.read_bytes()
    copies[rel]={'path':str(q.relative_to(root)),'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
p=root/'PREAMBLE.tex';text=p.read_text()
anchor=r'\renewcommand*\l@subsection{\@dottedtocline{2}{3.8em}{4.2em}}'
assert text.count(anchor)==1
p.write_text(text.replace(anchor,r'\renewcommand*\l@subsection{\@dottedtocline{2}{2.8em}{4.2em}}'))
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'preserved':copies,
         'reason':'The widened number box consumed an extra em of title width and introduced two excessive contents boxes in each edition (2.51363pt and 9.34952pt). Move the subsection number column left by that em, retaining hierarchical indentation and the original title-column start. This preserves the wider identifier box and the successful title/page-number separation.',
         'render_trial':'The v2 comparison exited at its mechanical guard before rendering, exactly because the build had excessive boxes. No failed trial was visually accepted.',
         'checker_trial':'The first checkpoint19 checker was started on this trial; its unchanged output and receipt are retained. A fresh final invocation is required after a passing build.'}
(root/'records/CH04_TOC_NUMBER_INDENT_REFINEMENT_2026-12-06.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'at_utc':receipt['at_utc'],'new_preamble_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2))
