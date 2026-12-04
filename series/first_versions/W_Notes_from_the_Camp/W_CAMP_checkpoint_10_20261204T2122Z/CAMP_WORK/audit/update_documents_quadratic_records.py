"""Manually authored after complete raw and stated primary-source readings; execute once."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def ap(n,rows):
    with (R/'records'/n).open('a') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
ap('SOURCES_READ_DOCUMENTS.tsv', [[
 'sec:quadratic-forms',
 'Cote56 scans036–039, complete four leaves reread in French beside English before writing. Signed public Delzant1962 offprint, not a Grothendieck theorem. No His passage selected.',
 'Delzant1962 entire pp1366–1368 plus colophon. EKM2008 §§2–5 pp19–31 fully read, including missing short portion after output truncation; §14 pp63–64; Theorem35.10/Remark35.11 pp150–152 with visible preceding35.7–9 read. Schulze-Pillot author notes Definition/Lemma1.31 and full first assertion of Theorem1.32 pp10–11; Theorem7.22 and §§7.3 pp90–93, especially full Proposition7.28 proof; p93 visually inspected. Cassou-Nogues/Erez/Taylor2000 §1.e.1 pp614–615, p615 visually inspected; §§1.e.2–4 pp615–617 also read in extracted text but not imported as a proof of universal invariants. MilneCFT2020 VIII full Theorem3.5 proof and Propositions3.7–3.9/Corollary3.10 pp235–238; Proposition6.2 through6.11 pp251–255, Theorem6.3 and6.10 proofs fully read. Class-field norm principles remain identified classical inputs. General Milnor comparison cross-referenced to middle chapter, not independently duplicated.'
]])
ap('LITERATURE_READ_DOCUMENTS.tsv',[
 ['Elman, R., Karpenko, N., & Merkurjev, A. (2008). The Algebraic and Geometric Theory of Quadratic Forms. AMS Colloquium Publications56.',
  'Theorem4.7 pp22–23 binary presentation; §4.B p24 GW augmentation J^r≅I^r; §§5 pp28–31 total classes and Lemma5.6; Theorem14.3 pp63–64 Clifford invariant; Theorem35.10/Remark35.11 pp150–152 limits of classification.',
  'sec:quadratic-forms','https://sites.ualberta.ca/~karpenko/publ/Kniga.pdf; exact used proofs read; complete §§2–5 pp19–31 read. No claim to have read whole435-page book.'],
 ['Schulze-Pillot, R. (2020). Lecture Notes on Quadratic Forms and their Arithmetic. Author notes; arXiv2008.12847, v2 dated21March2021.',
  'Theorem1.32 pp10–11 reflection generation, first assertion; Proposition7.28 p93 exact mod8 Hasse/Clifford normalization and proof, with §§7.3 pp91–93.',
  'sec:quadratic-forms','https://www.math.uni-sb.de/ag/schulze/rsp_lecturenotes_quadraticforms.pdf; author-hosted version retrieved4December2026, possibly newer than arXiv as author page states. Full used proof portions read; p93 visually checked.'],
 ['Cassou-Noguès, P., Erez, B., & Taylor, M. J. (2000). Invariants of a quadratic form attached to a tame covering of schemes. Journal de théorie des nombres de Bordeaux12(2),597–660.',
  'Section1.e.1 pp614–615 orthogonal central extension defining w2, and warning that a different Pin convention gives w2+w1².',
  'sec:quadratic-forms','https://jtnb.centre-mersenne.org/item/JTNB_2000__12_2_597_0.pdf; exact definition read and p615 visually checked. Field diagonal cocycle explicitly recomputed in this chapter; main tame-covering theorem not imported.'],
 ['Milne, J. S. (2020). Class Field Theory. Version4.03,6August2020.',
  'VIII Theorem3.5 pp235–238 isotropy local-to-global; Proposition3.9 p238 quaternion norms; Theorem6.3 p252 Hasse-Minkowski; Remark6.6 p253 S versus epsilon normalization; Proposition6.9/Theorem6.10 pp254–255 local classification.',
  'sec:quadratic-forms','https://www.jmilne.org/math/CourseNotes/CFT.pdf; full displayed proof portions read, with local/global norm principles explicitly retained as class-field-theoretic inputs.']
])
ap('FIELD_READ_DOCUMENTS.tsv',[
 ['Delzant1962Quadratic','1962-09-10','Published original note; complete supplied source read','Included','sec:quadratic-forms',
  'Rank-enriched target and ordinary versus signed determinant made explicit. Clifford comparison given with actual mod8/determinant correction from read primary source; no claim that an unavailable Springer convention has been refuted. Historical questions answered via modern degree-two comparison.'],
 ['ElmanKarpenkoMerkurjev2008','2008','Published monograph; exact used proof portions read','Included','sec:quadratic-forms',
  'Binary chain presentation, total characteristic-class descent, J^r≅I^r, and higher vanishing formula read at proofs. Laurent-series 3-fold Pfister example independently checked by valuation parity.'],
 ['SchulzePillot2020Quadratic; arXiv2008.12847','2020; arXivv2 2021-03-21; author version retrieved2026-12-04','Author course notes; primary mathematical treatment; relied proof portions read','Included','sec:quadratic-forms',
  'Exact Proposition7.28 normalization visually checked and verified in ranks1–4; reflection-generation induction read. No assertion that this author PDF is byte-identical to arXivv2.'],
 ['CassouNoguesErezTaylor2000','2000','Published after refereeing; relevant construction read','Included for specified central extension','sec:quadratic-forms',
  'Section1.e.1 p615 inspected as original page; own field-valued diagonal sign cocycle identifies w2. General covering formula not relied on.'],
 ['Milne2020CFT','2020-08-06','Author course notes; relevant complete proofs read','Included','sec:quadratic-forms',
  'Local represented-value induction and Hasse-Minkowski proof read. Distinguishes Milne S with diagonal pairs from epsilon=w2; substantive local/global norm inputs named.']
])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
checks=[
 ('W:QUAD:GW','raw and primary proof reading','GW is cancellative group completion with integer rank, W its hyperbolic quotient. Binary relation uses vectors(1,1),(b,-a), second coefficient ab/(a+b); full binary chain presentation read in EKM. Raw additive square-class notation is not field addition.'),
 ('W:QUAD:SW','raw and primary proof reading','Kummer H1 and H2=Br2, quaternion cups, total product and binary-move invariance checked. w1 is unsigned determinant; hyperbolic plane has w1=(-1). Whitney product and formal inverse treat virtual forms.'),
 ('W:QUAD:tensor','independent symbolic derivation','Roots xi+yj give w1=sX+rY and w2=sX2+rY2+C(s,2)X²+C(r,2)Y²+(rs−1)XY. Counts pairs with equal/different indices; line-times-binary example checks coefficients. Target addition is total-class multiplication, tensor law is separate.'),
 ('W:QUAD:Clifford','primary proof reading and independent computation','Schulze-Pillot7.28 p93 visually read. w2=c(q)-c(1^n)+floor((n−1)/2)(−1,det q). Four-rank Clifford generators give (a,b) tensor(-abc,-abd); real -111 form has cw0, baseline1111 has H, correction cancels. No refutation of unread Springer normalization.'),
 ('W:QUAD:Pin','primary construction and independent cocycle','Specified reflection lifts ei²=1 and pairwise anticommutation. Lift of diagonal Galois cocycle produces sign sum_{i>j}chi_i(sigma)chi_j(tau), class w2. Cassou-Nogues/Erez/Taylor p615 explicitly distinguishes alternative Pin convention adding w1².'),
 ('W:QUAD:real','independent proof and arithmetic','(1+ut)^n binary factorization recovers every negative-index digit; n13 yields degrees0,1,4,5,8,9,12,13, rank16 signature−10. Integral virtual exponents inject viaZ→Z2. Rank5 indices1/5 agreew1,w2 but differw4; rank coordinate necessary.'),
 ('W:QUAD:local-global','primary proof reading','Milne VIII3.5 and6.3/6.10 full used proofs read. Local norm pairing classifies represented values; quaternion norm surjectivity handlesrank4; common represented line permits induction. Weak approximation plus norm principles yields isotropy local-global, then cancellation. S=epsilon(-1,det) normalization kept.'),
 ('W:QUAD:augmentation','primary and independent proof','KernelGW→W isZH withrank2; tensorH withq givesrank(q)H. HenceJ→I injective and onto by subtractingrank/2 H; productsJ^r≅I^r. Product(<a>−1)(<b>−1) total class starts1+(a)(b)t².'),
 ('W:QUAD:historical-questions','checked cross-reference','The two1962degree2questions becomeJ²/J³→Br2 injection and quaternion generation. Referred to middle eq:clifford-milnor and thm:milnor-comparison; no unsupported claim that the historical questions remain open.'),
 ('W:QUAD:higher-limit','primary formula and independent example','EKM5.6 and5.9 full proof read: totalw onJ^n first possible degree2^(n−1), coefficient symbol times(-1)^(2^(n−1)−n). OverC((x))((y))((z)), iterated Pfister anisotropic by even/odd valuation induction but totalw1 since-1square. Equal rank8 hyperbolic comparison shows higherMilnor invariant is not generalw3.')
]
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o] for i,t,o in checks])
ap('SEARCH_DOCUMENTS.tsv',[
 ['2026-12-04','RD56;RD57','primary-source normalization follow-up; prior newestarXiv/web searches already recorded',
  '"Stiefel Whitney" "Clifford invariant" "(-1"; "Pin" "Hasse-Witt" "w2" quadratic form; Schulze-Pillot quadratic forms arithmetic',
  'Retrieved EKM complete author book, MilneCFT, Schulze-Pillot author notes and Cassou-Nogues/Erez/Taylor original journal PDF. Exact mod8 formula and specified central extension verified at source.',
  'Use these explicit primary conventions. Springer1959 original unavailable and excluded from direct theorem reliance; do not infer an error in its uninspected construction.']
])
# Resolve preliminary source tasks without rewriting the actual historical search log.
p=R/'records'/'LITERATURE_READ_DOCUMENTS.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[0].startswith('Delzant, A. (1962)'):
        row[1]='Complete pp1366–1368 total Stiefel–Whitney construction, rank data, real/number-field classification and two degree-two questions. Normalized Clifford comparison now given explicitly using Schulze-Pillot7.28; no claim about unavailable Springer wording.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=R/'records'/'FIELD_READ_DOCUMENTS.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[0].startswith('Springer1959;'):
        row[3]='Not used as a proof source'
        row[4]='sec:quadratic-forms uses explicit normalization from read modern primary treatments; no claim of an error in Springer or that its historical convention was inspected.'
        row[5]='Metadata corroborated, original text not retrieved. Mathematical normalization resolved by Schulze-Pillot Proposition7.28 and direct Clifford/cocycle computations; final decision is exclusion from direct reliance, not a pending task.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=R/'records'/'READING_56.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[1]=='56_scan037.tex':
        row[3]='For a diagonal form, w=product(1+[a_i]); w1 is unsigned determinant and w2 the pairwise symbol sum. The chapter makes the Clifford normalization explicit: w2=c(q)-c(1^n)+floor((n−1)/2)(−1,det q); no historical-source error is inferred.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
with (R/'READING'/'56.md').open('a') as f:
    f.write('\n\n### Writing-stage verification: complete section 84\n\nAll four supplied leaves were reread beside English. The preliminary Clifford-source task is resolved mathematically by the exact convention in Schulze-Pillot Proposition7.28, p93, read with proof and inspected visually. With c(q) the full even-rank or even-part odd-rank Clifford Brauer class, w2(q)=c(q)-c(1^n)+floor((n−1)/2)(−1,det q). The source cited by Delzant, Springer1959, remains unavailable and is not directly relied upon; no error in its uninspected normalization is asserted. The positive-reflection lift cocycle is computed explicitly, with a precise warning that alternative Pin conventions addw1². EKM §§2–5 pp19–31 and the relevant Clifford/classification portions were fully read. Milne supplies the actual local classification and Hasse-Minkowski proof architecture, with norm-theoretic inputs named. The two1962questions are answered by cross-reference to the modern Milnor comparison after the explicit J^r≅I^r identification. An iterated Laurent-series Pfister example computes the failure of totalw to classify forms over arbitrary fields; it is a classical example derived from EKM5.6, not a new finding.\n')
with (R/'OPEN_DECISIONS.md').open('a') as f:
    f.write('\n\n### Quadratic-form normalization: final source decision, 4 December 2026\n\nThe cited Springer1959 article could not be retrieved. Rather than infer its unexpanded convention from an ordinary Brauer difference, section84 defines the Clifford convention and states the exact correction from a read primary source, Schulze-Pillot7.28, corroborated by the full rank-four calculation and the specified orthogonal lifting cocycle. Springer is excluded from direct reliance. This resolves the mathematical exposition while leaving historical attribution honest; it does not assert an error in Delzant or Springer. The retained rank coordinate and GW/W distinction resolve the other preliminary ambiguities.\n')
print('Saved quadratic-form source, literature, field, check and reading records.')
