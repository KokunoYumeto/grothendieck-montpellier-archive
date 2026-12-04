#!/usr/bin/env python3
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(n):
 with (R/n).open() as f:return list(csv.reader(f,delimiter='\t'))
def add(n,x):
 z=read(n);k={a[0] for a in x}
 with (R/n).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows([z[0]]+[a for a in z[1:] if a[0] not in k]+x)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Hatcher,A. (2002). Algebraic Topology, Section4.J.','Theorem4J.1 andLemma4J.2 pp470–473: James weak equivalence, fullpath-fibration/Mayer–Vietoris proof and connectedH-space qualification; Hopf remarkp474.','sec:james-construction','https://pi.math.cornell.edu/~hatcher/AT/AT.pdf; sharedcachedWEB_SOURCES_EARLY/HatcherAT.pdf, SHAbebb3032bf9021b956da3bd070eb6c67dc662cf849be9cdf6679f677560e5618; fullpp470–474read plusopening475; remainingDoldThomproofnotread/notused.']])
for n in ['LITERATURE_ROOT.tsv']:
 p=R/n;p.write_text(p.read_text().replace('Theorems0.1,2.2,3.2 and Proposition3.4','Theorems0.1,2.2,3.2 and3.4'))
add('FIELD_ROOT.tsv',[
 ['arXiv2606.17313v1','2026-06-15','Preprint; primaryarXivmetadata andabstractverified','Exclude spectral-Lie James andEHP generalizations','sec:james-construction','Primaryabstractread;44pageproofnotread. AmbientcategoryspectralLiealgebras differs fromfilteredspacesandcrossedcomplexes; no theorem imported.'],
 ['arXiv2402.07072v2','2024-08-10','Preprintversion; relatedpublisherrecordfound','Exclude relativeJames computations beyondmetastablerange','sec:james-construction','Primaryabstract/versionhistoryread; no fullproofread. DetailedMoorespacehomotopycalculationsoutsidearchivewordfiltration/Hopfstrand.'],
 ['Morton1967doi10.1017/S0305004100041256','1967-04','Published classicalpaper','Exclude optionalfinite-symmetric-circlebundlecomparison','sec:james-construction','PrimaryCambridgepublicationmetadataread; fulloriginalnotread. NoDoldThomorMortontheoremused; noncommutativewordandquadraticquotientexamplesarecomputedfromcheckedsources.']])
add('CHECK_EVENTS_ROOT.tsv',[
 ['JAMES-FILTRATION','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','Baues–Brownall12pagesreread:productdegradedcells/CWapproximation, cofibredvanKampencolimits, Whiteheadexactsequence andsquaresquotient. Theorem3.4numbercorrected.'],
 ['JAMES-LOOP-EQUIVALENCE','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run','Hatcher4J.1/4J.2completeproofread:two-conepathspaceMayerVietoris,tensoralgebrainduction,allfieldstoZandabelian-spaceWhitehead. Generalconnectedcase not falselyassumedsimplyconnected.'],
 ['JAMES-EXAMPLES','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','computation or formal certificate','CirclecubicalfacecancellationyieldseachHn=Z; Hopffibrationgivespi3S2=Z. Z2tensorhasrank4,squarelatticerank3,exteriorquotientZ. CyclicHopfformula0andHeisenbergcommutatorinfiniteordercomputed.']])
p=P/'scripts/root_progress.py';s=p.read_text();new=""",
('sec:james-construction','r34_james_construction.tex','W-R44','119/285–286 (mathematical portions only)',
 'Baues–Brown1993 complete12page2007electronicversion, Theorems0.1/2.2/2.4/3.2/3.4; Hatcher2002 Theorem4J.1/Lemma4J.2 pp470–473 andHopfremark474.',
 'Connected/cofibredhypotheses andwordfiltrationmadeexplicit; product/colimitproofideas andloopspaceMayerVietorisproofchecked. Circleallcellsboundaryzero,Z2rank4tensor/rank3squarequotient,cyclicHopfformulaandHeisenbergtestcomputed. Symmetricproductproposalnotdeducedfromwordtheorem; currentadjacentambientgeneralizationsconsidered/excludedatabstractscope.')
"""
if 'r34_james_construction.tex' not in s:s=s.replace('\n]\nput(',new+'\n]\nput(');p.write_text(s)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:f.write('\n##20:03–20:07UTC,4December2026,Jamesconstruction\nBaues–Browncomplete12pagesreread; allthreeproofsectionsandreferencesdirectlyinspected. CorrectTheorem3.4notProposition3.4. Hatcher2002sharedfullbookcachedbypeer, directlyreadSection4.Jpp470–474plusopening475;usedfull4J.1/4J.2proof. NeisendorferauthorPDFretrieval503notused. CurrentBlans–Heuts2606.17313v1 andZhu–Jin2402.07072v2 primaryabstractsread/excluded; Mortoncirclebundleprimarymetadataonly/excluded.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:f.write('\n##4December2026,Jamescurrentrefresh\nQueries:arxiv2026Jamesconstructioncrossed;2026Jamesconstructionhomotopysuspensionsplitting;Morton1967symmetricproductcircle;JamesconstructionproofHatcher. Blans–HeutsJune15spectralLiepreprintconsidered/excludedbecause44pageproofunreadanddifferentambientcategory; Zhu–Jin2024relativeconstructionconsidered/excludedbecausehigherMooregroupsbeyondthisstrand. ClassicalcomparisonproofrecoveredinsharedHatcherprimarybook.\n')
print('RecordedJamessectionandchecks.')
