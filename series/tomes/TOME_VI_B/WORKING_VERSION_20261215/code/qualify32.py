"""Adjust the connected-cover lead and record the two levels of comparison."""
from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parents[1]
def change(p,a,b):
 p=B/p;t=p.read_text()
 if b in t:return
 assert t.count(a)==1
 p.write_text(t.replace(a,b))
change('chapters/reconstruction.tex',r'''\begin{proof}[A second reconstruction by connected covers]
We can also form the groupoids in
Theorem~\ref{thm:galf31-topos} using just connected
objects of \(\mathcal L\).''',r'''\begin{proof}[Proof by connected covers]
The groupoids in Theorem~\ref{thm:galf31-topos} can be formed
using only connected objects of \(\mathcal L\).''')
change('chapters/link.tex',r'''below. We distinguish the map itself from any choices in''',r'''below. For maps preserving all colour masses,
\cite[Lemmas~4.3 and 4.5, pp.~39--40]{DouteauWaasLink32}
give a homotopy equivalence by evaluation at an interior
point. For maps preserving just the last colour the comparison in
\cite[Theorem~4.8, p.~41]{DouteauWaasLink32} is stated as a
weak equivalence. We distinguish the map itself from any choices in''')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
(B/'records/strata32/WORDING.json').write_text(json.dumps({p:sha(B/p) for p in ['chapters/reconstruction.tex','chapters/link.tex']},indent=2))

