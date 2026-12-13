"""Apply the source-audit corrections and display reflow to Chapter 2.

Run after assemble_triangulated_chapter.py. The independent mathematical
reviews read the resulting chapter. This program never admits inventory rows.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

ROOT=Path(__file__).resolve().parents[1]
path=ROOT/'chapters/02_triangulated.tex'
text=path.read_text()
before=hashlib.sha256(path.read_bytes()).hexdigest()
changes=[]

def change(old,new,why):
    global text
    if new in text:
        return
    if old not in text:
        assert new in text,why
        return
    assert text.count(old)==1,why
    text=text.replace(old,new)
    changes.append(why)

change(r''' R=\mathbb Z/12,\quad V_m=(\mathbb Z/m)^2,\quad
 P=\{(c,d)^t\in R^2:cR+dR=R\}/(v\sim-v),\quad
 S_m=V_m\times P.''',r'''\begin{gathered}
 R=\mathbb Z/12,\qquad V_m=(\mathbb Z/m)^2,\qquad S_m=V_m\times P,\\
 P=\{(c,d)^t\in R^2:cR+dR=R\}/(v\sim-v).
\end{gathered}''','Reflow the coefficient and primitive-column display.')
change(r''' A=\begin{pmatrix}1&-1\\1&0\end{pmatrix},\quad
 B=\begin{pmatrix}1&-1\\0&-1\end{pmatrix},\quad
 X=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad e_1=(1,0)^t,''',r'''\begin{gathered}
 A=\begin{pmatrix}1&-1\\1&0\end{pmatrix},\qquad
 B=\begin{pmatrix}1&-1\\0&-1\end{pmatrix},\qquad e_1=(1,0)^t,\\
 X=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\end{gathered}''','Reflow the four matrices without scaling the font.')
change(r''' \Gamma=\operatorname{PSL}_2(\mathbb Z)
 =\langle X,U\mid X^2=(XU)^3=1\rangle,
 \qquad
 \Gamma(n)=\ker\bigl(\Gamma\to
 \operatorname{SL}_2(\mathbb Z/n)/\{I,-I\}\bigr).''',r'''\begin{gathered}
 \Gamma=\operatorname{PSL}_2(\mathbb Z)
 =\langle X,U\mid X^2=(XU)^3=1\rangle,\\
 \Gamma(n)=\ker\bigl(\Gamma\to
 \operatorname{SL}_2(\mathbb Z/n)/\{I,-I\}\bigr).
\end{gathered}''','Reflow the modular presentation and principal kernel.')
change(r''' B(p,q)=E(\eta^{-1}p,q)=B(q,p),\qquad
 N_B(p)=\eta A(p)=A(\eta^{-1}p),\qquad
 N_B(\eta p)=A(p).''',r'''\begin{gathered}
 B(p,q)=E(\eta^{-1}p,q)=B(q,p),\\
 N_B(p)=\eta A(p)=A(\eta^{-1}p),\qquad N_B(\eta p)=A(p).
\end{gathered}''','Reflow the three exact endpoint identities.')

credits={
 'cor:tri-centralizers':r'''\sourcecredit{For the principal base, the scalar centralizer is
\citet[Theorem~59.1(2)--(4), p.~297]{Hua2026} at
\(R=\mathbb Z/12\). The fixed-point calculation here extends that
description to the displayed affine covers.}''',
 'prop:tri-actions':r'''\sourcecredit{The polygon-power action and its vertex independence
are \citet[Theorems~59.6--59.7, pp.~304--306]{Hua2026}.
Here the displayed permutations construct both surfaces and verify
the actual homomorphism \(1\mapsto[1]\), \(\lambda\mapsto[5]\).}''',
 'thm:tri-displaced-star':r'''\sourcecredit{The distance exclusions and the octahedral exception are
Grothendieck's statements in cote~79, scans~187--188 and~275, proved in
\citet[Theorems~59.2(1) and~59.3--59.5, pp.~301--304]{Hua2026}.
The equivalence with triangle coverage is the manuscript's
scans~187--189, equations~(26)--(32); the proof below gives all three
conditions with the endpoint convention of Definition~\ref{def:tri-twist}.}'''
}
for label,credit in credits.items():
    marker=r'\begin{proof}\label{'+label+':proof}'
    if credit not in text:
        change(marker,credit+'\n'+marker,'Add exact source overlap at '+label+'.')

mapping=r'''The coset convention in Hua's formulation has the following explicit
identification. Choose a directed edge \((p_0,q_0)\), put
\(U_0=G_{p_0}\), and choose \(\sigma\in G\) sending
\((p_0,q_0)\) to \((q_0,p_0)\). Then \(\sigma^2\in U_0\), and
\[
 G/U_0\longrightarrow S,\qquad gU_0\longmapsto gp_0
\]
is a bijection taking every coset arc \((gU_0,g\sigma U_0)\)
to \((gp_0,gq_0)\). Transitivity on directed edges makes these
exactly the edges used here. On each open star the induced graph
is the simplicial link, because all graph triangles are faces.
These maps identify the graph and local-circle data used in the
double-cone argument.

'''
change(r'\begin{proof}\label{thm:tri-displaced-star:proof} Write',
       r'\begin{proof}\label{thm:tri-displaced-star:proof}'+'\n'+mapping+'Write',
       'Prove the exact coset-to-vertex identification for the Hua comparison.')

start=text.rfind(r'\begin{example}',0,text.index(r'\label{ex:tri-unit-quotients}'))
end=text.index(r'\end{example}',start)+len(r'\end{example}')
old=text[start:end]
new=r'''\begin{example}[The unit quotients and their threshold]\label{ex:tri-unit-quotients}
For \(n>2\), the order of \((\mathbb Z/n)^\times/\{\pm1\}\)
is \(\varphi(n)/2\). Its order is at least three exactly for
\(n\in\{7,9,11\}\) and for all \(n\geq13\). The values appearing
in cote~79, scans~142--143, are as follows; the quotient for \(n=2\)
is also trivial.
\begin{center}
\begin{tabular}{cl}
order&moduli\\\hline
\(1\)&\(3,4,6\)\\
\(2\)&\(5,8,10,12\)\\
\(3\)&\(7,9,14,18\)\\
\(4\)&\(15,16,20,30\)\\
\(5\)&\(11,22\)\\
\(6\)&\(13,26\)\\
\(8\)&\(17,34\)\\
\(9\)&\(19,38\)
\end{tabular}
\end{center}
For \(n=9,18\) the quotient is cyclic of order three; for
\(n=15,30\) it is cyclic of order four.
\end{example}
\begin{proof}\label{ex:tri-unit-quotients:proof}
For \(n>2\), multiplication by \(-1\) acts freely on the units:
an equality \(u=-u\) would give \(2=0\) after multiplication by
\(u^{-1}\), hence \(n\mid2\). This proves the order formula.
For a prime power \(p^a\), the units are exactly the residue classes
not divisible by \(p\), so there are \(p^{a-1}(p-1)\) of them.
The Chinese remainder isomorphism therefore gives
\[
 \varphi(n)=\prod_{p^a\parallel n}p^{a-1}(p-1).
\]
This product gives every displayed value. It also classifies all
\(n\) with \(\varphi(n)\leq4\). Each prime divisor then belongs
to \(\{2,3,5\}\). The exponent of \(5\) is at most one; its
presence excludes \(3\) and allows at most one factor of \(2\),
giving \(5,10\). With no \(5\), the exponent of \(3\) is at most
one; its presence allows at most two factors of \(2\), giving
\(3,6,12\). With neither \(3\) nor \(5\), the exponent of \(2\)
is at most three, giving \(1,2,4,8\). Thus the complete list is
\(1,2,3,4,5,6,8,10,12\), which proves the asserted threshold.

Modulo nine the units \(1,2,4,5,7,8\) form three sign pairs;
the class of two generates the quotient since \(2^3=-1\) and
\(2\ne\pm1\). Modulo fifteen the successive powers are
\([1],[2],[4],[8]=[7],[1]\), four distinct sign classes.
Reduction from eighteen to nine, and from thirty to fifteen,
is an isomorphism on unit groups by the Chinese remainder theorem
with the factor \(\mathbb Z/2\), and carries global signs to global
signs. These maps prove the cyclic assertions for the even moduli.
They recheck the arithmetic corrections already recorded in the
earlier AI reading of scans~142--143. The transcribed values four
at nine and eighteen, and twelve at fifteen and thirty, disagree
with the proved orders; this calculation makes no decision about
the handwritten numerals.
\end{proof}'''
if 'The unit quotients and their threshold' not in text:
    text=text[:start]+new+text[end:]
    changes.append('Complete the unit-quotient table, exact threshold and cyclic cases with proof; preserve earlier correction credit.')

change(r'''geometric level \(6\), with noncongruence kernel.

\end{theorem}''',r'''geometric level \(6\), with noncongruence kernel.
For \(x_0(v)=e_1-v\), the subgroups
\(U_0=\langle A\rangle\), \(T_H=1\), and
\(N_H=\langle x_0\rangle\) satisfy
\[
\begin{gathered}
 U_0\cap x_0U_0x_0^{-1}=1,\qquad
 T_H\trianglelefteq N_H,\qquad [N_H:T_H]=2,\\
 T_HU_0\cap N_H=T_H.
\end{gathered}
\]
The subgroup \(T_H\) normalizes \(U_0\) and meets it trivially,
and the element of \(N_H\setminus T_H\) is an involution.
Here \(A\) is the displayed integral matrix in
Definition~\ref{def:tri-family}.
\end{theorem}''','Include the proved pinned-torus clauses in its quotable statement.')
torus_credit=r'''\sourcecredit{The flat equilateral construction is
\citet[Lemma~3.3 and proof, pp.~5--6]{DattaGupta2017}.
The linear map \((u,v)\mapsto(u-v/2,\sqrt3v/2)\) carries the six
displayed directions to unit equilateral directions and carries
\(m\mathbb Z^2\) to the period lattice. It therefore identifies
this triangulation with that flat lattice quotient. The proof also
determines its full group, centralizer and modular kernel.}'''
marker=r'\begin{proof}\label{thm:tri-torus:proof}'
if torus_credit not in text:change(marker,torus_credit+'\n'+marker,'Give the exact Datta--Gupta flat-model comparison.')
genus_credit=r'''\sourcecredit{The three genus-fourteen maps in
\citet[Table~1 and \S\S5.15--5.19]{BokowskiKevin2025} have
\(156\) vertices, \(546\) edges and \(364\) triangular faces.
The construction here specifies its vertices as cosets and its
adjacency by the displayed matrices; the distance certificate is
proved for precisely that marking. Its earlier AI authorship is
\citet{Triangulated2026}.}'''
marker=r'\begin{proof}\label{prop:tri-genus14:proof}'
if genus_credit not in text:change(marker,genus_credit+'\n'+marker,'State the exact bounded genus-fourteen catalogue comparison.')

change('The displayed nine-vertex model therefore records both exact face counts.',r'''The displayed nine-vertex model therefore records both exact face counts.
It also has three distinct vertices with the same open star. Indeed,
\(L=\{0,(1,2),(2,1)\}\) is a subgroup of \(W\), and the six
step directions are exactly \(W\setminus L\). Consequently
\(N(p)=W\setminus(p+L)\), so all three vertices of \(L\) share
the same six neighbors. The chosen face structure has Euler
characteristic \(9-27+18=0\).''','Include the exact three-vertex open-star control requested by the earlier idea row.')
change(r'''It is a strict homothety when \((S,E_\eta)\) is isomorphic to
\((S,E)\).

\end{definition}''',r'''It is a strict homothety when \((S,E_\eta)\) is isomorphic to
\((S,E)\). The same formulas define compatible endpoint twists and
strict homotheties for every graph \((S,E)\), a subgroup of its
automorphism group transitive on directed edges, and a centralizing
permutation satisfying H1. The surface assumptions above are the
assumptions used in the theorem below.
\end{definition}''','Preserve the general graph scope of the endpoint-twist definition.')
star_tail=r'''
It also has three distinct vertices with the same open star. Indeed,
\(L=\{0,(1,2),(2,1)\}\) is a subgroup of \(W\), and the six
step directions are exactly \(W\setminus L\). Consequently
\(N(p)=W\setminus(p+L)\), so all three vertices of \(L\) share
the same six neighbors. The chosen face structure has Euler
characteristic \(9-27+18=0\).'''
if star_tail+star_tail in text:
    text=text.replace(star_tail+star_tail,star_tail)
    changes.append('Remove one repeated copy of the open-star paragraph introduced by an editorial rerun.')
path.write_text(text)
receipt={'checked_at':datetime.now(timezone.utc).isoformat(),
 'before_sha256':before,'after_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
 'changes':changes,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'status':'Proof and source corrections submitted to separate chapter reviewer; no inventory admission.'}
record=ROOT/'records/TRI_CHAPTER_REFINEMENT.json'
if changes:record.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
