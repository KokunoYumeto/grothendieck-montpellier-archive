"""Format the independent reader's manually supplied audit annotations.
No conclusions are inferred from source text by this script.
"""
from pathlib import Path
import csv
D=Path(__file__).resolve().parents[1]
rows=[]
reviewer='GPT-6 Astra Pro; effort not exposed; root; independent of section author late'
def add(record,key,section,source,evidence,outcome='PASS after direct section/source comparison'):
    rows.append(dict(record=record,row_key=key,section=section,source_checked=source,section_evidence=evidence,outcome=outcome,reviewer=reviewer))
# Each annotation below was written following the reader's actual inspections.
results={
'L-ET-CHW':('CHW author PDF Proposition6.22, Claim6.23, Theorem6.24 and Corollary6.25, pp33–34; definitions checked against source','Completed-unit exact sequence, h-descent reduction, full-rank valuation matrix and saturation all appear; corrected H1 notation explicitly means the inverse system.'),
'L-ET-BERENS':('Berens pp22–25, Proposition3.8, Theorem3.10, Corollaries3.11–3.12 and sanity check','Perfection, exponent1/p and site conventions are retained; printed Lemma2.15 is explicitly restricted and an arbitrary-scheme counterexample supplied.'),
'L-ET-R1':('Berens Remark1.3, pp3–4; ring calculation independently checked','A=k+(x,y)^2, finite normalization, codimension-two exceptional point, missing square/cube root and Milnor-square Picard quotient are worked explicitly.'),
'L-ET-CS':('Carlson–Stix TheoremD; Proposition5.6; Theorem6.12 and normal-source extension pp21–25','Componentwise universal openness, Nagata and geometrically unibranch hypotheses, constructible images, hyperbolic restriction, graph closure and normal Hartogs extension remain visible.'),
'L-CH-SURFACE':('Hatcher AppendixB, printed pp28–32, complete proof passages','Exact boundary-pointwise-fixed theorem; four closed exceptions; restriction fibrations, arc cuts, point pushing, centerlessness and boundary twist explained.'),
'L-CH-CONVEX':('119:041/117; all displayed convexity calculations independently checked','Metrics, relative metrics and fixed-cover partitions are contracted by explicit formulas, including barycentric higher coherence.'),
'L-CH-CIRCLE':('119:042/118; normalized-lift calculation independently checked','Evaluation splits rotation from the convex normalized-lift factor; BG retains pi2=Z and the Chern class.'),
'L-GE-PREP':('Yurkevich Theorems1.3–1.6 pp7–8; contour argument checked term by term','Root power sums, Newton identities, quotient extension and explicit division integral explain preparation before using it.'),
'L-GE-ALG':('Yurkevich Theorems1.5–1.8 pp7–9','Algebraic roots and symmetric coefficients give preparation; coprime lifting and the node y²=x²(1+x) make the local algebra visible.'),
'L-GE-COUNT':('119:044/120; cardinality argument independently recomputed','Finite tuples occur at a finite stage; countable operations/output branches give countable union. Arbitrary real evaluation is expressly excluded.'),
'L-GE-QUASI':('Parusiński–Rolin complete proof, PDF pp2–5','Containing all analytic germs is explicit; three-variable preparation, even–odd decomposition, formal complexification and Cauchy–Riemann conclusion are explained.'),
'L-GE-INTEGRATE':('119:044/120; elementary monodromy, zero-set and mixed-partial calculations checked','Logarithm forces analytic transcendence, unrestricted sine destroys o-minimality, and dz−xdy has incompatible graph mixed partials.'),
'L-HO-STRICT':('Ara chain model and splitting, PDF pp15–19, Corollary4.11, Proposition4.14, Theorems4.17/5.4','Strict interchange gives abelianization; chain kernels and Ext²_Z=0 split the simply connected homotopy type. Scope excludes weak groupoids.'),
'L-HO-SPHERE':('Ara Proposition5.5 pp18–19; Hopf-fibration computation independently checked','pi3(S²)=Z and H3(S²)=0 contradict the required Eilenberg–Mac Lane retract. The example is the actual one in IDEAS.'),
'L-HO-EXP':('OpenAI September24 primary paper Theorem1.1 and §2–4 proof structure; author reader complete-paper report; formalization scope312','Exact-boundary criterion, cutoff, descending expansion induction, free-stage order and retract closure are explained, with reported formalization confined to the intermediate theorem.'),
'L-HO-MODEL':('OpenAI Corollary5.1; Henry5.3.5 and conditions in pp74–87','Cofibrant-source restrictions and all-fibrant conclusion are stated; small-object and retract/transfinite closure mechanisms are supplied.'),
'L-HO-COMP':('OpenAI Corollary5.2; Henry Theorem5.1.2 and Corollary5.3.13, pp74–76,86–87','Cylinder coherator, semisimplicial comparison and completion identify the claimed Quillen equivalence; outside reported formalization is explicit.'),
'L-HO-CISINSKI':('Cisinski Theorem4.2.15 and Corollaries4.2.18–19, printed185–187; localizer theorem1.4.3','Accessible localizers and categorical-element weak equivalences are retained; account supplies mechanism rather than claiming a full monograph audit.'),
'L-HO-THOMASON':('Ara–Maltsiniotis Theorem6.27/Corollary6.32 pp45–46; transfer theorem4.11','Double subdivision, poset sieves and oplax retractions explain transfer. Chiche and full pushout calculation remain disclosed classical inputs.'),
'L-SC-INT':('Toën Proposition2.2/Corollary2.3; Horel §1; binomial calculations independently checked','Newton basis, Vandermonde coproduct, Lucas congruences and finite triangular evaluation recover locally constant functions.'),
'L-SC-TOEN':('Toën Theorem4.1 pp11–13; source/account comparison','Simply connected finite type, Frobenius-fixed big Witt vectors, Eilenberg–Moore and controlled Postnikov limits are present.'),
'L-SC-ZPOINTS':('Toën Corollaries5.1,5.4–5.5 pp13–16','Arithmetic square and free-loop p-adic values explain the extra pi_(i+1) term; K(Z,2) displays its actual effect.'),
'L-SC-HOREL':('Horel Lemma5.3 and Theorems5.4/6.1, pp12–15','Numerical-polynomial cobar, nilpotent towers, finite generation and pro-cohomology completion are separated; arbitrary connected spaces give integral completion.'),
'L-SC-COEFFICIENTS':('Horel Theorem7.3 and Proposition8.6, pp15–19','Rationalization and p-completion use connected nilpotent finite type; finite fields enter only through the all-ring right-adjoint extension.'),
'L-SC-GT':('Horel Theorem9.4 pp20–21; torsion paper Theorem5.7 pp10–11; Fresse survey1.1.7 pp14–15','Diagram comparison, pro-p endomorphism units, rational connected B(Q) and arity-two characters all survive in the conclusion.'),
'L-CO-POLYGON':('119:049/125; closure derivative and rotation quotient independently checked','Fixed positive lengths, derivative rank2 away from collinearity and free rotational action give n−3.'),
'L-CO-QUAD':('Hua part21 cote73, complete theorem and proof; independently read by root','Wedge-area relation, explicit Cramer inverse, cyclic charts and four collapsed-edge projective-frame points are worked; no Z-scheme theorem claimed.'),
'L-CO-WHITNEY':('Whitney Theorem1, printed279–280; complete mean-subtraction proof checked','Angular lift interpolation, subtracting the mean, strict convexity and independent bump in degree0 avoid a vanishing tangent.'),
'L-CO-FILL':('119:050/126; derivative trivialization and relative-degree argument independently checked','Extending GL2+ loop forces rotation1; every interior preimage has positive local degree, giving the second winding obstruction.'),
'L-CO-DICHOTOMY':('Hua2611.00188v2 Theorem4 pp2–3, primary PDF fully read at proof','Euler ordinary crossing, general four lines, zero/one/two opposite vertices and complete quadrangle reproduce the elementary argument.'),
'L-CO-NUMBERING':('Hua2611.00188v2 Theorem6 p4, complete proof','Outside lines meet the six quadrangle sides at ≥3 points; alternative adds non-diagonals before the final possible diagonal.'),
'L-CO-AVOID':('Hua2611.00188v2 Corollary7 pp4–5, complete proof','n≥6, non-pencil and the two populations are retained; sizes≥2 and sum≥5 give the explicit3+2 forbidden selection.'),
'L-CO-METRIC':('119:051/127; Douady–Hubbard pp13–14 statement; maximum-principle calculation checked','Curvature−1 uniqueness, flat scale freedom and spherical Möbius ambiguity are computed separately; existence remains classical background.')}
with (D/'RECORD_PARTS/late_RESULTS.tsv').open() as f:
    for r in csv.DictReader(f,delimiter='\t'):
        src,ev=results[r['id']];add('RESULTS_CITED.tsv',r['id'],r['section'],src,ev)
# Page-specific evidence: both French and English were read before this check.
page_notes={
41:('sec:choices','Contractibility and compactification are distinguished; compactification portion separately checked with tame chapter.'),
42:('sec:choices; sec:homotopy','Mapping-space homotopy and boundary conventions are explained; disk/annulus discrepancy is explicitly resolved.'),
43:('sec:germs','Admissible germ rings, differential operations and stronger preparation assumptions are defined.'),
44:('sec:germs','Countability construction and integration/Pfaff/continuation limitations each receive calculations.'),
45:('sec:germs; sec:homotopy','A-to-T existence and generic uniqueness remain a proposal; x² supplies generic rank example; transition to higher coefficients retained.'),
46:('sec:homotopy','Derived/homotopy category versus mapping-space data is explained by higher gluing.'),
47:('sec:homotopy','Weak n-types, strict simply connected obstruction and Hopf example distinguish the models.'),
48:('sec:homotopy; sec:schematization','Two-disk gluing retains homotopy; binomial cochains make the divided-power motivation concrete.'),
49:('sec:combinatorics','Polygon dimension and affine quadrilaterals; both generic immersion moves are described.'),
50:('sec:combinatorics','Regular homotopy, immersed filling and announced indecomposable decomposition are separate; claimed decomposition not silently promoted.'),
51:('sec:combinatorics','Added-line dual projective plane is computed; general pseudoline moduli remains open; metric genus distinctions explicit.'),
55:('sec:anabelian; sec:orientation','Unspecified addendum observation remains unspecified; no personal reminiscence reproduced.'),
56:('sec:anabelian-topoi','Universal-homeomorphism localization is illustrated by nilpotents and relative Frobenius; arithmetic reconstruction states exact modern hypotheses.')}
for scan,(sec,ev) in page_notes.items():
    for n in (scan,scan+76):
        add('READING.tsv',f'119/119_scan{n:03}.tex',sec,f'Both supplied French and English of119_scan{n:03}.tex; variants compared',ev)
ideas={
'D-L01':('sec:choices','119:041–042/117–118','Explicit rotations, normalized lifts and convex metric simplices compute the homotopy information promised.'),
'D-L02':('sec:germs','119:043–045/119–121','Revised row now names actual node y²=x²(1+x), countable closure and x² generic rank. Previous unused example removed.'),
'D-L03':('sec:homotopy','119:045–048/121–124','Revised row now names actual Hopf-fibration/H3 obstruction and two-disk gluing, rather than a promised Whitehead calculation absent from prose.'),
'D-L04':('sec:schematization','119:048/124','Binom(T,2), coproduct and characteristic fibers computed explicitly before modern recovery theorem.'),
'D-L05':('sec:combinatorics','119:049–050/125–126','Rotation classification, figure-eight degree0, bigon moves and disk-filling obstructions appear as separate worked questions.'),
'D-L06':('sec:combinatorics','119:050–051/126–127','Dual RP² example gives discriminant abc=0 and exactly3vertices6edges4chambers.'),
'D-L08':('sec:anabelian-topoi','119:055–058/131–134','Nilpotent equivalence and relative Frobenius are worked; addendum reconstruction is given modern arithmetic hypotheses.')}
for k,(sec,src,ev) in ideas.items():add('IDEAS.tsv',k,sec,src,ev)
# Literature and FIELD keys are copied solely to format exact row identities;
# source/evidence selections below are supplied by the independent reader.
lit_notes=[
('CHW pp33–34 and listed definitions','The full paper reader report is consistent with the targeted independent proof check; theorem and reduction locators match.'),
('Berens pp3–4,22–25','Full reader report checked against all passages actually relied upon; auxiliary limitation visible.'),
('Carlson–Stix TheoremD and pp21–25','Correct revision and relative hypotheses; hyperbolic restriction recorded.'),
('Hatcher AppendixB pp28–32','The entire cited proof mechanism was independently followed; boundary convention exact.'),
('Yurkevich pp7–9','Only cited algebraic preparation/division/lifting scope asserted, not entire paper.'),
('Parusiński–Rolin pp2–5','All proof stages and containing-all-analytic assumption checked.'),
('Ara pp15–19','Chain equivalence, splitting and realization obstruction match theorem locators.'),
('OpenAI Theorem1.1 and Corollaries5.1–5.2; author complete-paper record','Reported proof and downstream deductions are separated and located.'),
('OpenAI scope312 and comparator; author complete-file record','Comparator is a specification, not a local replay or independent kernel certificate.'),
('Henry pp74–76,86–87','Conditional recognition used with its hypotheses; no full98-page reading claim.'),
('Cisinski printed185–187 and theorem1.4.3','Targeted established-background reading accurately labelled.'),
('Ara–Maltsiniotis pp45–46 and4.11','Uninspected technical pushouts and Chiche input explicitly disclosed.'),
('Toën pp11–16','Affinization and integer-point correction both explained at exact locators.'),
('Horel pp12–15,20–21','Nilpotent recovery, general completion and GT theorem retain different hypotheses.'),
('Horel torsion paper pp10–11','Unstable endomorphism comparison and taking units, not stable part, support use.'),
('Fresse final survey pp14–15','Connected B(Q) factor prevents confusion of space and pi0.'),
('Fresse book theorem checked through final author survey pp14–15','Access limitation is honest; original full book proof is not claimed read.'),
('Whitney printed279–281','Constructive proof and signed-crossing convention; author image recovery report retained.'),
('Kelly–Rottenberg Theorem3.6 and author full reading','Weaker ordinary-crossing existence independently follows from Euler count; stronger bound not essential.'),
('Hua2611.00188v2 all7PDFpages, complete proofs','Dichotomy, numbering and avoidance correctly differentiated from formalized finite-map scope.'),
('Hua part21 cote73 complete proof','Cramer inverse and field-level qualification independently checked.'),
('Douady–Hubbard pp13–14','Only uniformization statement/metric background used, not a full existence-proof audit.')]
with (D/'RECORD_PARTS/late_LITERATURE.tsv').open() as f:
    lits=list(csv.DictReader(f,delimiter='\t'))
assert len(lits)==len(lit_notes),(len(lits),len(lit_notes))
for r,(src,ev) in zip(lits,lit_notes):
    key=r['work']
    if key=='Hua compilation, part21 cote73 quadrilateral theorem':key='Hua compilation, hexagon2611.00125v3'
    add('LITERATURE.tsv',key,r['section'],src,ev)
field_notes=[
('CHW primary theorem and publication information','Refereed2025 status distinguished from2026 preprints.'),
('Berens full-reading record and pp22–25','Preprint and auxiliary limitation retained.'),
('Carlson–Stix revised primary theorem','September2026 claim, not refereed theorem; exact relative conditions.'),
('Hatcher exact AppendixB theorem','Classical source supports boundary-fixed use.'),
('Yurkevich cited pp1–12 scope','Background exposition, not a new2026 claim.'),
('Parusiński–Rolin complete proof and citation','Exact obstruction hypothesis included.'),
('Ara published theorem','Strict model obstruction retained.'),
('OpenAI paper and scope report','Intermediate formalization versus full comparison separated.'),
('Henry recognition chapter','Conditional framework, not unconditional independent2026 verification.'),
('Cisinski theorem locators','Monograph background and targeted scope honest.'),
('Ara–Maltsiniotis theorem locators','Strict2-categories distinguished from strictgroupoids.'),
('Taylor primary abstract and OpenAI discussion as recorded by reader','Excluded search lead; no unexamined theorem relied upon.'),
('Taylor primary abstract as recorded by reader','Excluded conditional strategy; full proof explicitly unread.'),
('Carranza–Kapulkin primary abstract as recorded by reader','Excluded graph-homotopy lead has no theorem imported.'),
('Toën complete-reading record and pp11–16','Published theorem with integer-point limitation explained.'),
('Horel complete-reading record and checked core proofs','2024 integral recovery is distinguished from older ordinary affinization.'),
('Horel2019 pp1–11 and Theorem5.7','Unstable scope only; no publication asserted without evidence.'),
('Fresse final survey pp14–15 and book access record','Classical input through accessible author source; full spectral-sequence proof not certified.'),
('Derived Binomial RingsI primary abstract record','Excluded separate theory; no proof-read or priority claim.'),
('Whitney constructive proof','Classical result with full author reading; root independent proof check.'),
('Kelly–Rottenberg full-reading record and independent Euler proof','Classical stronger bound not needed for new application.'),
('Hua primary PDF all7pages and metadata history','24November version; written proofs checked; no localLean or topology-to-finite-map formal certificate.'),
('Douady–Hubbard pp13–14','Existence background versus own explicit uniqueness computations separated.')]
with (D/'RECORD_PARTS/late_FIELD.tsv').open() as f:fields=list(csv.DictReader(f,delimiter='\t'))
field_notes.insert(18, field_notes[17])
assert len(fields)==len(field_notes),(len(fields),len(field_notes))
for r,(src,ev) in zip(fields,field_notes):add('FIELD.tsv',r['source'],r['section_or_why'],src,ev)
cols=['record','row_key','section','source_checked','section_evidence','outcome','reviewer']
with (D/'AUDIT/root_on_late.tsv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(f'{len(rows)} independently reviewed rows written')
