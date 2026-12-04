"""Manually authored after full raw reading; append once only."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def ap(n,rs):
 with (R/'records'/n).open('a') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rs)
ap('SOURCES_READ_DOCUMENTS.tsv',[[
 'sec:representations','Cote91 scans090 and088; cote58 scan063, all3 full raw leaves reread French beside English before writing. Scan090 Lie portion is in sec:groups; the exercise context is treated as finite-dimensional, and the final Rp assertion on58 has missing definition/continuation.',
 'Milne2013LAG pp49–54 full displayed text read; used Proposition5.17 p51 and Theorem5.20(b) pp52–53, not the unrelated converse5.20(a) or Aside5.23. Fontaine1971 pp121–122 introduction,140–144 full section2,178–180 section8 read; used split-over-centers definition p142 and character criterion Proposition2.1 p144, not the full later Rp classification. Serre1955 complete7 mathematical pages107–113 read, formulas107–112 also visually checked. Swan1960 Theorem4.1(c) read in published1964 Russian translation: primary MathNet PDF text §§3–4 pp9–14 and projection formula §1 pp3–6; Theorem4.1 statement and full rational induction proof read; corrupted OCR counts reconstructed by explicit induction formula. Original English PDF and downloadable translation PDF unavailable; honest web-extraction snapshot checksum recorded, not a purported PDF checksum.'
]])
ap('LITERATURE_READ_DOCUMENTS.tsv',[
 ['Milne, J. S. (2013). Lie algebras, algebraic groups, and Lie groups.','Proposition5.17 p51 invariant Casimir; Theorem5.20(b) pp52–53 complete reducibility proof.','sec:representations','Official PDF WEB_SOURCES_DOCUMENTS/Milne2013LAG.pdf, hash DOCUMENTS_FETCHED; pp49–54 read; only specified assertions used.'],
 ['Fontaine, J.-M. (1971). Sur la decomposition des algebres de groupes. Annales scientifiques ENS4(1),121–180.','Section2.2 p142 decomposed means matrix algebras over commutative centers; Proposition2.1 p144 Schur-index divisibility criterion.','sec:representations','https://www.imo.universite-paris-saclay.fr/~fontaine/decomposition.pdf; full pp140–144 read; introduction121–122 and section8 pp178–180 also read. DOI10.24033/asens.1208 verified on Numdam.'],
 ['Serre, J.-P. (1956). Le theoreme de Brauer sur les caracteres. Seminaire Bourbaki3, expose111,107–113 (February1955).','Theorems3–5 pp111–112 integral induction and cyclotomic splitting; positivity argument for an honest character in a virtual representation lattice.','sec:representations','https://www.numdam.org/item/SB_1954-1956__3__107_0.pdf; all7 mathematical pages read, displayed formulas107–112 visually rechecked.'],
 ['Swan, R. G. (1960). Induced representations and projective modules. Annals of Mathematics71(3),552–578.','Theorem4.1(c), rational hyperelementary induction; Proposition4.1 and Lemmas4.2–4.5 rational generator classes, extensions and congruence proof.','sec:representations','Published Russian translation by B.B.Venkov, Matematika8(1),1964,pp3–28; relevant §§3–4 pp9–14 and §1 projection formula read in primary MathNet PDF text at https://www.mathnet.ru/eng/mat292. Full English original not obtained; cached primary web extraction and access-response HTML distinguished in fetch ledger.']
])
ap('FIELD_READ_DOCUMENTS.tsv',[
 ['Milne2013LAG Casimir/Weyl portions','2013-05-05','Authored primary lecture notes; exact used proof portions checked','Included','sec:representations','Read49–54; use only5.17 and5.20(b); no blanket endorsement of nearby unrelated claims.'],
 ['Fontaine1971 group-algebra decomposition','1971','Published journal article; used definitions and proof portions read','Included','sec:representations','Section2 pp140–144 checked; decomposition is over centers, with Schur indices. Introduction gives later Rp context but its fullclassification not relied on.'],
 ['Serre1955 Bourbaki Brauer proof','1955-02; collected1956','Published primary exposition; complete mathematical text read','Included','sec:representations','Full107–113 read; integral induction and honest-versus-virtual positivity step checked.'],
 ['Swan1960 hyperelementary induction','1960; translation1964','Published article; relevant proof read in published primary translation','Included','sec:representations','Theorem4.1(c) exact rational statement and proof read through MathNet; all coefficient/count steps recomputed, with commuting condition explicit in mod-q character congruence.'],
 ['Serre1960 Sur la rationalite des representations d Artin','1960','Published article; full source not recovered','Excluded','Missing Rp application on58:063 is left as a source boundary; Fontaine1971 supplies only the stated context.','JSTOR attempted but supplied access HTML rather than PDF. No proof or conclusion attributed to unread source.']
])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
cs=[
 ('W:REP:adjunction','raw and primary proof reading','Contraction/coevaluation give Hom(M1,M2 tensorN)=Hom(M1 tensorN*,M2). Simplicity gives injection on left and quotient on right; splitting under semisimple finite char0 uses Weyl5.20(b).'),
 ('W:REP:reciprocity-counterexample','used and rechecked exact computation','Affine[h,e]=e,N hdiag1,0 eE12,M1=k1,M2=k0: M1 embedsN, whereas onM1 tensorN* hdiag0,1 e−E21 jointkernelzero; quotientf1→1,f2→0 exists.'),
 ('W:REP:base-change','independent argument under explicit finite-dimensional hypothesis','Finite image algebraA on nonisomorphic simples is semisimple because its radical kills faithful semisimple sum; centralidempotent separates types after arbitrary fieldextension. No infinite-dimensional or absolute-simplicity claim.'),
 ('W:REP:tensor-detection','raw formula and PBW highest-symbol check','For degree s modulo identity-factor tensors, action is s! averagedtopPBWsymbol. sl(V) injectsEnd(V)/kI because char0; lowerdegreesvanish. z=h²−1 killsstandardk² but on tensor square eigenvalues3,−1,−1,3 and topclass2h tensorh.'),
 ('W:REP:dual-basis','raw correction and independent exact computation','j(v)=beta(v,−); xprime=j inverse dualbasis requiresbeta(xprime_i,x_j)=delta. One-dimensional basisrescaling a yields a timesa inverse, notbasisdependent a. Casimirtraceformsl2 gives h²/2+ef+fe acting3/2I.'),
 ('W:REP:universal-trace','independent cyclic-generator argument','Ad-invariance meansell(xu)=ell(ux); movingmonomialgenerators yieldsell(ab)=ell(ba). [U,U]islinearspan notideal. Matrixunitcommutators spantracezero, abelianUallfunctionals invariant.'),
 ('W:REP:Schur-criterion','primary proof reading and exact examples','Fontaine2.2/2.1 distinguishesmatrixalgebrasovercenters. SimpleEcharacters haveorbitmultiplicitym withm²dimdivision; divisibilityplusnonnegativityturnsvirtualhonestcharacterintoactualmodule. Q[C3]=Q timesQzeta3 splitovercenters; R[Q8]=R⁴ timesH withSchurindex2.'),
 ('W:REP:Witt-induction','primary proof reading and independent coefficient/count reconstruction','Swan4.1(c):cyclicu_C=|C|ongenerators virtualrational; Indvalue|N_G(C)|. SylowqnormalizerP extendscyclotomicmodules toCP; Indextensionvalue[N:P]prime-to-q. Rationalcommutingp-partcongruence constructs f_q≡1; product(1−f_q)^v_qN=Nf, Artinstep andidealforce1.'),
 ('W:REP:realizability-induction','raw and primary proof reconstruction','Multiply unitinductionidentitybyE-valuedhonestchi andprojectionformula. Hyperelementarysplitcentersmakesrestrictionsrealizable; integratedlatticeandSchurpositivitygiveactualGmodule. S3 signedexample(3,1,0)−(2,0,−1)=(1,1,1)overQzeta3.'),
 ('W:REP:Rp-boundary','source boundary verification','58:063finalRp definitionandcontinuingproofnotinsuppliedleaf; Fontainelaternormalpgroup/cyclicprime-to-pcontextisexplicitcomparisononly, notanassertedreconstructionofmissingtext.')
]
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o]for i,t,o in cs])
ap('SEARCH_DOCUMENTS.tsv',[[
 '2026-12-04','RD36;RD37;RD38;RD58','primary follow-up; newest family searches already recorded','Swan1960 Theorem4.1 hyperelementary rational induction; Fontaine decomposition group algebras; Serre Brauer1955','Primary Swan translation, Fontaine1971 and complete Serre1955 source recovered; Schur-index and signed-induction proof checked.','Included exact portions in sec:representations; unread Serre1960 Rp application excluded.'
]])
p=R/'records'/'FLAGS_58.tsv'
with p.open() as f:rows=list(csv.reader(f,delimiter='\t'))
confidence={'58_scan010.tex':'sure','58_scan006.tex':'likely','58_scan008.tex':'sure','58_scan016.tex':'sure','58_scan018.tex':'possible','58_scan063.tex':'sure'}
for row in rows[1:]:row[-1]=confidence[row[1]]
with p.open('w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=R/'records'/'READING_58.tsv'
with p.open() as f:rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
 if row[1]=='58_scan063.tex':
  row[2]='Uses signed rational hyperelementary induction and a character-realizability criterion to reduce decomposition of a finite group algebra to special subgroups; begins a separate local-field application with missing Rp context.'
  row[3]='For characteristic-zero E, if E[H] is a product of matrix algebras over commutative centers for every q-hyperelementary H, then E[G] has the same property. Unit character is a signed integral sum of inductions; the Schur-index multiplicity lattice converts a virtual honest character into an E-module. The final Rp assertion lacks its defining context and continuation.'
  row[4]='sec:representations'
with p.open('w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
for cote,txt in [('58','The representation section now recovers the classical meaning of decomposed from Fontaine1971 section2: matrix factors over their centers, not necessarily over E. It explains the full signed induction and Schur-multiplicity argument of063. The final Rp application remains a source boundary, not a theorem proved by this fragment.'),('91','The representation section supplies the complete finite-dimensional adjunction counterexample, base-change central-idempotent separation, PBW tensor-detection proof and h²−1 example, corrected pairing-dual basis and Casimir normalization, and universal trace quotient. All090/088 reread before writing.')]:
 with (R/'READING'/f'{cote}.md').open('a') as f:f.write('\n\n### Writing-stage verification: representations\n\n'+txt+'\n')
