"""Preserve the first compiled state and repair its five measured overflows."""
from pathlib import Path
import datetime,difflib,hashlib,json,shutil

R=Path(__file__).resolve().parents[1]
D=R/'records/CH04_QUATERNIONIC_TYPESET_REPAIR_V1_20261206'

def main():
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 assert not D.exists();D.mkdir()
 replacements={
 'chapters/04_quaternionic_setup.tex':[(r""" p_\Omega(a)=\tau(\Omega a^n),
 \qquad
 M_\Omega=\Lambda W/\operatorname{Ann}(\Omega),
 \qquad
 \operatorname{Ann}(\Omega)^k
   =\{\alpha\in\Lambda^kW:\Omega\alpha=0\}.""",r""" \begin{gathered}
 p_\Omega(a)=\tau(\Omega a^n),\qquad
 M_\Omega=\Lambda W/\operatorname{Ann}(\Omega),\\
 \operatorname{Ann}(\Omega)^k
   =\{\alpha\in\Lambda^kW:\Omega\alpha=0\}.
 \end{gathered}""")],
 'chapters/04_quaternionic_joint.tex':[("""For a subspace of a nondegenerate Hermitian space, splitting its
nondegenerate part and the hyperbolic partners of its radical gives""","""In a nondegenerate Hermitian space, split the subspace into
a nondegenerate part and its radical. Adding hyperbolic partners
for the radical gives""")],
 'chapters/04_quaternionic_strict.tex':[(r""" E_0=\operatorname{Ann}(A)^n,\qquad
 K_i=\operatorname{Ann}(a)^{n-i}\ (i=1,2),\qquad
 P(\beta,\gamma)=\varepsilon_{n-1}\tau_V(A\beta j\gamma).""",r""" \begin{gathered}
 E_0=\operatorname{Ann}(A)^n,\qquad
 K_i=\operatorname{Ann}(a)^{n-i}\ (i=1,2),\\
 P(\beta,\gamma)=\varepsilon_{n-1}\tau_V(A\beta j\gamma).
 \end{gathered}""")],
 'chapters/04_axes_transfer.tex':[
 (r'\subsection{Balanced diagrams and rational algebraic coefficient extraction}',r'\subsection{Balanced diagrams and algebraic coefficients}'),
 (r"""Their ratio, including the intersection factor $t^2$, is
precisely \eqref{eq:ch04-axes-positive-string-multiplier}.
Equivalently, the extra sign from""",r"""Including the intersection factor $t^2$, their ratio equals
\eqref{eq:ch04-axes-positive-string-multiplier}.
The extra sign from""")]
 }
 names=list(replacements)+['records/BUILD_REPORT.json']
 for ed in ('TOME','TOME_WITH_HIS_TEXT'):
  names += [ed+'.'+x for x in ('pdf','aux','log','bbl','blg','out','toc')]
  names += ['logs/'+ed+'_full_parallel_'+str(i)+'.txt' for i in range(1,6)]
  names += ['logs/bibtex_'+ed+'.txt']
 names += ['logs/fill_his.txt','logs/passage_headers.txt']
 kept=[]
 for name in names:
  p=R/name
  if p.is_file():
   q=D/'before'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
   assert q.read_bytes()==p.read_bytes()
   kept.append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 applied=[]
 for name,pairs in replacements.items():
  p=R/name;before=p.read_text();after=before
  for old,new in pairs:
   assert after.count(old)==1, name
   after=after.replace(old,new)
  diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='before/'+name,tofile='after/'+name))
  q=D/'diffs'/(name.replace('/','__')+'.diff');q.parent.mkdir(parents=True,exist_ok=True);q.write_text(diff)
  p.write_text(after)
  applied.append({'path':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'replacement_count':len(pairs)})
 record={'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'measured_before_overflows_each_edition_pt':[18.22618,16.06538,2.49785,7.2835,7.10312],
  'preserved':kept,'applied':applied,'scope':'Display wrapping, sentence reflow and a shorter subsection title. All mathematical formulas, theorem hypotheses, labels and proof steps are preserved.','next_build':'pending','visual_review':'pending'}
 (D/'REPAIR_RECORD.json').write_text(json.dumps(record,indent=2)+'\n')
 print(json.dumps({'record':str(D/'REPAIR_RECORD.json'),'preserved_files':len(kept),'applied':applied},indent=2))

if __name__=='__main__':main()
