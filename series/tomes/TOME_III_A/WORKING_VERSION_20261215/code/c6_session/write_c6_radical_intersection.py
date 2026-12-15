from pathlib import Path
import re,csv
A=Path('SERIES_BOOK_III_C6/TOME_III_A')
source=(A/'records/work_in_progress/C6_radical_cm_intersection.tex').read_text()
fresh=(A/'records/work_in_progress/C6_radical_CM_intersection_fresh.tex').read_text()
compare=(A/'records/work_in_progress/C6_radical_CM_intersection_postfreeze_comparison.tex').read_text()
start=source.index('Fix an algebraic closure inside')
cut=source.index(r'\subsection{The arithmetic paired image')
s=source[start:cut]
s=r'''\section{The common radical--CM field}
\label{sec:aq-radical-cm-intersection}

We determine the exact intersection with both maximal abelian CM
extensions. Two complete proofs are given. The first separates
coefficient primes and uses a Gaussian three-torsion point for the
exceptional radical. The second realizes the full commutator subgroup
with at most two commutators and constructs the required abelian
extensions by explicit generators. A separate GPT-6 Astra (OpenAI),
ChatGPT Pro mode, worker derived the second proof from the statement
and the established joint Kummer interface before reading the first
proof or the received intersection argument. Earlier exposure to the
radical quotient was disclosed. The two arguments and their finite
controls have been checked at their respective stated scopes.
The received result is recorded in
\cite{C5AArithmeticQuotient2026,C5AArithmeticQuotientNov2026}; no
human authorship of the entire present intersection calculation is
inferred from its classical inputs.

'''+s
s=s.replace('The exact human locator inspected is Milne (2020), Chapter I,','The exact human locator is Milne (2020), Chapter I,')
s=s.replace('Theorem 4.16 and its proof, printed pp.~49--50.','Theorem~4.16 and its proof, printed pp.~49--50\n\\cite[I, Theorem~4.16, pp.~49--50]{MilneCFT}.')
s=s.replace('Lemma~\\ref{lem:aq-joint-rational-kummer} in canonical\n\\texttt{01i\\_general\\_kummer\\_parity.tex}.','Lemma~\\ref{lem:aq-joint-rational-kummer}.')
s=s.replace('in the notation of that\ncanonical chapter.  This is the subgroup denoted $D$ in the\nstandalone radical--CM statements.','in the notation of the joint Kummer theorem; we also write $D$\nfor this kernel.')
old='The supplied primary\nLaTeX \\texttt{library/arXiv\\_1203.4313/hrankfinal.tex}, lines 286--490,\nwas inspected.'
s=s.replace(old,r'The needed finite-rank argument is read at that exact locus'+ '\n'+r'\cite[Section~2, equations~(2.1)--(2.4) and Theorem~2.5]{C6AMoreeStevenhagen2013}.')
s=s.replace(r'\subsection{The complete simultaneous derived subgroup over $F_{12}$}',r'\subsection{First proof: coefficient primes and finite CM torsion}'+ '\n'+r'\proofanchor{thm:c6rc-field:proof-coefficient-primes}'+ '\n\n'+r'\subsubsection{The complete simultaneous derived subgroup over \(F_{12}\)}')
s=s.replace(r'\subsection{Both exceptional eighth roots in the CM compositum}',r'\subsubsection{Both exceptional eighth roots in the CM compositum}')
# Add the exact source locator at the finite, defined-over-base CM use.
s=s.replace('This is the finite-level version of the usual CM centralizer\nargument.',r'This is the finite-level version of the usual CM centralizer'+ '\n'+r'argument \cite[Corollary~12.11 and Proposition~12.13, pp.~118--119]{C6AMilneMF1997}.')
# A catalogue link is attached to the actual numbered theorem.
cat={r['eid']:r for r in csv.DictReader(open('inputs/TOME_III_A/index/LIBRARY.tsv'),delimiter='\t')}
refs=[]
for eid,num in [('E:GT_AFTER_H17:thm:radical-cm-intersection','152.48'),('E:VOL_I_A_TOWER_papers:thm-aq-radical-cm-intersection','101.18')]:
 refs.append(r'\href{'+cat[eid]['url'].replace('#',r'\#')+'}{results library '+num+'}')
s=s.replace(r'\begin{theorem}[Complete arithmetic radical--CM intersection]',r'\begin{theorem}[Complete arithmetic radical--CM intersection; '+'; '.join(refs)+']')
# Preserve every target-specific step of the independent derivation.
b=fresh[fresh.index(r'\subsection*{1. The allowed affine Kummer group}'):fresh.index(r'\subsection*{8. Exact controls and their limits}')]
b=re.sub(r'\\subsection\*\{\d+\. ([^\n]+)\}',r'\\subsubsection{\1}',b)
b=b.replace(r'\Gamma',r'U_{12}')
for old,new in [('H',r'A_{12}'),('D','J'),('T',r'T_{\mathrm{rad}}'),('F',r'F_{12}')]:
 b=re.sub(r'(?<![A-Za-z_\\])'+old+r'(?![A-Za-z_])',lambda m,new=new:new,b)
b=b.replace(r'\(R=\widehat{\mathbb Z}\)',r'\(\mathcal R=\widehat{\mathbb Z}\)')
b=re.sub(r'(?<![A-Za-z_\\])R(?![A-Za-z_])',lambda m:r'\mathcal R',b)
# Manual tags occur inside already matched equation environments; convert only the tag.
b=re.sub(r'\\tag\{RCM-(\d+)\}',lambda m:r'\label{eq:aq-rcm-fresh-'+m.group(1)+'}',b)
b=re.sub(r'\(RCM-(\d+)\)',lambda m:r'\eqref{eq:aq-rcm-fresh-'+m.group(1)+'}',b)
# Statements originally before the excerpt are the displayed main field/group theorem.
b=b.replace(r'\eqref{eq:aq-rcm-fresh-1}',r'\eqref{eq:c6rc-field}').replace(r'\eqref{eq:aq-rcm-fresh-2}',r'\eqref{eq:c6rc-group}')
b=b.replace('The imported joint-image interface identifies','Lemma~\\ref{lem:aq-joint-rational-kummer} identifies')
b=b.replace('the permitted interface','the joint Kummer interface')
b=b.replace('the frozen proof','this proof')
b=b.replace('Sections~4--6 show',r'The three preceding radical constructions show')
b=b.replace('in Section~2','in the simultaneous commutator argument')
b=b.replace('As in Section~5,','By the same Eisenstein and reality argument,')
s+=r'''

\subsection{Second proof: two commutators and explicit abelian fields}
\label{subsec:aq-rcm-elementary}
\proofanchor{thm:c6rc-field:proof-elementary}

We retain all defining relations, degrees and generator actions.
This proof uses the classical quadratic-entanglement interface
\cite[Theorem~3.1 and Example~3.4, pp.~47--48]{C5APalenstijn2014},
as proved in Lemma~\ref{lem:aq-joint-rational-kummer}; it does
not require a CM reciprocity theorem.

'''+b
# Explicit stronger supporting statement, with proof already printed in full.
s+=r'''

\begin{corollary}[Closed commutator subgroup of width at most two]
\label{cor:aq-rcm-commutator-width}
For \(A_{12}=\operatorname{Gal}(L_{\mathrm{rad}}/F_{12})\),
the ordinary derived subgroup is closed and equals
\[
 [A_{12},A_{12}]
  =(24\widehat{\mathbb Z})_{\{2,3\}}^2
        \times\prod_{q\ne2,3}12\widehat{\mathbb Z}.
\]
Every element of this group is a product of at most two commutators.
\end{corollary}
\begin{proof}
The upper inclusion is the integral commutator calculation in
\eqref{eq:aq-rcm-fresh-6}. The global unit
\(u_*-1=12e\) gives every element of
\(\prod_q24\widehat{\mathbb Z}\) as one mixed commutator.
For an arbitrary element of the displayed group, prescribe its full
residual tuple modulo that product. The simultaneous quadratic-sign
construction in \eqref{eq:aq-rcm-fresh-11} gives one commutator with
that residual tuple. Subtracting it leaves the mixed commutator
just described. Thus every element is a product of two, and the
ordinary derived subgroup equals the explicitly closed product.
\end{proof}
'''
# Print the post-freeze bridge as a separately credited result, in full.
c=compare[compare.index('Use the frozen notation'):compare.index(r'\subsection*{6. Checks of the further proved lemmas}')]
c=c.replace('Use the frozen notation','Use the notation of the elementary proof')
c=c.replace('used by the source-aware proof','used in the first proof')
c=c.replace('The frozen proof gives','The elementary proof gives')
c=c.replace('The frozen automorphisms','The explicit automorphisms')
c=c.replace(r',qquad',r',\qquad')
s+=r'''

\subsection{The relation between the two exceptional-root constructions}

The following identification was obtained by comparing the two
completed derivations. It does not enter the separate derivation
of either main proof.

\begin{proposition}[The elementary auxiliary field and Gaussian three-torsion]
\label{prop:aq-rcm-auxiliary-torsion}
Put \(c=3^{1/4}\), \(b=\sqrt2\),
\(\gamma=3^{1/8}(2+\sqrt3)^{1/4}\), and
\(M=K_4(c,b,\gamma)\). For \(E_4:y^2=x^3-x\), one has
\[
 M=K_4(E_4[3],\sqrt2),\qquad
 [K_4(E_4[3]):K_4]=8,
 \qquad \operatorname{Gal}(K_4(E_4[3])/K_4)\simeq C_8.
\]
Moreover \(\sqrt2\notin K_4(E_4[3])\), and the kernel of
restriction from \(\operatorname{Gal}(M/K_4)\) to that cyclic
octic quotient is generated by \(\tau\sigma^2\), in the
notation of \eqref{eq:aq-rcm-fresh-20}.
\end{proposition}
\begin{proof}
\proofanchor{prop:aq-rcm-auxiliary-torsion:proof}
'''+c+r'\end{proof}'+'\n'
# Additional complete arithmetic and specified-map arguments, before native gate recap.
a=source[source.index(r'\subsection{The arithmetic paired image'):source.index(r'\paragraph{The recovered native gate')]
a=a.replace(r'\subsection{The arithmetic paired image, without a GT CM map}',r'\subsection{The common CM field and arithmetic fibre products}')
start=a.index('This proves the field clause of native')
end=a.index(r'\begin{lemma}[Actual arithmetic fibre product]',start)
a=a[:start]+'The field equality will also identify the common quotient of the\nnormalized CM representations when their image theorem is established.\n\n'+a[end:]
a=a.replace('A proved abstract defect lemma and its exact orientation','The comparison of two specified quotient maps')
s+='\n'+a
# Operational context belongs in the registers; reference mathematical statements directly.
s=s.replace('the canonical Kummer theorem','Lemma~\\ref{lem:aq-joint-rational-kummer}')
s=s.replace('the canonical chapter','the joint Kummer theorem')
# Name collision with the fixed GT subgroup is avoided in the auxiliary fields.
# The explicit M in the elementary field subsection is local and is introduced as a number field.
p=A/'chapters/01ai_radical_cm_intersection.tex';assert not p.exists();p.write_text(s)
labels=re.findall(r'\\label\{([^}]+)\}',s);assert len(labels)==len(set(labels)),[x for x in labels if labels.count(x)>1]
stack=[]
for m in re.finditer(r'\\begin\{([^}]+)\}|\\end\{([^}]+)\}|\\\[|\\\]',s):
 if m.group(1) or m.group()==r'\[':stack.append(m.group(1) or 'DISPLAY')
 else:
  want=m.group(2) or 'DISPLAY';assert stack and stack.pop()==want,(want,s[:m.start()].count('\n'))
assert not stack
print('Written complete two-method chapter, bridge, arithmetic lemmas and abstract comparison:',len(s.splitlines()),'lines.',len(labels),'unique labels. Not yet added to current build input.')
