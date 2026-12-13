from c2_ch36 import *
D=A/'C2_XV44';main=B/'TOME.tex'
path=B/'chapters/44_constants.tex'
op=src('XV44','opening.tex')
op=op.replace('The figures on scan~248 have been retouched.',r'''The figures on scan~248 have been retouched.
For the earlier sum assertion of Corollary~9.2 see
Counterexample~\ref{ce:wk27-adjoin}.''')
op=op.replace('cannot change the summand.',r'''cannot change the summand. So the map factored
there has source \(X\), despite the \(X_1\) before
the factorization, also in the edition. In Corollary~9.3
the restriction of \(X\to X'\) must end in \(X'_0\),
as in the manuscript, rather than the \(Y_0\) printed
on p.~66. As observed in the commentary on pp.~121--123
by GPT-6 Astra (OpenAI), ChatGPT Pro mode, one must
also check which perfect maps occur. We use ordinary
perfect maps as in XII, p.~53 and
Theorem~\ref{thm:wk27-perfect}. Merely writing
\(\mathrm{Parf}_W\) does not check the restriction in XII.''')
op=op.replace('in both directions.\n% B-03460',r'''in both directions, as the edition does
\cite[pp.~66--67]{GrothendieckDerivateursXVwk}.
% B-03460''')
op=op.replace('inverse image of each component. The revision of',r'''inverse image of each component. See
Corollary~\ref{cor:wk27-decompose}. The revision of''')
op=op.replace('nonempty source. In (d) compare the component\ncardinalities of the two preassigned nonempty objects',r'''nonempty source and nonbijective map on components.
In (d) fix two nonempty objects with different
component cardinalities,''')
op=op.replace(r'\(X_0,Y_0\). With retract',r'\(X_0,Y_0\). With retract').replace('objects become isomorphic by every arrow in the other.',r'''objects become isomorphic by every arrow in the other.
Without the extra hypothesis take \(W^\sharp\) of
Counterexample~\ref{ce:wk27-merge}. It merges components
yet the projection of a circle and a disjoint point
to a point stays noninvertible. Indeed the objects
remain distinct up to isomorphism by first homology.''')
op=op.replace('For a relative localizer the product step is justified',r'''The commentary on XV, p.~133, by GPT-6 Astra (OpenAI),
ChatGPT Pro mode, also isolates this product hypothesis.
For a relative localizer the product step is justified''')
op=op.replace('on the leaves inserted after p.~134','on the leaves inserted after p.~134')
sy=src('XV44_SYN','synthesis.tex')
sy=sy.replace('On XV, p.~134, Grothendieck brings together',r'''On XV, p.~134, Grothendieck brings together''')
sy=sy.replace('The announced next section\nis absent. We give the argument directly on categories.',r'''The announced next section
is absent. We use the model on categories, as proposed
in the commentary on XV, pp.~134--135, by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.''')
sy=sy.replace('the marginal','the marginal').replace('There (2.9.3)',r'''See \cite[pp.~28--29]{GrothendieckDerivateursXIX}.
There (2.9.3)''')
sy=sy.replace('pp.~164--165 (157-2, scans~219--220), as on',r'''\cite[pp.~164--165, Montpellier 157-2,
scans~219--220]{GrothVIHotC2}, as on''')
sy=sy.replace(r'by Propositions~\ref{prop:wk27-left} and~\ref{prop:wk27-split}.',r'''by Propositions~\ref{prop:wk27-left} and~\ref{prop:wk27-split}.
For opposition see Maltsiniotis
\cite[Proposition~1.1.21, p.~25]{Maltsiniotis2020}.''')
sy=sy.replace(r'ordinary equivalences by Proposition~\ref{prop:wk27-split}.',r'''ordinary equivalences by Maltsiniotis
\cite[Lemma~1.1.19, p.~25]{Maltsiniotis2020},
as in Proposition~\ref{prop:wk27-split}.''')
sy=sy.replace('for ordinary', 'for ordinary')
la=src('XV44','labels.tex').replace(r'The same conclusion holds for the class \(\wkS\) of',r'''One may also allow any class \(E\) with a common small
bound on the numbers of connected components of the
sources and targets. This includes the case of
\(\wkS\) in''')
la=la.replace(r'\begin{proof}',r'''The first proof also works when one has a common small
bound only on the sizes of the first homology groups
of the individual components. The second proof handles
the bound on numbers of components.
\begin{proof}''')
la=la.replace('The same conclusion holds','The same conclusion holds')
cp=src('XV44_CONST_BLIND','components.tex')
assert '% INSERT CONSTANT LABELS HERE' in sy
body=op+'\n\n'+sy.replace('% INSERT CONSTANT LABELS HERE',la+'\n\n'+cp)+'\n'
body=body.replace(r'\wkT',r'W_{\mathrm{tor}}').replace(r'\wkS',r'W_{\mathrm{circ}}')
labels={m[3]for m in numbered(body)}
assert len(labels)==6,labels
assert '1.1.19' in body
kb=set(re.findall(r'\\label\{([^}]+)\}',body))|set(re.findall(r'\\newlabel\{([^}]+)\}',(B/'TOME.aux').read_text()))
used=set(re.findall(r'\\(?:page)?ref\{([^}]+)\}',body))
assert not used-kb,used-kb
bib=(B/'TOME_references.bib').read_text()
refs=set(y for x in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',body)for y in x.split(','))
assert all('{'+a+',' in bib for a in refs),[a for a in refs if '{'+a+',' not in bib]
findings=r'''In XV, \S\S9--10, passage to a product accounts for
the gap in the component argument
(p.~\pageref{par:xv-collapse}). The full assumptions
give both Kan extensions (p.~\pageref{prop:xv-synthesis}).
Relative Theorem~A and strong saturation suffice for the
test by constants in every nonempty shift
(p.~\pageref{prop:xv-constants}). The absolute version
of the test in the margin fails, even on finite shapes
(p.~\pageref{ce:xv-constants}). We give two ways of
recovering ordinary homotopy comparisons after further
localization (p.~\pageref{thm:xv-constant-labels}).
The fibre interpretation of the last test works
(p.~\pageref{thm:xv-shift}). Its other reading fails
for a group of order two (p.~\pageref{ce:xv-shift}).

'''
print(len(body),labels,len(refs))
if '--apply'in sys.argv:
 path.write_text(body)
 if r'\input{chapters/44_constants}'not in main.read_text():
  v=r'\input{chapters/43_tests}'
  main.write_text(main.read_text().replace(v,v+'\n'+r'\input{chapters/44_constants}').replace('% C2 END FINDINGS',findings+'% C2 END FINDINGS'))
  h=read(B/'HIS_PASSAGES.tsv')
  write(B/'HIS_PASSAGES.tsv',h+read(A/'C2_XV44_SYN/HIS_PASSAGES.tsv'))
