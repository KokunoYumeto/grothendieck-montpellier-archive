from pathlib import Path
from datetime import datetime, timezone
import csv

A=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6/TOME_III_A')
now=datetime.now(timezone.utc).isoformat()
items=[
 ('hh-half-relation','HH','p.4, Corollary 2 proof, first sentence',
  r'The sentence introducing the four halves prints only \(2*Q_i\), without its equality to the point being halved.',
  'typographical omitted equality',
  r'The quantified points are the four preimages of \(P\) under multiplication by two, as the corollary and the following proof specify.',
  r'Complete the relation as \(2Q_i=P\).'),
 ('hh-torsion','HH','p.4, Corollary 2 proof, first sentence',
  r'The full rational torsion group of a split cubic is \((\mathbb Z/2)^2\).',
  'false intermediate assertion',
  r'On \(y^2=x(x+1)(x+4)\), the point \(Q=(2,6)\) has slope \(3\) and doubles to \((0,0)\), so has order four.',
  r'Replace the full torsion group by \(E[2](\mathbb Q)\). Rationality of one half then implies rationality of all its translates by the four rational two-torsion points.'),
 ('hh-ordinate','HH','p.4, Corollary 2 proof, rationality inference and final implication',
  r'A half has rational ordinate if and only if its abscissa is rational; four rational half-abscissae force all three square roots rational.',
  'false intermediate implication at two-torsion; repaired proof',
  r'On \(y^2=x(x-1)(x-4)\), the halves of \((0,0)\) are \((2,\pm2i)\) and \((-2,\pm6i)\). Direct duplication verifies all four; the abscissae are rational, the ordinates are not.',
  r'Use the complete halving criterion with both coordinates and the product \(r_0r_1r_2=-y_P\), including the inverse root formula in Lemma lem:aq-complete-halving. The stated Corollary 2 remains valid.'),
 ('hh-curve-variable','HH','p.2, Theorem 1, displayed split curve equation',
  r'The curve is written \(y^2=(x_0-e_0)(x_0-e_1)(x_0-e_2)\).',
  'typographical error',
  r'The right side is constant in the curve variable; the three specified roots are roots of the cubic in \(x\).',
  r'Use \(y^2=(x-e_0)(x-e_1)(x-e_2)\).'),
 ('hh-half-index','HH','p.3, Theorem 1 proof, half ordinate and first duplication denominator',
  r'The radicand and denominator contain \(a_2x_{11}^2+a_4x_{11}\) for a point with abscissa \(x_{ij}\).',
  'repeated typographical index error',
  r'The curve equation at that point requires the same abscissa in every term; the immediately following factorized denominator correctly uses \(x_{ij}\).',
  r'Use \(a_2x_{ij}^2+a_4x_{ij}\) in both occurrences.'),
 ('hh-coefficient','HH','p.3, Theorem 1 proof, coefficient substitution after the four products',
  r'The source writes \(a_6=(\alpha^2-\gamma^2)(\beta^2-\gamma^2)\).',
  'typographical coefficient error',
  r'After \(e_0=0\), the cubic is \(x(x-e_1)(x-e_2)\). Its linear coefficient is \(e_1e_2=(\alpha^2-\gamma^2)(\beta^2-\gamma^2)\), whereas its constant coefficient is zero.',
  r'Replace \(a_6\) by \(a_4\).'),
 ('hh-doubled-point','HH','p.3, Theorem 1 proof, sentence introducing the duplication formula',
  r'The sentence asks for the abscissa of \(Q_{ij}\) to equal \(x_0\).',
  'typographical missing doubling',
  r'The next displayed calculation computes \(x(2Q_{ij})\), which is the abscissa required for a half of \(P\).',
  r'Replace \(Q_{ij}\) by \(2Q_{ij}\) in that sentence.'),
 ('hh-example-family','HH','p.1, final paragraph of Introduction',
  r'The example family is written \(y^2=x^3-n^2+x\).',
  'typographical polynomial error',
  r'Example 1 uses the congruent-number curve \(y^2=x^3-n^2x\), with roots \(0,n,-n\).',
  r'Use \(y^2=x^3-n^2x\).'),
 ('hh-cardano-branch','HH','p.2, Theorem 1, definitions of r and d',
  r'The root-selection expression divides by \(r=-9a_6+\sqrt3\sqrt{4a_4^3+27a_6^2}\) without a nonzero branch condition.',
  'missing branch condition in a root-selection formula',
  r'For the nonsingular curve \(y^2=x^3+1\), positive real square roots give \(r=0\), so the written expression contains the undefined term \(0(2/0)^{1/3}\).',
  r'Choose the discriminant-square-root sign so \(r\ne0\), and choose \(u^3=r/18\), \(d=u-a_4/(3u)\). Such a sign exists on a nonsingular cubic. Equivalently handle \(a_4=0\) by choosing \(d^3=-a_6\). The halving formulas for valid distinct roots are unchanged.'),
 ('bz-base-abscissa','BZ','p.3, Section 2, derivation immediately before equation (3)',
  r'Two intermediate terms contain \(x_2\): \(x_1-(x_2-r_i^2)\) and \((x_1-x_2)r_i\).',
  'repeated typographical subscript error',
  r'The substitution is \(\alpha_i=x_0-r_i^2\); the next displayed cubic already has \(x_1-x_0\).',
  r'Replace both occurrences of \(x_2\) by \(x_0\).'),
 ('bz-determinant-ordinate','BZ','p.3, footnote 1',
  r'The determinant equation \(lx_1+m=0\) is identified with \(y_0=0\).',
  'typographical subscript error in a proof',
  r'The tangent point is \(Q=(x_1,y_1)\), so \(lx_1+m=y_1\). If this is zero, \(Q\) is two-torsion and \(2Q\) is the identity, the intended contradiction.',
  r'Replace \(y_0\) by \(y_1\).'),
 ('bz-collinearity-sign','BZ','p.5, Theorem 2.3 proof, part (iii)',
  r'The proof gives \(y_1=(r_j+r_k)(x_1-\alpha_i)\), then labels the second point \(-Q_i\), although its final collinearity concerns \(-Q,Q_i,W_i\).',
  'sign and point-label errors in a proof; repaired collinearity step',
  r'The proved formula is \(y_1=-(r_i+r_j)(r_j+r_k)(r_k+r_i)\). Thus \(-y_1=(r_j+r_k)(x_1-\alpha_i)\). For the sign-flipped half, \(y(Q_i)=(r_j+r_k)(r_i-r_j)(r_i-r_k)\).',
  r'Use \(-Q\) in the first ordinate equality and \(Q_i\) in the second. Both lie on \(y=(r_j+r_k)(x-\alpha_i)\), as does \(W_i\). Theorem 2.3 and \(Q_i-Q=W_i\) remain valid.'),
 ('bz-part-reference','BZ','p.5, Theorem 2.3 proof, part (ii)',
  r'The proof refers to part (a).',
  'typographical internal reference error',
  r'The theorem and proof use parts (i)--(iv); the invoked case \(P=W_j\) is part (i).',
  'Replace (a) by (i).'),
]

def load(n):
 with (A/n).open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,fields,rows):
 with (A/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)

ff,findings=load('SOURCE_FINDINGS.tsv');ef,events=load('CHECK_EVENTS.tsv')
assert not any(r['finding_id']=='err:hh-torsion' for r in findings)
for slug,src,loc,claim,kind,evidence,repair in items:
 fid='err:'+slug
 source=('Lorenz Halbeisen and Norbert Hungerbühler; C6AHalbeisenHungerbuhler2023' if src=='HH' else 'Boris M. Bekker and Yuri G. Zarhin; C6ABekkerZarhin2017')
 version=('Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas' if src=='HH' else 'arXiv:1702.02255v2, 9 February 2017, SHA256 7e9674695454557d58233417151459398bc061b474df57e369eed8f444dff01a')
 unaffected=('The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.' if src=='HH' else 'Theorem 2.1, the explicit halving formulas and Theorem 2.3 remain valid with the displayed repairs. No whole-paper review is claimed.')
 checks=[]
 for actor in ['root','inspect_attachments']:
  cid='C6-A-'+slug.upper()+'-'+('ROOT' if actor=='root' else 'PEER')
  checks.append(cid)
  events.append(dict(statement_id=fid,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type='targeted proof check',outcome='PASS: bounded primary-source finding and repair checked',scope='Actual same-version primary passage and page image inspected; displayed algebra and repair checked. '+evidence+' '+repair,record='SOURCE_FINDINGS.tsv; chapters/99_source_findings.tex',check_id=cid))
 findings.append(dict(finding_id=fid,source=source,version=version,locator=loc,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,unaffected_results=unaffected,check_events='; '.join(checks),check_scope='Root and inspect_attachments, separate same-model source-aware checks of the bounded passages and repairs; actual PDF pages viewed. No independent whole-paper proof or human review.'))
save('SOURCE_FINDINGS.tsv',ff,findings);save('CHECK_EVENTS.tsv',ef,events)

chapter=r'''

\section{Two halving sources}
\label{sec:source-halving-findings}

The following bounded checks concern Halbeisen and Hungerbühler's
six-page author PDF \cite{C6AHalbeisenHungerbuhler2023} and
Bekker and Zarhin's arXiv version of 9 February 2017
\cite{C6ABekkerZarhin2017}. The author PDF of the former prints no
version date; its Corollary~2 findings also occur in
arXiv:2302.00568v1 of 1 February 2023. We retain the exact versions
of the sources. Two workers of the same
model checked the stated passages, the actual page images and the
repairs. These are bounded source-aware checks. The complete halving
criterion is proved in Lemma~\ref{lem:aq-complete-halving}.

\subsection{Halbeisen and Hungerbühler}

\paragraph{The relation defining the halves.}\label{err:hh-half-relation}
The first sentence of the proof of Corollary~2 on p.~4 omits
\(=P\) after \(2Q_i\). The intended defining relation is
\(2Q_i=P\); this literal omission changes no mathematical claim.

\paragraph{The rational torsion group.}\label{err:hh-torsion}
The opening of the proof of Corollary~2, printed p.~4, identifies
the entire rational torsion group of a split cubic with
\((\mathbb Z/2)^2\). For
\[
 E:y^2=x(x+1)(x+4),\qquad Q=(2,6),
\]
the tangent slope is \((3\cdot2^2+10\cdot2+4)/12=3\).
The addition law gives \(x(2Q)=9-5-4=0\) and
\(y(2Q)=3(2-0)-6=0\). Thus \(Q\) has order four.
The correct group in that sentence is \(E[2](\mathbb Q)\).
Its rationality suffices to show that, whenever one half of a rational
point is rational, all four translates by \(E[2]\) are rational.

\paragraph{The ordinate of a half.}\label{err:hh-ordinate}
The same proof infers rationality of a half's ordinate from
rationality of its abscissa. This fails at nonzero two-torsion.
On \(y^2=x(x-1)(x-4)\), the four halves of \((0,0)\) are
\[
 (2,\pm2i),\qquad(-2,\pm6i).
\]
For \((2,2i)\) the tangent slope is \(-4/(4i)=i\),
giving doubled abscissa \(-1+5-4=0\) and ordinate zero.
For \((-2,6i)\) the slope is \(36/(12i)=-3i\), giving
\(-9+5+4=0\) and ordinate zero. Negation supplies the other two.
Their abscissae are rational but their ordinates are not.
The final inference from four rational abscissae to three rational
square roots fails for the same example.
Keeping both coordinates, the condition
\(r_0r_1r_2=-y_P\), and the inverse root recovery in
Lemma~\ref{lem:aq-complete-halving} repairs the proof, including
two-torsion. The statement of Corollary~2 remains valid.

\paragraph{The curve variable.}\label{err:hh-curve-variable}
Theorem~1, printed p.~2, writes the split curve with the constant
\(x_0\) in all three factors. Use
\(y^2=(x-e_0)(x-e_1)(x-e_2)\), with the curve variable \(x\).

\paragraph{The half-point indices.}\label{err:hh-half-index}
In the proof on p.~3, the radicand defining the half's ordinate and
the first duplication denominator contain
\(a_2x_{11}^2+a_4x_{11}\). Both must use
\(a_2x_{ij}^2+a_4x_{ij}\). This follows by evaluating the cubic
at the stated abscissa; the subsequent factorized denominator
already uses the corrected indices.

\paragraph{The linear coefficient.}\label{err:hh-coefficient}
The substitution on p.~3 labels
\((\alpha^2-\gamma^2)(\beta^2-\gamma^2)\) as \(a_6\).
After the shift \(e_0=0\), this is \(e_1e_2=a_4\), the linear
coefficient of \(x(x-e_1)(x-e_2)\). The constant coefficient is
zero. Replace \(a_6\) by \(a_4\).

\paragraph{The point being doubled.}\label{err:hh-doubled-point}
The introductory sentence for the duplication calculation on p.~3
requires the abscissa of \(Q_{ij}\) to equal \(x_0\).
The required point is \(2Q_{ij}\), as the next sentence and
calculation correctly indicate.

\paragraph{The example polynomial.}\label{err:hh-example-family}
The final paragraph of the Introduction on p.~1 writes
\(x^3-n^2+x\). Example~1 uses \(x^3-n^2x\), with roots
\(0,n,-n\); the latter is the intended polynomial.

\paragraph{A nonzero branch in the root selection.}\label{err:hh-cardano-branch}
The formula for \(d\) in Theorem~1, p.~2, divides by
\[
 r=-9a_6+\sqrt3\sqrt{4a_4^3+27a_6^2}.
\]
For the nonsingular cubic \(x^3+1\), the positive real choices
give \(r=0\), so that the printed expression contains
\(0(2/0)^{1/3}\). Specify a discriminant-square-root branch with
\(r\ne0\). Such a branch exists: both signs could give zero only
if \(a_6=0\) and \(4a_4^3+27a_6^2=0\), contrary to
nonsingularity. Choose \(u^3=r/18\), and set
\[
                         d=u-\frac{a_4}{3u}.
\]
The identity \(r^2+18a_6r-12a_4^3=0\) gives
\(d^3+a_4d+a_6=0\) directly. This also fixes the compatible
cube-root choices. Alternatively, when \(a_4=0\), choose
\(d^3=-a_6\) separately. The halving formulas for valid distinct
roots are unaffected; this is a repair to their preliminary root
selection.

\subsection{Bekker and Zarhin}

\paragraph{The base abscissa.}\label{err:bz-base-abscissa}
In the derivation before equation~(3), printed p.~3, two occurrences
of \(x_2\) must be \(x_0\). Indeed the substitution is
\(\alpha_i=x_0-r_i^2\), giving
\[
 l(x_0-r_i^2)+m
   =r_i\bigl(x_1-x_0+r_i^2\bigr).
\]
The next cubic in the source already has the correct subscript.

\paragraph{The determinant ordinate.}\label{err:bz-determinant-ordinate}
Footnote~1 on p.~3 identifies \(lx_1+m=0\) with \(y_0=0\).
The tangent point is \(Q=(x_1,y_1)\), so the equality is
\(y_1=0\). Then \(Q\) is two-torsion and \(2Q\) is the
identity, which is exactly the intended contradiction. This one
subscript correction preserves the argument and Theorem~2.1.

\paragraph{The points in the collinearity proof.}\label{err:bz-collinearity-sign}
In the proof of Theorem~2.3(iii), printed p.~5, the first ordinate
equality must refer to \(-Q\), since the preceding formula gives
\[
 -y_1=(r_j+r_k)(x_1-\alpha_i).
\]
The second point must be \(Q_i\), the half obtained by negating
\(r_j,r_k\). Its coordinates satisfy
\[
 x(Q_i)-\alpha_i=(r_i-r_j)(r_i-r_k),\qquad
 y(Q_i)=(r_j+r_k)(r_i-r_j)(r_i-r_k).
\]
Thus \(-Q,Q_i,W_i\) all lie on
\(y=(r_j+r_k)(x-\alpha_i)\), as the theorem asserts.
Their sum is the identity, whence \(Q_i-Q=-W_i=W_i\).
The theorem and its translation formula remain valid; the displayed
point labels and signs in this proof need the stated correction.

\paragraph{The internal part reference.}\label{err:bz-part-reference}
The proof of Theorem~2.3(ii), p.~5, refers to part (a).
The invoked case \(P=W_j\) is part (i); there is no part (a).
Replace that reference by (i).
'''
with (A/'chapters/99_source_findings.tex').open('a') as f:f.write(chapter)
print('Added',len(items),'findings and',2*len(items),'actual bounded check events at',now)
