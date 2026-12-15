from pathlib import Path
from datetime import datetime,timezone
import csv
A=Path('SERIES_BOOK_III_C6/TOME_III_A');now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
items=[
('milne-cft-cup-coefficients','CFT','Chapter III, p. 107, two coefficient domains after Theorem 3.1',r'The restriction argument puts \(x\) in \(H_T^r(\operatorname{Gal}(L/K),L^\times)\), and the inflation argument puts it in \(H^r(\operatorname{Gal}(E/K),E^\times)\).','incorrect coefficient-module symbols',r'The isomorphism under discussion has source with coefficient \(\mathbb Z\) and is cup product with a fundamental class having multiplicative-field coefficients. The displayed cup products are the stated maps only with the first factor in cohomology with coefficients \(\mathbb Z\).',r'Use \(H_T^r(\operatorname{Gal}(L/K),\mathbb Z)\) and \(H^r(\operatorname{Gal}(E/K),\mathbb Z)\), respectively.','The theorem, its displayed source/target, and the intended naturality identities are unchanged.'),
('milne-cft-local-norm-proof','CFT','Chapter III, Lemma 3.2, p. 107','Both norm/inclusion and inclusion/transfer diagrams are asserted, but the proof is explicitly left to be added.','explicitly omitted proof',r'No proof follows either diagram. Both follow from the preceding Tate cup-product isomorphism: corestriction in degree \(-2\) is inclusion on abelianized groups, while restriction is transfer; in degree zero these are the field norm and inclusion. The appendix gives the naturality argument.','Supply the two Tate-cup-product naturality arguments, with the fundamental class restricted from the larger group.','The two diagrams and their local/global reciprocity applications remain valid. This documents an explicit source omission, not a false lemma or a claim of a new historical result.'),
('milne-cft-local-tower-proof','CFT','Chapter III, item 3.3, p. 107; its proof and footnote 3, p. 108',r'The tower compatibility is said to follow directly from the definition and equation (33).','source-acknowledged proof gap',r'Milne explicitly reports a concern of Hervé Jacquet about that proof and points to Proposition 3.6. Equation (33) is an inflation relation for fundamental classes; the text does not supply the needed degree-minus-two deflation compatibility. No counterexample to the tower statement is claimed.','For the finite abelian towers used here, Proposition 3.6 proves compatibility by inflating a character, naturality of the connecting map and cup product, and equality of the resulting Brauer class over the same base field. Character separation then gives the restriction equality.','The abelian tower compatibility needed to construct the local Artin map is repaired at the stated imported character formula. The full nonabelian formulation is not re-proved in this bounded finding; the cited Serre proof of Proposition 3.6 was not opened.'),
('milne-cft-theorem-reference','CFT','Chapter III, p. 109, sentence after Proposition 3.6','The text calls the earlier item 3.4 a proposition.','typographical statement-kind error','Item 3.4 on p. 108 is headed Theorem 3.4.','Replace Proposition 3.4 by Theorem 3.4.','The reference number and mathematical claims are unchanged.'),
('milne-cft-local-domain','CFT','Chapter V, p. 178, proof of Lemma 5.1, two local Artin maps',r'The two local Artin maps are printed with domain \(K^\times\) and targets over \(K_v\).','omitted completion subscript',r'Here \(K\) is the global number field, while the extensions \(\Omega,\Omega^{\prime}\) and the maps from Chapter III are local over \(K_v\). The following Proposition 5.2 diagram correctly uses \(K_v^\times\).',r'Use \(K_v^\times\) as the domain of both maps.','The conjugacy-independence argument and local-global compatibility proposition are unchanged.'),
('milne-ft-eigenvector-domain','FT','Proposition 5.27, p. 74, converse proof',r'The powers \(1,\sigma,\ldots,\sigma^{n-1}\) are described as distinct maps \(F^\times\to F^\times\).','incorrect field in homomorphism domain and codomain',r'They are all the identity on the fixed base field \(F\); they are distinct automorphisms of \(E\). Dedekind independence is needed on \(E^\times\), to choose the nonzero eigenvector sum there.',r'Write \(E^\times\to E^\times\). The sum \(\sum_i\zeta^i\sigma^i\) is then nonzero on \(E\), and its nonzero value has the required eigencharacter.','The cyclic Kummer theorem and the eigenvector proof remain valid with the corrected field.'),
('milne-ft-kummer-exponent','FT','Theorem 5.30(a), p. 75; corresponding proof and Example 5.31, p. 76',r'The correspondence uses finite abelian extensions of exponent \(n\), after defining exponent as the least positive annihilating integer, but allows every finite-index subgroup \(B/F^{\times n}\) on the other side.','missing divisibility qualification',r'For \(n=3\), \(F=\mathbb Q(\omega)\), and \(B=F^{\times3}\), the permitted subgroup has index one and corresponds to \(E=F\), whose Galois group has exponent one. It is not in the literal exact-exponent-three class.',r'Replace exponent \(n\) by exponent dividing \(n\) in the unrestricted correspondence. If exact exponent \(n\) is intended, restrict the second side to \(B/F^{\times n}\) of exact exponent \(n\).','The degree formula, perfect Kummer pairing and proof hold with the divisibility wording; the radical construction always yields exponent dividing \(n\). The present low-exponent arguments already use that formulation.')]
ff,fs=load('SOURCE_FINDINGS.tsv');ef,es=load('CHECK_EVENTS.tsv')
for slug,src,loc,claim,kind,evidence,repair,boundary in items:
 fid='err:'+slug;cid='C6-A-'+slug.upper()+'-ROOT';assert not any(f['finding_id']==fid for f in fs)
 es.append(dict(statement_id=fid,date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',type='targeted proof check',outcome='PASS: bounded source finding and stated repair',scope='Root read the bounded passage and viewed the actual page image. '+evidence+' '+repair,record='SOURCE_FINDINGS.tsv; chapters/99_source_findings.tex',check_id=cid))
 fs.append(dict(finding_id=fid,source='James S. Milne; '+('MilneCFT' if src=='CFT' else 'C5AMilneFT2022'),version='Class Field Theory, version 4.03, 6 August 2020' if src=='CFT' else 'Fields and Galois Theory, version 5.10, September 2022',locator=loc,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=repair,unaffected_results=boundary,check_events=cid,check_scope='Root alone; bounded source-aware check with actual primary-page image. No human expert review and no full source/Serre proof reading claimed.'))
save('SOURCE_FINDINGS.tsv',ff,fs);save('CHECK_EVENTS.tsv',ef,es)
with (A/'chapters/99_source_findings.tex').open('a') as f:f.write(r'''

\section{Bounded corrections and proof omissions in Milne's reciprocity and Kummer notes}
These findings concern \cite{MilneCFT}, version~4.03 (6 August 2020),
and \cite{C5AMilneFT2022}, version~5.10 (September 2022).
One AI reader checked the indicated passages and their actual page images.
No complete review of either book, or of the Serre proofs cited there, is
claimed. The explicitly omitted and author-acknowledged proofs are identified
as such; their statements are not claimed false.

\paragraph{The coefficient modules in the cup-product argument.}
\label{err:milne-cft-cup-coefficients}
On p.~107 of the class-field notes, the restriction argument after
Theorem~III.3.1 puts its first factor in
\(H_T^r(\operatorname{Gal}(L/K),L^\times)\); the inflation paragraph
uses \(H^r(\operatorname{Gal}(E/K),E^\times)\).
Both coefficients should be \(\mathbb Z\), as in the theorem's
correct displayed source. Cup product with the fundamental class then has
values in the multiplicative-field module. With two such multiplicative
modules the displayed formulas would instead require an additional
coefficient pairing that is not the stated map. The theorem and the
intended restriction, corestriction and inflation identities are unchanged.

\paragraph{The explicitly omitted proof of the norm and transfer diagrams.}
\label{err:milne-cft-local-norm-proof}
Lemma~III.3.2, p.~107, states two diagrams and leaves their proof to be
added. Here is the missing naturality argument. Put
\(G=\operatorname{Gal}(L/K)\), \(J=\operatorname{Gal}(L/E)\), and
let \(u_G\) be the fundamental class. The preceding theorem identifies
\(H_T^{-2}(G,\mathbb Z)=G^{\mathrm{ab}}\) with
\(H_T^0(G,L^\times)=K^\times/N_{L/K}L^\times\) by cup product
with \(u_G\), whose restriction is \(u_J\).
Corestriction in degree \(-2\) is the inclusion-induced map
\(J^{\mathrm{ab}}\to G^{\mathrm{ab}}\); in degree zero it is the
norm from \(E\) to \(K\). The projection formula
\[
 \operatorname{Cor}(x\smile\operatorname{Res}u_G)
       =\operatorname{Cor}(x)\smile u_G
\]
therefore gives the first diagram after inverting the cup-product
isomorphisms. Restriction in degree \(-2\) is the group transfer,
while in degree zero it is inclusion \(K^\times\to E^\times\).
The identity
\[
 \operatorname{Res}(x\smile u_G)
       =\operatorname{Res}(x)\smile u_J
\]
gives the second diagram. These degree-minus-two descriptions are the
usual restriction/corestriction maps on first group homology: the former
sums the coset lifts and is transfer, and the latter is induced by subgroup
inclusion. Thus both diagrams remain valid. This fills the explicit
omission at the standard Tate cup-product interface already used there.

\paragraph{The tower-compatibility gap already acknowledged by Milne.}
\label{err:milne-cft-local-tower-proof}
Item~III.3.3, pp.~107--108, states compatibility of local Artin maps with
restriction in a Galois tower. Its proof invokes the definition and (33).
Footnote~3 reports Hervé Jacquet's objection to that proof and points to
Proposition~III.3.6. The printed inflation identity does not itself supply
the required degree-minus-two deflation diagram. No counterexample to
the compatibility statement is asserted here.

For the finite abelian towers needed in this work, the indicated repair
can be written explicitly. For a character
\(\chi:\operatorname{Gal}(E/K)\to\mathbb Q/\mathbb Z\), apply
Proposition~III.3.6 to its inflation to \(\operatorname{Gal}(L/K)\).
Naturality of the connecting map and cup product gives
\[
 \chi\bigl(\phi_{L/K}(a)|_E\bigr)
   =\operatorname{inv}_K(a\smile\delta\operatorname{Inf}\chi)
   =\operatorname{inv}_K(a\smile\delta\chi)
   =\chi\bigl(\phi_{E/K}(a)\bigr).
\]
The middle terms denote the same class in \(\operatorname{Br}(K)\),
represented through the two finite splitting fields. Characters separate
the finite abelian group, proving the restriction equality. This repairs
the abelian-tower use at the imported character formula of Proposition~3.6.
Its cited Serre proof and the full nonabelian version of item~3.3 are not
claimed re-proved by this bounded check.

\paragraph{The statement kind in the next reference.}
\label{err:milne-cft-theorem-reference}
The sentence after Proposition~III.3.6, p.~109, calls item~3.4 a
proposition. It is Theorem~3.4 on p.~108. Correct the statement kind;
its number and mathematical content are unchanged.

\paragraph{The domains of the two local maps.}
\label{err:milne-cft-local-domain}
In the proof of Lemma~V.5.1, p.~178, the two Artin maps over
\(K_v\) are printed with domains \(K^\times\). Here \(K\) is
the global number field. Both domains should be \(K_v^\times\),
as the following Proposition~5.2 diagram correctly states. The
conjugacy-independence and local-global compatibility arguments are
unchanged.

\paragraph{The eigenvector argument uses automorphisms of the extension field.}
\label{err:milne-ft-eigenvector-domain}
In the converse proof of Proposition~5.27 of the field-theory notes,
p.~74, the powers of \(\sigma\) are called distinct maps
\(F^\times\to F^\times\). Their restrictions to \(F\) are all
the identity. The intended maps are \(E^\times\to E^\times\).
Dedekind independence then makes
\(\sum_{j=0}^{n-1}\zeta^j\sigma^j\) a nonzero function on \(E\).
A nonzero value \(\alpha\) satisfies
\(\sigma\alpha=\zeta^{-1}\alpha\), giving the asserted Kummer
generator. The proposition and this corrected proof remain valid.

\paragraph{Exponent dividing the specified integer in the unrestricted Kummer correspondence.}
\label{err:milne-ft-kummer-exponent}
Theorem~5.30(a), p.~75, says exponent \(n\), immediately after
exponent was defined as the least positive annihilating integer. Its
other side allows every subgroup \(B\subset F^\times\) containing
\(F^{\times n}\) with finite index. Take
\(n=3\), \(F=\mathbb Q(\omega)\), and \(B=F^{\times3}\).
The permitted subgroup has index one and gives the trivial extension,
whose group has exponent one, not three. The unrestricted statement
therefore requires exponent \emph{dividing} \(n\).
Alternatively, to retain exact exponent \(n\), require
\(B/F^{\times n}\) to have exact exponent \(n\) too. The
perfect Kummer pairing identifies these exponents. The proof on p.~76,
the degree formula and the examples hold with the divisibility wording;
the radical construction always gives that weaker exponent bound.
The low-exponent fields in this chapter already use exponent dividing
three and elementary exponent dividing two.
''')
with (A/'records/current_build/BUILD_SCOPE.md').open('a') as f:f.write('\nSeven additional bounded Milne findings were recorded after this build at '+now+'. The current appendix has 40 findings; the validated PDFs retain their captured 33-findings scope.\n')
with (A.parent/'PROGRESS_LEDGER.md').open('a') as f:f.write('\nBounded primary-source corrections recorded '+now+': seven Milne findings (five local/global reciprocity proof/symbol issues and two Kummer wording/domain issues), all root-only with actual page images. Two are explicit/acknowledged source proof omissions; no false local reciprocity theorem is alleged. The appendix contains 40 findings; the current 377-page PDFs contain the first33. No additional inventory decision or movement is credited to the record update.\n')
print({'at':now,'findings':len(fs),'checks':len(es)})
