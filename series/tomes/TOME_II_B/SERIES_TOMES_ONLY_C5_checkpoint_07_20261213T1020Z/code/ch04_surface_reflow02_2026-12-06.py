from pathlib import Path
from datetime import datetime,timezone
import json,shutil,hashlib
R=Path(__file__).resolve().parents[1]
H=R/'records/history/ch04_surface_integral_first_complete_build_20261206';H.mkdir(exist_ok=False)
for rel in ['chapters/04_surface_reduction.tex','chapters/04_surface_hilbert_alternative.tex','records/BUILD_REPORT.json']+[f'{s}.{e}' for s in ['TOME','TOME_WITH_HIS_TEXT'] for e in ['pdf','log','aux','toc','bbl']]:
 q=H/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/rel,q)
p=R/'chapters/04_surface_reduction.tex';s=p.read_text()
old='We establish the three constructions separately before proving\nTheorem~\\ref{thm:ch04-surface-original-field-tate-reduction}.\n\n'
assert old in s;s=s.replace(old,'')
old='Cut to a surface over \\(F\\), verifying smoothness and geometric\nconnectedness for each generic section.'
assert old in s;s=s.replace(old,'Produce a smooth surface over \\(F\\) and verify that each generic\nsection is geometrically connected.')
p.write_text(s)
p=R/'chapters/04_surface_hilbert_alternative.tex';s=p.read_text()
old=' u:H^2(S_{\\bar k},\\mathbf Q_\\ell(1))\n       \\longrightarrow H^2(Y_{\\bar k},\\mathbf Q_\\ell(1)),\\qquad\n v:H^2(Y_{\\bar k},\\mathbf Q_\\ell(1))\n       \\longrightarrow H^2(S_{\\bar k},\\mathbf Q_\\ell(1))'
new=' \\begin{aligned}\n u&:H^2(S_{\\bar k},\\mathbf Q_\\ell(1))\n       \\longrightarrow H^2(Y_{\\bar k},\\mathbf Q_\\ell(1)),\\\\\n v&:H^2(Y_{\\bar k},\\mathbf Q_\\ell(1))\n       \\longrightarrow H^2(S_{\\bar k},\\mathbf Q_\\ell(1)).\n \\end{aligned}'
assert old in s;s=s.replace(old,new)
old='Apply additive-torsor injectivity and compute the remaining\ncohomology invariants using only the prime-to-\\(p\\) subgroup.'
assert old in s;s=s.replace(old,'Use the injectivity for additive torsors. Compute the remaining\ncohomology invariants using only the prime-to-\\(p\\) subgroup.')
p.write_text(s)
rec={'utc':datetime.now(timezone.utc).isoformat(),'before_pages':[434,439],'before_horizontal_above_2pt':[2.83742,12.29866,9.13388,5.15123],
 'reflow':'remove a forward-summary sentence, rephrase two outline items, align the two Hilbert correspondence maps on separate lines',
 'mathematical_change':False,'new_build_and_visual':'pending'}
(R/'records/CH04_SURFACE_REFLOW02_2026-12-06.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec))
