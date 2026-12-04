#!/usr/bin/env python3
"""Records authored after the complete modular source readings."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1]
def add(name,rows):
    p=P/'records'/name
    with p.open(newline='') as f:
        reader=csv.reader(f,delimiter='\t');head=next(reader);old=list(reader)
    keys={r[0] for r in rows}
    old=[r for r in old if r[0] not in keys]+rows
    with p.open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(old)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Atkin, A. O. L., & O’Brien, J. N. (1967). Some properties of p(n) and c(n) modulo powers of13. Transactions AMS,126,442–459.',
  'Theorems1–2 and Lemmas1–10; full valuation and minor recurrences, modular equation, trace identity and appendices read. AppendixB unproved identity is not promoted to a theorem.',
  'sec:modular-congruences;sec:padic-hecke;sec:coefficient-computation','https://math.uchicago.edu/~fcale/Files/AtkinOBrien2.pdf; all18pages read.'],
 ['Atkin, A. O. L. (1968). Congruences for modular forms. Computers in Mathematical Research,8–19.',
  'Entire supplied public typescript: p243 counterexample, U29 matrix, quadratic weight24 eigenforms, normalization and operation counts.',
  'sec:modular-congruences;sec:padic-hecke;sec:coefficient-computation','Supplied his_french/63/63_scan042.tex through055.tex, directly reread before writing; publication metadata checked against Guerzhoy2006 references.'],
 ['Atkin, A. O. L. (1969). Congruence Hecke operators. Proceedings of Symposia in Pure Mathematics,12,33–40.',
  'Entire supplied public typescript, especially §§2–3 and Conjectures1–3; finite dimensionality, commutation and distinct-root conditions distinguished.',
  'sec:padic-hecke','Supplied his_french/63/63_scan057.tex through064.tex, all8pages directly reread.'],
 ['Guerzhoy, P. (2006). On a conjecture of Atkin for the primes13,17,19,and23. Mathematical Research Letters,13(4),549–555.',
  'Theorems1–2, Corollary1 and Proposition1 with complete proofs; ordinary rank1 gives eventual precision M(a), not the uniform sharp M(a)=a assertion.',
  'sec:padic-hecke','https://math.hawaii.edu/~pavel/publications/atkin.pdf; all7pages read; originalp4 image checked; final pagination verified at International Press.'],
 ['Bringmann, K., Guerzhoy, P., Kane, B., Mertens, M., & Rolen, L. (2026). On U_p-congruences for meromorphic modular forms via supersingularity. arXiv2606.14020v1.',
  'Theorem1.1 and proposed slope-projection proof; reported as claim because auxiliary Lemma2.1 fails a p5 check and Proposition2.4 needs qualification. Main theorem is not refuted by these checks.',
  'sec:padic-hecke','https://arxiv.org/abs/2606.14020; all19PDFpages read; pp7,8,13 original images inspected.'],
 ['Lauder, A. G. B. (2011). Computations with classical and p-adic modular forms. LMS Journal of Computation and Mathematics,14,214–231.',
  'Theorem1.6, Algorithms1–2 and complete correctness/complexity proofs, pp214–224; Notes1.5,3.1,3.7 preserve basis, integrality and precision assumptions.',
  'sec:coefficient-computation;sec:padic-hecke','https://doi.org/10.1112/S1461157011000155; publisherPDF printed214–224 read completely.'],
 ['Stein, W. A. (2007). Modular Forms: A Computational Approach. Graduate Studies in Mathematics79.',
  'Theorem9.18 and Corollaries9.19–9.20, full proofs pp171–174; fixed weight/level and integral Fourier-coefficient hypotheses.',
  'sec:coefficient-computation','https://wstein.org/books/modform/stein-modform.pdf; printed171–175 read, relying only on171–174.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
 ['AtkinOBrien1967','1967','Published classical article; complete source proof read','Used for exact U13 recurrence and exterior-minor proof.','sec:modular-congruences','All18pages read; two finite leading-minor computations independently verified in exact arithmetic.'],
 ['Atkin1968 Congruences for modular forms','1968','Published classical report; supplied public typescript read','Used with historical conjecture status distinguished from later theorems.','sec:modular-congruences;sec:padic-hecke;sec:coefficient-computation','All14supplied typescript pages reread; arithmetic examples recomputed.'],
 ['Atkin1969 Congruence Hecke operators','1969','Published classical report; supplied public typescript read','Use exact classical/congruence analogy and original conjecture scopes.','sec:padic-hecke','All8pages reread; dimensions, signs and normalization modernized.'],
 ['Guerzhoy2006 Atkin conjecture','2006','Refereed publication; entire proof read','Use eventual multiplicative congruences for13,17,19,23, retaining pole and bounded-valuation hypotheses.','sec:padic-hecke','All7pages read; ordinary-generator coefficients independently computed.'],
 ['arXiv2606.14020v1','2026-06-12','Unrefereed preprint; entire proposed proof read','Report Theorem1.1 as claim; do not rely on the faulty auxiliary Hasse-lift lemma.','sec:padic-hecke','All19pages read; root counterexample to Lemma2.1 independently confirmed by read_documents; no counterexample to final theorem claimed.'],
 ['arXiv2601.12157','2026-01-17','Preprint; primary abstract inspected only','Excluded from proof dependence; adjacent cohomological explanation of meromorphic congruences.','sec:padic-hecke','Primary arXiv abstract gives rigid/crystalline/Gysin scope; full proof not read.'],
 ['arXiv2602.09135','2026-02-01','Preprint lead; search metadata only','Excluded from proof dependence.','Adjacent modular-function exponents topic; no theorem imported into sec:padic-hecke.','Search result only; not represented as a source proof reading.'],
 ['Lauder2011 Computations with modular forms','2011','Refereed publication; relied proof portions read','Use spectral truncation and log-weight algorithm with all listed hypotheses.','sec:coefficient-computation','Printed214–224 read completely, including both correctness proofs and precision caveats.'],
 ['Stein2007 Modular Forms','2007','Published primary exposition; full relied proofs read','Use fixed-weight Sturm certificate and level-index bound.','sec:coefficient-computation','Printed171–174 full proof read;691example independently calculated.'],
 ['Newman1962 Modular forms whose coefficients possess multiplicative properties II','1962','Published classical input; original source unavailable in this run','Cited only as an input attributed by the fully read Garvan–Shomanov proof; no independent original-proof reading claimed.','sec:modular-congruences','DOI10.2307/1970172 located but article inaccessible; modular-function pole mechanism explained through the modern primary proof.'],
 ['Newman1958 Congruences for coefficients of modular forms and j','1958','Published classical input; original source unavailable in this run','No separate proof dependence: the needed mod13 identity is proved in the fully read Atkin–O’Brien appendix.','sec:modular-congruences','DOI10.2307/2033217 located; access failure distinguished from reading.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
 ['AO1967:Theorems1–2','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All18pages read; modular-equation Newton recurrence, operator valuation bounds, unit first coefficient and exterior-square induction followed through both parity steps.'],
 ['Garvan2026:Theorem1.2','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All18public proof pages read; Theorem4.4 floor bounds checked on full14residue ranges, exceptional leading D minor and initial coefficients calculated exactly. Normalization uses Z_(13) and clearing the auxiliary prime cube.'],
 ['modular-exact-computations','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','computation or formal certificate','verify_modular_coefficients.py passes partitions, U13 minor valuations, three Hecke examples, U29 period840, weight24 eigenvalues, four ordinary residues and the Sturm691 arithmetic. Finite tests are not described as an infinite certificate except where a stated theorem supplies the reduction.'],
 ['Katz1973:canonical-subgroup-U','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Printed112–141 read completely: Newton construction, subgroup verification, all five Lubin valuation assertions, finite etale Frobenius, trace integrality, compact U and Atkin consequences.'],
 ['Guerzhoy2006:Theorem1','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Full7pages read; ordinary rank1, bounded normalization loss and eventual versus sharp precision distinguished. The original source reports Hida and Serre as external inputs.'],
 ['Bringmann2026:Lemma2.1','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','refuted, with refined statement BGMKR:embedding-requires-repair','Atp5, E:y²=x³+5x+1 has good supersingular reduction, nonzeroj and cannot be a zero of a nonzero weight4 level-one form. Independent read_documents check confirmed; final Theorem1.1 remains a claim, not refuted.'],
 ['Lauder2011:Algorithm1','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Full correctness and complexity proof pp219–222 read; pU alternative, matrix scaling and precision loss kept; general-level Note3.7 also read.'],
 ['Stein2007:Sturm9.18','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Entire proof and character corollary read; constant term, index bound and holomorphic/integral hypotheses retained in the691worked certificate.']
])
for name in ['scripts/root_source_records.py','records/LITERATURE_ROOT.tsv','records/FIELD_ROOT.tsv']:
    p=P/name;s=p.read_text()
    s=s.replace('two direct base calculations require separate computational checking.','the two direct base calculations and all floor-residue bounds were independently checked exactly.')
    s=s.replace('small stated base calculations separately flagged.','small stated base calculations and full floor-residue bounds independently verified exactly.')
    p.write_text(s)
log=P/'audit/ROOT_LITERATURE_READINGS.md'
with log.open('a') as f:
    f.write('\n## Modular congruence and spectral readings completed4December2026\nAtkin–O’Brien1967: all18pages, including all appendices, read. Garvan–Shomanov public18page version reread completely; final2026publication verified. The finite minor and initial-vector computations previously pending have now passed exact checks. Newman1962 and Newman1958 originals were inaccessible and are not marked read. Katz1973 printed112–141 read completely, following every canonical-subgroup and trace argument. Guerzhoy2006 all7pages read; originalp4 image inspected and final pagination verified. Bringmann etal2606.14020v1 all19pages read and original7,8,13 images inspected; Lemma2.1 counterexample sent to a nonauthor and confirmed. Lauder2011 printed214–224 read completely, including Algorithms1–2, correctness, complexity and Note3.7; later numerical experiments not relied upon. Stein2007 printed171–175 read, relying on full171–174Sturm proof and character corollary.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
    f.write('\n## Modular follow-up searches,4December2026\nQueries: AtkinOBrien Some properties1967 pdf442459; Atkin Congruences1968 computers pages8 19; Newman1958 c13n tau13 pdf; arxiv partition Hecke powers13 2026(recency365); Newman Modular forms whose coefficients multiplicativeII1962 pdf; exactDOIs1970172 and2033217; arxiv2026 overconvergent modular forms slopes U_p eigencurve(recency365); arxiv2026 Atkin U operator j function congruences primes29 p-adic(recency365);2026 fast power series modular forms exact arithmetic Sturm bound(recency365); Guerzhoy On a conjecture of Atkin2006; Lauder2011 computations overconvergent modular forms pdf; William Stein Theorem9.18Sturm; Atkin Congruence Hecke operators1969. The directly relevant new source2606.14020 was fully read and qualified after proof checking.2601.12157 remained an abstract-level adjacent lead;2602.09135 remained metadata-only. Lauder and Stein primary sources supplied the exact algorithm and certification bounds. No absence-of-newer-work theorem is inferred from these searches.\n')
print('Recorded modular source, field and check decisions.')
