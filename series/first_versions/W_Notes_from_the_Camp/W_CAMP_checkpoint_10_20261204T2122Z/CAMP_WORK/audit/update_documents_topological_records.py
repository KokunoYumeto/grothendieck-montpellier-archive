"""Manually authored after full rereading of eight raw leaves; append once."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def ap(n,rs):
 with (R/'records'/n).open('a') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rs)
ap('SOURCES_READ_DOCUMENTS.tsv',[[
 'sec:topological-groups','Cote36 scans066,068,070,072 and cote91 scans096,102,100,098: all8 complete leaves reread French beside English immediately before drafting. Cote36 supplies printed3,7,9,10 only; intervening proof and definitions absent. Left-Haar convention, unimodular quotient hypotheses and counting normalization are explicitly supplied in the exposition. Cote91 historical homomorphism in Proposition24 is interpreted by its proof as open onto its image.',
 'Chabauty1950 complete9 mathematical pages143–151 read; relied common-neighborhood selection argument144–148 and exact Theorem1 scope148, not claiming every later OCR argument independently certified. GelanderLevit2018 introduction781–785, definitions2.1–2.10 pp786–788, full geometric definitions/Propositions3.2–3.6/Remark3.7 pp789–791, and full§11pp821–824 read;822–823 also visually inspected. Used Definition2.7 and cocompactness proof3.5–3.6/Remark3.7. Proposition11.4,Lemma11.5 andRemark11.6 are excluded in printed scope following independently checked compact-product counterexample. Mainlocalrigidityproofs not read/not relied.'
]])
ap('LITERATURE_READ_DOCUMENTS.tsv',[
 ['Chabauty, C. (1950). Limite d ensembles et geometrie des nombres. Bulletin SMF78,143–151.','Discrete-subgroup selection pp144–148; Theorem1 p148 explicitly assumes a common identity neighborhood and bounded covolume, with the original sigma-compact/unimodular/M hypotheses.','sec:topological-groups','https://www.numdam.org/item/10.24033/bsmf.1412.pdf; complete143–151 read in primary French source; modern net/Haar compactness explanation supplied independently.'],
 ['Gelander, T., & Levit, A. (2018). Local rigidity of uniform lattices. CMH93(4),781–827.','Definition2.7 p788 Chabauty topology; Propositions3.5–3.6 and Remark3.7 pp790–791 common compact coset-cover under compact generation.','sec:topological-groups','Official EMS PDF https://ems.press/content/serial-article-files/43480; all stated proof portions read. Section11 continuity statements checked but not used in their unqualified printed scope; see separately recorded source counterexample.']
])
ap('FIELD_READ_DOCUMENTS.tsv',[
 ['Chabauty1950 subgroup and lattice limits','1950','Published journal article; stated used proofs read','Included','sec:topological-groups','Read143–151, use precise common-discreteness mechanism144–148. General normalized Haar-net argument in chapter checked independently; no identification of counting normalization with Chabauty convergence.'],
 ['GelanderLevit2018 Definition2.7 andPropositions3.5–3.6','2018-11-21','Published after refereeing; exact relevant proof portions read','Included','sec:topological-groups','Read786–791 full definitions and coarse-cover proof. Main local-rigidity theorems are not relied upon.'],
 ['GelanderLevit2018 Proposition11.4,Lemma11.5,Remark11.6','2018-11-21','Published after refereeing; printed generality refuted by independently checked example','Excluded as unconditional inputs','sec:topological-groups uses normalized-Haar continuity and common-discreteness hypotheses; source issue reserved for NEW_FINDINGS.','G=productC2 compact, Gamma_n={0,e_n}→{0}, countingcovolumes1/2→1/2 versus1. n_G2 versus1 refutes uppersemicontinuity step; countmeasures→2delta0. Root independently read exactoriginal822–823 and checked allhypotheses; audit/GELANDER_LEVIT_INDEPENDENT.md. No claim mainlocalrigiditytheoremsfalse.']
])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
cs=[
 ('W:TOPO:orbit','raw and exact topology check','Continuous transitiveaction givescontinuousbijectiveG/H→X; homeomorphism iff orbitmapquotient, thenopen. Rdiscrete actingonRusualcontinuousbutquotientwrong; Rusual/Z→circleopenworks.'),
 ('W:TOPO:inverse-kernels','raw and direct coordinate check','Inverse limit preserveskernels andembeddedsubgroups. KdenseL=limimages viaoneupperindex; L=closureK onlywhenimagesclosed, constantR/Q showsnotalways.'),
 ('W:TOPO:limit-openness','raw hypothesis recovery','Sequentialsurjectivebondingspermitrecursivecompatiblelifts; arbitrarydirectedprojectionsneedseparatesurjectivity. Surjectiveprojectionsplusopenbondingmaps⇒openprojections. Historicalhomomorphism inProp24 meansquotient-map, notmerelycontinuous.'),
 ('W:TOPO:completion','raw proof and exact example','ShrinkingclosednormalN givesinjectivedensetopologicalembeddingG→limG/N: VN⊂V². Finite-supportF2sequencesdenseproperinproduct; two-sidedcompleteG givescompatibleclosedcosetCauchyfiltercommonpoint, henceonto.'),
 ('W:TOPO:Haar-limit','raw and independent general proof','NonzerovaguelimitofsubgroupHaarmeasures: supportpointsapproximatedbypointsinsubgroups; translationinvariancepassesuniformcompacttests, supportclosedsubgroupandmeasureHaar. Normalizedphi(e)>0 yieldsuniformmassboundviafinitecovergVandV^-1V.'),
 ('W:TOPO:Chabauty-normalization','independent compactness and support check','PositiveRadoncompactnessplusfixedphi integral1 producescompactHaarbase; supportmaphomeomorphismtoSubG bypointapproximation/limitinvariance. Periodizationconvergeslocallyuniformlyusingcompactfamilyoftranslatedtestfunctions.'),
 ('W:TOPO:discreteness','raw and exact set calculation','D_UcompactinSubG; countnormalizationcontinuousthere. Delta countingmeasuresspace locallycompact bybump<2; compactfamilyhascommonU byfinitecover. CorrectD_U1 intersectionD_U2=D_union; nestedRneighborhoodswith1.5Zrefutewrongcaps.'),
 ('W:TOPO:count-limit','independent explicit examples','aZ→Ras a→0 countsdivergeoninterval, a timescounts→LebbyRiemannsums. Zp hasno nontrivdiscreteclosedsubgroupsbutp^mZp small nondiscrete; sourceL weakerthanNSS.'),
 ('W:TOPO:covolume-lsc','raw and independent variational calculation','Gunimodular,Huni,Weilnu normalizedbyalpha. v=supmuf/maxsuppfPalpha f, numeratorconstantdencontinuous⇒lsc. Scalingalpha c scalesv c^-1; R/aZ countcovolumea.'),
 ('W:TOPO:integrable-majorant','raw proof completion and exact estimate','CommongL1 withPalpha g≥1a.e givesfinitev. ApproximatehC_c,KliftsF=1onimageK, getvbeta(piK)≤valpha/(1−eps); outsideimageK Weil bound≤||g−h||1<eps. lsc+limsup estimate⇒continuity.'),
 ('W:TOPO:compact-generator','raw and primary proof reading','Liftconstant2oncocompactquotienttogC_c. NearbymassesgivePbeta g≥1onDK⇒DK⊂KH;iteratecompactgeneratorpowers⇒G=KH andglobalperiodizationbound. Geometricvariant3.5–3.6read. Infinite-directsumZ/H_m givesnoncompactquotientsconvergingtopoint andcov infinity→1withoutcompactgeneration.'),
 ('W:TOPO:Mahler','raw and exact normalized topology check','CommonU makescountmeasurescontinuous; v≤M isclosedbylscincompactD_U, hencecompactfamilywithfinitelimitcovolume. Doesnotassertarbitrarycount-normalizedcovolumecontinuousonallChabautylattices.'),
 ('LF-COV-1','primary proof reading and exact counterexample','PrintedGelanderLevit11.4,11.5and11.6 failforcompactsecondcountableG=productC2,Gamma_n={0,e_n}→{0}. Quotientmass1/2vs1fromWeilconstant1; counts→2delta0; n_G2vs1 invalidatesuppersemicontinuity. No maximalrepairor mainlocalrigidityrefutationclaimed.')
]
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o]for i,t,o in cs])
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[
 'LF-COV-1','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','independent nonauthor source and counterexample check','PASS. Rootread originaldefinitions2.1–2.10, introductoryscope,exact822–823andvisuallyinspectedbothpages; verifiedcompactproductexample,alluniformlatticehypotheses,Chabautyconvergence,Weilcov1/2vs1andcountingsemicontinuityfailure. Details audit/GELANDER_LEVIT_INDEPENDENT.md.'
]])
ap('SEARCH_DOCUMENTS.tsv',[
 ['2026-12-04','RD53;RD54;RD55','primary follow-up; newest searches already recorded','Chabauty1950 Limite ensembles geometrie nombres; Gelander Levit2018 covolume Proposition11.4','OriginalChabauty andofficialEMSarticle obtainedandproofportionsread. Exactnormalizedmeasureconditions retained.','IncludeChabautyselectionandGelanderLevitcocompactnessargument; excludeunqualified11.4/11.5/11.6.'],
 ['2026-12-04','RD53;RD54','web correction search;system1;recency3650','Gelander Levit covolume erratum; Local rigidity of uniform lattices11.4 correction','Officialpublishedsourceandolderpreprintdescriptionfound; no retrievedofficialerratum. This negative search is not proof no correction exists.','Usepreciseofficial2018textaudit; no priorityclaim or inference about later unseen versions.']
])
p=R/'records'/'FIELD_READ_DOCUMENTS.tsv'
with p.open() as f:rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
 if row[0].startswith('Commentarii Mathematici Helvetici93(2018)'):
  row[2]='published journal article; relevant actual proof now read'
  row[3]='cocompactness portion included; unqualified covolume claims excluded'
  row[4]='sec:topological-groups; Definition2.7,Propositions3.5–3.6,Remark3.7 used'
  row[5]='Readspecifiedprimaryproofs;11.4,11.5,11.6 fail compact-product test independentlycheckedbyroot; laterdetailedFIELDrowandLF-COV-1.'
with p.open('w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
for cote,txt in [('36','All066/068/070/072 reread for topological-group section. Complete normalized-Haar compactness/periodization/L1tail/compact-generation arguments given. Counting topology kept distinct, union correction explicit. Published2018 unqualifiedcovolumeclaim rejected afterindependentcompact-productaudit; onlyitscocompactnessargument used.'),('91','All096/102/100/098 reread. Orbitquotient counterexample,limitkernel/images/density,openbonding-mapconvention andcompleteclosedcosetlifting fullyexplained. General inverseimageofimagesneednot equalambientclosureunlessimagesclosed.')]:
 with (R/'READING'/f'{cote}.md').open('a') as f:f.write('\n\n### Writing-stage verification: topological groups\n\n'+txt+'\n')
