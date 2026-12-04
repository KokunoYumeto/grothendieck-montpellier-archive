#!/usr/bin/env python3
"""Root reader's explicitly authored étale finiteness reading records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(name):
 with (R/name).open() as f:return list(csv.reader(f,delimiter='\t'))
def write(name,rows):
 with (R/name).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows)
def add(name,rows):
 z=read(name);keys={r[0] for r in rows}
 write(name,[z[0]]+[r for r in z[1:] if r[0] not in keys]+rows)
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R40':
  r[1]='119/205–206,228–229'
  r[3]='Étale finite-coefficient and adic finiteness, affine vanishing and Lefschetz lead to proper finite presentation, with precise distinctions among wild, original-boundary and valuation-tame groups.'
  r[4]='Compute infinitely many Artin–Schreier classes on A1, the Kummer Zl lattice of Gm, and the diagonal-translation quotient surface whose original-boundary group is Cp but valuation-tame group is trivial.'
write('IDEAS_ROOT.tsv',z)
z=read('LITERATURE_ROOT_ADDITIONS.tsv')
for r in z[1:]:
 if r[0].startswith('Milne,J.S. (2013).'):
  r[1]+=' Sections15,17–19: finite coefficients, compact supports and adic finiteness; Theorems15.1,17.7,19.1,Propositions18.2–3,19.2.'
  r[2]+=';sec:etale-finiteness'
  r[3]+=' Additional pp105–108,116–121,123–125 read completely; affine vanishing is a named external input where these lectures omit its proof.'
write('LITERATURE_ROOT_ADDITIONS.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Esnault,H.,Shusterman,M.,and Srinivas,V. (2022). Finite presentation of the tame fundamental group. Selecta Mathematica28,37.',
  'Theorems1.1/1.3,Propositions3.4/4.1 and proof1.1: Lubotzky criterion, prime-to-p bounds and p-linear Artin–Schreier/coherent two-curve estimate.',
  'sec:etale-finiteness','https://arxiv.org/pdf/2102.13424v2; pp3–6,9–12,13–16 selected passages read completely; §3.5 proof not used. SHA5591c035525a7720a65a05eb9610f21a0295ab3ba2e9e09c70561b7dc10363ba; journal DOI10.1007/s00029-021-00732-4.'],
 ['Lara,M.,Srinivas,V.,and Stix,J. (2024). Fundamental groups of proper varieties are finitely presented. Comptes Rendus Mathématique362,51–54.',
  'Theorem1.2,Proposition2.2 and Section3: proper descent, generators/relations and twice-applied alteration argument.',
  'sec:etale-finiteness','https://arxiv.org/pdf/2303.11161v2; complete3page deposited source read; published metadata verified at DOI10.5802/crmath.518. SHA2416c0934e12b639e398016a3a7249362e483354b3d08174323bf83ca7e1e921.'],
 ['Noohi,B. (2004). Fundamental groups of algebraic stacks. Journal of the Institute of Mathematics of Jussieu3(1),69–103.',
  'Propositions7.7–8,Theorem7.11 and Sections10–11: FPR covers/coarse quotient, inertia-image stratification and killing by a finite cover.',
  'sec:etale-finiteness','https://arxiv.org/pdf/math/0201021; deposited pp15–17 and22–26 relevant full proof ranges, plus firstpage read; not whole source. SHAe8024516d2e367ba01313e93f2695f05c4223e375f5d25df2d3f9bb8c2d0da69. Cambridge primary publication metadata2004 corrects2026 preprint bibliography2002.'],
 ['Chowdhury,C.,and Modin,L. (2026). Fundamental groups of proper algebraic stacks are finitely presented.',
  'Theorems1.2/3.2 and3.1, with2.5/2.6: finite-inertia proper stacks, coarse spaces, proper descent and finite-index passage.',
  'sec:etale-finiteness','https://arxiv.org/pdf/2609.17255v1; all5pages read. SHA797213e445372608aa38fb49d945ca03ace115e48989bfac215e70ab48f77544. SubmittedSeptember15,manuscriptSeptember16. Bibliographical SGA1/SGA2 confusion not copied.'],
 ['GPT-6 Astra Pro and Claude Opus5.5. (2026). Finite generation of the étale fundamental group of open varieties in characteristic p: Grothendendieck’s original-boundary question.',
  'Theorem1.3 complete Sections3–4 proofs; Propositions5.1/6.1 explicit separating surface and non-finitely-generated kernel. Entire source also read, but later claims not used.',
  'sec:etale-finiteness','https://hexagonmath.org/pdf/2611.01432v2; all12pages read; SHA92a72e084c0d10e3baf66e0ee12313b3c1c068c6a1a356a3834d3e0e8c5efb7a. PublishedNovember30,CC0; no human referee or formal certificate asserted.'],
 ['The Stacks Project Authors. (2026). Étale cohomology, Theorem59.83.10, Tag03SC.',
  'Curve torsion-cohomology dimension, finiteness and algebraically closed base-extension comparison with characteristic restrictions.',
  'sec:etale-finiteness','https://stacks.math.columbia.edu/tag/03SC; entire theorem and reduction proof read; Lemma59.83.9 remains a named upstream input.']
])
add('FIELD_ROOT.tsv',[
 ['arXiv2609.17255v1','2026-09-15','Preprint; complete proof read','Include finite presentation for proper finite-inertia stacks','sec:etale-finiteness','All5pages read and Noohi input proof ranges independently read; coarse space reduction and finite-index extension explained.'],
 ['hexagon2611.01432v2','2026-11-30','Posted on Hexagon without refereeing; GPT-6AstraPro/ClaudeOpus5.5 authorship, contributorFlorisAlderliefste','Include three original-boundary finite-generation cases and two worked examples as claims','sec:etale-finiteness','All12pages read; fixed complete-intersection curve, normal-cover killing of finite inertia, quotient-surface blowup and wreath-product kernel calculation checked. General proper question explicitly open.'],
 ['Lara–Srinivas–Stix2024 DOI10.5802/crmath.518','2024-02-02','Published after refereeing','Include proper-scheme finite presentation','sec:etale-finiteness','Complete3page arXivv2 proof and primary journal publication metadata read; proper descent presentation explained.'],
 ['Esnault–Shusterman–Srinivas2022 DOI10.1007/s00029-021-00732-4','2022','Published after refereeing','Include smooth-projective/good-compactification finite presentation and proof ideas','sec:etale-finiteness','Selected full proof ranges of Theorem1.1,Propositions3.4/4.1 read in v2; prime-to-p Euler and p-linear coherent bounds distinguished.'],
 ['arXiv2608.12601v1','2026-08-12','Preprint; primary abstract and author listing considered','Exclude rigid-space theory from this section and do not claim a proof reading of its algebraic tame input','sec:etale-finiteness','Primary arXiv metadata and Stix author listing verified; the boundary paper cites2.6.1 but its proof was not separately read, so this extension is not relied on.'],
 ['TU Darmstadt Chowdhury seminar2026-10-30','2026-10-30','Public seminar abstract','Use only as a dated lead; theorem cited from arXiv source','sec:etale-finiteness','University page verified; proof read in2609.17255v1, not inferred from announcement.']
])
add('CHECK_EVENTS_ROOT.tsv',[
 ['ET-FIN-1','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Artin–Schreier polynomial leading-degree independence, Gm Kummer inverse limit, discrete-versus-adic distinction and weak Lefschetz vanishing range checked.'],
 ['ET-FIN-2','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','ESS selected complete proofs and LSS entire source read. Rank-linear H2 estimates, two-curve coherent restriction and proper overlap presentation retain their separate hypotheses.'],
 ['ET-FIN-3','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Chowdhury–Modin all5pages and Noohi7/10/11 used proofs read; finite images of inertia killed, not stabilizers. BG/Balpha_p examples and finite-index step checked.'],
 ['ET-FIN-4','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Hexagon2611.01432v2 entire12pages read; all included theorem reductions and both explicit examples checked. Wild inertia under valuation extension and purity remain named classical inputs; no claim to a formal certificate.']
])
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## 19:13–19:31UTC, 4December2026: étale finiteness\nFresh paired raw119/205206228229 read. Chowdhury–Modin complete5pages, Lara–Srinivas–Stix complete3pages, Hexagon2611.01432v2 complete12pages read. Noohi deposited pp15–17 and22–26 all relevant proof ranges read, including coarse FPR descent and inertia-image strata. ESS2102.13424v2 selected pp3–6,9–12,13–16 proofs read; section3.5 not used. Milne2013 additional105–108,116–121,123–125 read. Stacks03SC theorem/reduction read, underlying59.83.9 named not claimed proof-read. Exact bytes/hashes in FETCHED_SOURCES.tsv. Artin–Schreier, Kummer, quotient-surface blowup and wreath-product computations checked. All new preprints retain claim status.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n## 4December2026, étale finiteness update\nQueries: proper étale fundamental group finite presentation2026; Chowdhury Modin proper algebraic stacks; finite generation2611.01432; Noohi algebraic stacks publication; Esnault Shusterman Srinivas tame finite presentation; Achinger Hübner Lara Stix2608.12601. Primary arXiv and author/journal pages verified. Included2024proper theorem, September2026stack claim and November30boundary v2 claim; October30seminar is only a lead. AHLS rigid theorem and its2.6.1 extension not relied on because proof not separately read. Search is not an assertion that no other relevant work exists.\n')
print('Recorded étale finiteness sources, field decisions and checks.')
