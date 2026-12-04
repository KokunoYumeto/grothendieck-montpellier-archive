#!/usr/bin/env python3
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def rows(n):
 with (R/n).open() as f:return list(csv.reader(f,delimiter='\t'))
def put(n,z):
 with (R/n).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(z)
def add(n,x):
 z=rows(n);k={a[0] for a in x};put(n,[z[0]]+[a for a in z[1:] if a[0] not in k]+x)
z=rows('IDEAS_ROOT.tsv')
for a in z[1:]:
 if a[0]=='W-R43':a[1]='119/283–284,286 (mathematical portions only)'
 if a[0]=='W-R44':a[1]='119/285–286 (mathematical portions only)'
put('IDEAS_ROOT.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Brown,R. (1994). Higher order symmetry of graphs. Bulletin Irish Mathematical Society32,46–59.','Section2, electronicpp4–8: mapping graph, internal automorphism group, Peiffer quotient; p8 reports inner-block and centre classification.','sec:higher-symmetry','https://groupoids.org.uk/pdffiles/IRISHCON.pdf; entire10page electronic version read. SHAedf02b4b2b804d2375fad883a7b0d939374ca61be44c6d5f261c411c09890818. Classification proof not supplied by this exposition; only directly computed cases used as inputs.'],
 ['Shrimpton,J. (1991). Some groups related to the symmetry of a directed graph. Journal Pure Applied Algebra72(3),303–318.','Classical finite-graph inner-block and exponent2-centre theorem reported through Brown1994p8.','sec:higher-symmetry','https://doi.org/10.1016/0022-4049(91)90068-D; publisherabstract and metadata verified; originalPDFretrieval403. Full originalproof notread; theorem reported as classical reference, not independentlychecked or used as premise for computed examples.'],
 ['Şahan,T.,andBerberoğlu,B. (2026). Cat1-Objects in the Category of Crossed Modules. Turkish Journal Mathematics Computer Science18(3),722–734.','Definitions2.4/2.8/2.10/3.1/4.1 andTheorems4.5/4.10: cat1 crossed modules, crossed squares andcat2groups; complete used proofs.','sec:higher-symmetry','https://dergipark.org.tr/en/download/article-file/5468485; pp724–733 read, plusfirstpagepublicationmetadata/abstract. SHA17d8ccef9d688a38e58d5329e3334c47d3960c06f0db3f67f58b234e3bac8969. Reversecat2formula supplied explicitly asA semidirectB; imported earlier equivalences4.6/4.7/4.16 not independentnewinputs.']])
z=rows('FIELD_ROOT.tsv');put('FIELD_ROOT.tsv',[z[0]]+[a for a in z[1:] if a[0]!='Current crossed-module and James searches'])
add('FIELD_ROOT.tsv',[
 ['doi10.47000/tjmcs.1833989','2026-10-13','Published after refereeing; acceptedMarch27,2026','Include explicit crossed-square/cat1-crossed-module/cat2 constructions','sec:higher-symmetry','FulluseddefinitionsandTheorems4.5/4.10proofsread; semidirectproductandfourendomorphismswrittenouttoresolvecompressedinverseconstruction.'],
 ['arXiv2610.17389','2026-10-14','Preprint; search index indicatesv2, primaryabstractopenfailed','Exclude central extensions relative to nilpotent objects','sec:higher-symmetry','Searchabstractonly; no proofread; concerns relative centralization not the selected automorphism/graph calculations. Versionnotassertedfromconflictingmirrors.'],
 ['arXiv2502.19165v4','2026-12-04 search date','Preprint lead; revisionmetadata not independentlyverified','Exclude adjacent homological crossed-module generalization','sec:higher-symmetry;sec:james-construction','Earliersearchleadonly; no theorem imported and no fullproofreadingclaimed.'],
 ['doi10.3934/math.20261095','2026-08-31','Published after refereeing; publisherdateverified','Exclude covering/lifting equivalence forstrict2groupoids','sec:higher-symmetry','Primarypublisherabstractread; searchindexlast-weekdateisnotpublicationdate. Full26pageproofnotread; coveringtheorybeyondthesegraphsymmetrystrands.']])
add('CHECK_EVENTS_ROOT.tsv',[
 ['SYMMETRY-CROSSED','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Crossed-moduleidentities,semidirecttensor,centre/outersymmetry,C2extensionfactorandC4versusKlein4computed. Huebschmann17pagefullreadingrecordretained.'],
 ['SYMMETRY-GRAPH','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','computation or formal certificate','Peifferquotientderived; completeanddiscretegraphscomputed; onevertexmloopsE=Sm timesS(m-1)^2,centreSmab=C2formatleast2. GeneralclassificationonlyreportedfromBrownp8; unavailableoriginalnotclaimedproofchecked.'],
 ['SYMMETRY-CAT2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','CompleteTh4.5/4.10proofsread; actionhboundaryandproductidentitiesverified, inversekernel/imageconstructionchecked. ExplicitG=A semidirectB andfourmapsreplacethepublishedcompressedinversephrase.']])
p=P/'scripts/root_progress.py';s=p.read_text();new=""",
('sec:higher-symmetry','r33_higher_symmetry.tex','W-R43','119/283–284,286 (mathematical portions only)',
 'Huebschmann2023 Sections2–7,11 complete17pages; Brown1994 complete10page electronicversion; Şahan–Berberoğlu2026 Definitions2.4/2.8/2.10/3.1/4.1 andTheorems4.5/4.10 pp724–733.',
 'Crossed-modulekernel/cokernel andcategoricalgroupoperations, outer-actionH3cocycle andC2centralextensions, reflexivegraphinternalHom andPeifferquotientcomputed. Discrete/completegraphcomparison andm-loopcentreC2 worked fully. Octoberconstructionsexplainedwith explicitsemidirectinverse; broadgraphclassificationreportedwithunreadoriginalscopehonestlyidentified.')
"""
if 'r33_higher_symmetry.tex' not in s:s=s.replace('\n]\nput(',new+'\n]\nput(');p.write_text(s)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:f.write('\n##19:58–20:02UTC,4December2026, symmetry\nRaw119283–287allrereadpaired,mathematicalstrandsactual283–284286andJames285–286; personalcontentexcluded. Brown1994all10pagesread; graphclassificationhasstatementwithoutproofandoriginal1991download403, so onlyclassicalreportandfullycalculatedinstancesused. Şahan–Berberoğlu2026pp724–733completeusedproofsread; explicitinversecat2formulaexpanded. Huebschmannpriorfull17pagereadingretained. PublisherTemeldateAugust31correctssearchindexrecency; notreadfull/excluded.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:f.write('\n##4December2026,symmetryrefresh\nQueries:Shrimptonsymmetrygraphs categoricalmethods;2610.17389 crossed; crossedmodules higher symmetry2026automorphismgroupoidscrossedsquares. PrimaryBrownoriginalexpositionrecoveredandread. Şahan–BerberoğluOctober13publicationreadatproofandinclude. TemelAugust31coveringtheoryexcluded. Elsevier1991primarymetadataverifiedbutfullPDF403; nofullproofclaim.\n')
with (P/'OPEN_DECISIONS.md').open('a') as f:f.write('\nGraphclassificationoriginal: the1991articlecouldnotberetrievedafterprimarypublisherandPDFattempts. Brown1994publicauthoraccountstatesitwithoutproof. Decision: reporttheclassicalclassificationwithprecisescope,do notuseitasapremise,andfullycomputethecomplete/discreteandonevertexcases. The unavailableoriginalisexplicitlyrecordedasnotproofread; noindependentcertificateisclaimed.\n')
print('Recorded symmetry sources andsection.')
