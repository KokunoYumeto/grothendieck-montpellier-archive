from c2_stage import *
B=Path('b')
def fix(f,a,b):
 p=B/f;t=p.read_text()
 if b in t:return
 assert t.count(a)==1,a
 p.write_text(t.replace(a,b))
fix('TOME.tex',r'\usepackage{hislayer}',r'''\usepackage{hislayer}
\ifhislayer
  \makeatletter
  % The notes remain at their manuscript locations, inside the block.
  \long\def\ARCH@shortorlong#1{\ARCH@blocknote{#1}\ARCH@afterblocknote}
  \makeatother
\fi''')
fix('chapters/cofibrations.tex','scans 348--352','scans 347, 349--352')
f='chapters/32_cocones.tex'
fix(f,'scans~348--352','scans~347, 349--352')
fix(f,'refers in notes~5--6\non p.~11 to the covering-space argument','refers in the margin of p.~10\n(scan~345, printed p.~7, notes~5--6) to the covering-space argument')
fix(f,'The final\nsection isolates a rank-two question for arbitrary\nfundamental groups.',r'''For arbitrary fundamental groups we isolate a rank-two
question. For sieves we give two composition criteria
in terms of suspension.''')
fix(f,r'''base change. In particular, a smooth fibration over the''',r'''base change. In XII, Corollary~1, p.~147 (157-3, scan~198),
the comparison is from the integral on the three inputs to
the fourth corner. Its weakness therefore says that the square
is homotopy cocartesian, despite the designation of a pullback
in the insertion. The dual argument with proper maps changes
the model for the integral and gives the same conclusion.
In particular, a smooth fibration over the''')
fix(f,'The comparison by number of support points','The comparison by number of support points')
fix(f,r'subcomplexes \cite[Theorem~A.6, p.~524]{Hatcher2002}',r'subcomplexes \cite[Proposition~A.1, p.~520]{Hatcher2002}')
fix('TOME.tex',r'\bibliographystyle{plainnat}',r'''% Retain complete URLs inside the body, including monospaced punctuation.
\microtypesetup{protrusion=false}
\bibliographystyle{plainnat}''')
fix(f,r'\cite[XII, \S6, printed pp.~138--139]{GrothendieckDerivateursXII}',r'\cite[XII, VI, no.~4, printed pp.~138--139]{GrothendieckDerivateursXIIc33}')
fix(f,r'No generic rank argument is needed in that range.',r'''No generic rank argument is needed in that range.
If only nontrivial characters are tested and \(t\le d\), the relative
argument below applies also when \(\delta_p(A)=\infty\).''')
if not 'GrothendieckDerivateursXIIc33,' in (B/'TOME_references.bib').read_text():
 with open(B/'TOME_references.bib','a')as a:a.write('\n'+(B/'records/C2_33/extra.bib').read_text()+'\n')
p=B/f
p.write_text(p.read_text().replace('IV, Lemma~5.2 and (5.3), pp.~234--236','IV, Lemma~5.2 and its specialization to the identity, pp.~235--236'))
