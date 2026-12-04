import csv,hashlib,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from middle_records import add,check,done
base=Path(__file__).resolve().parents[1]
add('LITERATURE',
 ['StacksProject2026, Kummer theory and quasi-coherent cohomology','Fppf Kummer exactness, line-bundle pairs, affine additive vanishing and topology independence','sec:fppf-cohomology','https://stacks.math.columbia.edu/tag/03PK full mathematical section, https://stacks.math.columbia.edu/tag/0GN8 full section, and complete proofs https://stacks.math.columbia.edu/tag/023L and /023M read. Descent contraction and long exact sequences independently checked.'],
 ['Mondal–Olsson2604.16066v1, Height1groups and prismaticF-gauges','Height-one Hoobler complex Theorems1.4/1.8 and required Cartier-dual convention','sec:fppf-cohomology','https://arxiv.org/pdf/2604.16066 ; all16pages including every internal proof read. Rendered p11 confirms Cor4.14 literal missingdual; p14 preceding6.6 has correctG*height1. Prismatic equivalence, crystalline Dieudonne theorem, and flat realization remain external inputs; not independently certified.'])
check('W-M055-Kummer','independent exactness and counterexample','A[t]/(t^n−a)free rankn; forunit a derivativeinvertibleiffnunit. H1mu=units/powers plusPictorsion. K=Fp(s),sclassnonzero byvaluation1 while small-etale mu_p zero becauseallobjectsreduced.')
check('W-M055-additive','independent derived calculation','FaithfulflatAmitsurcontraction afterbasechangeproved; HqaffineGa=0q>0, H1alpha_p=A/A^p,Hq>=2zero. k[x]/k[x]^p representedbymonomialsp∤j; ASquotientbyb^p−b keptdistinct.')
check('W-M055-Cartier','independent monomial calculation','F_*deRham affine-linebasis1..x^(p−1);H1=k[x^p]x^(p−1)dx. CartierC(cx^jdx)=c^(1/p)x^((j+1)/p−1)dxwhenp|(j+1),otherwise0;kerC=dA≃A/A^pchecksHooblershiftforalpha_p.')
check('MondalOlsson2026-Cor4.14','source qualification','Renderedp11literallyassumesGheight1,whereasmap4.10.1sourceLieG*targetM_crysG needsG*height1. G=mu_p:source0,targetlength1. Introandp14G*height1agreewithcorrectscope. Textdoesnotassertunqualifiedprintedcorollary. SuppressedEfactorsin§7displayedproofreadwithadjacenttypedformulas; nofoundationalproofsclaimedread.')
done('sec:fppf-cohomology','sections/m45_fppf_cohomology.tex','W-M055','66/002topic1;FrenchonlybecauseEnglish002absent','StacksFlatCohomologyMiddle;MondalOlsson2026Middle;independentrootandCartiercalculations')
def append(name,row):
 with (base/'records'/name).open('a',newline='',encoding='utf-8') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerow(row)
append('SEARCH_MIDDLE.tsv',['2026-12-04','W-M055','arXiv and primaryweb','site:arxiv.org fppf cohomology finite flat group schemes crystalline2026;StacksKummertheory;quasicoherentfppfcohomology','Mondal–Olsson2604.16066v1;Kundu2605.01984purity;Booher2601.14006computingcurves;primaryStacksproofs','Readall16ppMondal–OlssonanduseboundedHooblercomparisonwithdualityqualification. KunduandBooherabstractsonly: valuationpurityandcurvealgorithmnotneededforthisformalism. Rootbroaderfamilyqueriespreserved.'])
append('FIELD_MIDDLE.tsv',['Mondal–Olsson2604.16066v1','2026-04-17','arXivpreprint; all16pagesread; specificliteraldualityerroridentified','Inbookwithscopequalification','sec:fppf-cohomology','Theorems1.4/1.8proofarchitecture andalpha_pcheck;correctG*height1forcrystallinestatement. Generalprismaticinputsnotreproved.'])
append('FIELD_MIDDLE.tsv',['Kundu2605.01984;Booher2601.14006','2026-05-03;2026-01-20','Primaryabstractsread','Notinthissection','sec:fppf-cohomology:valuation-ringpurityandalgorithmicJacobiansareadjacenttotheintroductoryformalism','Nounreadproofused;rootmayincludevaluation/crystalworkatitsownscope.'])
p=base.parent/'WEB_SOURCES_MIDDLE/Mondal_Olsson_2604.16066.pdf'
append('FETCHED_SOURCES_MIDDLE.tsv',[p.name,'https://arxiv.org/pdf/2604.16066',hashlib.sha256(p.read_bytes()).hexdigest(),p.stat().st_size,'All16pagesreadincludingallinternalproofs;Cor4.14p11imagechecked;externalinputsexplicit'])
