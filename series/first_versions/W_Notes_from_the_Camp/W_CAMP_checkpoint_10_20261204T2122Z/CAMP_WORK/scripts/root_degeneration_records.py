#!/usr/bin/env python3
"""Root writer's direct degeneration readings and explicit scope records."""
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
 if r[0]=='W-R42':r[1]='119/207,230–231'
write('IDEAS_ROOT.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Illusie,L. (2021). Grothendieck and vanishing cycles. Annales Toulouse30(1),83–115.',
  'Theorems3.1–3.2,4.1,Corollary4.4 andSection4.4: orthogonality, semistable reduction, integral graph monodromy and component cokernel.',
  'sec:degeneration-bridge','https://www.numdam.org/item/10.5802/afst.1667.pdf; originalpp90–101 read, plus introductory83–84 andopening85; SHAe5669fedbc97b874fc7b2ec2230ad8722ff69c0e77dc9aee8bca5f0aaa19d219. Negative variation sign distinguished from positive graph convention.'],
 ['Philip,S. (2026). The local obstruction to semi-stable reduction for abelian varieties. Mathematics Research Reports7,45–58.',
  'Theorem1.2.4 andSections3.1–3.2: finite monodromy characterization and equal-characteristic realization.',
  'sec:degeneration-bridge','https://mrr.centre-mersenne.org/item/10.5802/mrr.26.pdf; all14originalpages read; SHAd5887eb0636ba897c6c4fa5ecf5566717ba287304b159d88df1fe2d05538cef7. Publisher verifiesJune10,2026; longer2024/25 construction sources read separately.'],
 ['Philip,S. (2025). The(p,t,a)-inertial groups as finite monodromy groups.',
  'Theorems2.14,2.22,3.10,4.6,4.8 andCorollary4.9: rational symplectic blocks, group-algebra centres, Honda–Tate realization and integral action.',
  'sec:degeneration-bridge','https://arxiv.org/pdf/2503.21199; retrievedv2Sept12,manuscriptSept15; all29pages read including references. SHAd5012769896b1536a5641679823cb4232417730c023d6300756c4cedebe20ff7. Auxiliary trace normalizations not copied; local Brauer equality interpreted with matrix multiplicities.'],
 ['Philip,S. (2024). Groupes de monodromie finie des variétés abéliennes.',
  'Theorem2.2,2.11,Lemmas2.15/2.26–32,Theorem3.2,Proposition3.5/3.8,Theorem3.9/3.10: compatible admissible filtration, integral lift and positive period lattice.',
  'sec:degeneration-bridge','https://arxiv.org/pdf/2412.11900; retrievedv1Dec16; allSections2–3 pp5–29 read, introduction selected pp1–3. SHA02619974335fe671a46a654fdc8fd89a5866ab9515bb245a2c05f13c62f96477. Section4 quantitative degree applications not read/not used.'],
 ['Mohajer,M. (2026). Semistable1-Motives: Monodromy, Explicit Periods, and Local Duality.',
  'Section3.1 extension complex andTheorem6.1/Proposition6.2: universal monodromy boundary, rank increase and dual period spaces.',
  'sec:degeneration-bridge','https://arxiv.org/pdf/2611.17685v1; pp1–2,5–6,9–12,19–21 and55–56credits/references read. SHA46529c90bb5c545f1ce6d356e8799e43f6d2977e4b66b6c2b5583e6cb62c8159. Complete used proofs read; no whole56page reading claimed; later analytic theory excluded.'],
 ['Besser,A.,Loeffler,D.,andZerbes,S.L. (2016). Finite polynomial cohomology for general varieties. Annales Mathématiques du Québec40,203–220.',
  'Section1.1,Theorems1.1–1.2 in public2014v2: filtered modules, Colmez–Fontaine and Bloch–Kato/Nekovar Ext complex.',
  'sec:degeneration-bridge','https://arxiv.org/pdf/1405.7527v2; firstpageSection1.1 read in full, SHA93a4d9c057fa790dfac27722f4c4c3c952bc0a4a1fe27fac7c3750ccfec3e344. Published numbering differs; no claim to have read entire finite-polynomial theory.']
])
add('FIELD_ROOT.tsv',[
 ['Philip2026doi10.5802/mrr.26','2026-06-10','Published after refereeing','Include finite inertia characterization and equal-characteristic extension','sec:degeneration-bridge','All14pages read; underlying2025all29pages and2024Sections2–3 read. Integral lattice and positive period-data stages included.'],
 ['arXiv2503.21199v2','2025-09-12','Submitted preprint; author page confirms submitted standing','Include full mixed-characteristic representation/construction chain behind2026article','sec:degeneration-bridge','All29pages read; actual retrieved versionSept15header; compatible characteristic polynomials, centre restriction, matrix multiplicities and integral automorphism step distinguished.'],
 ['arXiv2412.11900v1','2024-12-16','Submitted preprint','Include lifting input used by published2026overview','sec:degeneration-bridge','AllSections2–3 pp5–29 read; supersingular parity argument, stable lattice, Breuil–Kisin/Serre–Tate, symmetric torsor and positive period lattice followed; not quantitativeSection4.'],
 ['arXiv2611.17685v1','2026-11-13','Human-authored preprint; ChatGPT-assisted Python and selectedLean checks disclosed','Include general monodromy boundary as claim','sec:degeneration-bridge','FullSection3 andTheorem6.1/Proposition6.2 proofs read; generalfiniteKhyp retained; Hst not substituted for unrestrictedH1. SelectedLean checks not treated as fullpaperformalization.'],
 ['arXiv2608.10742v2','2026-08-20','Preprint; indexedAugustrevision, author site offers olderApril20draft','Exclude additional quantitative curve stability-degree claim','sec:degeneration-bridge','Author primary page lists30page preliminarywork; primaryAprilPDFmetadataread, arXivabstractopen failed. Search index reportsAuguststrongerclaim; no proofread or version conflation. Section includesNovembersemistableboundary andJuneclassification instead.']
])
add('CHECK_EVENTS_ROOT.tsv',[
 ['DEGEN-CLASSICAL','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Illusie orthogonality proof and graph pairing read; Tate root cocycle, n-gon cokernel, logarithmic period untwisting and first-order endomorphism criterion computed.'],
 ['DEGEN-FINITE2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Published2026all14pages; 2025all29pages;2024Sections2–3all read. Rational character blocks, crossed-productcentre, Honda–Tate stage, integral action, admissible filtrations, period torsor and faithfulness traced. Matrix/Brauer and dual-Frobenius normalization slips not reproduced.'],
 ['DEGEN-BOUNDARY2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','MohajerTheorem6.1/Proposition6.2 complete proofs checked: d1d0=0, quotientwell-defined, surjectivityviaExt, finitekernel, Hodgequotient, rankimage and traceadjunction. Qp(1)valuation example computed; arithmetic pairing normalization not silentlyidentified.']
])
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## 19:37–19:49UTC,4December2026: degeneration and monodromy\nRaw119/207230231 reread paired; oldIDEA208209231232 corrected. Illusiepp90–101 selected complete arguments andintroduction83–84andopening85read. Philip2026all14pages and2025all29pages read; original2024Sections2–3 pp5–29 allread after overview proved insufficient for lifting explanation. Mohajer fullSection3 pp9–12 and6.1 pp19–21 plusmetadata/creditsread; onlyTheorem6.1/Prop6.2 used, noentirepaperclaim. BLZ2014v2Section1.1 read, authornumbering retained. Groth1966publisherdownloadreturnedHTMLnotPDF, renamedmetadata; GDZresolver andIIIFmanifest located originalarticleLOG0010, retrievalongoing. Morphismextensionstrand still requires completion before sectionregistration.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,degeneration/currentqueries\nQueries:Philipmonodromy2026/2503.21199;2611.17685;2608.10742;BesserLoefflerZerbesExt;Groth1966homomorphisms abelianschemes. PrimarypublisherJune10dateverified; authorpage lists2025and2024submitted. Augustcurvestabilitysourceconsideredbutversionmismatchandproofunreadsoexcluded. Novemberboundary selectedcompleteproofsreadandinclude. GrothoriginalretrievalpursuedthroughGDZafterSpringermetadataresponse.\n')
print('Recorded degeneration sources; morphism subsection remains to finish.')
