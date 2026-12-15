from pathlib import Path
import re,shutil
B=Path(__file__).resolve().parents[1];V=B/'records/exactness22'
p=B/'chapters/strong_order.tex';r=p.read_text()
if not (V/'failed_first.log').exists():shutil.copyfile(B/'TOME.log',V/'failed_first.log')
z=r.splitlines();proof=False;within=set()
for i,t in enumerate(z):
 if t.startswith(r'\begin{proof}'):proof=True
 if t.startswith(r'\end{proof}'):proof=False
 if r'\paragraph' in t and proof:
  z[i]=t.replace(r'\paragraph{',r'\textit{' if z[i-1].startswith(r'\begin{proof}') else r'\par\smallskip\noindent\textit{')
  within.add(i+1)
 if t.startswith(r'\paragraph') and i+1 in (725,1095,1156):z[i]=r'\phantomsection'+t[t.index(r'\label'):]
print(sorted(within))
assert len(within)==6
p.write_text('\n'.join(z)+'\n')

