"""Manually decided independent r14 audit and exact locator repairs."""
import csv,hashlib
from pathlib import Path
from middle_independent_audit import rows,BASE

p=BASE/'records/READING_63.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    n=int(v['page_file'].split('scan')[1].split('.')[0])
    if n==48:v['section_or_why']='sec:modular-congruences;sec:padic-hecke'
    elif n in list(range(49,53))+list(range(57,65)):v['section_or_why']='sec:padic-hecke'
    elif n==53:v['section_or_why']='sec:padic-hecke;sec:coefficient-computation'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

for page,assessment,status in [
 ('048','The larger-prime continuation is explained by the common one-dimensional ordinary weight p−1 cusp space; the earlier prime13 argument remains in r13.','PASS'),
 ('049','Added the exact mod19² basis system and the distinction between theoretical valuation bounds and extra computed divisibility needed in iteration.','REPAIRED'),
 ('050','The residual U29 matrix, irreducible eigenvector polynomial and conjugate eigenlines are correct. Independent finite arithmetic is saved.','PASS'),
 ('051','The exponent841 follows from F29² multiplicative order840. Added the quadratic31/cubic37 continuation as historical evidence, with the separate all-precision module requirement.','REPAIRED'),
 ('052','The weight24 basis and T2 matrix were independently derived from q-products. The discriminant, eigenforms, Delta² decomposition and exponent23 recurrence check.','PASS'),
 ('053','Exact5-adic denominator valuation, cancellation before inversion and the reported3a precision are accurately separated from a compactness theorem. Computation begins here and continues in r15.','PASS'),
 ('057','The announced partition progression is now preserved explicitly as an illustration without pretending the conceptual report supplies its proof; the proved modern comparison is cross-referenced.','REPAIRED'),
 ('058','The old dimension convention, three cusp behaviors, finite dimensionality and current interior-pole question are accurately translated.','PASS'),
 ('059','Petersson self-adjointness, commutation, normalized coefficient relation and the weaker distinct-root criterion are explained; the latter now has explicit projectors and a Jordan counterexample.','REPAIRED'),
 ('060','Increasing principal-part pole orders prove the infinite-dimensional obstruction. Modern weight-zero recurrence and prime-power coefficient rings are correctly used.','PASS'),
 ('061','All-prime historical precision qualifications and the two-dimensional29/31 alternative are retained. The newer uniform theorem is restricted to13,17,19,23 and eventual M(a).','REPAIRED'),
 ('062','Prime-level old/new distinction, non-self-adjoint U, its eigenvalue and ramified coefficient relation are correct. This is original English with no separate EN file.','PASS'),
 ('063','Added compatible normalized F_a, coefficientwise Zp limit, possible growing cusp poles, fixed-shift universal attraction including the constant, and the historical uniqueness gap. This is original English with no separate EN file.','REPAIRED'),
 ('064','Uniform finite modules and distinct residual eigenvalues are now separate explicit requirements. The Hensel projectors are valid over the stated unramified coefficient ring.','REPAIRED')]:
    rows(['READING_63.tsv','63_scan'+page+'.tex','sec:padic-hecke',status,'63/'+page+' complete original English and supplied EN counterpart where present','r14 full prose and all added passages checked',assessment,'Corrected obsolete section locator; added the stated missing strand.' if status=='REPAIRED' else 'Corrected obsolete section locator where needed.'])

rows(
 ['IDEAS_ROOT.tsv','W-R12','sec:padic-hecke','REPAIRED','63/049–055,057–064 fully read; computation-only continuation reserved for r15','r14 complete','All promised spectral, residue-extension and precision ideas are treated. Added the19² system, higher-degree continuation, compatible limit/universal attraction, fixed-shift qualification and distinct-root obstruction.','Coverage additions; exact READINGS locators repaired.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Atkin1968 — r14 scope','sec:padic-hecke','REPAIRED','Supplied49–55 fully independently read','r14 and its computation cross-reference','The actual matrix coefficients and quadratic-field example are correct; missing general-prime and precision strands were restored. The computation-only material is audited next in r15.','Added missing strands without promoting finite experiments to all-precision proofs.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Atkin1969','sec:padic-hecke','REPAIRED','Supplied57–64 fully independently read','r14 complete','The conceptual report contains no proofs. All three conjectural strands now occur with their scope and compatibility requirements, alongside classical proofs and later qualified results.','Added Conjecture3 and the distinct-root condition explicitly.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Guerzhoy2006','sec:padic-hecke','REPAIRED','All7 primary PDF pages independently read','r14 eventual theorem, three proof inputs and polynomial examples','The pole hypotheses, bounded normalization valuation and eventual M(a) check. Added the one-exceptional-beta polynomial family, explained by decreasing filtration and ordinary rank1. Integral scaling is made explicit before the integral approximation.','Added Theorem2 example and integral-scaling qualification; source printed alpha for beta is not propagated.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','BringmannEtAl2026','sec:padic-hecke','PASS','Primary pp6–18 complete proof/context read; Theorem1.1 p3 read; prior independent counterexample rechecked','r14 reported claim and conditional spectral mechanism','The final theorem remains a claim, not a proved input. The false Hasse-lift lemma and strict/cuspidal classicality issue are disclosed; the corrected low-slope stabilization calculation and fixed denominator rate are valid under a valid embedding.','Added direct Coleman proof citation and explicit low-slope Eisenstein exclusion.'],
 ['LITERATURE_ROOT.tsv','GarvanShomanov2026 — r14 cross-reference','sec:padic-hecke','PASS','All18 pages independently read in r13 audit','r14 half-integral contrast and exact cross-reference','The chapter points to the fully treated prime13 partition theorem in r13, preserving its extra character term rather than importing an integral-weight recurrence.','None'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','AtkinOBrien1967 — r14 cross-reference','sec:padic-hecke','PASS','Primary446–450,457–459 independently read in r13 audit','r14 sharper13-adic-rate cross-reference','The sharper elementary prime13 mechanism is explicitly delegated to r13; compactness is not claimed to give its exact precision.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','Atkin1968 — r14 scope','sec:padic-hecke','REPAIRED','Full supplied49–55 paired reading','r14 historical evidence','All-precision proof claims for2,3,5,7,13 and finite tested exponents otherwise are distinguished from modern proofs.','Added exact historical precision scope.'],
 ['FIELD_ROOT_ADDITIONS.tsv','Atkin1969','sec:padic-hecke','REPAIRED','Full supplied57–64 paired reading','r14 conjectures and classical model','The old sign convention is corrected, and all conjectural compatibility/splitting clauses are retained as such.','Restored compatible inverse-system and fixed-shift attraction clauses.'],
 ['FIELD_ROOT_ADDITIONS.tsv','Guerzhoy2006','sec:padic-hecke','PASS','Complete7-page primary proof independently read','r14 normalized congruences','The unit generator data were recomputed exactly. Hida control and Serre approximation are named classical inputs; the paper does not supply their original proofs.','Integral scaling is explicit, avoiding the printed unnormalized integrality problem for F=j/p.'],
 ['FIELD_ROOT_ADDITIONS.tsv','arXiv2606.14020v1','sec:padic-hecke','PASS','Completepp6–18 plus theorem statement; auxiliary p5 witness independently checked','r14 current claim','The preprint status and material proof qualifications remain explicit. Neither its final theorem nor a replacement theorem is claimed proved here.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','arXiv2601.12157','sec:padic-hecke','PASS','Existing abstract-only scope checked against prose','r14 complete','No theorem from this adjacent cohomological lead is used. This audit does not claim a new proof reading of it.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','arXiv2602.09135','sec:padic-hecke','PASS','Existing metadata-only scope checked against prose','r14 complete','Excluded lead remains absent from proof dependence; no stronger inspection is implied.','None'],
 ['FIELD_ROOT.tsv','Garvan–Shomanov2504.10824 — r14 cross-reference','sec:padic-hecke','PASS','Full18 pages independently read in r13 audit','r14 cross-reference','The current proved comparison is correctly located in r13, distinct from the interior-pole claim.','None'])

def append(name,items):
    with (BASE/'records'/name).open('a',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(items)
append('LITERATURE_MIDDLE.tsv',[
 ['Katz, N. M. (1973). p-adic properties of modular schemes and modular forms. LNM350,69–190.','Theorem3.1 and complete canonical-subgroup/quotient proofs3.6–3.10; trace3.11, compactness3.12 and coefficientwise limit Lemma3.13.4.','sec:padic-hecke','Shared primary PDF CAMP_WORK/literature_cache/Katz_1973_padic_modular.pdf; complete printed112–139 independently read during nonauthor audit. Earlier chapter2 foundations are explicit inputs, not newly claimed read.'],
 ['Coleman, R. F. (1995). Classical and overconvergent modular forms. Journal de théorie des nombres de Bordeaux,7(1),333–365.','Theorem6.1 and full printed §6 proof: strict slope<weight−1; theta-image exclusion, dimension comparison, Eisenstein terms and small-level descent.','sec:padic-hecke','https://www.numdam.org/item/JTNB_1995__7_1_333_0/; primary printed346–351 independently read and visually collated in full. Earlier cohomological comparison is a named input; not all33pages claimed read.']])
append('FIELD_MIDDLE.tsv',[
 ['Katz1973 canonical-subgroup and U theory','2026-12-04','Classical primary article; complete used proof range independently read','Use canonical-subgroup geometry, trace compactness and conditional p-adic limit; preserve strict height thresholds.','sec:padic-hecke','Printed112–139 read completely; Newton slopes and p5 height example checked directly. No claim of a full122-page source reading.'],
 ['Coleman1995 classicality','2026-12-04','Published primary theorem; complete printed §6 proof independently read','Use strict slope<weight−1 and classical-modular conclusion; separately justify cuspidality in the level-one low-slope application.','sec:padic-hecke','Printed346–351 visually collated in full. Numdam publication record confirms volume7, not volume5 as cited in the2026 preprint. The earlier cohomological construction remains an explicit input.']])
for work,url,scope in [
 ('CAMP_WORK/literature_cache/Guerzhoy_2006_Atkin.pdf','https://math.hawaii.edu/~pavel/publications/atkin.pdf','All7pages independently read during r14 audit; normalized theorem checked, fixed integral scaling noted.'),
 ('CAMP_WORK/literature_cache/Katz_1973_padic_modular.pdf','https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf','Printed112–139 complete canonical-subgroup, trace, compactness and limit argument independently read.'),
 ('CAMP_WORK/literature_cache/Bringmann_et_al_2026_Up.pdf','https://arxiv.org/pdf/2606.14020v1','Theorem1.1 p3 and completepp6–18 independently read; not all19pages claimed read.'),
 ('WEB_SOURCES_DOCUMENTS/Coleman1995.pdf','https://www.numdam.org/item/JTNB_1995__7_1_333_0.pdf','Printed346–351 complete§6 proof independently read and visually collated; prior comparison named input.')]:
    path=BASE.parent/work;b=path.read_bytes()
    append('FETCHED_SOURCES_MIDDLE.tsv',[[work,url,hashlib.sha256(b).hexdigest(),len(b),scope]])
append('SOURCES_MIDDLE.tsv',[['sec:padic-hecke','63/049–053,057–064','Nonauthor audit: Katz1973; Coleman1995ClassicalMiddle; Guerzhoy2006; BringmannEtAl2026']])
append('CHECK_EVENTS_MIDDLE.tsv',[['AUDIT-r14','2026-12-04','GPT-6 Astra Pro; middle nonauthor auditor; inherited effort','Independent source and mathematical audit','Complete raw/prose/record audit; coverage repaired, U29/weight24/ordinary coefficients recomputed, Coleman strict classicality read at source. See MIDDLE_ROOT_ROW_AUDIT.tsv and R14_ARITHMETIC_INDEPENDENT.txt.']])
for key in ['Katz1973 canonical range','Coleman1995ClassicalMiddle']:
    rows(['LITERATURE_MIDDLE.tsv',key,'sec:padic-hecke','PASS','Exact newly recorded primary proof ranges independently read','r14 final amendments checked','The new direct primary citation supports the exact proof mechanism and qualifications, without implying a full-source reading.','Added bounded primary reading record.'])
for key in ['Katz1973 canonical-subgroup and U theory','Coleman1995 classicality']:
    rows(['FIELD_MIDDLE.tsv',key,'sec:padic-hecke','PASS','Exact primary proof ranges independently read','r14 final amendments checked','Standing, scope and proof dependence match the final prose.','Added bounded primary source-status record.'])

