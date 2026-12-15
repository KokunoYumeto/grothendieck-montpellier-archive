from pathlib import Path
import re,csv
A=Path('SERIES_BOOK_III_C6/TOME_III_A');W=A/'records/work_in_progress'
s=(W/'C6_radical_cm_actual_gate.tex').read_text();f=(W/'C6_radical_CM_gate_fresh.tex').read_text()
s=s[s.index('\\subsection{The actual maps to the common arithmetic field}'):]
a=s.index('This proves the whole statements of native 101.73,');b=s.index('There is a useful exact normalization for later use.',a)
s=s[:a]+s[b:]
a=s.index('This proof also supplies, by restriction of the constructed field');b=s.index('The raw beta clause of that same native row',a)
s=s[:a]+r'''The constructed field character is an ordinary homomorphism on \(G\),
so its restriction to \(D\) is invariant under conjugation by \(G\).
It is zero on \(D\cap H\), and the factorization \(G=DH\) proves
uniqueness of its ordinary extension that vanishes on \(H\).
The raw scalar formula is supplied by
'''+s[b:].replace('The raw beta clause of that same native row is the already\nproved ', '',1)
a=s.index('The complete native assertions now covered are:');b=s.index('The newly removed part of the discrepancy',a);s=s[:a]+s[b:]
s=s.replace('The native notation $\\eta_q$ for the second summand means exactly\n$\\theta_q^{\\mathrm{CM}}$; it is distinct', 'The second summand $\\theta_q^{\\mathrm{CM}}$ is the half-coordinate\nof the actual CM action; it is distinct')
s=s.replace('They are exactly the native $w_3$ and $\\tau_3$ in 152.253,\nwith the signed matrices and integral marking fixed.', 'These are the signs $w_3$ and $\\tau_3$, with the signed matrices\nand integral marking fixed.')
s=s.replace('the canonical simultaneous Kummer theorem','the simultaneous Kummer theorem').replace('the completed arithmetic intersection theorem','Theorem~\\ref{thm:c6rc-field}').replace('The completed arithmetic intersection theorem','Theorem~\\ref{thm:c6rc-field}')
s=s.replace('the preceding complete CM derivation','Theorem~\\ref{thm:c6cm-complete}').replace('the preceding CM derivation','the preceding CM theorem').replace('accepted canonical eight-division lemma','eight-division lemma')
s=s.replace('accepted eight-division theorem','eight-division theorem').replace('accepted lemma','lemma').replace('accepted canonical','established').replace('the canonical extension constructed','the extension constructed').replace('the canonical finite signs','the finite signs')
# Complete the primary-decomposition clause inside the actual gate statement.
needle='For $h\\in M$, and in particular for $h\\in D$, it reduces to\n$d(ghg^{-1})=\\lambda_gd(h)$.\n\\end{proposition}'
assert needle in s
s=s.replace(needle,r'''For $h\in M$, and in particular for $h\in D$, it reduces to
$d(ghg^{-1})=\lambda_gd(h)$.
The remaining comparison has exponent dividing twelve: it consists
of one cubic coordinate for every rational prime, one quadratic
coordinate for each prime other than two and three, and one coordinate
modulo four for each of two and three.
\end{proposition}''')
# State every clause of the exceptional-character occurrence formally.
needle='after the quartic coordinate of three is fixed.\n\\end{proposition}'
assert needle in s
s=s.replace(needle,r'''after the quartic coordinate of three is fixed.
On \(D\), the character \(w+\tau\) is invariant under conjugation by
\(G\), is zero on \(D\cap H\), and has that unique ordinary
continuous extension vanishing on \(H\). Moreover, on \(D\),
\[
 \tau_3(x)=\tau(x)
 =\frac{B_{x,2}(\omega,\omega)-1}{4}\pmod2
 \in\mathbb F_2\subset\mathbb F_4,
\]
with the raw scalar congruent to one modulo four before division.
\end{proposition}''')
# Give the finite group model separate display lines.
s=s.replace('I=k(q^{1/12}:q\\ {\\rm prime},\\,2^{1/8},3^{1/8}),\n\\qquad\n C:=', 'I=k(q^{1/12}:q\\ {\\rm prime},\\,2^{1/8},3^{1/8}),\n\\end{equation}\n\\[\n C:=',1).replace('\\times\\prod_{q\\ne2,3}\\mathbb Z/6.\n\\end{equation}\nPut $n_2', '\\times\\prod_{q\\ne2,3}\\mathbb Z/6.\n\\]\nPut $n_2',1)
s=s.replace(' A_{\\mathrm{rad}}:=\\operatorname{Gal}(L_{\\mathrm{rad}}/\\mathbb Q),\n\\qquad', ' A_{\\mathrm{rad}}:=\\operatorname{Gal}(L_{\\mathrm{rad}}/\\mathbb Q),\n\\end{equation}\n\\[',1)
s=s.replace(' A_{\\mathrm{CM}}:=\\operatorname{Gal}(L_{\\mathrm{CM}}/\\mathbb Q).\n\\end{equation}', ' A_{\\mathrm{CM}}:=\\operatorname{Gal}(L_{\\mathrm{CM}}/\\mathbb Q).\n\\]',1)
# Preserve the entire independent mathematical proof, removing only its operational wrapper.
f=f[f.index('\\subsection*{1. The actual field maps and their coordinates}'):f.index('\\subsection*{6. Exact controls and the scope of the derivation}')]
f=f.replace('\\subsection*{','\\subsubsection{')
f=re.sub(r'\\subsubsection\{\d+\. ',r'\\subsubsection{',f)
f=f.replace('C,qquad d|_H=0','C,\\qquad d|_H=0')
f=f.replace('accepted ', 'established ').replace('The supplied arithmetic field theorem states','Theorem~\\ref{thm:c6rc-field} gives').replace('the preceding separate note','the preceding CM theorem').replace('the two established quotient maps','the two arithmetic quotient maps')
intro=r'''\section{The actual radical--CM discrepancy and the eighth root of three}
\label{sec:c6gate-actual}

We now compare the two constructed arithmetic quotients on the exact
common field. The first proof identifies the quartic character before
the eighth-root action; the second computes both actions from an
explicit Gaussian three-torsion point. Both complete derivations are
printed. The second was obtained by a separate GPT-6 Astra (OpenAI),
ChatGPT Pro mode, worker from the stated common-field theorem and its
own completed CM proof before reading the other target derivation.
The earlier joint Kummer, finite-character and eight-division results
are inputs, with their full proofs already printed. The exact
exposure is distinguished from a source-aware comparison.
The received formulations are recorded in
\cite{C5AArithmeticQuotient2026,C5AArithmeticQuotientNov2026}.

The global vanishing used at the final step is
Corollary~\ref{cor:aq-global-finite-defects-zero}. The proof first
identifies its actual character with the field discrepancy.

\subsection{First proof: quartic calibration and the positive eighth root}
\proofanchor{prop:c6gate-actual-defect:proof-first}
'''
# Demote first proof's component headings under the named method.
s=s.replace('\\subsection{','\\subsubsection{')
end=r'''

\begin{corollary}[The exact zero locus of the crossed discrepancy]
\label{cor:aq-cm-defect-zero-locus}
For \(K=D\cap C_{\mathrm{CM}}\) and
\(L=L_{\mathrm{rad}}L_{\mathrm{CM}}\), one has
\[
 d^{-1}(0)=KH,\qquad
 KH/K\simeq\operatorname{Gal}(L/\mathbb Q).
\]
The subgroup \(KH\) is closed. No normality of that zero locus is
asserted without an additional argument.
\end{corollary}
\begin{proof}
The complete arithmetic fibre-product calculation above says that
\(d(g)=0\) if and only if an element \(h\in H\) has the same two
quotient images as \(g\). This is equivalent to \(gh^{-1}\in K\),
which proves the equality. The joint restriction on \(H\) has
kernel \(H\cap K\) and image \(\operatorname{Gal}(L/\mathbb Q)\).
The first isomorphism theorem and compactness give the stated
topological isomorphism. The product \(KH\) is compact because
\(K\) and \(H\) are compact, and therefore is closed.
\end{proof}

The exact computational controls check the polynomial identities of
the Gaussian point and its double, the positive radical recovery,
and all 9,216 cases of the finite affine crossed-law model. The two
negative controls detect a missing factor two and an omitted
cyclotomic multiplier. The finite affine examples are not asserted
to be GT elements, and no infinite field or vanishing theorem is
inferred from those finite calculations.
'''
out=intro+s+r'''

\subsection{Second proof: direct field actions and the exact zero locus}
\proofanchor{prop:c6gate-actual-defect:proof-second}
\proofanchor{prop:c6gate-character-identification:proof-second}
\proofanchor{thm:c6gate-eighth-three:proof-second}
'''+f+end
# Attach exact results-library links to the statements they index.
cat={r['eid']:r for r in csv.DictReader(open('inputs/TOME_III_A/index/LIBRARY.tsv'),delimiter='\t')}
mp={
'prop:c6gate-actual-defect':[('E:VOL_I_A_TOWER_papers:prop-aq-radical-cm-gate','101.73'),('E:GT_AFTER_H17:prop:radical-cm-joint-gate','152.219')],
'prop:c6gate-character-identification':[('E:GT_AFTER_H17:prop:lr-exceptional-three-character','152.253')],
'thm:c6gate-eighth-three':[('E:VOL_I_A_TOWER_papers:thm-aq-eighth-three-compatibility','101.122')]}
for label,items in mp.items():
 pat=r'(\\begin\{(?:theorem|proposition)\})\[([^]]*)\](\s*\\label\{'+re.escape(label)+r'\})';m=re.search(pat,out);assert m,label
 title=m.group(2)+'; '+'; '.join(r'\href{'+cat[eid]['url'].replace('#',r'\#')+'}{results library '+num+'}' for eid,num in items)
 out=out[:m.start()]+m.group(1)+'['+title+']'+m.group(3)+out[m.end():]
p=A/'chapters/01ak_actual_radical_cm_gate.tex';assert not p.exists();p.write_text(out)
labels=re.findall(r'\\label\{([^}]+)\}',out);assert len(labels)==len(set(labels))
stack=[]
for m in re.finditer(r'\\(begin|end)\{([^}]+)\}|\\(\[|\])',out):
 if m.group(3):typ='begin' if m.group(3)=='[' else 'end';env='display'
 else:typ,env=m.group(1),m.group(2)
 if typ=='begin':stack.append(env)
 else:assert stack and stack.pop()==env,(m.group(),out[:m.start()].count('\n')+1)
assert not stack
print({'path':str(p),'lines':len(out.splitlines()),'labels':len(labels),'balanced':True})
