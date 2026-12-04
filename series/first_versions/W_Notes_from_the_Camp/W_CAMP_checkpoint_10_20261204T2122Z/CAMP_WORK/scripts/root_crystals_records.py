#!/usr/bin/env python3
"""Root reader's explicitly authored crystal records."""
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
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['The Stacks Project Authors. (2026). Crystalline cohomology.',
 'Definitions60.5.2/60.11.1; Proposition60.17.4 andLemma60.17.5; Lemma60.20.1,Propositions60.21.1–4,Examples60.22.1–2.',
 'sec:crystals-bridge','https://stacks.math.columbia.edu/download/crystalline.pdf; version88ff78July14; pp8–11,24,29–46 read, including all used proof ranges; SHA d1cad9f56d1e30b8311d95ea00f9b3e784341fcaf3e69083ccbc8dc786e10041. Section60.17 web proof also read in full.'],
['The Stacks Project Authors. (2026). de Rham cohomology.',
 'Propositions50.20.4 and50.24.5, with all lemmas and proofs inSections20/24, pp46–50 and60–67.',
 'sec:crystals-bridge','https://stacks.math.columbia.edu/download/derham.pdf; pp46–50,60–69 read; SHA d1dc49a3e49b26b2b205f1ca87c36d1a79829fbf98be4eeab4665924005d1c42. Separate proof of top differential vanishing retained; differential is not O-linear.'],
['Lau,E. (2026). Divided Dieudonné crystals.',
 'Definitions5.1/8.11; Proposition6.3,Theorems6.6/7.6/7.9/9.3,Corollary9.5,Propositions8.15/10.5/10.10 andCorollary10.13.',
 'sec:crystals-bridge','https://arxiv.org/pdf/1811.09439v2; all46pages read; SHA500172dd16399cafa9e8b9487f0e5f7ce68a2bd9a04998dedb7f1c621ddd5ad3. PublishedSeptember22doi10.1515/crelle-2026-0072; proof locators use public revisionJuly2026.'],
['GPT-6AstraandClaudeOpus5.5. (2026). A reduced counterexample to Grothendieck’s full-faithfulness question for Dieudonné crystals.',
 'TheoremA,Lemma2.1,Proposition3.1,Lemmas4.1–2,Corollary5.1 andRemark5.2,pp2–7.',
 'sec:crystals-bridge','https://hexagonmath.org/pdf/2611.01501v1; all8pages read; SHA f4f3ac258ad537ef819992d5d7ee73bf068e568890838cbacfe8075c09496095. Exact finite detector and all-index proof checked; status remains unrefereed.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['Lau2026;arXiv1811.09439v2;doi10.1515/crelle-2026-0072','2026-09-22','Published after refereeing; revised author source read completely',
 'Include divided classification, ordinary special cases and quantitative Hom bound',
 'sec:crystals-bridge','All46pages read. Semiperfect frame quotient, divided-Frobenius nilpotence, deformation tower and triple-overlap descent traced. Characteristic-p all primes distinguished from p-nilpotent extension with p≥3; Hom bound variance corrected to contravariant convention.'],
['hexagon2611.01501v1','2026-11-30','Posted on Hexagon without refereeing; AI-authored; no human check or formal certificate',
 'Include reduced nonfullness claim and its complete mechanism as current continuation of workshop crystal programme',
 'sec:crystals-bridge','All8pages read. Radical intersection, horizontal scalar, p/F annihilation, finite9dimensional detector with p2 mixed term, completion survival, ordinary F/V equations and group Hom vanishing checked. Full theorem is reported as a source claim.'],
['DAddezio2026;arXiv2610.15521','2026-10-11','Unrefereed expository notes; primary abstract considered',
 'Exclude from proof reliance; parabolicity developments are not needed for the explicit infinitesimal reconstruction comparison',
 'sec:crystals-bridge','Abstract only read; no PDF proof used and no new parabolicity theorem asserted.'],
['Gardner–Madapusi;arXiv2412.10226','2026-04-20','Unrefereed preprint; revised date from search metadata, author page and primary abstract considered',
 'Record adjacent syntomification classification lead; not used as a proof input in this divided-crystal bridge',
 'sec:crystals-bridge','Primary abstract and author page read, not the139page proof; no assertion here that this target is equivalent to Lau’s divided-crystal target over every base.'],
['TU-Darmstadt2026crystalline-seminar','2026-11-27','Seminar announcement only',
 'Exclude from mathematical reliance; an announcement supplies no inspectable proof',
 'sec:crystals-bridge','Search announcement considered; no author manuscript obtained and no theorem imported.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['Lau2026:Theorem9.3','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'Entire46page source read. Normal decomposition, kernel sigma1 nilpotence using(np)!/(p n!), Cartesian deformation squares, perfect-ring input and finite-root ff descent checked. PD torsion free and reduced hypotheses distinguished; theorem9.5 displayed Hom notation has variance slip corrected in exposition. No local formal certificate.'],
['hexagon2611.01501v1:TheoremA','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'All8pages read and proof reconstructed against Lau§3 andStacks60.17/60.21. Finite detector generating polynomial checked by support/product/iteration cases, including p2 coincident indices; scalar nonzero before and aftercompletion; ordinary crystal equations and root-of-unity group obstruction checked. No separate program/formal build claimed.'],
['sec:crystals-bridge:classical-transport-and-duality','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','used and rechecked in this run',
 'Rank2Taylorcocycle anddual inverse transpose computed; quasi-nilpotence definition preserved. P1Cech trace calculated. Affineeta primitive coefficients show nonzero class in everyp^tH1. Full deRham duality proof read through top differential lemma and truncated-complex pairings; no illegal O-linear dualization of d.']
])
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R35':
  r[1]='119/202–203,206,222,224–225,228'
  r[4]='Compute rank-two nilpotent Taylor transport and its dual, P1 trace, affine crystalline nonseparated H1, and the reduced torsion-scalar detector.'
write('IDEAS_ROOT.tsv',z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Crystals bridge,4December2026\nRaw119202203206222224225228229French/English reread;66/002Frenchfull,Englishmissingasrecorded. Corrected oldmislocatedR35range203–204225–226. Lau1811.09439v2ALL46pagesread, including §§2–11 and bibliography; do not label it covariant: §3.2 explicitlycontravariant. SourceCor9.5 HomorientationisprinteduncorrectedbutbookreversesDarguments. Cor6.5printsoppositeidealcontainmentfromFnildefinition; bookusesnilpotentboundfromProp6.3andthecompletedtowerwithoutcopyingthatline. Stackscrystallinepp8–11,24,29–46andfullweb§60.17read; truncatedp36reread. Stacksderhampp46–50and60–69read; fullrelativeandfielddualityproofs. Hexagon2611.01501v1all8pagesread; all-indexfinitePDproofchecked; p2detectorrepairbelongsalreadytothissource, notournewfinding. GMprimaryabstract/authorpageonly,notproof; no reliance. DAddezioabstractonly;seminarannouncementonly.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,crystals\nQueries:crystals Dieudonne November December2026(recency60); An algebraicity conjecture of Drinfeld Gardner Madapusi2026(recency365); Divided Dieudonne crystals2026; site:stacks.math.columbia.edu deRham cohomology duality trace smooth proper perfect pairing; crystalline Poincareduality smoothproper. PrimarypublisherconfirmedLauSeptember22andrefereeacknowledgment. IncludedLauafterentirereadingandHexagonNovember30claimafterall8pages. AdjacentDAddezio2610.15521,GM2412.10226andseminarannouncementindividuallyrecordedasnotreliedon. RR2611.41601surfacedforlaterRiemannRochbridge;arXivabstractopenfailed, follow-uprequiredthere.\n')
print('Crystal records saved.')
