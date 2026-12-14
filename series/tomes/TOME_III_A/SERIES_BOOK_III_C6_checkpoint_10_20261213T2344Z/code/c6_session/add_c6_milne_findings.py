from pathlib import Path
from datetime import datetime,timezone
import csv
A=Path('SERIES_BOOK_III_C6/TOME_III_A');now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rows):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rows)
items=[
('milne-integral-tate-symbol','MF','p.119, proof of Theorem12.14, first inertia-action sentence',r'The proof writes \(T_\ell A\) for the integral Tate module, although its elliptic curve is \(E\).','typographical object-symbol error',r'No abelian variety \(A\) is introduced; the subsequent displayed target is \(\operatorname{Aut}(T_\ell E)\).',r'Replace \(T_\ell A\) by \(T_\ell E\).','The potential-good-reduction theorem is unchanged; the bounded correction does not claim a new proof of that theorem.'),
('milne-unit-target-subscript','MF','p.119, proof of Theorem12.14, final kernel equality',r'The final equality uses \(\mathcal O^\times\) and \(\mathcal O^\times/V\) without the subscript defining that target.','typographical omitted target subscript',r'The target in the preceding construction is \(\mathcal O_\ell^\times\), and \(V\) is its pro-\(\ell\) subgroup. No unsubscripted \(\mathcal O\) is defined in that argument.',r'Write \(\ker(U^1\to\mathcal O_\ell^\times)=\ker(U^1\to\mathcal O_\ell^\times/V)\).','The argument and potential-good-reduction theorem are unchanged.'),
('milne-j-integral-base','MF','p.119, Corollary12.15',r'For an elliptic curve over a number field \(k\) with CM, the displayed conclusion is \(j(E)\in\mathcal O_K\), with capital \(K\) the CM field.','base-field subscript error; false literal stronger conclusion',r'The argument proves integrality in the field of definition \(k\). A CM field with class number greater than one has \([K(j(E)):K]=h_K>1\) by Ghate Theorem6.3, so its CM j-invariant is not even in \(K\). The example \(K=\mathbb Q(\sqrt{-5})\) has class number two, as the printed ideal-norm calculation shows.',r'Replace the conclusion by \(j(E)\in\mathcal O_k\).','The integrality theorem remains true over the correct field of definition. No full potential-good-reduction or CM-theorem proof review is claimed for this finding.'),
('milne-order-ideal-coefficient','MF','p.116, Proposition12.3(c) and its parenthetical local description',r'For an order \(R\subset K\), projectivity and multiplier ring \(R\) are said equivalent to \(\mathfrak a=x\mathcal O_K\) for an idele \(x\).','false equivalence for a nonmaximal order; wrong coefficient order',r'Take \(K=\mathbb Q(i)\), \(R=\mathbb Z+2\mathbb Zi\), and \(\mathfrak a=\mathcal O_K=\mathbb Z[i]\). Condition(c) holds with \(x=1\), but the multiplier ring of \(\mathfrak a\) is \(\mathcal O_K\ne R\), contradicting(b).',r'Under the intended nonzero fractional-lattice hypothesis, the locally principal condition is \(\widehat{\mathfrak a}=u\widehat R\) for \(u\in\mathbb A_{K,f}^\times\); use the order \(R\), rather than its maximal overorder, throughout the local description. The local projectivity equivalence is explained in the appendix.','The maximal-order specialization used for the two CM models is unchanged. The cited Shimura proof was not opened, so no claim about its wording or correctness is made.'),
('milne-classgroup-field-symbol','MF','p.116, last sentence following Proposition12.4',r'The comparison with the usual ideal class group says that \(R\) is the full ring of integers in \(E\), although the number field in this subsection is \(K\).','typographical field-symbol error',r'No number field \(E\) is defined in this subsection; its order, ideals and class group are all attached to \(K\).',r'Replace \(E\) by \(K\).','The definition and maximal-order class-group comparison are unchanged.'),
('milne-ray-quotient-omission','CFT','ChapterV, p.151, proof of Theorem1.7, paragraph beginning the canonical isomorphisms',r'The sentence says that \(K_{\mathfrak m}\) itself is canonically isomorphic to the displayed finite residue/sign groups.','typographical omitted quotient',r'The theorem states the quotient \(K_{\mathfrak m}/K_{\mathfrak m,1}\). The proof constructs a surjective residue/sign map whose kernel is explicitly \(K_{\mathfrak m,1}\), so the group before quotienting is not the indicated finite group.',r'Replace \(K_{\mathfrak m}\) by \(K_{\mathfrak m}/K_{\mathfrak m,1}\) in that sentence.','The exact sequence, residue-group isomorphisms and ray-class order formula in the theorem are unchanged.'),
('milne-ray-unit-index','CFT','ChapterV, p.151, proof of Theorem1.7, last displayed order formula',r'The order formula has the factor \((U_{\mathfrak m}:U_{\mathfrak m,1})^{-1}\), although \(U_{\mathfrak m}\) has not been defined.','typographical unit-group subscript',r'The theorem defines \(U=\mathcal O_K^\times\) and \(U_{\mathfrak m,1}=U\cap K_{\mathfrak m,1}\). Its exact sequence gives the index of \(U_{\mathfrak m,1}\) in \(U\). One could introduce \(U_{\mathfrak m}=U\cap K_{\mathfrak m}=U\), but the text does not do so.',r'Use \((U:U_{\mathfrak m,1})^{-1}\), as in the theorem statement.','The theorem and resulting class-number formula are unchanged.')]
ff,fs=load('SOURCE_FINDINGS.tsv');ef,es=load('CHECK_EVENTS.tsv')
for slug,src,loc,claim,kind,evidence,repair,boundary in items:
 fid='err:'+slug;cid='C6-A-'+slug.upper()+'-ROOT';assert not any(r['finding_id']==fid for r in fs)
 es.append(dict(statement_id=fid,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',type='targeted proof check',outcome='PASS: bounded primary finding checked',scope='Root read the bounded primary passage and actually viewed the page image. '+evidence+' '+repair,record='SOURCE_FINDINGS.tsv; chapters/99_source_findings.tex',check_id=cid))
 fs.append(dict(finding_id=fid,source='James S. Milne; '+('C6AMilneMF1997' if src=='MF' else 'MilneCFT'),version='Modular Functions and Modular Forms, version1.10 (1997), MF110.pdf' if src=='MF' else 'Class Field Theory, version4.03,6August2020, CFT.pdf',locator=loc,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,unaffected_results=boundary,check_events=cid,check_scope='Root alone; same-model source-aware bounded check, including actual primary-page image. No human expert review or whole-source review.'))
# A later actual image inspection is documented without overwriting earlier text-only events.
cid='C6-A-MILNE-P119-IMAGE-CONFIRM';assert not any(e['check_id']==cid for e in es)
es.append(dict(statement_id='err:milne-minimal-polynomial; err:milne-tate-module-symbol',date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',type='targeted proof check',outcome='PASS: earlier text findings confirmed in actual page image',scope='The actual printed p119 image was viewed. The minimum-polynomial base field K and the V_l A symbol are confirmed as literal source printing, not extraction artifacts. The earlier actors and dates remain unchanged.',record='SOURCE_FINDINGS.tsv; chapters/99_source_findings.tex',check_id=cid))
for f in fs:
 if f['finding_id'] in ['err:milne-minimal-polynomial','err:milne-tate-module-symbol']:
  f['check_events']+='; '+cid;f['check_scope']+=' Root subsequently confirmed the literal printing in the actual page image; no image review is attributed to the other actor.'
save('SOURCE_FINDINGS.tsv',ff,fs);save('CHECK_EVENTS.tsv',ef,es)
s=(A/'chapters/99_source_findings.tex').read_text()
s=s.replace('These findings were checked in C5 by the root\nworker, including the recorded symplectic finite controls; their','These findings were checked by one AI reader, including\nthe symplectic finite controls; their')
s=s.replace('The C6 root worker checked these three corrections','One AI reader checked these three corrections').replace('The root worker and the source-aware worker \\texttt{inspect\\_attachments}','Two separate source-aware AI readers')
s+=r'''

\section{Further bounded corrections in the CM and class-field notes}
These findings concern Milne's \emph{Modular Functions and Modular Forms},
version~1.10 (1997), printed pp.~116 and~119, and his
\emph{Class Field Theory}, version~4.03 (6~August~2020), printed
pp.~150--151 \cite{C6AMilneMF1997,MilneCFT}.
One AI reader checked each bounded passage in both extracted text and
its actual page image. This is not a review of either complete course.
The two earlier findings on p.~119 were also confirmed in the image;
that later inspection does not change the scope of the earlier checks.

\paragraph{The integral Tate module.}\label{err:milne-integral-tate-symbol}
The first inertia-action sentence in the proof of Theorem~12.14,
p.~119, writes \(T_\ell A\). The elliptic curve is \(E\), and no
abelian variety \(A\) has been introduced. The later target is
\(\operatorname{Aut}(T_\ell E)\). Replace the earlier symbol by
\(T_\ell E\); this changes no assertion of the theorem.

\paragraph{The target of the final kernel equality.}
\label{err:milne-unit-target-subscript}
The last equality in that proof omits the subscript on its two
unit-group targets. With the notation established immediately before
it, the equality is
\[
 \ker(U^1\longrightarrow\mathcal O_\ell^\times)
 =\ker(U^1\longrightarrow\mathcal O_\ell^\times/V).
\]
Here \(V\) is the stated pro-\(\ell\) subgroup of
\(\mathcal O_\ell^\times\). The omitted subscript does not affect
the coprime-prime argument.

\paragraph{The field of integrality of the CM invariant.}
\label{err:milne-j-integral-base}
Corollary~12.15, p.~119, has \(j(E)\in\mathcal O_K\), although
its curve is defined over the number field \(k\) and \(K\) has denoted
the imaginary quadratic CM field. The correct conclusion is
\(j(E)\in\mathcal O_k\). Potential good reduction gives integrality
at every finite place after finite extension, and hence at every
finite place of \(k\); the invariant already belongs to \(k\).
The capital-field reading is false in general. By Ghate's
Theorem~6.3, printed p.~10, \([K(j(E)):K]=h_K\)
\cite[Theorem~6.3, p.~10]{C6AGhateCM2000}.
For example \(K=\mathbb Q(\sqrt{-5})\) has class number two:
the imaginary-quadratic Minkowski bound is
\((2/\pi)\sqrt{20}<3\), so its class group is generated by the
unique prime \(\mathfrak p=(2,1+\sqrt{-5})\) of norm two.
It has \(\mathfrak p^2=(2)\), and is not principal because
\(a^2+5b^2=2\) has no integer solution. Thus the corresponding
CM invariant is not in \(K\). The corrected integrality assertion
is unchanged; the full potential-good-reduction proof is not being
rechecked by this local subscript correction.

\paragraph{The coefficient order in the ideal criterion.}
\label{err:milne-order-ideal-coefficient}
Proposition~12.3(c), p.~116, uses
\(\mathfrak a=x\mathcal O_K\) for an idele \(x\), although
\(R\) is allowed to be a nonmaximal order. Its equivalence with
multiplier ring \(R\) is false as printed. Take
\[
 K=\mathbb Q(i),\qquad R=\mathbb Z+2\mathbb Zi,
 \qquad \mathfrak a=\mathbb Z[i]=\mathcal O_K.
\]
Condition (c) holds with \(x=1\), including its parenthetical
local condition, while
\(\{a\in K:a\mathfrak a\subseteq\mathfrak a\}=\mathcal O_K\ne R\).
For the intended nonzero fractional \(R\)-lattices, the locally
principal condition is instead
\[
 \widehat{\mathfrak a}=u\widehat R,
 \qquad u\in\mathbb A_{K,f}^{\times},\qquad
 \widehat R=R\otimes_{\mathbb Z}\widehat{\mathbb Z}.
\]
This condition uses the order itself at every coefficient prime.
A projective rank-one module over the semilocal ring
\(R\otimes\mathbb Z_\ell\) is free: choose generators after
reduction at its finitely many maximal ideals, combine their
residues by the Chinese remainder theorem, and apply Nakayama's
lemma at each localization. Its generator lies in
\((K\otimes\mathbb Q_\ell)^\times\). Conversely, these local
free rank-one descriptions give projectivity of the finite
fractional lattice and multiplier ring \(R\). They hold with
unit generators at all but finitely many primes, producing the
indicated finite idele. This explains the order correction needed
in (c); no reading of the cited Shimura proof is claimed.
For the two maximal CM orders used here, \(R=\mathcal O_K\),
so their application is unchanged.

\paragraph{The field symbol after the class-group definition.}
\label{err:milne-classgroup-field-symbol}
The last sentence on p.~116 says that \(R\) is the full ring of
integers in \(E\). The field throughout that subsection is \(K\),
and no field \(E\) is defined there. Replace \(E\) by \(K\).
The comparison with the usual ideal class group is unchanged.

\paragraph{The omitted ray quotient.}\label{err:milne-ray-quotient-omission}
In the proof of Chapter~V, Theorem~1.7, p.~151, the sentence
introducing the canonical isomorphisms names \(K_{\mathfrak m}\)
instead of \(K_{\mathfrak m}/K_{\mathfrak m,1}\).
The theorem states the quotient correctly. The proof constructs the
residue and sign map, proves it surjective by weak approximation,
and identifies its kernel as \(K_{\mathfrak m,1}\). The first
isomorphism theorem therefore gives the stated finite product only
after that quotient. Insert the missing denominator in the sentence.

\paragraph{The unit index in the ray-class order.}
\label{err:milne-ray-unit-index}
The last order formula of the same proof contains
\((U_{\mathfrak m}:U_{\mathfrak m,1})^{-1}\).
The notation immediately before the theorem defines
\(U=\mathcal O_K^\times\) and
\(U_{\mathfrak m,1}=U\cap K_{\mathfrak m,1}\), with no separate
\(U_{\mathfrak m}\). The exact sequence yields
\[
 |C_{\mathfrak m}|=|C|\,
 |K_{\mathfrak m}/K_{\mathfrak m,1}|\,
 (U:U_{\mathfrak m,1})^{-1},
\]
as in the theorem statement. Use \(U\) in the proof too.
One could define \(U_{\mathfrak m}=U\cap K_{\mathfrak m}=U\),
but that additional notation is absent from the source.
The exact sequence, residue-group isomorphisms and final ray-class
number formula remain valid.
'''
(A/'chapters/99_source_findings.tex').write_text(s)
b=(A/'TOME_references.bib').read_text().replace('Two literal corrections are printed in the source-findings appendix.','The bounded p116 and p119 corrections are printed in the source-findings appendix; the nonmaximal-order criterion is not used in the two maximal-order CM models.')
b=b.replace('Theorem 12.27, p.124','Theorem 12.27, p.124')
(A/'TOME_references.bib').write_text(b)
lh,lit=load('LITERATURE.tsv')
for r in lit:
 if r['identifier']=='C6AMilneMF1997':r['locator']+='; bounded additional p116 Proposition12.3(c)/class-group sentence and p119 Theorem12.14/Corollary12.15 findings';r['verification']+=' Root actually viewed pp116,119. The corrected order criterion and integrality base field are explicit; no Shimura source proof was opened.'
 if r['identifier']=='C6AGhateCM2000':r['locator']+='; Theorem6.3 statement p10';r['verification']+=' Root additionally read the exact Hilbert-class-field and degree statement of6.3, used for the CM integrality counterexample; this does not add a full proof-reading claim for6.3.'
 if r['identifier']=='MilneCFT':r['locator']+='; V Theorem3.27 and Remark3.28 p165';r['verification']+=' Root read the conductor–discriminant statement, following explanation and character-kernel remark; the source explicitly omits the first formula proof. Used as a stated theorem.'
save('LITERATURE.tsv',lh,lit)
print({'findings':len(fs),'events':len(es),'added':len(items),'at':now})
