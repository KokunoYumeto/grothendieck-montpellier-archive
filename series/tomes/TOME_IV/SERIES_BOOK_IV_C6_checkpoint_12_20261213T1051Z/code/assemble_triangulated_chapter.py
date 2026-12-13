"""Assemble chapter 2 from this run's new, reviewed research fragment.

This changes exposition and formal placement, not the frozen independent
derivations. The resulting chapter receives its own subsequent gate review.
"""
from pathlib import Path
import hashlib,json,re
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT.parent/'work_analysis/triangulated_surfaces/WORKING_FRAGMENT.tex'
text=SOURCE.read_text()
operations=[]

def change(old,new):
    global text
    assert text.count(old)==1,(old[:90],text.count(old))
    text=text.replace(old,new)
    operations.append({'old_start':old[:120],'new_start':new[:120]})

def enclose(start,end,kind,label,title):
    global text
    a=text.index(start);b=text.index(end,a)
    text=text[:a]+rf'\begin{{{kind}}}[{title}]\label{{{label}}}'+'\n'+text[a:b]+rf'\end{{{kind}}}'+'\n\n'+text[b:]
    operations.append({'formal_environment':kind,'label':label,'title':title})

text=re.sub(r'^%.*\n','',text,flags=re.M)
text=text.replace('tri-working','tri')
a=text.index('Fix \\(m\\geq1\\)')
text=r'''\chapter{Simultaneous triangulations and modular kernels}\label{ch:triangulated}
\noindent\textit{Methods: primitive columns, affine group extensions, cyclic links, flag propagation, and finite coset certificates.}

The principal level-twelve map admits a family of covers carrying two disjoint triangulations on the same vertices. Their common centralizer changes one endpoint of every edge, and their displaced links are related by the fifth power of a twelve-cycle. The normal modular kernel is exactly the intersection of the principal level-twelve subgroup with a multiplication subgroup of the free commutator group. This intersection makes the congruence question and the complete covering towers explicit.

Grothendieck's conditions are in cote~79, scans~130--144, with the subgroup-product question on scans~248--249. His distance calculation is on scans~184--189. The family and the marked genus-fourteen construction were obtained in the earlier AI-authored work \citet{Triangulated2026}; their authorship and earlier independent reviews are retained. The human arithmetic input is Wohlfahrt's level theorem as stated by \citet[Theorem~2.3, p.~1352]{Hsu1996}. The intrinsic multiplication subgroup is that of \citet[\S3.2.2]{BabeiFioriFranc2023}, and the principal base is the Farey map of \citet[Lemma~4 and Theorem~5, pp.~44--45]{SingermanStrudwick2020}. The exact maps connecting these constructions are given below. Michel Hua's modernized treatment of cote~79 is \citet[\S59]{Hua2026}; its AI drafting and checking provenance is recorded in that publication.

\hispassage{tri-homothety}

\section{The coefficient data and the family}
\label{sec:tri-main}

'''+text[a:]
enclose('Fix \\(m\\geq1\\)','Use the modular presentation','definition','def:tri-family','The two edge relations')
change('The theorem\nproves that \\(K_i(m)=(S_m,E_i,F_i)\\) are surfaces.','Write \\(K_i(m)=(S_m,E_i,F_i)\\).')
enclose('Use the modular presentation',r'\begin{theorem}[The surfaces','definition','def:tri-modular','The modular and multiplication subgroups')

flagproof='''An automorphism of a connected closed simplicial surface that fixes
a flag is the identity. It fixes the base triangle vertexwise;
across any edge, it fixes the unique other incident triangle and
its third vertex. Successive adjacent triangles cover the surface,
since the surface is connected and its links are connected. This
propagates the identity to all vertices.'''
assert flagproof in text
flaglemma=r'''\begin{lemma}[Propagation from one flag]\label{lem:tri-flag-bound}
An automorphism of a connected closed simplicial surface that fixes one incidence flag is the identity. Its full simplicial automorphism group therefore acts freely on flags and has order at most six times the number of triangular faces.
\end{lemma}
\begin{proof}\label{lem:tri-flag-bound:proof}
Fixing a flag fixes its triangular face vertexwise. Across each of its edges, the unique other incident face is fixed, as is its third vertex. The dual facet graph is connected by Lemma~\ref{lem:flags-residues}; propagation across its edges therefore fixes every vertex. There are exactly six flags on each triangular face, giving the group bound.
\end{proof}

'''
change(r'\begin{theorem}[The surfaces',flaglemma+r'\begin{theorem}[The surfaces')
change(flagproof,'Lemma~\\ref{lem:tri-flag-bound} bounds the full group by the flag count.')
change('The full simplicial\nautomorphism group consequently has order at most the number of\nflags, namely \\(6|F_0|=1152m^2\\).','Here that count is \\(6|F_0|=1152m^2\\).')
change(r'\subsection*{Proof of the four family theorems}'+'\nThe following argument was frozen from the statements before the supplied\nproofs were read. The stronger centralizer clause for \\(H_m\\) is\nwritten out again in the later source-clause section, using the same\nfixed-point computation.',r'''\section{Proof of the family theorems}
\label{sec:tri-family-proof}
\label{thm:tri-surfaces:proof}\label{thm:tri-arithmetic:proof}
\label{thm:tri-covers:proof}\label{thm:tri-kernel:proof}''')

finite_statement=r'''\begin{lemma}[The level-twelve quotient]\label{lem:tri-level12}
The group \(Q=\operatorname{SL}_2(\mathbb Z/12)/\{I,-I\}\) has order \(576\), is generated by the displayed \(X,U\), and acts faithfully and transitively on the \(48\) primitive sign classes. The stabilizer of \([e_1]\) is \(\langle U\rangle\), of order \(12\). There is a character \(\psi:Q\to\mathbb Z/6\) with \(\psi(X)=3\), \(\psi(U)=5\), and \(\psi(5I)=0\). Its composite with reduction from \(\Gamma\) is the abelianization, so \(\Gamma(12)\subset\Gamma'\) with index \(96\) inside \(\Gamma'\).
\end{lemma}
\begin{proof}\label{lem:tri-level12:proof}
'''
change('Put \\(Q=\\operatorname{SL}_2(R)/\\{I,-I\\}\\). The Chinese remainder',finite_statement+'Put \\(Q=\\operatorname{SL}_2(R)/\\{I,-I\\}\\). The Chinese remainder')
change(r'\subsection{The affine realization and the exact image}',r'\end{proof}'+'\n\n'+r'\subsection{The affine realization and the exact image}')
affine_statement=r'''\begin{lemma}[The integral affine quotient]\label{lem:tri-affine}
Let \(L=\mathbb Z^2\rtimes\mathbb Z/6\), with the cyclic generator acting by \(A\). The map
\[
 \alpha(X)=(e_1,3),\qquad \alpha(U)=(0,5)
\]
is surjective and has kernel \(\Gamma''\). The group \(\Gamma'\) is free of rank two, and \(\alpha\) induces an isomorphism \(\Gamma'/\Gamma''\cong\mathbb Z^2\). For the permitted \(m\), the family action has image \(V_m\rtimes_\psi Q\), with multiplication
\[
 (u,q)(v,h)=(u+A^{\psi(q)}v,qh).
\]
This image acts faithfully and transitively on \(S_m\), has stabilizer \(\langle r\rangle\) at \(s\), and has kernel \(\Gamma(12)\cap\Gamma'(m)\) as a quotient of \(\Gamma\).
\end{lemma}
\sourcecredit{The multiplication subgroup is \citet[\S3.2.2]{BabeiFioriFranc2023}. The map below identifies the commutator abelianization and its multiplication sublattice, hence the actual subgroup in their projective convention. The product representation also realizes the kernel-intersection construction in \citet[Definition~3.1 and following paragraph, p.~7]{Stanier2022}.}
\begin{proof}\label{lem:tri-affine:proof}
'''
change('Write \\(L=\\mathbb Z^2\\rtimes\\mathbb Z/6\\), where the cyclic',affine_statement+'Write \\(L=\\mathbb Z^2\\rtimes\\mathbb Z/6\\), where the cyclic')
change(r'\subsection{The first surface from its full local star}',r'\end{proof}'+'\n\n'+r'\subsection{The first surface from its full local star}')

enclose('Put \\(a_k=A^{5k}e_1\\)', 'They are distinct because equality', 'lemma','lem:tri-star','The full local star')
change('neighbors of \\(s\\) are exactly','neighbors of \\(s\\) in \\(E_0\\) are exactly')
change('They are distinct because equality',r'\begin{proof}\label{lem:tri-star:proof}'+'\nThey are distinct because equality')
change(r'\subsection{All automorphisms and the second surface}',r'\end{proof}'+'\n\n'+r'\subsection{All automorphisms and the second surface}')

change('At \\(s\\), the vertex \\(\\lambda s\\) is distinct, is not a',r'''\begin{corollary}[Displacement in the simultaneous family]\label{cor:tri-displacement}
For every permitted \(m\) and every vertex \(p\), the graph distance from \(p\) to \(\lambda p\) is three in both \(K_0(m)\) and \(K_1(m)\).
\end{corollary}
\begin{proof}\label{cor:tri-displacement:proof}
At \(s\), the vertex \(\lambda s\) is distinct, is not a''')
change(r'\section{Consequences, source clauses, and the earlier finite example}',r'\end{proof}'+'\n\n'+r'\section{Homotheties and finite specializations}')

change('The preceding construction also computes the centralizer of the orientation\ngroup itself:',r'\begin{corollary}[Both permutation centralizers]\label{cor:tri-centralizers}'+'\nThe centralizers of the two indicated groups are')
change('Indeed an equivariant permutation for the transitive group',r'\end{corollary}'+'\n'+r'\begin{proof}\label{cor:tri-centralizers:proof}'+'\nAn equivariant permutation for the transitive group')
change('clause in the inherited local proposition as well as the main statement.','clause of Theorem~\\ref{thm:tri-surfaces}.\n'+r'\end{proof}')
change('For clarity, the assertion that', 'The assertion that')
change('This also proves the older assertion that no vertex is\nadjacent to its image under \\(\\lambda\\).','No vertex is adjacent to its image under \\(\\lambda\\).')

change(r'\paragraph{The two actions on the family.}',r'\begin{proposition}[The two actions on the family]\label{prop:tri-actions}')
change('Ordinary transport by \\(\\lambda\\) fixes each member, since',r'''Ordinary transport gives the trivial action of \(T\) on \(\Pi\), while endpoint twisting gives its regular two-element action. The square of the endpoint action equals ordinary transport. The family satisfies Grothendieck's conditions \(\mathrm{To}\,1\)--\(\mathrm{To}\,8\) in cote~79, scans~130--144, including the marginal nontriviality condition.
\end{proposition}
\begin{proof}\label{prop:tri-actions:proof}
Ordinary transport by \(\lambda\) fixes each member, since''')
change('holds because \\(|T|=|\\Pi|=2\\).','holds because \\(|T|=|\\Pi|=2\\).\n'+r'\end{proof}')

change(r'\paragraph{The earlier modulus-five construction.}',r'\begin{example}[The prime-field model and small parameters]\label{ex:tri-specializations}')
change('This supplies the inherited common-cycle example without changing its\ncenters or its vertex set.','These cycles give the two link structures on the specified common neighbor set.\n'+r'\end{example}')
change(r'\paragraph{Both middle cosets in the product formula.}',r'\begin{proposition}[The two middle-coset products]\label{prop:tri-products}')
change('To prove the equality, use',r'\end{proposition}'+'\n'+r'\begin{proof}\label{prop:tri-products:proof}'+'\nUse')
change('This is the correction preserved by the integration record\n\\texttt{run:HEXAGON\\_SERIES\\_IV\\_COMBINATORIAL\\_2:F73}; the\nmiddle set in the \\(288\\)-product assertion is \\(T\\).',r'\end{proof}')
change(r'\paragraph{The role of the modulus condition.}',r'\begin{example}[The excluded moduli]\label{ex:tri-coprimality}')
change('coprime to \\(6\\).\n\n\\section{The pinned intersection','coprime to \\(6\\).\n'+r'\end{example}'+'\n\n'+r'\section{The pinned intersection')

change(r'\paragraph{Pinned intersection.}',r'\begin{lemma}[The index-two intersection]\label{lem:tri-pinned-general}')
change('The normalization gives \\(TU=UT\\)',r'\end{lemma}'+'\n'+r'\sourcecredit{Grothendieck, cote~79, scan~270, equations~(163)--(165).}'+'\n'+r'\begin{proof}\label{lem:tri-pinned-general:proof}'+'\nThe normalization gives \\(TU=UT\\)')
change('argument already written in Grothendieck, cote \\(79\\), scan \\(270\\),\n\\((163)\\)--\\((165)\\).','argument in the cited manuscript page.\n'+r'\end{proof}')
change(r'\paragraph{Finite congruence test.}',r'\begin{proposition}[A finite factorization test]\label{prop:tri-congruence-test}')
change('Indeed every cusp width of the normal kernel is \\(n\\). Hsu\'s',r'\end{proposition}'+'\n'+r'\begin{proof}\label{prop:tri-congruence-test:proof}'+'\nEvery cusp width of the normal kernel is \\(n\\). Hsu\'s')
change('Theorem \\(2.4\\), with all Cayley\nedges explicitly included.','Theorem~2.4, with all Cayley edges explicitly included \\citep[p.~1353]{Hsu1996}.\n'+r'\end{proof}')

enclose('For \\(m\\geq4\\), put','Here is a full verification.','theorem','thm:tri-torus','The valence-six torus')
change('Here is a full verification.',r'\begin{proof}\label{thm:tri-torus:proof}')
change('in\n\\texttt{E:RESEARCH\\_SA04:A2-pinned}.','in the indicated torus action.')
change('argument above then gives \\(T_HU_0\\cap N_H=T_H\\).','argument above then gives \\(T_HU_0\\cap N_H=T_H\\).\n'+r'\end{proof}')
enclose('The endpoint \\(m=3\\) explains','\\section{The additive group','example','ex:tri-torus-three','The modulus-three face count')
change('This is the concrete distinction required by idea\n\\texttt{79-I15}.','The displayed nine-vertex model therefore records both exact face counts.')

enclose('For \\(R=\\mathbb Z\\) or','For the integral proof, induct','theorem','thm:tri-envelope','The primitive-vector presentation')
change('For the integral proof, induct',r'\begin{proof}\label{thm:tri-envelope:proof}'+'\nFor the integral proof, induct')
change('free action of negation.','free action of negation.\n'+r'\end{proof}')

enclose('Let \\(K=(S,E,F)\\)','The twist is a simple undirected graph.','definition','def:tri-twist','Compatible endpoint twists')
enclose('The twist is a simple undirected graph.','Here are the details of the proof check.','theorem','thm:tri-displaced-star','The displaced-star criterion')
change('The twist is a simple undirected graph.','For the data of Definition~\\ref{def:tri-twist}, the twist is a simple undirected graph.')
change('Here are the details of the proof check.',r'\begin{proof}\label{thm:tri-displaced-star:proof}')
change('transports a triangular face to a triangle, proving the strict clause.','transports a triangular face to a triangle, proving the strict clause.\n'+r'\end{proof}')
change('three-edge word, which also supplies the inherited corollary independently\nof the general criterion.','three-edge word in Corollary~\\ref{cor:tri-displacement}.')

enclose('All matrices in this section are over','We give the matrix and finite-certificate proof.','proposition','prop:tri-genus14','The marked genus-fourteen surface')
change('We give the matrix and finite-certificate proof.',r'\sourcecredit{The marked matrices and distance correction originate in \citet[Proposition~8.4]{Triangulated2026}. The complete arithmetic certificate and the proof are retained here with their exact marking.}'+'\n'+r'\begin{proof}\label{prop:tri-genus14:proof}')
change('being central in this direct product, commutes with the full group.','being central in this direct product, commutes with the full group.\n'+r'\end{proof}')
change('The fresh exact program in the checking packet generates the full','An exact enumeration generates the full')
change('The displaced-star theorem consequently gives no triangles in the\nendpoint twist; the fresh program also enumerates that twist and\nchecks its triangle count directly.','Theorem~\\ref{thm:tri-displaced-star} consequently gives no triangles in the endpoint twist; direct enumeration of the same cosets also gives triangle count zero.')
change('certificate checks all \\(27\\) graph triangles and the \\(18\\)\ndisplayed faces.','certificate checks all \\(27\\) graph triangles and the \\(18\\) displayed faces.')

enclose('The modular group in this proof is','These source corrections','remark','rem:tri-conventions','The exact arithmetic conventions')
change('These source corrections\nwere already present in the inherited referee record and are retained\nwith that history.','These corrections concern the exact displayed conventions in \\citet[pp.~41, 43]{SingermanStrudwick2020} and \\citet[\\S3.2.2]{BabeiFioriFranc2023}.')
text=text.replace('Wohlfahrt\'s level theorem, in Hsu, Theorem~2.3,','Wohlfahrt\'s level theorem, in \\citet[Theorem~2.3, p.~1352]{Hsu1996},')
text=text.replace('Babei--Fiori--Franc, \\S3.2.2','\\citet[\\S3.2.2]{BabeiFioriFranc2023}')
text=text.replace('Theorem \\(2.3\\), the cited form of Wohlfahrt\'s theorem,','Theorem~2.3, the cited form of Wohlfahrt\'s theorem \\citep[p.~1352]{Hsu1996},')

# The statistical example and the source corrections are proved arithmetic,
# with no claim about an unread manuscript image.
text+=r'''
\begin{example}[The small unit quotients]\label{ex:tri-unit-quotients}
The groups \((\mathbb Z/n)^\times/\{\pm1\}\) for \(n=9,18\) are cyclic of order three; for \(n=15,30\) they are cyclic of order four. Modulo nine the unit representatives \(1,2,4,5,7,8\) form three sign pairs, and the class of two generates them because \(2^3=-1\). Modulo fifteen there are eight units, represented modulo sign by \(1,2,4,7\); the successive powers of the class of two are \([1],[2],[4],[8]=[7],[1]\), so it generates all four classes. Reduction from eighteen to nine, and from thirty to fifteen, is an isomorphism on unit groups by the Chinese remainder theorem with the factor \(\mathbb Z/2\), and carries global signs to global signs. These maps prove the assertions for the even moduli as well. They correct the numerical values in the supplied text of cote~79, scan~143; no reading of the handwritten numerals is needed for these arithmetic equalities.
\end{example}
'''

text=re.sub(r'(\\begin\{(?:theorem|lemma|proposition|corollary|definition|example|question|remark)\})',lambda m:r'\Needspace{6\baselineskip}'+'\n'+m[1],text)
text=re.sub(r'\\begin\{(theorem|lemma|proposition|corollary|definition|example|question|remark)\}(\[[^]]*\])?\s*\\label',lambda m:r'\begin{'+m[1]+'}'+(m[2] or '')+r'\label',text)
assert '\\texttt{run:' not in text and 'tri-working' not in text
path=ROOT/'chapters/02_triangulated.tex';path.write_text(text)
receipt={'created_at':datetime.now(timezone.utc).isoformat(),'source_fragment_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'chapter_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'operations':operations,'status':'Written for independent chapter gates; not yet admitted.'}
(ROOT/'records/TRI_CHAPTER_ASSEMBLY.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'chapter':str(path),'bytes':path.stat().st_size,'formal_statements':len(re.findall(r'\\begin\{(?:theorem|lemma|proposition|corollary|definition|example|question|remark)\}',text))},indent=2))
