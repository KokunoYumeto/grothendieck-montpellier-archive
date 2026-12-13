from pathlib import Path
B=Path('b')
def modify(name,changes):
 p=B/name;s=p.read_text()
 for a,b in changes:
  assert s.count(a)==1,a
  s=s.replace(a,b)
 p.write_text(s)
modify('TOME.tex',[('A single smaller localizer captures any small family of','One small-generated sublocalizer captures any small family of'),('For ordinary weak equivalences the factorization\nto a point exists precisely for categories representing',r'''For ordinary weak equivalences the map to a point
factors as a weak map followed by a map lifting on the
right against all couniversal equivalences precisely for
categories representing''')])
modify('chapters/41_intrinsic.tex',[(r'''\section{Changing the source of a test}''',r'''\paragraph{Which definition is intended on p.~76?}
\label{par:xv-intrinsic-reading}
For the standing hypotheses use XV, pp.~44--46
(Montpellier 157-4, scans~170--172).
The relevant equivalence on scan~202 is in
Definition~5.12(2), conditions (a) and (a\('\)),
on p.~66 and the justification on p.~67 (scans~192--193).
Corollary~5.11 on p.~64 deals with a cofinal functor.
Proposition~5.13 treats unions and intersections.
The absolute criterion used here is the one proved
in \ref{par:xv-absolute-envelope}.

\section{Changing the source of a test}'''),(r'''For \(f:A\to B\) and \(a:A\to X\), use the comparison''',r'''Compare the homotopy pushout criterion of Batanin and
Berger \cite[Proposition~1.6, pp.~156--157]{BBIntrinsicXV}
in a left proper model category. Here the category is
fixed and the localizer need not have a given model.
For \(f:A\to B\) and \(a:A\to X\), use the comparison'''),('acyclic by the homology sequence, hence contractible','acyclic by the homology sequence of the mapping\ncylinder relative to its source, hence contractible')])
