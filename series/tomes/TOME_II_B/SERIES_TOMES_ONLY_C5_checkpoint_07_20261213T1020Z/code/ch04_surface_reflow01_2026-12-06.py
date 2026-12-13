from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,re,shutil
R=Path(__file__).resolve().parents[1]
H=R/'records/history/ch04_surface_integral_first_build_failure_20261206'
H.mkdir(exist_ok=False)
for rel in ['chapters/04_surface_reduction.tex','TOME.aux','TOME.log','logs/TOME_pass1.txt']:
 p=R/rel;q=H/rel;q.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():shutil.copy2(p,q)
p=R/'chapters/04_surface_reduction.tex';s=p.read_text()
s=s.replace(r'\section{Reduction to simply connected surfaces with prescribed numerical growth}',r'\section{Surface reduction over the original finite field}')
s,count=re.subn(r'(?m)^\\paragraph\{(.*)\}$',lambda m:r'\par\smallskip\noindent\textbf{'+m.group(1)+r'}\enspace',s)
assert count==5
s=s.replace('B^2=0,\\qquad K_Z=K_X-2B,\\qquad\n c_2(Z)=c_2(X)-2K_XB,\\qquad [Y]=m(A+B).',r'\begin{aligned}'+'\n B^2&=0,\\qquad K_Z=K_X-2B,\\\\\n c_2(Z)&=c_2(X)-2K_XB,\\qquad [Y]=m(A+B).\n'+r'\end{aligned}')
s=s.replace('Cut to a surface over \\(F\\), checking smoothness and geometric\nconnectedness of each generic cut separately.','Cut to a surface over \\(F\\), verifying smoothness and geometric\nconnectedness for each generic section.')
p.write_text(s)
rec={'utc':datetime.now(timezone.utc).isoformat(),'fatal_error':'paragraph sectioning command inside an amsthm proof triggered a missing-item error; replaced five proof headings by ordinary inline bold paragraphs',
 'other_reflow':'shorter section title, two-row Chern-class display, reworded proof-outline item',
 'before_main_horizontal_above_2pt':[21.21817,6.064,11.565],
 'mathematical_change':False,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'dual_build':'pending'}
(R/'records/CH04_SURFACE_REFLOW01_2026-12-06.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec))
