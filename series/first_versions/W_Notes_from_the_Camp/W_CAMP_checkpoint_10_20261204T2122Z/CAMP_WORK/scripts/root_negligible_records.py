#!/usr/bin/env python3
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records';S='sec:negligible-cohomology'
def add(n,rows):
    with (R/n).open() as f:z=list(csv.reader(f,delimiter='\t'))
    keys={x[0] for x in rows}
    with (R/n).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows([z[0]]+[x for x in z[1:] if x[0] not in keys]+rows)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Gherman,M., and Merkurjev,A. (2022). Negligible degree two cohomology of finite groups. Journal of Algebra611,82–93.',
 'Authorpp1–4 read; Proposition2.1/Corollary2.2 p3 fully read generic-torsor criterion in all degrees and arbitrary modules; Proposition2.3/Corollary2.4 p4. Later degree-two coefficient classification not used.',
 S,'https://www.math.ucla.edu/~merkurev/papers/negligible3.pdf; SHA2fecf5a127b4d00bc30f3e1ef7f8826148b03d74ea6f6daf781b9611b832e532.'],
['Gherman,M., and Merkurjev,A. (2024). Krull dimension of the negligible quotient in mod p cohomology of a finite group. JPAA228(3),107489.',
 'Complete8page April2023author version read; Theorems2.2/3.3 pp3–4 and4.1/4.3 pp4–7, Laurent-residue normal forms. Finite-generation uniformity supplied by the generic test. Printed finite normal-form range typo not propagated.',
 S,'https://www.math.ucla.edu/~merkurev/papers/negligible.pdf; SHAc4ff80583ee106332e60098e05dd324c27d92340fb3138bdc9a893f988c4ae57; DOI10.1016/j.jpaa.2023.107489.'],
['Merkurjev,A., and Scavia,F. (2026). The lifting problem for Galois representations. Mathematische Annalen394(2),29.',
 'Complete38page author version read; Theorem1.1 Sections3–6 pp10–35; Theorem7.1 pp35–36; arbitrary-field Witt/Frobenius twist, flag lifting and full centralizer/double-coset negative proof.',
 S,'https://www.math.ucla.edu/~merkurev/papers/Negligible5.pdf; SHA1c49046a9eca7e3fe586bfed37e95e6918a402d332d67e60d5dbbd50c5df17b0; DOI10.1007/s00208-026-03351-6; published13February2026. Distinct from JAMS paper, not a revision of it.'],
['Scavia,F. (2026, November12). The lifting problem for Galois representations of global fields.',
 'Complete26pages read, all proofs. Theorems1.2/1.3/1.5,Corollary1.6, universal obstructionProposition3.3 pp11–12, canonical liftLemma3.1 p10, Poitou–TateProposition5.2 pp17–18, odd-p constructionSection6 pp19–24.',
 S,'https://arxiv.org/pdf/2611.17255v1; SHA6d65d503dc1e30c4aaa2d37fecd4aaac99823c39af9732ca1895af1a17915370; source datedOctober, postedNovember12. Unrefereed claim; no full formalization claimed.'],
['Khare,C.B., and Merkurjev,A. (2026). A lifting property for finite groups. PAMS154(10),4141–4147.',
 'Complete7page author version read. Lemmas2.2–2.4, Corollaries3.2/3.4 andPropositions4.1/5.1 used for corrected classification; Proposition4.2 quaternion exclusion contradicted by ScaviaNovember theorem, not used as true.',
 S,'https://www.math.ucla.edu/~merkurev/papers/lifting.pdf; SHAffa371a360d0708a0ba99bb6aa7094fb5145af01f7f938eddf46139479035bed; DOI10.1090/proc/17737. PublishedJune12 online, Octoberissue; corrected version not inspected.'],
['Touzé,A., and van der Kallen,W. (2010). Bifunctor cohomology and cohomological finite generation for reductive groups. Duke MathJ151,251–278.',
 'Printedpp268–269 read completely; Theorem5.1 andRemark5.2 identify nonzero one-dimensional rational degree-two cohomology and Witt class. Other bifunctor finite-generation proofs not used or claimed read.',
 S,'https://webspace.science.uu.nl/~kalle101/TvdK.pdf; SHA1e75a7bbbb5ebbfb5cb947970d4793d50e78ab271f5e041c8ea729675daca4a3.']
])
add('FIELD_ROOT.tsv',[
['Merkurjev–Scavia JAMS39','2026-01-01','Published after refereeing; complete author proof read','Include transfer description and odd-p nonlifting',S,'All21pages read; pp13–19 reread4December. Stabilizer-divisor proof, exact roots hypothesis, torus weights and generic rational field construction checked.'],
['MerkurjevScavia2501.18906','2026-02-13','Published after refereeing in MathAnn394article29; author version fully read','Include all-field lifting classification',S,'All38pages read. Positive Kummer flags, odd-p scalar extension, two-dimensional Klein obstruction, five-dimensional centralizer cases and double-coset proof checked; harmless scalar/character slips recorded separately and avoided.'],
['Scavia2611.17255v1','2026-11-12','Unrefereed preprint; entire26pages read and proof checked here','Include global characteristic-two lifting, odd-p local/global counterexamples and quaternion correction',S,'All proofs followed, external rational-cohomology input read atTouzé–van derKallenRemark5.2, classical duality inputs identified. Author says current proofs obtained withoutAI; AI proofreading/exposition help acknowledged.'],
['KhareMerkurjev2601.23089v1','2026-01-30','Published paper; inspected earlier author version contains a contradicted quaternion claim','Use surviving elementary inputs and explain precise later correction',S,'Entire7pages read; originalProp4.2 not accepted. ScaviaNov12 supplies independent positive proof and correctedSylow classification. No claim to inspect a corrected publisher revision.'],
['GhermanMerkurjevKrull2024','2024-03-01','Published after refereeing; all8author pages read','Include exact elementary-abelian negligible ideals and quotient dimensions',S,'Normal forms and Laurent-residue independence read; uniform nilpotence phrasing repaired via generic criterion; finite spanning-range typo isolated.'],
['Gherman–Moss2611.08942v1','2026-11-06','Unrefereed preprint; pp1–15 read and exact threshold defects found','Exclude printed universal numerical thresholds from book reliance',S,'Theorem4.3 fails forC2,F2,Q; weighted-degree argument does not justifyunweightedbound; Theorem5.1 fails forrank2level2 with exactthreshold4. Detailed NEW_FINDINGS checks reserved outside monograph.']
])
add('CHECK_EVENTS_ROOT.tsv',[
['NEGLIGIBLE-CLASSICAL','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Raw119300FR/EN reread; cubicKummeridentity and rank2degree3line matrix computed. Generic test/GhermanMerkurjev normal-form proofs read. Arbitrarymodule odd-order highdegree assertion kept distinct from trivialmodp ring statements.'],
['NEGLIGIBLE-TRANSFER-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All21JAMSauthor pages read; roots e(A)e(G), constantdivisibility, divisorstabilizers/transgression, torusweights andnorms checked. Nonsplit finitegroup extension not confused with nonnegligible class.'],
['NEGLIGIBLE-ALLFIELD-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All38MathAnnauthor pages read. Frobenius twist, fieldquantifiers, completeflag lift, oddp extension, k>F2Klein norms and F2dim5Jordan/doublecoset proofs checked. ScalarI inunipotentcentralizers omitted byprintedlemmas is handledseparatelybyLemma6.5; characterbasis normalization chosen consistently.'],
['NEGLIGIBLE-GLOBAL-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','CompleteScavia26pages read. UniversalWittclass viaalpha2, canonicalextensionlift, localTateduality/PoitouTateannihilation, finitefielddescent andsquare-zeroextension reduction checked. Oddp d2=0construction, trace0/2, norm-character approximation andBrauer reciprocity followed; p3 sixdimensionalexamplecomputed. Preprintclaimretained.'],
['NEGLIGIBLE-QUATERNION-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','ScaviaSections3–4full; fourperiodicTateduality kills quadraticobstruction, Sylowrescorclassification andsubgroupobstructions read. KhareMerkurjev oldProp4.2 explicitlysuperseded bynewclaim, noassumptionofpublishercorrection.'],
['NF-NEG-1-2-3','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','refuted, with refined statement ids NF-NEG-1 NF-NEG-2 NF-NEG-3','Version2611.08942v1 exactclaims counterchecked in audit/NEGLIGIBLE_NEW_FINDINGS_DRAFT.md; separate original observations, independent second-reader audit requested.']
])
add('RESULTS_ROOT.tsv',[
['EXTERNAL-NEGLIGIBLE-TRANSFERS-2026','With primitive roots of order e(G)e(A), negligible H2(G,A) is generated by corestrictions of fixed-vector cup integral-character classes.','Proved in refereed publication; entire inspected author proof checked.','Galois representations modulo p that do not lift modulo p squared','JAMS39(2026),73–94; arXiv2410.12560','Theorem1.3',S,'Generic torsor transgression and affine-space divisor orbits turn all obstruction classes into stabilizer transfers; Kummer roots make each generator negligible.'],
['EXTERNAL-ALLFIELD-LIFTING-2026','All representations over every extension of F lift to W2(k) exactly in equal characteristic, dimension≤2, or k=F2 and dimension≤4.','Proved in refereed publication; complete author proof read and checked.','The lifting problem for Galois representations','MathAnn394(2026),29; arXiv2501.18906','Theorem1.1',S,'Kummer flags prove the positive range; transfer generation and carefully chosen Klein restrictions detect the negative obstruction.'],
['EXTERNAL-GLOBAL-LIFTING-2026','Global-field Galois groups lift in characteristic2 through square-zero rings; for oddp and mu_p2 notcontainedin F(mu_p), a2mp-dimensional representation liftsintegrallyeverywherelocallybutnotmodp2globally.','Claimed; complete26page preprint proof read and checked; no refereeing verified.','The lifting problem for Galois representations of global fields','arXiv2611.17255v1','Theorems1.2 and1.3',S,'QuadraticWittobstruction has canonical extension lifts annihilating PoitouTatepairings; oddp extensiontrace0/2 forces impossible single-place Brauerinvariant.'],
['EXTERNAL-QUATERNION-LIFTING-2026','Finite liftable groups have order2^r or3*2^r and cyclic or generalized-quaternion Sylow2subgroups.','Claimed; full relevant preprint proofs checked; corrects inspected earlier exclusion ofQ8.','The lifting problem for Galois representations of global fields','arXiv2611.17255v1','Theorem1.5 andCorollary1.6',S,'FourperiodicTateduality forces universalquadraticobstructionzero forquaternions; elementary forbiddensubgroups andSylow restriction/corestriction giveclassification.']
])
with (R/'IDEAS_ROOT.tsv').open() as f:z=list(csv.reader(f,delimiter='\t'))
for row in z[1:]:
    if row[0]=='W-R52':
        row[1]='119/300;119/301–302 are public seminar lists treated insec:documents'
        row[3]='Universal and relative negligible ideals, generic tests, transfer generation, all-field lifting, and November global/quaternion lifting claims are distinguished and proved through their key constructions.'
        row[4]='Compute x²y+xy² and all rank2degree3restrictions; derive transvection and Klein lifting contradictions; work the six-dimensional p3 odd-global construction and its twelve-dimensional induction toQ.'
with (R/'IDEAS_ROOT.tsv').open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(z)
with (P/'FETCHED_SOURCES.tsv').open() as f:z=list(csv.reader(f,delimiter='\t'))
for row in z[1:]:
    if row[5]=='Merkurjev_Scavia_Lifting_2026.pdf':
        row[0]='Merkurjev and Scavia (2026), The lifting problem for Galois representations, MathAnn394article29; distinct from JAMS nonlifting paper'
        row[6]='Complete38page author version read; all-field classificationTheorem1.1 and splittingTheorem7.1'
with (P/'FETCHED_SOURCES.tsv').open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:f.write('\n##20:57–21:13UTC,4December2026: negligible cohomology and lifting\nRaw119300FR/EN all reread,119302FR/EN all read as publicnotice. GhermanMerkurjev2022pp1–4all; GM2024all8pages; MSJAMS2026all21previously,pp13–19allreread; MSMathAnn2026all38pages(theNegligible5 file is a different work, not a revision of JAMS); Scavia2611.17255all26pages including references/credits; KhareMerkurjev2026all7pages; TouzéVanderKallen2010pp268–269all. GhermanMoss2611.08942pp1–15all,10–15reread; laterpagesunreadunused. BroadcombinedoutputtruncatedGMp4, subsequentlyp4readalone; no claim basedonmissingoutput. Source spelling/centralizer scalar/character-basis slips inMS normalized in exposition; no new theorem attributedtoourbook.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:f.write('\n##4December2026: negligible/lifting refresh\nQueries:negligible cohomology2026; GhermanMerkurjev negligiblequotient; MerkurjevScavia lifting2026; Scavia globalfieldsNovember2026; finitegroupliftingquaternioncorrection; Touzévan derKallenWittclassRemark5.2. Primaryauthorpages,publisher metadata andarXivfoundtwo distinctpublishedMS papers, ScaviaNov12currentpreprint andearlierKhareMerkurjevquaternionexclusion. All relied-onnewproofs read. Novemberthresholdpaper excludedafterversion-specificcounterchecks; not presentedasrefereedtheorem.\n')
print('Recorded negligible-cohomology section, four result records and six check events.')
