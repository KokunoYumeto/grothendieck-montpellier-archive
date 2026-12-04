"""Manually authored independent r20 decisions; run once, never a row generator."""
import csv,hashlib
from pathlib import Path
from middle_independent_audit import rows,BASE

def amend(name,fn):
 p=BASE/'records'/name
 with p.open() as f:
  rd=csv.DictReader(f,delimiter='\t'); fields=rd.fieldnames; data=list(rd)
 data=fn(data)
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
  w.writeheader();w.writerows(data)

def reading119(data):
 mapping={
 '119_scan208.tex':'sec:abelian-motives-current',
 '119_scan209.tex':'sec:research-programme;sec:abelian-motives-current;sec:rearrangements;sec:functional-ideals;sec:banach-algebras',
 '119_scan230.tex':'sec:k-theory-bridge;sec:riemann-roch;sec:degeneration-bridge;sec:abelian-motives-current',
 '119_scan231.tex':'sec:finite-flat-bridge;sec:crystals-bridge;sec:degeneration-bridge;sec:abelian-motives-current',
 '119_scan232.tex':'sec:abelian-motives-current'}
 for r in data:
  if r['page_file'] in mapping:r['section_or_why']=mapping[r['page_file']]
 return data
amend('READING_119.tsv',reading119)
def reading66(data):
 for r in data:
  if r['page_file']=='66_scan002.tex':
   r['section_or_why']='sec:fppf-cohomology;sec:fppf-duality;sec:conductors-lefschetz;sec:riemann-roch;sec:abelian-motives-current;sec:arithmetic-duality;sec:crystals-bridge;sec:analytic-moduli-bridge;sec:neron-models'
 return data
amend('READING_66.tsv',reading66)
def ideasmiddle(data):
 for r in data:
  if r['id']=='W-M059':
   r['section']='sec:abelian-motives-current;sec:conductors-lefschetz'
   r['what_the_reader_learns']='The operator-ring Euler question has a precise l-adic conductor refinement for an abelian scheme over a curve, obtained componentwise after splitting its semisimple operator algebra; fixed-point and coherent characters are kept distinct.'
   r['example_and_what_it_computes']='For E:y²=x³−x compute L([m])=(m−1)², L(i)=2 and coherent character1+i; for the constant CM family over the three-punctured projective line compute the operator Euler class −[S_i]−[S_−i] of dimension−2.'
 return data
amend('IDEAS_MIDDLE.tsv',ideasmiddle)
def ideasroot(data):
 for r in data:
  if r['id']=='W-R21':
   r['what_the_reader_learns']='The polarization programme connects to the2026 CM Hodge and rationality preprint claims, their detailed construction mechanisms, and the proved conditional implications for full abelian finite-field Tate and the signed Hodge standard pairing.'
 return data
amend('IDEAS_ROOT.tsv',ideasroot)
def litroot(data):
 for r in data:
  if r['work'].startswith('Milne, J. S. (1999). Lefschetz motives'):
   r['statement_used']='Theorems6.1 and7.1 and Proposition7.4 pp19–28: character-kernel intersection, semisimple Frobenius commuting algebra and dimension squeeze proving numerical=homological before the Tate invariant comparison.'
   r['where_read']+=' Independent audit reread complete pp1–3,19–30 and repaired the omitted Proposition7.4 step in prose.'
  if r['work'].startswith('ChatGPT, & Claude. (2026'):
   r['where_read']=r['where_read'].replace('entire1200line source','entire1215line source')
   r['where_read']+=' Independently reread all1215lines, including AppendixA.1. The separate36page OpenAI account supplies the expanded bounded-degree filtration and framed-transport explanation.'
  if r['work'].startswith('Kleiman, S. L. (1968)'):
   r['section']=r['section'].replace(';sec:abelian-motives-current','')
 return data
amend('LITERATURE_ROOT.tsv',litroot)
def fieldroot(data):
 out=[]
 for r in data:
  if r['source']=='Milne2026HTS':
   out.extend([
    dict(source='2611.00244v2; Milne author-hosted November29 revision',date='2026-11-29',standing='Author-hosted report; related Hexagon v2 deposited November27 without refereeing',decision='Include implication overview; use the signed primitive form of the separately listed2002 primary proof',section_or_why='sec:abelian-motives-current',how_checked='All11pages of the November29 author PDF independently read. Hexagon history checked: v1 November9, v2 November27; header date differs. The report is one work, separate from1999 and2002 papers.'),
    dict(source='Milne1999Tate; Lefschetz motives and the Tate conjecture',date='1999',standing='Published after refereeing, Compositio Mathematica117,45–76',decision='Include the proved conditional Hodge-to-Tate implication and its numerical/homological comparison',section_or_why='sec:abelian-motives-current',how_checked='Independent complete reading pp1–3,19–30 of author PDF; exact group intersection and Proposition7.4 dimension squeeze checked. No common rational fibre functor assumed.'),
    dict(source='Milne2002Polarizations; Polarizations and Grothendieck’s standard conjectures',date='2002',standing='Published after refereeing, Annals of Mathematics155,599–610',decision='Include polarization descent and the proved conditional Hodge-standard implication',section_or_why='sec:abelian-motives-current',how_checked='Entire11page author PDF independently read; Proposition1.4, Theorems2.1/3.3 and the sign(−1)^r checked. The source distinguishes l-adic cohomology and arbitrary good Weil theories.')])
  else:out.append(r)
 return out
amend('FIELD_ROOT.tsv',fieldroot)

with (BASE/'records/LITERATURE_MIDDLE.tsv').open('a',newline='') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerow([
 'OpenAI. (2026, October7). Milne’s rationality conjecture for abelian varieties.36page preprint.',
 'Proposition3.1 and Lemmas3.2–3.3 pp8–17: strongly admissible datum, framed period realization and rational scalar normalization; Theorem4.1/Lemmas4.2–4.4 pp17–23: bounded-degree avoidance and largest-defect argument; Proposition5.2/Lemma5.4 pp24–28: Weil dichotomy and rational coefficient extraction; Theorem1.1 and Corollaries6.3–6.4 pp31–33.',
 'sec:abelian-motives-current',
 'https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/paper.pdf; complete36pages independently read. Identical SHA256 to the alphaXiv PDF indexed December3. External Kisin–Zhou, Pappas–Rapoport, Gleason–Lim–Xu and Colmez–Fontaine theorems are named inputs, not claimed freshly re-proved.'])
with (BASE/'records/FIELD_MIDDLE.tsv').open('a',newline='') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerow([
 'OpenAI2026Rationality; official October7 PDF; alphaXiv2612.milne-rationality-abelian-varieties',
 '2026-10-07; alphaXiv index2026-12-03',
 'Unrefereed preprint claim; full connecting proof independently read and checked at stated external inputs',
 'Include direct finite-descent filtration construction, marked uniformization and rational normalization; December3 is not a new theorem date.',
 'sec:abelian-motives-current',
 'All36pages read. Official repository and alphaXiv PDF are byte-identical, SHA256640701a0ea8d8026d2f019e571e052f2d106cad3f5216cf6f7fca0d643873234. Polynomial avoidance, stable maximizer, rational coefficient extraction and cycle specialization checked; no formal certificate or complete re-proof of external lifting machinery claimed.'])

rows(
 ['READING_119.tsv','119_scan208.tex','sec:abelian-motives-current','REPAIRED','Full French/English page reread','Entire r20, including both repaired proof mechanisms','The motivic programme is developed through actual cycles, tensor invariants, Hodge specialization and the conditional Tate/positivity implications. Personal material is omitted.','Replaced stale nuclear/programme locator with this section.'],
 ['READING_119.tsv','119_scan209.tex — standard-conjecture bibliographic portion','sec:abelian-motives-current','REPAIRED','Full French/English bibliography page reread','r20 classical implications','The bibliography supplies leads, not proofs; the source implications and signed pairing are read in Milne’s primary papers. Functional-analytic references are routed separately.','Expanded stale locator into the actual sections.'],
 ['READING_119.tsv','119_scan230.tex — abelian/motivic connection','sec:abelian-motives-current','REPAIRED','Full French/English page reread','r20 opening and specialization construction','The chapter uses the abelian/motivic connection; K-theory, Riemann–Roch and degeneration are separate mathematical units, whose detailed audits are not claimed here.','Added their actual secondary labels.'],
 ['READING_119.tsv','119_scan231.tex — motivic portion','sec:abelian-motives-current','REPAIRED','Full French/English page reread','r20 Hodge-filtration transport','The modern construction makes the filtration, isocrystal, good reduction and special-fibre marking precise. Other deformation and monodromy portions have their own sections.','Added finite-flat, crystals and degeneration labels without claiming their audits here.'],
 ['READING_119.tsv','119_scan232.tex','sec:abelian-motives-current','REPAIRED','Full French/English page reread','r20 motivic conclusions','Second witness of the motivic outlook; no second theorem or private assessment invented.','Replaced stale programme locator.'],
 ['READING_66.tsv','66_scan002.tex — topic5 only','sec:abelian-motives-current','REPAIRED','Complete French page reread; no supplied English exists','r20 operator Euler and family conductor subsections','The original Ogg–Shafarevich connection was missing. Split semisimple-operator multiplicity sheaves reduce the refined K0 Euler identity to the already sourced conductor theorem; constant CM family computes both summands. Other ten topics are outside this row-scope audit.','Added equation eq:abelian-operator-conductor and the worked family example; replaced umbrella locator by all substantive section labels.'],
 ['IDEAS_MIDDLE.tsv','W-M059','sec:abelian-motives-current','REPAIRED','66/002topic5 full French reread','r20 expanded first subsection','Single-variety topological/coherent characters and the family conductor refinement are both explicit. Semisimple coefficient algebra, splitting extension and opposite-action convention are specified.','Updated intended learning, complete example and section labels.'],
 ['IDEAS_ROOT.tsv','W-R21','sec:abelian-motives-current','REPAIRED','119/062–077 independently read in r16–r19;208–209,230–232 fully reread here','Entire r20 including 4×4 intersection calculation, finite-field reductions, filtration and dimension squeeze','The elliptic product matrix has determinant−4 and primitive signed form2I3; point counts5→8 and3→4 agree. New inputs retain preprint-claim status. Classical implications stay conditional and prove their comparison step.','Changed unqualified CM theorem wording to preprint claims and strengthened two omitted bridges.'],
 ['LITERATURE_ROOT.tsv','VanHoftenSempliner2026','sec:abelian-motives-current','PASS','All four mathematical TeX sources independently read completely','r20 complete CM construction','Trace transfer, one-dimensional projector pairing, Picard Albanese input, splitting-character cancellation, doubled value at0, two-stage constant term, real approximation and finite torus Fourier support agree. Published Liu/BMM/GQT inputs are explicit external results.','No claim that those entire external monographs/articles were independently reconstructed.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Hazama2003CM','sec:abelian-motives-current','PASS','Primary pp625–628,632–637,641–655 read completely','r20 codimension-two reduction','Auxiliary CM powers and algebraic contractions are indispensable. The valid character proof spans even weights by antipodal pairs and odd weights≥3 by a four-label coefficient4, without using the false unrestricted7.11–7.12. Negative coefficients are not an effective-cycle decomposition.','No additional prose repair needed.'],
 ['LITERATURE_ROOT.tsv','MilneHTS2026','sec:abelian-motives-current','PASS','All11pages of November29 author PDF independently read','r20 statuses and implication chain','The recent report is distinguished from the older proved conditional theorems; its missing primitive sign is corrected from2002. CM Hodge does not imply a claimed theorem for arbitrary complex non-CM varieties here.','Split FIELD report from its1999/2002 source papers.'],
 ['LITERATURE_ROOT.tsv','Milne2002Polarizations','sec:abelian-motives-current','PASS','Complete11page primary article independently read','r20 polarization descent and specialization','Proposition1.4 tests quotient Weil forms on invariant endomorphisms; Theorem2.1 uses Rosati trace positivity and faithful quotient representation; Theorem3.3 specializes the primitive form and invokes known Lefschetz standard operators. Sign and l-adic scope retained.','None.'],
 ['LITERATURE_ROOT.tsv','Milne1999Tate','sec:abelian-motives-current','REPAIRED','Complete pp1–3,19–30 independently read','r20 group intersection and numerical comparison','P=L intersect S gives equality of numerical motivic groups. The Proposition7.4 characteristic-polynomial dimension squeeze is needed before identifying cohomological invariants; now fully explained.','Added r(f), the two inequalities and faithfulness on Hom spaces; exact proof locator added to record.'],
 ['LITERATURE_ROOT.tsv','ChatGPTClaudeRationality2026','sec:abelian-motives-current','PASS','Entire1215line primary source independently read','r20 full rationality mechanism','CM transport, balanced Weil reduction, projector dichotomy, Rosati-conjugate blocks, simultaneous lifting and normalized specialization match its stated hypotheses. The detailed OpenAI source now supplies the less compressed filtration and framed-realization explanations.','Corrected source line count; retained both source identities and preprint standing.'],
 ['LITERATURE_ROOT.tsv','Kleiman1968 — former r20 label','sec:abelian-motives-current','REPAIRED','Milne2002 actual primary implication proof read here','r20 exact citations','This section directly develops and cites Milne’s proof, not a separately explained Kleiman work. Kleiman remains assigned to the sections that actually develop it.','Removed this overbroad secondary locator; no mathematical strand removed.'],
 ['LITERATURE_MIDDLE.tsv','OpenAI2026RationalityMiddle','sec:abelian-motives-current','PASS','Complete36page official PDF read; repository and alphaXiv hashes match','r20 added filtration, uniformization, scalar and divisor-identity explanations','Bounded degree versus algebraic degree, all subisocrystals over a fixed field, largest total-defect maximizer, finite descent, precise framed marking, common rational intersection scalar and rational coefficient extraction were rederived. Named deep external inputs remain inputs.','New individually sourced work row, exact locators and bibliography entry added.'],
 ['FIELD_ROOT.tsv','2610.00259v2','sec:abelian-motives-current','PASS','Primary landing history and all four proof files','r20 CM claim','Version2 October18 follows October15 initial deposit; header uses initial date. Human-written with extensive AI assistance is correctly reported, without a refereeing or universal certification claim.','Date retained after direct history verification.'],
 ['FIELD_ROOT.tsv','2610.00226v1','sec:abelian-motives-current','PASS','Primary landing and entire source','r20 rationality claim','October13 contributor/authorship and AI provenance match the source. It is not conflated with the36page OpenAI source.','None.'],
 ['FIELD_ROOT.tsv','Milne2026HTS → three individual works','sec:abelian-motives-current','REPAIRED','Current Hexagon history plus complete report and exact older proof ranges','r20 classical implications','One considered work per row: November29 author report related to November27 Hexagon version;1999 published Tate implication;2002 published standard-conjecture implication.','Split the grouped FIELD row and preserved each actual standing and read scope.'],
 ['FIELD_MIDDLE.tsv','OpenAI2026Rationality — October7/December3 dates','sec:abelian-motives-current','PASS','December3 alphaXiv entry and identical October7 official PDF, all36pages','r20 detailed proof account','A new index date is not presented as a new mathematical theorem date. Inclusion is based on the complete primary proof read, not its abstract.','Added separate FIELD work and source provenance.'])

sources=[
 ('CAMP_WORK/literature_cache/VanHoften_Sempliner_2026_Introduction.tex','https://hexagonmath.org/api/v1/works/2610.00259v2/source?path=Sections/Introduction.tex','Complete75line introduction independently read.'),
 ('CAMP_WORK/literature_cache/VanHoften_Sempliner_2026_Reduction.tex','https://hexagonmath.org/api/v1/works/2610.00259v2/source?path=Sections/Reduction.tex','Complete129line reduction independently read.'),
 ('CAMP_WORK/literature_cache/VanHoften_Sempliner_2026_Picard.tex','https://hexagonmath.org/api/v1/works/2610.00259v2/source?path=Sections/Picard.tex','Complete105line Picard section independently read.'),
 ('CAMP_WORK/literature_cache/VanHoften_Sempliner_2026_Theta.tex','https://hexagonmath.org/api/v1/works/2610.00259v2/source?path=Sections/Theta.tex','Complete318line theta section independently read. External Liu/BMM/GQT proofs are not claimed fully reread.'),
 ('CAMP_WORK/literature_cache/Madapusi_2026_Rationality.tex','https://hexagonmath.org/api/v1/works/2610.00226v1/source?path=milne-rationality.tex','Complete1215line proof, appendix and references independently read.'),
 ('CAMP_WORK/literature_cache/Hazama_2003_CM.pdf','https://www.jstage.jst.go.jp/article/kyotoms1969/39/4/39_4_625/_pdf/-char/en','Complete printed625–628,632–637,641–655 independently read; valid kernel-character proof checked with false7.11–7.12 qualified.'),
 ('CAMP_WORK/literature_cache/Milne_2026_HTS.pdf','https://www.jmilne.org/math/xnotes/HTS.pdf','Complete11page November29 report independently read; primary deposited history checked separately.'),
 ('CAMP_WORK/literature_cache/Milne_2002_Polarizations.pdf','https://www.jmilne.org/math/articles/2002aP.pdf','Complete11page primary article independently read; quotient positivity and signed primitive specialization proof.'),
 ('CAMP_WORK/literature_cache/Milne_1999_Tate.pdf','https://www.jmilne.org/math/articles/1999bP.pdf','Complete author pp1–3,19–30 independently read; Theorem6.1, Theorem7.1 and full Proposition7.4 dimension squeeze.'),
 ('WEB_SOURCES_MIDDLE/OpenAI_2026_Milne_Rationality_repository.pdf','https://raw.githubusercontent.com/openai/math/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/paper.pdf','All36pages independently read through byte-identical alphaXiv PDF; complete connecting proofs checked at named external inputs.'),
 ('WEB_SOURCES_MIDDLE/OpenAI_2026_Milne_Rationality_Oct7.pdf','https://www.alphaxiv.org/abs/2612.milne-rationality-abelian-varieties.pdf','All36pages read; indexed December3, primary PDF dated October7, identical to official repository.')]
with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for rel,url,scope in sources:
  p=BASE.parent/rel;b=p.read_bytes()
  w.writerow([rel,url,hashlib.sha256(b).hexdigest(),len(b),'Independent r20 audit: '+scope])
with (BASE/'records/CHECK_EVENTS_MIDDLE.tsv').open('a',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 for id,outcome in [
  ('W-M059','Operator-conductor refinement checked by split semisimple multiplicity sheaves and componentwise GOS. Constant CM family over P1 minus three points has Euler class−[S_i]−[S_−i].'),
  ('thm:cm-to-tate','Independent Milne1999 full proof read: character intersection plus commuting-algebra dimension squeeze established before cohomological invariants. Omitted squeeze repaired in prose.'),
  ('thm:milne-rationality-2026','Both15page cleanup and36page official source fully read. Direct bounded-degree filtration, stable maximizer, rational scalar normalization, framed transport and divisor coefficient extraction checked at explicit external inputs; retains unrefereed claim status.'),
  ('W-R21','CM trace transfer, surface projector duality, doubled theta constant term, torus Fourier support, signed primitive pairing and finite-field examples independently checked at named classical inputs; no universal or formal certification asserted.')]:
  w.writerow([id,'2026-12-04','GPT-6 Astra Pro; independent middle auditor; inherited effort','targeted proof check',outcome])
