#!/usr/bin/env python3
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def add(n,rows):
    with (R/n).open() as f:z=list(csv.reader(f,delimiter='\t'))
    keys={x[0] for x in rows}
    with (R/n).open('w',newline='') as f:
        csv.writer(f,delimiter='\t').writerows([z[0]]+[x for x in z[1:] if x[0] not in keys]+rows)
S='sec:exceptional-invariants'
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Serre,J.-P. (1995). Cohomologie galoisienne: progrès et problèmes. Astérisque227,229–257.',
 'Theorem9/Section8.2 pp247–248; Sections9.1–9.4 pp249–251; all Sections8–9 pp247–252 read. Section2 restriction and twisting discussion read separately.',
 S,'https://www.numdam.org/item/SB_1993-1994__36__229_0.pdf; SHA31272048a4914b2d1a808ba8ce4caa313e533347f981eda427bc18442a01cc4b. Mathematical symbols missing in text layer compared with supplied public-report formulas and modern GPR source.'],
['Baek,S., Neher,E., and Zainoulline,K. (2012). Basic polynomial invariants, fundamental representations and the Chern class map. Documenta Mathematica17,135–150.',
 'Section4 pp141–142 completely read: normalized linear Dynkin index and half-sum of squared weights; Theorem4.4 proof. OpeningSection5 p143 also read; not used for higher exponent claims.',
 S,'https://ems.press/content/serial-article-files/26143?nt=1; DOI10.4171/DM/363; SHA in FETCHED_SOURCES.tsv.'],
['Garibaldi,S., Petersson,H.P., and Racine,M.L. (2024). Albert algebras over commutative rings.',
 'Section41 pp429–440 completely read: off-diagonal form, idempotent norm class, Lemmas41.15/41.18/41.20, Theorem41.21/Corollary41.24 and nilpotent criterion41.26. January19,2026 author draft agrees item numbering. April28,2026 errata pp1–4 read.',
 S,'https://www.garibaldibros.com/linked-files/GPR-draft.pdf; SHAe1077da44b0029b811dd6f0b21ce4e4b06f41598a383ff4956d4b661dc51c49c; PDF447–458. Errata https://www.garibaldibros.com/linked-files/GPR-errata-addenda.pdf; no correction to the usedSection41 claims.'],
['Rost,M. (1991). A (mod3) invariant for exceptional Jordan algebras. C.R.Acad.Sci.Paris313,823–827.',
 'Complete five-page author-hosted version read; Section3 theorem and Lemmas1–2 pp4–5: relative invariant, norm-variety Brauer injectivity, residue vanishing, generic pair and specialization. The source explicitly gives a proof sketch.',
 S,'https://www.math.uni-bielefeld.de/~rost/data/mod3inv.pdf; SHAb00e17d2166334a592f6a38ef3db70c31e9b9f10c5d74714b97bc2f7ccef28c8. Author page notes possible slight difference from printed original.'],
['Rost,M. (2002, October5 revision). On the classification of Albert algebras.',
 'Complete9pages read; Corollary4 p8 gives isomorphism after separate prime-to3 and degree-dividing3 extensions. Main proof uses elementary regular orders, polynomial norm representation and cubic-symbol changes; does not prove full invariant classification.',
 S,'https://www.math.uni-bielefeld.de/~rost/data/albert.pdf; SHA30322f53154a065cdcdbd8e1360cc3cb94a0bbe167d7619a06a1a0098f89fbb4; preliminary unpublished text, not the1991 invariant paper.'],
['Garibaldi,S. (2016). E8, the most exceptional group. Bulletin of the AMS53,643–671.',
 'Manuscriptpp14–20 completely read: Example7.3 Hasse classification; Rost and Semenov invariants; Section10 spin index30 and Killing-form difference; torsion index p20.',
 S,'https://www.garibaldibros.com/linked-files/e8.pdf; SHAa427a0001c13a53edca822db17ad6ba62d1c84491c3a8100ac415fd46f0b598b. Example10.1 misprints−248 as the compact-minus-split signature; arithmetic gives−256 and is used in the book.'],
['Garibaldi,S., and Semenov,N. (2010). Degree5 invariant of E8. IMRN2010(19),3746–3762.',
 'Author manuscriptpp1–6 completely read: Theorem3.10 full proof, Corollary3.13/Remark3.14 equal Killing forms with different degree5 invariant. The motivic construction itself is an identified external classical input.',
 S,'https://www.garibaldibros.com/linked-files/deg59.pdf; SHAf1d6070e8dc26b1f227ac0aa99e9df6c2e4ce45f309179378cfe9f7a52bc0fb5; DOI10.1093/imrn/rnq018 publication verified.'],
['Petersson,H.P., and Thakur,M. (2026). Homogeneous Freudenthal algebras and the first Tits construction.',
 'Allpp1–19 read; Theorem4.1 pp10–11 and Corollary6.5(b) pp18–19 with all intermediate proofs used; Proposition5.7,Example5.14,Proposition6.1. Later valuation sections not used.',
 S,'https://arxiv.org/pdf/2603.17649v1; March18,2026; SHA62c428b580f26adfb65b6ce048c9df35b463cccd9baa55561ee8a4c55bf3f284. Claim unrefereed; external cyclic-isotope and norm-similarity extension inputs explicit.'],
['Ofek,D., Reichstein,Z., and Scavia,F. (2026). Finite abelian subgroups of algebraic groups.',
 'Complete29pages read, including all proofs inSections2–7. Theorems1.2/1.3/1.5, Proposition5.2, Lemma5.3, Section6Table/Remark6.3 and Section7 depth computations. Section8 also read but not used for a new genus-one claim.',
 S,'https://arxiv.org/pdf/2608.01595v1; August3,2026; SHA690dd0b2b923b61531c8929f22afa14fe33aa0653663b10dffc130090306e9ac. Characteristic-zero reductive case stated, avoiding the paper-specific good-characteristic definition.'],
['Gille,P., and Parimala,R. (2024; accepted2026). Local-global principle for torsors over semiglobal fields.',
 'Section6.1 pp15–16 completely read for precise restriction-versus-kernel distinction and known cases; firstpage/version verified. No local-global theorem used.',
 S,'https://arxiv.org/pdf/2406.17355v2; November4,2024 version; journal acceptance verified on author page and publisher metadata, issue dateDecember15,2026 is future relative to book date.']
])
add('FIELD_ROOT.tsv',[
['arXiv2603.17649v1','2026-03-18','Unrefereed preprint; selected complete proofs read and checked here','Include first-Tits and strict-homogeneity claims',S,'Readpp1–19; checked isotope normalization, extension-theorem input, cyclic-isotope input, generic polynomial degree contradiction and odd-degree descent. Later valuation classifications excluded.'],
['arXiv2608.01595v1','2026-08-03','Unrefereed preprint; complete29pages read and proof checked here','Include index-realization and E8 Laurent-field torsion-index claims',S,'All finite subgroup/valuation/toral-product arguments read; classical maximal-finite-abelian classification identified as input. Lcm60 separated from ordinary2880 and individualindex≤12.'],
['arXiv2609.27550v1','2026-09-23','Unrefereed preprint; firstpage and abstract read only','Exclude integral Albert-order counting theorem',S,'Definite integral orders and finite configurations are a separate classification problem from field torsors. No count or proof reliance in book.'],
['RostAlbert2002','2002-10-05','Preliminary unpublished text; complete9pages read','Include explicitly partial classification statement',S,'Corollary4 distinguishes two separate scalar extensions from an isomorphism overk; not misidentified as1991 invariant construction.'],
['GPR2024-and-2026errata','2026-04-28','Published book; author errata inspected','Include reduced Albert classification and exact trace formulas',S,'ReadcompleteSection41pp429–440 and errata1–4; author draftJanuary19 used; no source is redistributed.'],
['GilleParimala2406.17355v2','2026-12-04','Accepted JournalofAlgebra paper; inspected preprint datedNovember4,2024','Use onlySection6.1 account of Serre question',S,'Primary author page confirms acceptance; publisher futureissueDecember15 not treated as an event already elapsed. Source proof outside scope not claimed read.'],
['ChernousovLifschitzPianzolaF4draft2022','2022-09-14','Primary author draft retrieved; introduction/theorem statement only inspected','Exclude additional first-Tits classification and maximal-tori theorem',S,'No proof reliance; selected modern GPR and PT sources suffice. Full34page draft was not read.']
])
add('CHECK_EVENTS_ROOT.tsv',[
['EXCEPTIONAL-G2','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','computation or formal certificate','Recomputed octonion norm, iterated-residue example, indexformula and every residue pair mod8. R36_G2_PARITY.txt records full polynomial-function period certificate mod32. Raw119292–295 FR/EN reread.'],
['EXCEPTIONAL-ALBERT-CLASSICAL','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','GPRSection41 completeused proof read; three real trace signatures, Pfister divisibility, reduced/division distinction and first-Tits triple symbol recalculated. Rost1991 all5pages and Rost2002 all9read with proof-sketch/preliminary scope retained.'],
['EXCEPTIONAL-HOMOGENEITY-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','PTpp1–19 read; polynomial-degree proof, reducedcase, separablecubic extension and oddSpringer descent checked. Theorem4.1 extension and cyclic-isotope external inputs identified. No failure found in used claims; unrefereed status retained.'],
['EXCEPTIONAL-E8','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Spinindex30/Rostorder60 comparison,3^rHasse examples, compact signaturedifference−256, domainker15r and full GaribaldiSemenov3.10coefficient-elimination proof checked. Motivic existence theorem used as classical background.'],
['EXCEPTIONAL-SPLITTING-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Entire ORS29pages read; fixed-point specialization, loop finiteAb reduction, coprimetoral-product realization, sevenfiniteAbcase proofs and Levi bounds followed. Index2 worked connectedtorsor and lcm4,3,5=60 checked; ordinarytorsionindex kept separate.']
])
add('RESULTS_ROOT.tsv',[
['EXTERNAL-ALBERT-HOMOGENEITY-2026','An Albert algebra is strictly homogeneous iff it is a first Tits construction; for division algebras first-Tits-at-every-separable-cubic-subfield characterizes first Tits.','Claimed; complete selected source proofs read and checked here; no refereeing verified.','Homogeneous Freudenthal algebras and the first Tits construction','arXiv2603.17649v1','Theorem4.1 andCorollary6.5(b)',S,'Norm similarities at cubic subfields force homogeneity and a cyclic presentation; strict homogeneity overk(s,t) forces a split coordinate octonion norm by degree parity.'],
['EXTERNAL-E8-SPLITTING-2026','Over iterated Laurent series over an algebraically closed characteristiczero field, reductive torsors have a splitting field of degree equal to their index; lcmofE8indices is60.','Claimed; complete29page source read and checked here; no refereeing verified.','Finite abelian subgroups of algebraic groups','arXiv2608.01595v1','Theorems1.3 and1.5',S,'Valuation fixed-point specialization identifies indices with finiteAbtoral depths; coprime toral products attain thegcd, and finiteE8classification computes thelcm.']
])
with (R/'IDEAS_ROOT.tsv').open() as f:z=list(csv.reader(f,delimiter='\t'))
for row in z[1:]:
    if row[0]=='W-R48':row[1]='119/293–295,301(public seminar programme only);119/300 treated insec:negligible-cohomology'
with (R/'IDEAS_ROOT.tsv').open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:f.write('\n##20:40–20:55UTC,4December2026: exceptional invariants\nRaw119/292–295,300–301 FR/EN read immediately before drafting;119/293 EN reread atformula check. PT2603.17649 pp1–19 all; ORS2608.01595 all29; GPRdraftSection41 pp429–440 all; GPRerrataApril28pp1–4 all; Serre1995 §§8–9 pp247–252 all, Section2 earlier; Rostactual1991 all5pages; Rostpreliminary2002 all9; BaekNeherZainoullineSection4pp141–142 full+opening143; Etingofpp99/145fulladditional; GaribaldiE8pp14–20 all; GaribaldiSemenovpp1–6all; GilleParimala2406.17355v2 firstpage andSection6.1pp15–16 all. Hohn2026 firstpageonlyexclude. Output once truncated broad errata filter; only exact errata1–4 subsequently reread are recorded as fully read. No unrestrictedsource scope inferred from downloads.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:f.write('\n##4December2026: exceptional groups refresh\nQueries:exceptional cohomological invariants2026; Albert homogeneous firstTits2026; E8splittingdegrees2026; G2Dynkin highestweightindex; Rost1991mod3; SerreinjectivityF4E8prime6/30; Albertcohomologicalclassificationcurrent. IncludedPTMarch18/ORSAugust3 asunrefereedclaimsafterfullusedproofreads. ExcludedHohnSeptember23integralordercounts atabstractscope; primaryGilleParimalaacceptedpaper checked toavoid confusing kernel and injectivity. GPRerrataApril28 compared; classicalRostfiles distinguished byactualfirstpage dates. ExactURLs/SHA inFETCHED_SOURCES.\n')
print('Recorded exceptional invariant section sources, two current results and five checks.')
