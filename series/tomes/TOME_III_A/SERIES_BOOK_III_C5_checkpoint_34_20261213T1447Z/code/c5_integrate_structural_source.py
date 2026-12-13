#!/usr/bin/env python3
"""Integrate the root-read structural exposition and its bounded credits."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,re,shutil
A=Path(__file__).resolve().parents[1]
P=A/'records/C5_workers/a_fresh/structural/monograph_proposal'
S=A/'records/C5_workers/a_source_map/structural_review'
R=A/'records/C5_root/structural_integration_01'
R.mkdir(parents=True,exist_ok=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def entries(text):return {m[1]:m[0] for m in re.finditer(r'^@\w+\{([^,]+),.*?^\}',text,re.M|re.S)}
seal=json.loads((P/'STRUCTURAL_MONOGRAPH_SEAL_01.json').read_text())
assert sha(P/'STRUCTURAL_MONOGRAPH_SEAL_01.json')=='b93cdb770ae089e1706a8ff9771ef33f8a43f7e7d9e9931af69be49f811d1e06'
for row in seal['files']:
    q=P/row['file'];assert sha(q)==row['sha256'] and q.stat().st_size==row['bytes']
assert sha(P/'STRUCTURAL_SECTION_PROPOSAL.tex')=='0093021ab9745b20dba4f51595cd9bbc6ec2cce67ad1d15c99d57729e3418763'
assert sha(A/'chapters/01_arithmetic_quotient.tex')=='5d0d641b83cad04150d83bec660ae8499a4357c4b853e59fa96d344caeb37fcc'
names=['TOME_BODY.tex','abstract.tex','frontmatter.tex','TOME_references.bib','REPORT.md']
before={}
for name in names:
    q=A/name;before[name]=sha(q);shutil.copyfile(q,R/('before_'+name))
candidate=(P/'STRUCTURAL_SECTION_PROPOSAL.tex').read_text()
marker='\\label{sec:aq-structural-quotients}\n'
credit=r'''
The coordinate law, the exact affine image and the marked abelian
decomposition occur in our earlier arithmetic-quotient account
\cite[Introduction and the section ``The arithmetic quotient'']
{C5AArithmeticQuotient2026}. We give their full arguments in the fixed
normalization. Ihara's arithmetic Kummer cocycle is used through the
comparison of Nakamura and Schneps. Kronecker--Weber, in Milne's
presentation, identifies the arithmetic abelianization. The parity
argument below supplies an explicit finite quotient of the full group.
'''
assert candidate.count(marker)==1
candidate=candidate.replace(marker,marker+credit,1)
out=A/'chapters/01b_structural_quotients.tex';assert not out.exists();out.write_text(candidate)
findings=r'''\chapter*{New findings}
\phantomsection\label{ch:new-findings}
\addcontentsline{toc}{chapter}{New findings}
The following results are proved in the arithmetic chapter. Their
attributions and the exact scope of each comparison are given at the
statements. The relative factor in the abelianization remains the object
of a further vanishing question.

\paragraph{The affine congruence.}
Lemma~\ref{lem:aq-affine-congruence} retains the multiplier in the
degree-seven coordinate calculation and proves the precise congruence
modulo nine. Its proof is on p.~\pageref{lem:aq-affine-congruence:proof}.

\paragraph{The uniform order-nine constraint.}
Theorem~\ref{thm:aq-f61-order-nine} proves divisibility by nine for every
commutator element in the finite-quotient kernel satisfying the specified
two-cycle and zero-exponent hexagon identities. Its proof is on
p.~\pageref{thm:aq-f61-order-nine:proof}.

\paragraph{The determinant and the multiplier.}
Lemma~\ref{lem:aq-orientation-determinant} identifies the determinant on
the indicated cyclic-cover homology with the multiplier modulo seven.
Its proof is on p.~\pageref{lem:aq-orientation-determinant:proof}.

\paragraph{A specific class with trivial full-group inflation.}
Theorem~\ref{thm:aq-f61-inflation} constructs a continuous primitive
for the stated cup-product-plus-Bockstein class with coefficients in
\(\mathbb F_3\). Its proof is on p.~\pageref{thm:aq-f61-inflation:proof}.

\paragraph{Changing the averaged coordinate.}
Lemma~\ref{lem:aq-average-normalization} gives the correction term for
the divided coordinate with an arbitrary integral parameter. Its proof
is on p.~\pageref{lem:aq-average-normalization:proof}.

\paragraph{The crossed coordinate on every cyclic cover.}
Proposition~\ref{prop:aq-schreier-coordinate-law} proves the integral
crossed law for every positive cover degree and its conjugation formula.
Its proof is on p.~\pageref{prop:aq-schreier-coordinate-law:proof}.

\paragraph{Parity on the full group.}
Proposition~\ref{prop:aq-rho-two-parity} obtains the parity of the
two-cover coordinate from the hexagon in a group of order thirty-two.
Its proof is on p.~\pageref{prop:aq-rho-two-parity:proof}.

\paragraph{The exact arithmetic affine image.}
Theorem~\ref{thm:aq-arithmetic-affine-quotient} identifies the quotient
defined by the multiplier and the positive-root coordinate with the
Galois group of \(\mathbb Q(\mu_\infty,2^{1/\infty})/\mathbb Q\).
The arithmetic subgroup already has that entire image. The proof is on
p.~\pageref{thm:aq-arithmetic-affine-quotient:proof}.

\paragraph{The marked relative factor.}
Theorem~\ref{thm:aq-marked-abelian-quotient} splits the profinite
abelianization into the specified multiplier quotient and a relative
factor, and identifies the latter's finite-prime character groups.
Its proof is on p.~\pageref{thm:aq-marked-abelian-quotient:proof}.
'''
(A/'chapters/00_new_findings.tex').write_text(findings)
body=(A/'TOME_BODY.tex').read_text()
assert body.strip()==r'\input{chapters/01_arithmetic_quotient.tex}'
(A/'TOME_BODY.tex').write_text('\\input{chapters/00_new_findings.tex}\n'+body+'\\input{chapters/01b_structural_quotients.tex}\n')
abstract=r'''
The same generator convention gives an integral crossed coordinate for
every cyclic cover. For the cover of degree two, Ihara's positive-root
Kummer cocycle, in Nakamura and Schneps's normalization, has a parity
forced on the full group by an explicit group of order thirty-two.
The image of the multiplier and this coordinate is precisely the Galois
group of \(\mathbb Q(\mu_\infty,2^{1/\infty})/\mathbb Q\), and the
arithmetic subgroup already attains it. Kronecker--Weber, as presented
by Milne, then gives a canonical decomposition of the abelianization
whose first projection is the specified multiplier. The second factor
represents exactly the continuous characters that vanish on the
arithmetic subgroup; its vanishing is not asserted here.
'''
with (A/'abstract.tex').open('a') as f:f.write(abstract)
title=(A/'frontmatter.tex').read_text()
old='and the Galois action on the tower}'
new=r'''and the Galois action on the tower\\[1em]
\normalsize Arithmetic quotients using Schreier's method in Ribes and Steinberg,\\
the braid action of Lochak and Schneps,\\
Ihara's Kummer cocycle through Nakamura and Schneps,\\
and the Kronecker--Weber theorem through Milne}'''
assert old in title;title=title.replace(old,new,1);(A/'frontmatter.tex').write_text(title)
bib=(A/'TOME_references.bib').read_text();old_entries=entries(bib);proposed=entries((P/'STRUCTURAL_BIBLIOGRAPHY_PROPOSAL.bib').read_text())
for key in ['NS2000','MilneCFT']:
    old=old_entries[key];new=proposed[key]
    nonnote=lambda t:'\n'.join(line for line in t.splitlines() if not line.startswith('  note ='))
    assert nonnote(old)==nonnote(new),(key,'metadata outside notes differs')
    bib=bib.replace(old,new,1)
assert 'C5AMilneFT2022' not in old_entries
bib+='\n'+proposed['C5AMilneFT2022']+'\n'
ai=entries((S/'BIBLIOGRAPHY_PROPOSED.bib').read_text())['C5AArithmeticQuotient2026']
assert 'C5AArithmeticQuotient2026' not in old_entries
bib+='\n% Earlier AI statement history, separately credited from human methods.\n'+ai+'\n'
assert len(entries(bib))==len(old_entries)+2
(A/'TOME_references.bib').write_text(bib)
at=now()
report=r'''
## Structural source integration and bounded source erratum

The complete structural section has been integrated after the root's full
reading of all 635 candidate lines and all four proofs. It contains four
printed results: three detailed inherited result correspondences and one
auxiliary parity statement. The introductory inherited occurrence is a
summary of the two quotient theorems; it is retained as a two-result
correspondence and is not another theorem discovery. The first arithmetic
source file is byte-identical to its prior accepted version.

The source writer's proposed provenance file is retained but is not merged:
its free-form roles are outside the required enum, and its AI-author entries
are unsuitable for the human-provenance fields. The separate source-aware
reviewer's human rows, supplemented by an explicit parity-method row and
the actual writer's later human-reading scopes, will supply the canonical
bindings. Earlier check histories and source statements are preserved.

The final line on author-version page 6 of Nakamura and Schneps (2000)
prints \(\rho_2(\sigma\tau)\) after calculating \(\tau\sigma\).
Under the displayed positive-root convention, its left side is
\(\rho_2(\tau\sigma)\), with right side
\(\chi(\tau)\rho_2(\sigma)+\rho_2(\tau)\); the last printed term
also lacks its subscript. The complete page image was actually inspected
separately by the root and both structural workers. The arithmetic
comparison in Lemma 2.3 is unaffected. In the actual affine image modulo
eight, \(\tau=(3,1)\), \(\sigma=(1,2)\) have translations seven and
three in the two orders, so the order distinction is substantive. This is
a local correction of that display, not a change to the source theorem.

An unnumbered New findings chapter now gives the nine proved result
statements and proof-page references. The title and abstract credit the
human inputs used by the current arithmetic results. No new mathematical
claim is inferred from this editorial integration. The two updated PDFs
still require compilation and actual visual review; neither the whole
chapter nor the whole tome is admitted by this source-only record.
'''
with (A/'REPORT.md').open('a') as f:f.write('\n'+at+'\n'+report)
assert (1+3*2)%8==7 and (2+1*1)%8==3
result={'at_utc':at,'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root','root_complete_candidate_read':True,'candidate_sha256':seal['candidate_sha256'],'mathematical_proof_bodies_changed':False,'new_section':{'path':str(out.relative_to(A)),'sha256':sha(out)},'existing_arithmetic_source_unchanged':True,'source_aware_root_review':'records/C5_root/structural_and_lowcentral_review_01/ROOT_REVIEW_RECEIPT.json','structural_source_review':'records/C5_workers/a_source_map/structural_review/NONWRITER_REVIEW.json','before_hashes':before,'after_hashes':{n:sha(A/n) for n in names},'new_findings_sha256':sha(A/'chapters/00_new_findings.tex'),'provenance_proposal_not_merged':'Writer proposal uses disallowed role strings and puts AI author records in human fields. Frozen proposal preserved; valid source-reader rows will be bound at registry integration.','source_erratum_scope':'NS author p6, last cocycle display only; actual independent image inspections in bounded receipts.','publication':'Source integration only. Actual compilation, labels and visual review pending.','canonical_inventory_status_mutation':False,'whole_chapter_admission':False,'full_B_zero_claim':False}
with (R/'SOURCE_INTEGRATION.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'at_utc':at,'receipt':str(R/'SOURCE_INTEGRATION.json'),'sha256':sha(R/'SOURCE_INTEGRATION.json'),'new_section_sha256':sha(out)},indent=2))
