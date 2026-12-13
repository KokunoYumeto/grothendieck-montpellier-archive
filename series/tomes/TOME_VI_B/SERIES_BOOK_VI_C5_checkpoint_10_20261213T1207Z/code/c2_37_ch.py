from c2_ch36 import *
X=A/'C2_XIV';D=A/'C2_COHERENT_BLIND';U=A/'C2_Q_BLIND'
l=(X/'literal.tex').read_text()
u=(U/'unrestricted.tex').read_text().replace('Cart(5b)','Cart~(5b)').replace('Cart(5a)','Cart~(5a)')
u+=r'''
The distinction from a phased limit in Tull's sense
\cite[Remark~2.7, p.~5]{TullPhasesXIV} is real. Take
both legs equal to the first projection \(V^2\to V\)
over \(\mathbb F_3\). The marked pullback has projections
\((x,y,z)\mapsto(x,y),(x,z)\). An endomorphism preserving
the projections up to signs must use the same sign on
both, by their common first coordinate. It is the identity
in the quotient. Yet the two maps
\(t\mapsto(0,t,t),(0,t,-t)\) are distinct lifts of the
same cone. The automorphisms over the cospan need not
act transitively on the lifts.

There is a more direct verification of the example with
a terminal object. Restrict to finite free \(G\)-sets and
the singleton. Pullbacks stay in this category since
an invariant subset of a product with a free factor is
free, and maps from the singleton require a fixed point.
If the target is free and the corner nonempty, strict
commutation after translating the four representatives
forces \(su=tv\) in the notation of the proof. The two
translations of the projections identify the pullbacks.
Over the singleton there is no constraint on the two
translations. For an empty pullback the invariant images
of the cospan legs stay disjoint. With a commuting
representative of the square nearest the base fixed,
translate an incoming map at the new corner to arrange
commutation of the second square. This checks cancellation
directly. In the example over the singleton the two tests
are both bijectivity of the map to \(G\times T\) given
by the first coordinate and the leg to \(T\), for any
next base arrow \(T\to G\). Finally, a map fixing the
two projections up to translations is injective by
joint monicity, hence bijective by finiteness.
'''
h=(X/'coherent.tex').read_text()
e=(X/'examples.tex').read_text()
a,b=e.split(r'\section{Suspension')
w=(D/'DISCRETE.tex').read_text().split(r'\subsection{When')[1]
w=r'\subsection{When'+w
w=w.replace("The two failures in the editors' postface to XIV, pp.~8--9,",r"""The failures in the postface of K\"unzer, Malgoire
and Maltsiniotis \cite[pp.~8--9]{XIVEditors}""").replace('the self-pullback of a diagonal.',r'''the self-pullback of a diagonal.
The method combines their endomorphism test with
Lurie's diagonal criterion
\cite[Lemma~5.5.6.15, pp.~495--496]{Lurie2009HigherTopos}.''')
w=w.replace(r'For (1) implies (2),',r'''Use the test of the editors \cite[postface, p.~8]{XIVEditors}
with a general comparison in place of the zero map.
For (1) implies (2),''')
w=w.replace(r'Assume (3).',r'''Alternatively test the graph of any \(f:X\to Y\)
between bifibrant representatives, in place of the
diagonal. The graph is split monic in the homotopy
category, so the same argument makes its homotopy
diagonal invertible. Apply \(M_X\). For \(S=M_X(X)\),
\(R=M_X(Y)\), the resulting graph sends \(s\) to
\((s,fs)\) in \(S\times R\). Its homotopy fibre over
\((1_X,f)\) has invertible diagonal as above. This
fibre consists of \(s\), a path from \(s\) to \(1_X\)
and one from \(fs\) to \(f\). The first two data form
a contractible space. Using path fibrations, the fibre
over the constant choice is \(\Omega_f R\). Thus this
one graph tests the loops at \(f\).

Assume (3).''')
w+=r'''
There is also a direct test of necessity which keeps one
leg unchanged. Take the mixed cospan
\(E\xrightarrow pY^2\xleftarrow{\Delta}Y\) of the proof.
Its strict pullback \(L\) computes the homotopy pullback
by the mixed replacement criterion. Evaluation \(e:L\to Y\)
has the constant section \(s\) given by \(i\). The first
projection to \(E\) agrees in \(\mathcal H\) with \(ie\),
since \(\operatorname{pr}_1 p\) is inverse to \(i\) there.
Thus precomposing the two projections by \(se\) changes
neither ordinary arrow. The new comparison is precisely
\(se\). Detection makes this an equivalence and hence
makes \(e\) an equivalence. Mapping out of \(T\) gives
evaluation from the free loop space to \(M_T(Y)\), since
the path model of its diagonal pulls back to free loops.
Its homotopy fibres are the based loop spaces. This gives
the same conclusion without testing all comparisons.
'''
w=w.replace('Axiom SM7 gives Kan fibrations on fibrations.',r"""Axiom SM7 gives Kan fibrations on fibrations
\cite[Lemma~4.2.2, p.~108 and Definition~4.2.18,
p.~114]{Hovey1999}.""")
chapter='\n\n'.join(x.strip()for x in [l,u,h,a,w,r'\section{Suspension'+b])+'\n'
if (X/'historical.tex').exists():chapter+='\n'+(X/'historical.tex').read_text()
print([x.group(3) for x in numbered(chapter)])
(X/'chapter.tex').write_text(chapter)
if '--apply'in sys.argv:
 p=B/'chapters/37_squares.tex';p.write_text(chapter)
 p=B/'chapters/36_lifting.tex';p.write_text(p.read_text().replace('This stronger starting size was also checked in the SA32 return,\nagent b, B16.','This stronger starting size was also checked in our study\nof XIII of 27 November 2026.').replace('(SA32, agent b, B17).','(our check of XIII, 27 November 2026).'))
 p=B/'TOME.tex';t=p.read_text()
 if 'chapters/37_squares'not in t:
  t=t.replace(r'\input{chapters/36_lifting}',r'''\input{chapters/36_lifting}
\input{chapters/37_squares}''')
  i=t.index(r'\input{chapters/',t.index(r'\pageref{par:xiii-sharp}'))
  print(t[i-345:i+22])
  # Findings of the new chapter belong before the opening of the body.
  j=t.index(r'\pageref{par:xiii-sharp}')
  j=t.index('\n\n',j)
  t=t[:j]+r'''

\paragraph{Squares in a single category.}
The two iterated fibres are the fibre of the comparison
(p.~\pageref{prop:xiv-fibres}). Cancellation gives the
fourth-vertex rule, and binary products force actual pullbacks
(pp.~\pageref{prop:xiv-cube}, \pageref{thm:xiv-products}).
With just a terminal object, Tull's quotient constructions
allow nonunique comparisons
(pp.~\pageref{prop:xiv-quotient}, \pageref{ce:xiv-quotient}).
The ordinary images of homotopy pullbacks admit composition
(p.~\pageref{prop:xiv-paste}). For the loop counterexample
of K\"unzer, Malgoire and Maltsiniotis we compute the
forgotten scalar (p.~\pageref{par:xiv-scalar}).
Detection by the ordinary square is equivalent to all
mapping spaces being homotopy \(0\)-types
(p.~\pageref{thm:xiv-discrete}). Literal coincidence with
the dual class in a pointed category forces every object
to be zero (p.~\pageref{ce:xiv-additive}).'''+t[j:]
  p.write_text(t)
 p=B/'TOME_references.bib'
 if 'XIVEditors'not in p.read_text():
  add('TOME_references.bib',(X/'additions.bib').read_text()+(U/'TullPhasesXIV.bib').read_text().replace('  url =','  keywords = {verified},\n  url ='))
 p=B/'HIS_PASSAGES.tsv';rows=read(p)
 if not any(r['id']=='xiv-coherence'for r in rows):
  rows.append(dict(id='xiv-coherence',cote='157-4',page_file='157-4_scan118.tex',first_line=5,last_line=9,why='XIV, p. 2. The distinction between coherent diagrams and commutativity after localization motivates the counterexample.',commentary='On the left of the comparison functor we invert maps between entire squares. On the right we keep only their individual arrows in the homotopy category. Two pairs of paths around a circle can have the same endpoints and different winding. The example below realizes this distinction with all four vertices fixed.'))
  write(p,rows)
