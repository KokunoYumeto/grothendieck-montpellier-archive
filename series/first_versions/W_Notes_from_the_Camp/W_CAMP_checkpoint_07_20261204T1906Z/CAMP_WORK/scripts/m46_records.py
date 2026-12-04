import csv,hashlib,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from middle_records import add,check,done
base=Path(__file__).resolve().parents[1]
add('LITERATURE',
 ['Milne, ArithmeticDualityTheorems2nded(2006),with2025errata','Finite-flat localduality,integralannihilators,andfinite-fieldcurveglobalduality','sec:fppf-duality','https://www.jmilne.org/math/Books/ADTnot.pdf ; I.2.1–2.3pp26–28 fullproofs; III.6pp272–280complete; III.7.1/7.2pp281–283fullproof; III.8.1–8.9pp289–292fullproof. Errata https://www.jmilne.org/math/Books/add/ADT2006.pdf pp1–7relevantcorrectionsread,especiallyp273Weilrestrictionrepair,topologyrepair,andcompact-support2019details. Historicaltopologygapsnotrepeatedasobvious.'],
 ['Demarche–Harari, Artin–Mazur–Milneduality(2019)','Compact-supportcone and chain-levellocal/globalpairing compatibility','sec:fppf-duality','https://msp.org/ant/2019/13-10/ant-v13-n10-p03-p.pdf ; IntroductionTheorem1.1pp2323–2325; definitionpp2326–2327; topologydefinitionandThm3.1pp2338–2339; complete§4mainTheorem1.1proofpp2342–2351 includingLemmas4.1–4.8andallcone/signcompatibilitydiagrams. §2localizationandCesnaviciusstrictnesstheoremsusedasnamedinputs,notalltheirproofsreadhere.'],
 ['Lazda2610.21622v2(10Nov2026)','DerivedlocaldualityTheorem8.1 andintegralTheorem9.3 for lisseD-moduleF-gauges','sec:fppf-duality','https://arxiv.org/pdf/2610.21622 ; Intropp1–5,Definitions1.6/1.11–1.13/2.6; §3dual/Matlisfibersequencepp17–18; complete§5pp20–22; §6.2pp24–27includinggauge-likecounterexampleandCor6.11; complete§§7–9pp27–37allproofs. Earlieroperator/Frobeniusdescentfoundationsnotfullyreadandremaininputs. Topologicalfinite-flatidentification§8.3usesShatzclassicalduality;notcalledindependentreproof.'],
 ['Burns–Kakde–Kim2026, comparisonparagraph','Removalofp>2restrictioninflat/crystallinesyntomiccomparison','sec:fppf-duality','https://msp.org/ant/2026/20-4/ant-v20-n4-p01-p.pdf ; pp662–663exactcomparisonparagraphread:semiperfectcompleteintersectionbasechange,Anschutz–LeBrasThm4.44/Prop4.83/Rem4.85andfiltrationcompatibility. Those92pagesfoundationsnotread;noBSDstatementused.'])
check('W-M056-Cartier','Hopfcalculation','FiniteprojectiveHopfdual exchangesmultiplication/comultiplication;Z/n andmu_npairbyu^a,alpha_p truncatedexponentialperfectsincei!unitsi<p.')
check('W-M056-residue','independentperfectpairing','ForK=k((t)),alpha_pH1=K/Kp,TrRes(f dg)/pwelldefined;monomialpairjdelta(i+j=0),tracenondegenerate,negativefinite-support/positiveproductgivescontinuousduals. R/Rp exactselfannihilator. ASF−1inverseon tR=−Σa^(p^j),mu_pvaluationZ/ppluscompactunits.')
check('W-M056-globaldegree','independentexample','P1Fq:ASsequenceandOacyclicgiveZ/pH0,H1andzeroH>=2. Globaldegree3dualitygivesmu_pH2,H3=Z/pandH0,H1zero;O(1)KummerclasschecksH2. Noopen-curvefinitenessasserted.')
check('W-M056-Lazda-current','primaryproofaudit','v2dated10Nov2026includesp2usingBKK662–663explicitprismaticinput. §§7–9allproofsread:residuetrace,Matlis/Nygaardduality,Frobeniusfiber,andRperp=Rdt/refieldresolutionyieldintegraltriangle. Condensedcategoryandlisseperfectnessretained;nogeometric/prismaticsyntomificationequivalenceorglobaltheoremclaimed.')
done('sec:fppf-duality','sections/m46_fppf_duality.tex','W-M056','66/002topic2','MilneADT2006Middle;DemarcheHarari2019Middle;Lazda2026Middle;BurnsKakdeKim2026ComparisonMiddle')
def append(name,row):
 with (base/'records'/name).open('a',newline='',encoding='utf-8') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow(row)
append('SEARCH_MIDDLE.tsv',['2026-12-04','W-M056','arXiv and primaryweb','site:arxiv.org finiteflatgroup schemes localglobalduality2026;localdualityfiniteflatpositivecharacteristicCesnaviciustopology2026;MilneArithmeticDualitylatest;DemarcheHararifppfduality','RecoveredLazda2610.21622v2Nov10,MilneerrataOct2025,DH2019;DhillonNasserden2609.02826group-stackdualityadjacent','IncludeexactcurrentLazdaTheorems8.1/9.3afterproofreadingandp2sourcecheck. Group-stackstructuralleadnotusedforthiscohomologicalpairing;v1p>2abstractsupersededbyactualv2.'])
append('FIELD_MIDDLE.tsv',['Lazda2610.21622v2','2026-11-10','arXivpreprint;exactrelevantproofsread','Inbook','sec:fppf-duality','CondensedlocalandintegraldualityforlisseD-moduleF-gauges;unprovedgeometric/prismaticcomparisonsandglobalextensionexplicitlyexcluded.'])
append('FIELD_MIDDLE.tsv',['Demarche–Harari2019;Milne2025errata','2019;2025-10-26','Publishedproofandcurrentauthorcorrectionsreadatboundedlocators','Inbook','sec:fppf-duality','Compact-supportconesmustusecompletefields;topologyandcompatibilitytreatedasmathematicalinputs,notobviousformalities.'])
for n,u,portion in [
 ('Milne_ADT.pdf','https://www.jmilne.org/math/Books/ADTnot.pdf','I26–28;III272–283and289–292relevantproofsread'),
 ('Milne_ADT_errata.pdf','https://jmilne.org/math/Books/add/ADT2006.pdf','Relevantpp1–7readincludingIII6/8andhigherdimcorrections;notallsubsequentbibliography'),
 ('Lazda_2610.21622.pdf','https://arxiv.org/pdf/2610.21622','v2Nov10;Intro,exactdefinitions,§3dual,§5,§6.2,complete§§7–9proofsread'),
 ('Demarche_Harari_2019.pdf','https://msp.org/ant/2019/13-10/ant-v13-n10-p03-p.pdf','Intro/compactdefinition/topologysetup;full§4mainproof2342–2351;earlierlocalizationinputsbounded'),
 ('Burns_Kakde_Kim_2026.pdf','https://msp.org/ant/2026/20-4/ant-v20-n4-p01-p.pdf','Only662–663prismaticcomparisonparagraphread;noBSDproofclaim')]:
 p=base.parent/'WEB_SOURCES_MIDDLE'/n
 append('FETCHED_SOURCES_MIDDLE.tsv',[n,u,hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,portion])
