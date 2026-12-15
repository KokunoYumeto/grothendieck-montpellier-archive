from pathlib import Path
import csv, json, re, hashlib
from datetime import datetime, timezone

BASE=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6')
A=BASE/'TOME_III_A'
now=datetime.now(timezone.utc).isoformat()

def read_tsv(name):
    with (A/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)

def write_tsv(name,fields,rows):
    with (A/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)

bib=A/'TOME_references.bib'
s=bib.read_text()
if '@article{C6ALochakNakamuraSchneps2004,' not in s:
    s+=r'''
@article{C6ALochakNakamuraSchneps2004,
  author = {Lochak, Pierre and Nakamura, Hiroaki and Schneps, Leila},
  title = {Eigenloci of 5 point configurations on the Riemann sphere and the {Grothendieck--Teichm{\"u}ller} group},
  journal = {Mathematical Journal of Okayama University},
  volume = {46},
  year = {2004},
  pages = {39--75},
  url = {https://www.math.okayama-u.ac.jp/mjou/mjou46/_09_Lochak-Nakamura-Schneps.pdf},
  annote = {Verified bounded scope: Theorems 1--3, pp.41--42, primary PDF and page images read by C6 root; Section7 convention dictionary pp.71--74 read by C6 cubic_independent. Arithmetic equations are used on the actual Galois image only. No inspection of the original Forum Mathematicum proof is claimed.}
}
'''
    bib.write_text(s)
lf,lr=read_tsv('LITERATURE.tsv')
if not any(r['identifier']=='C6ALochakNakamuraSchneps2004' for r in lr):
    lr.append(dict(identifier='C6ALochakNakamuraSchneps2004',authors='Lochak, Pierre; Nakamura, Hiroaki; Schneps, Leila',title='Eigenloci of 5 point configurations on the Riemann sphere and the Grothendieck–Teichmüller group',date='2004',where_used='Chapters01ae,01af,01ag: arithmetic comparison and closest published formula',how_used=r'Theorems2–3 supply the published arithmetic \(\mathrm{HF1}\) and equianharmonic equations. Their stated domain is the actual Galois image, not all of \(\widehat{\mathrm{GT}}\). The compound full-group proof is supplied separately.',verification='C6 root read complete Theorems1–3 on pp41–42 in primary text and both page images; cubic_independent also read the full convention dictionary pp71–74; proof_programs read the arithmetic statements and page images independently. The original paper cited as [NT] is not newly claimed read. PDF SHA256 24ca47ad7978e95b24f28b33b8a08048c15e2b40d84ff1f80466223b5e79061b.',locator='Theorems1–3, pp41–42; Section7, pp71–74 (worker-specific reading scope as above)',url='https://www.math.okayama-u.ac.jp/mjou/mjou46/_09_Lochak-Nakamura-Schneps.pdf'))
for r in lr:
    if r['identifier']=='C5ANakamuraTsunogaiYasuda2010':
        r['verification']+=' | C6 root additionally read equation(1.1), p432, and the complete correction and based-rotation argument in Section5, p447; the arithmetic HF1 statement and proof of Proposition4.11, pp444–445, were compared with the LNS statement. Actual arithmetic scope retained.'
    if r['identifier']=='C5ATsunogaiNakamura2002':
        r['verification']+=' | C6 root reopened the primary RIMS1267-18 PDF and read pp197–200: Theorem1(II-prime) and Theorem2(HF1) on p199 and its continuation p200. This is the 2002 conference summary, distinct from the 2003 Forum paper cited as [NT].'
write_tsv('LITERATURE.tsv',lf,lr)

# Source-aware proof: the errata use page links, and the braid marking is joint.
p=A/'chapters/01ae_normalized_cubic_word.tex';s=p.read_text()
s=s.replace(r'Errata~\ref{err:enriquez-cover-index}'+'\n'+r'and~\ref{err:enriquez-distribution-argument}.',r'the source findings on pp.~\pageref{err:enriquez-cover-index}'+'\n'+r'and~\pageref{err:enriquez-distribution-argument}.')
old='This fixes the orientation of both generators.\nA full-rotation ambiguity is central'
new=r'''Transport the vanishing arc of \(Z_1,Z_2\) along the positive real
approach to the collision and choose the consecutive braid generators
using that arc and the oriented closing rotation. The rotation permutes
the three sides of the resulting marked triangle. This gives the
simultaneous marking \((r,a)=(uv,u^2)\), up to a common basepath
conjugacy; exponent two alone only identifies the periodic conjugacy
class. A common conjugacy changes both word evaluations by the same
conjugacy, since
\[
 f_g(kak^{-1},krk^{-1})=k f_g(a,r)k^{-1},\qquad
 A_g(kak^{-1},kbk^{-1})=k A_g(a,b)k^{-1}.
\]
It therefore preserves the asserted identity. This fixes the orientation
and the simultaneous marking of the two generators.
A full-rotation ambiguity is central'''
assert old in s;s=s.replace(old,new)
s=s.replace('The arithmetic\nbraid formula in Nakamura--Tsunogai--Yasuda',r'The published arithmetic comparison is Lochak--Nakamura--Schneps'+ '\n'+r'\cite[Theorems~2--3, pp.~41--42]{C6ALochakNakamuraSchneps2004}.'+'\n'+'The arithmetic\nbraid formula in Nakamura--Tsunogai--Yasuda')
p.write_text(s)

# Complete distinct fourteen-mark proof, with its source/exposure record retained
# separately in the original working note.
source=(A/'records/work_in_progress/C6_normalized_HF1_fresh_print.tex').read_text()
start=source.index(r'\paragraph{Notation.}')
end=source.index(r'\subsection*{10. Precise dependency and exposure record}')
s=source[start:end]
s=r'''\section{The cubic filling through a fixed orbit}
\label{sec:aq-normalized-cubic-rotation-proof}

This is a second complete proof of
Lemma~\ref{lem:aq-ncw-other-filling} and
Theorem~\ref{thm:aq-normalized-cubic-word}. It retains an extra fixed
orbit and uses a split six-point centralizer. The original GT parameter
is recognized on a three-point disk subgroup. The genus-zero rigidity,
finite-subgroup, cutting and congruence theorems are the same bounded
human inputs as before; the first-filling distribution relation is not
needed in this method. GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker
\texttt{normalized\_cubic\_fresh}, derived this proof from the statement
before reading the first proof. Exposure to the earlier rotation method
of Section~\ref{sec:aq-cubic-rotation-proof} was permitted and is recorded.

'''+s
s=re.sub(r'\\subsection\*\{\d+\. ([^}]+)\}',r'\\subsection{\1}',s)
# The arithmetic image keeps the name H throughout the tome.
s=s.replace(r'C_H(r)',r'C_{\mathcal E}(r)')
s=re.sub(r'(?<![A-Za-z_\\])H(?![A-Za-z_])',lambda m:r'\mathcal E',s)
s=s.replace(r' S=\begin{pmatrix}',r' J_{\mathrm{cyc}}=\begin{pmatrix}')
s=s.replace(r'neither \(S\) nor \(S^2\)',r'neither \(J_{\mathrm{cyc}}\) nor \(J_{\mathrm{cyc}}^2\)')
# Preserve the actual full proof, adding the two checked geometric details.
needle='The disks form the prescribed cyclic family.  Quotienting gives a\n'
insert=r'''An invariant hyperbolic metric realizes the preserved curve classes
by their invariant geodesic representatives. A marked isotopy carries
that geodesic family to the selected disk boundaries. Thus the finite
action can be realized with the actual cyclic disk family, rather than
only with its isotopy classes. Quotienting gives a
'''
assert needle in s;s=s.replace(needle,insert)
needle='fixes these two lift choices simultaneously.  The remaining\nlifts are then forced by equivariance.'
insert=r'''fixes these two lift choices simultaneously. If an initial lift
fixes the chosen sheet over \(p\) but takes \(D_0\) to \(D_k\),+compose the quotient identification with a disk-push around \(b_0\).
Its monodromy is a generator of \(C_3\), so the required power
corrects the disk sheet without changing the specified sheet over
\(p\). The remaining lifts are then forced by equivariance.'''
insert=insert.replace('\\+','')
assert needle in s;s=s.replace(needle,insert)
# Local hand tags become book equation labels.
def eqmatch(m):
    return '\\begin{equation}\\label{eq:aq-ncw-alt-'+m.group(2).lower()+'}\n'+m.group(1).rstrip()+m.group(3)+'\n\\end{equation}'
s=re.sub(r'\\\[(.*?)\\tag\{(F|\d+)\}(.*?)\\\]',eqmatch,s,flags=re.S)
s=re.sub(r'(?<![\\\d.])\((F|\d{1,2})\)(?![\d.])',lambda m:r'\eqref{eq:aq-ncw-alt-'+m.group(1).lower()+'}',s)
# Exact human locators are credited at the uses.
s=s.replace('printed p.~657.',r'printed p.~657 \cite[Section~1, equation~(1.1), author pp.~2--3]{NS2000}'+ '\n'+r'\cite[equation~(1.3), p.~657]{C5ASchneps2006Automorphisms}.')
s=s.replace('author pp.~16--17.',r'author pp.~16--17 \cite[Section~6.1, equation~(9) and Proposition~6.1]{IVBZFinite2024}.')
s=s.replace('p.~27.',r'p.~27 \cite[Theorem~4.5; Corollary~6.1]{IVBoggi2014}.',1)
s=s.replace('author\np.~3, conjugates',r'author'+'\n'+r'p.~3 \cite[Theorem~A(i)]{IVBZFinite2024}, conjugates')
s=s.replace('printed p.~660;',r'printed p.~660 \cite[Theorem~2.2 and Corollary~2.3]{C5ASchneps2006Automorphisms};')
s=s.replace('by genus-zero\ncongruence.',r'by genus-zero'+'\n'+r'congruence \cite[Theorem, introductory genus-zero clause]{C5AAsada2001}.')
s=s.replace('Theorem~A(iii), now gives',r'Theorem~A(iii) \cite{IVBZFinite2024}, now gives')
s=s.replace('and\n\(n=3\).',r'and'+'\n'+r'\(n=3\) \cite[Definition~2.7 and Corollary~2.8(i)]{C5AHoshiMinamideMochizuki2022}.')
s=s.replace('author pp.~31--32; its full-completion',r'author pp.~31--32 \cite[Theorem~6.6 and Lemma~6.7]{IVBoggi2014}; its full-completion')
s=s.replace('Herfort--Ribes (1985), Theorems~A--B, p.~155.',r'Herfort--Ribes (1985), Theorems~A--B, p.~155 \cite{C5AHerfortRibes1985}.')
orientation=s.index('As an orientation check only,')
s=s[:orientation]+r'''
\begin{corollary}[The cubic word on the whole multiplier kernel]
\label{cor:aq-cubic-unnormalized-word}
For every \(g\in M\), put \(h_g=\rho_3(g)/2\in\widehat{\mathbb Z}\)
and \(c=(uv)^3\). Then, in the full signed profinite braid group,
\begin{align}
 f_g(uv,u^2)&=u^{6h_g}A_g(u^2,v^2)c^{-h_g},
   \label{eq:aq-ncw-general-forward}\\
 f_g(u^2,uv)&=c^{h_g}A_g(u^2,v^2)^{-1}u^{-6h_g}.
   \label{eq:aq-ncw-general-inverse}
\end{align}
\end{corollary}

\begin{proof}
\proofanchor{cor:aq-cubic-unnormalized-word:proof}
Every step through \eqref{eq:aq-ncw-alt-22} was proved for arbitrary
\(g\in M\). That equality identifies the modular images of
\(f_g(uv,u^2)\) and \(u^{6h_g}A_g(u^2,v^2)\).
Their quotient is therefore a power \(c^e\). The first word has
degree zero, and the second has degree \(6h_g\), since \(A_g\in F'\).
Thus \(6h_g+6e=0\), and injectivity of multiplication by six gives
\(e=-h_g\). This proves the first equality. The two-cycle relation
and inversion, with the displayed factor order, give the second.
\end{proof}

For an actual Galois element this is the multiplier-one specialization
of the human HF1 formula, after identifying the accessory word with
\(A_g^{-1}\)
\cite[Theorem~2 (HF1), p.~42]{C6ALochakNakamuraSchneps2004}.
The proof above supplies the full-group statement from the stated
genus-zero interfaces. The finite permutation program tests every one
of the \(720\) label permutations at both nonzero weights modulo
three. Only the identity survives at positive weight; the branch
interchange survives at negative weight and is excluded only after
the multiplier has been identified. The integer filling calculation
gives \(3\rho_3/2\), and reversing the central correction gives the
wrong degree \(6\rho_3\). These controls are retained in
\texttt{code/C6\_normalized\_HF1\_fresh\_controls.py}; they check the
finite and linear parts, while the topological steps are proved above.
'''
(A/'chapters/01ag_normalized_cubic_rotation.tex').write_text(s)

# Harmonic proof, including both arithmetic methods and the raw scalar lemma.
s=(A/'records/work_in_progress/01af_harmonic_common_sign.tex').read_text()
s=s[s.index(r'\section{'):]
s=s[:s.index('% Primary bibliography to be keyed')]
s=s.replace(',quad',r',\quad')
s=s.replace('That cubic vanishing is not an\ninput or a conclusion of this section.',r'The harmonic proof in this section is independent of that cubic'+ '\n'+r'vanishing; the combination is proved in Corollary~\ref{cor:aq-global-finite-defects-zero}.')
s=s.replace('At the stated coordinates it gives',r'\cite[Theorem~3 (II$\prime$), p.~42]{C6ALochakNakamuraSchneps2004}.'+'\n'+'At the stated coordinates it gives',1)
s=s.replace('explicitly restricted to the actual Galois image. For',r'explicitly restricted to the actual Galois image'+ '\n'+r'\cite[Theorem~2 (HF1), p.~42]{C6ALochakNakamuraSchneps2004}. For')
needle=r'\subsection{The full-group extension and the precise remaining value}'
formal=r'''\begin{proposition}[The two finite comparison defects]
\label{prop:aq-two-finite-defects}
On \(D\), the functions \(\epsilon_h^D=w+\eta\) and
\(\epsilon_c^D=\tau+\eta\) are continuous homomorphisms and
\(\chi_3^D=\epsilon_h^D+\epsilon_c^D\). More explicitly,
\begin{align*}
 (-I)^{\epsilon_h^D(d)}
   &=q_3(\beta_d)^{-1}f_d(U,S)^{-1},\\
 (-I)^{\epsilon_c^D(d)}
   &=\kappa\bigl(q_8(A_d)^{-1}f_d(X,R)^{-1}\bigr).
\end{align*}
Both defects vanish on \(D\cap H\). Their simultaneous vanishing
implies \(\chi_3^D(d)=0\), and the exact condition for this last
equality is \(\epsilon_h^D(d)=\epsilon_c^D(d)\).
\end{proposition}

\begin{proof}
\proofanchor{prop:aq-two-finite-defects:proof}
The common finite theorem makes \(\eta\) a continuous homomorphism.
The harmonic comparison gives \(w=\eta\), and the cubic frame
calculation gives the continuous character \(\tau\). Hence the two
defects and their sum are continuous homomorphisms. Substitution of
\(q_3(\beta_d)^{-1}=(-I)^{w(d)}\),
\(f_d(U,S)=(-I)^{\eta(d)}\),
\(q_8(A_d)^{-1}=(5I)^{\tau(d)}\), and
\(\kappa(5I)=-I\) proves both displayed identities, using the
word-interchange formula for the second one. Arithmetic vanishing is
Corollary~\ref{cor:aq-harmonic-finite-arithmetic-calibration}.
Finally addition in \(\mathbb F_2\) proves both the sufficient
condition and the stated exact equality condition.
\end{proof}

'''
assert needle in s;s=s.replace(needle,formal+needle)
s=s.replace('No decision of that consequence is made in this section.',r'It is established in Corollary~\ref{cor:aq-global-finite-defects-zero}.')
s=s.replace('Its final announced cubic\nvanishing sentence remains outside the proof.',r'Its final cubic-vanishing clause follows in'+ '\n'+r'Corollary~\ref{cor:aq-global-finite-defects-zero}.')
s=s.replace('while the separate final cubic-vanishing sentence\nof 152.230 is not thereby proved.',r'and their final cubic-vanishing clause is proved in'+ '\n'+r'Corollary~\ref{cor:aq-global-finite-defects-zero}.')
(A/'chapters/01af_harmonic_common_sign.tex').write_text(s)

# The exact global consequence, with no field interpretation silently added.
p=A/'chapters/01ag_normalized_cubic_rotation.tex'
s=p.read_text()+r'''
\subsection{Vanishing of both global finite defects}

\begin{corollary}[The global harmonic and cubic comparisons]
\label{cor:aq-global-finite-defects-zero}
For every \(d\in D\),
\[
 w(d)=\eta(d)=\tau(d)=\xi_{2,3}(d),\qquad
 \epsilon_h^D(d)=\epsilon_c^D(d)=\chi_3^D(d)=0.
\]
The two finite defects have unique continuous homomorphism extensions
to \(G\) which vanish on \(H\). Their sum is the relative character
\(\chi_3\) defined by \(\chi_3|_D=w+\tau\) and \(\chi_3|_H=0\).
All three global characters vanish:
\[
 \epsilon_h=\epsilon_c=\chi_3=0\qquad\text{on }G.
\]
These are the full harmonic, cubic and relative-extension assertions
of the received results 152.180, 152.263 and 152.230.
\end{corollary}

\begin{proof}
\proofanchor{cor:aq-global-finite-defects-zero:proof}
Proposition~\ref{prop:aq-harmonic-finite-common-sign} gives \(w=\eta\)
on \(D\). Corollary~\ref{cor:aq-normalized-cubic-finite-sign} gives
\(\eta=\tau=\xi_{2,3}\) there. Addition in \(\mathbb F_2\)
therefore makes both defects and their sum zero on \(D\).
Proposition~\ref{prop:aq-harmonic-finite-global} constructs their
unique continuous extensions, with formula
\(e(dh)=e_D(d)\) for \(d\in D\), \(h\in H\).
Because \(G=DH\), the zero values on \(D\) give zero on every
element of \(G\). The same formula identifies their sum with the
specified relative character \(\chi_3\), proving all assertions.
\end{proof}

The finite character has thus been settled with its actual global
normalization. A statement identifying it with a coordinate in an
arithmetic compositum also requires the division fields, the common
field, and the two quotient maps to be identified. Those field claims
are separate from the character calculation proved here.
'''
p.write_text(s)

body=A/'TOME_BODY.tex';s=body.read_text()
needle=r'\input{chapters/01ad_finite_cubic_comparison.tex}'
assert r'\input{chapters/01ae_normalized_cubic_word.tex}' not in s
s=s.replace(needle,needle+'\n'+r'\input{chapters/01af_harmonic_common_sign.tex}'+'\n'+r'\input{chapters/01ae_normalized_cubic_word.tex}'+'\n'+r'\input{chapters/01ag_normalized_cubic_rotation.tex}')
body.write_text(s)

print('Printed sources integrated',now)
