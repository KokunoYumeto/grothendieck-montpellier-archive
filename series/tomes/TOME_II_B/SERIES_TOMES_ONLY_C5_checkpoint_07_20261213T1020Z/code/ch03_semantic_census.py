#!/usr/bin/env python3
"""Reproducible, source-specific Chapter 3 scope census. No master mutations.

The mappings below are explicit editorial judgments made after reading the
named statement fields. They are not inferred from label presence or keywords.
Counts describe occurrences and scope groups, never proved theorem totals.
"""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,re,hashlib,datetime
BASE=Path(__file__).resolve().parents[2]
ROOT=BASE/'TOME_II_B'; OUT=ROOT/'records/research'
OLD=Path('source/draft/HEXAGON_SERIES_II_MOTIVES_FINAL_20261203T1949Z')
NEW=Path('source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z')
UPD=Path('source_updates/TOME_II_B_in_001/extracted')
CANON=Path('source/volumes/VOL_III_A_MOTIVES/papers/chow_relations/VOL_III_A_MOTIVES_papers_chow_relations.tex')
hashes={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);p=p if p.is_absolute() else BASE/p
 b=p.read_bytes(); hashes[str(p.relative_to(BASE))]=sha(b);return b.decode()
def table(p):return list(csv.DictReader(read(p).splitlines(keepends=True),delimiter='\t'))
def write(name,rows,cols=None):
 cols=cols or list(rows[0]);p=OUT/name
 with p.open('w') as f:
  w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows({k:r.get(k,'') for k in cols} for r in rows)
 return p

def clean_statement(s):
 # Recover exact nested statement fields without printing a proof field.
 for key in ['statement','as_he_states']:
  m=re.search(r'"'+key+r'"\s*:\s*"((?:[^"\\]|\\.)*)"',s)
  if m:
   try:return json.loads('"'+m.group(1)+'"')
   except json.JSONDecodeError:pass
 return s

# id | title | precise retained scope / residual
DATA=r'''001|Point/diagonal subring and rational cycle map|Smooth projective connected positive-dimensional X over an algebraically closed field; a rational degree-one mark; rational source coefficients and a specified characteristic-zero Weil field. Definition only, not a proof of injectivity.
002|Low powers, spanning lists, and transcription corrections|All one-, two-, three-factor products; the P1 dependence δ12=y1+y2; positive dimension; lists are spans, not universal bases. Preserve the ambient X×X and third-index corrections separately from the table proof.
003|Pointed partitions and equality loci|Partitions of {0,…,k}; the distinguished block is allowed to be empty after removing0. An empty marked block contributes no free factor; dimensions and codimensions must use that convention.
004|Graph multiplication and marked joins|Unmarked connected tree/one-cycle/higher-cycle contributions δ,χ times points,0; marked components survive only when a tree. Cohomological graded signs and Chow premises c_n=χo, Δ_*o=o⊠o are distinct clauses.
005|Coordinate operations and generation|External products, coordinate permutations, coordinate pullbacks and coordinate projections; marked singleton, unmarked singleton and diagonal-block cases. Ordinary projection degree explains pushforward of1=0 in positive dimension. Cancelled extraordinary pullbacks are not restored.
006|Full contraction matrix and complete presentation|Pair with the entire complementary cohomology basis, including Koszul grouping signs. Perfect ambient pairing gives rank and kernel; graph reduction plus kernel relations gives the full fixed-power ideal. No restricted tautological-duality assumption.
007|Three-factor cohomological modified diagonal|Γ3 vanishes iff every triple of positive-degree classes has zero trace. This criterion alone does not generate all dimension relations or imply Chow vanishing.
008|Projective-space and abelian dimension algorithms|Exact coefficient matrices for projective-space monomials and abelian exterior cohomology; retain all-degree fixed-power ranks and the nonpalindromic P3 four-factor example.
009|Augmentation, reduced motive, recursion and bending|The degree-one mark splits the unit; Δ_*o=o⊠o is needed for multiplicative augmentation and the reduced ideal. Keep κ recursion and the explicit Γm bending formula with its Tate type.
010|Known pure covariant super tensor theorems|Signed-permutation commutant/FFT and rectangular Young kernel in the pure covariant schematic GL setting. Rational descent is a separate argument; no general mixed-tensor semisimplicity is inferred.
011|Covariant polynomial equivariant lifting|Fixed pure covariant degree and line character overQ; exact semisimple lifting of multiplication E⊗R→I. This is not the mixed-projective lemma.
012|Unconditional finite criterion A|All rational point/diagonal relations on all powers iff the two Chow normalizations, Γ_(2n+1), the reduced-motive rectangle and finitely many exact rational trace-form identities vanish. All hypotheses and coefficient-effectivity qualification retained.
013|Single finite-power cutoff|B=max{2,2n+1,2a(b+1),rν}; degree-one padding and retraction move each smaller test to one power. Not an algorithm deciding rational equivalence.
014|Controlled-sequence elimination bound|The finite computable bad-sequence tree and D(t,d)=d·2^L(t+1,d) give the stated Gröbner degree bound. Retain the termination argument, homogenization and degree bookkeeping.
015|Uniform rational-table bound B|The explicit orbit/supermatrix/exterior/marker-elimination parameter formula depends only on n,a,b for a rational cohomology table. The existence theorem over an unspecified Weil field is a different claim.
016|Presented-coefficient extension|With h named constants and exact relation degreee, add the coefficient variables and enlarge the degree bound as stated. This earlier exposed coefficient extension is not a new blind derivation and not uniform over unspecified fields.
017|Young normalization source correction|For shape(2,2), the unnormalized Young element obeys y²=12y; the printed reciprocal row/column-factorial normalization is not idempotent. The unnormalized kernel theorem is unaffected.
018|Worked controlled-length and orbit-size calculations|L(1,d)=d+1, L(2,1)=4; encoded P=7 forP1 and P=16402 for an elliptic curve. Finite arithmetic controls do not certify every geometric input or decide Chow equality.
019|Local one-middle-piece contractions|For a curve or regular surface, q=δ−ω_i−ω_j and the four local relations with β=−2g or b2. Preserve orthogonal versus odd symplectic signs.
020|Complete matching relations and ranks|Local identities plus first orthogonal determinant or odd all-plus matching relation generate all cohomological relations; retain the exact Specht/truncation and multinomial dimension formulas.
021|Four-slot matching block|Three-matching Gram eigenvalues β(β+2), β(β−1), multiplicities1,2; the stated four-factor middle ranks19,20,21 in their separate examples.
022|O’Sullivan distinguished cycles|Known rational Chow section of numerical cycles on abelian varieties, subalgebra and homomorphism push/pull closure; arbitrary geometric characteristic with characteristic-zero coefficients.
023|Positive abelian and hyperelliptic cases|Actual-point marks on abelian varieties; Weierstrass marks on hyperelliptic curves; stated genus0/1 cases. These geometric cases use distinct known inputs and methods.
024|Classification of abelian rational marks|All-power injectivity, the group-like identity Δ_*o=o⊠o, and o=[a] for an actual point are equivalent; a is unique modulo torsion. Preserve the finite Fourier-log argument and all-characteristic input bridge.
025|Exact curve criterion|All-power injectivity iff Γ3=0 for rational degree-one marks; g≥2 forces K_C/(2g−2), whereas g0/1 have all such marks. Canonical contraction and the residual Jacobian matching identity are separate steps.
026|Gross–Schoen hyperelliptic theorem|Known rational modified-diagonal vanishing for the involution fixing the mark with genus-zero quotient. Retain the original three-function proof and the separately derived involution-projector argument as distinct routes if used.
027|Product stability|Products of allowable marked varieties preserve all-power injectivity at the exact complex/rational-Betti scope. No arbitrary-Weil K-linear descent is silently substituted.
028|Narrow generated-category parity obstruction|E×P1 satisfies the property while parity lies outside the specified non-full diagram-generated category, although an algebraic graph realizes parity in the full motive category.
029|Bloch’s Fermat Ceresa theorem|Known Fermat-quartic Ceresa non-torsion modulo geometric algebraic equivalence; precise characteristic-zero/embedding/base-extension scope. The arithmetic proof is imported only at its recorded read scope.
030|Bloch delta19 arithmetic control|The specified finite-field character sum gives(17,16), order10, and four times it has order5. This finite computation alone proves no global non-torsion theorem.
031|Known Fermat modified-diagonal failure|The specified Fermat quartic and point have cohomologically zero but rationally nonzero Γ3. Exact known result: Ellenberg–Logan–Srinivasan Cor4.6; preserve the separately saved Bloch/Beauville pushforward calculation without novelty claim.
032|Surface contractions|For a regular surface, Γ3=0 gives the marked-point, divisor, zero-cycle, top-Chern and local q identities. Rational mark and positive dimension conditions retained.
033|Pure-even finite-dimensionality consequence|A Kimura finite-dimensional motive with purely even realization dimensionb has exterior^(b+1)=0. Imported nilpotence/finite-dimensionality hypotheses must not be dropped.
034|Regular-surface all-power criterion|For S/C with b1=0, all-power narrow injectivity iff Γ3(S,o)=0 and h(S) is Kimura finite-dimensional; any admissible mark equals H²/degH² for every ampleH.
035|Beauville–Voisin canonical mark|Known common integral class of points on rational curves of a complex projective K3; divisor products are multiples of it and c2=24o. Do not infer this canonical mark for arbitrary surfaces.
036|Beauville–Voisin small diagonal|Known rational seven-term Γ3(S,o_S)=0 for complex projective K3 surfaces. This does not imply the remaining dimension determinant.
037|Narrow K3 determinant gate|All-power narrow injectivity ⇔D23=0 on46factors ⇔exterior23 h2=0 ⇔Kimura finite-dimensionality. Universal K3 finite-dimensionality remains open; this is an equivalence, not its solution.
038|Transcendental K3 gate|Use the inverse-intersection divisor projector; removeρ Tate summands and test exterior^(23−ρ)t2 on2(23−ρ)factors in the larger divisor ring. Keep the distinction from the narrow ring.
039|Unconditional K3 stable range|Narrow injectivity for k≤45 and codimension2d with min(d,k−d)≤22; the rank-one quartic larger-ring range43 and critical44factors are separate from narrow45/46.
040|Known FLV larger divisor-ring criterion|Regular complex surface with p_g>0; larger divisor/Chern/diagonal ring, MCK and finite-dimensionality criterion. Do not apply p_g>0 theorem to the proposed p_g=0 route.
041|Kummer example and exact decomposition|Km(E1×E2), E1,E2 nonisogenous: 1+18L+h1(E1)⊗h1(E2)+L²; transcendental exterior5 vanishes, giving the stated10-factor test.
042|Jannsen all-powers nilpotence criterion|Known finite-dimensionality criterion with algebraic parity and numerical nilpotence on every tensor power. Nilpotence only in a low power is insufficient.
043|Critical alternating projector|A homologically zero alternating idempotent vanishes if composition-nilpotent in its own tensor-power endomorphism ring; its critical partial trace is zero. Homological vanishing alone is not nilpotence.
044|Actual Chow retractions and limitations|A genuine abelian Chow retraction gives the determinant vanishing. Homological splitting, low-power nilpotence and unrelated dense special loci do not by themselves yield that retraction.
045|Voisin conditional Kuga–Satake family theorem|Retain rationally connected ambient, bundle rank/determinant, two-general-point smooth connected q0 zero-locus property and the stated general Kuga–Satake algebraicity premise. Conditional conclusion for every smooth K3 member.
046|Moretti Theorem A|Any finite number of general points on a complex Picard-rank-one K3 lie on a curve with hyperelliptic normalization. Exact 2026 supplied-version input requires fresh primary receipt.
047|Moretti Theorem B|Number-field K3 with geometric Picard rank1; after finite extension, degree-at-most2 points are Zariski dense. Do not suppress the extension or rank hypothesis.
048|Moretti Theorem C|Complex Picard-rank-one K3 has a rational surface in its Hilbert square with dominating incidence. Distinct from a Chow-motive retraction.
049|Moretti Theorem D and integral2N bound|Rational small-diagonal vanishing and, under the specific rational incidence hypothesis, integral torsion killed by2N. Integral torsion bound does not imply Kimura finite-dimensionality.
050|Moretti Theorem E|Nonreduced-incidence image containing a curve gives a constant-cycle curve; positivity verifies that premise for the constructed surfaces.
051|Moretti Theorem F|Very general primitive-genus r(r+1) and(r+1)² K3s have the stated rational covering families of nodal hyperelliptic curves, genera2r and2r+1 respectively.
052|de Cataldo–Migliorini Hilbert-scheme motive|Known rational partition-incidence direct sum with Tate shifts and coefficients(−1)^(n−length) times product of parts. Retain the n=3 constants1,−2,3.
053|Floccari–Fu Theorem9.7|The exact supplied projective super-Kummer K3 family has abelian Chow motive generated by the indicated Weil-type abelian fourfold of discriminant1; proof normalization must use the recorded repair.
054|Floccari–Fu Corollary9.8|Transcendental rational quadratic space embeds in U_Q²+〈−1〉+〈−b〉 with b>0,b≡3mod4; conclusion is abelian Chow motive at that scope.
055|Incidence normalization and cusp source diagnosis|For actual partition21 incidence, Z^tZ=−2Δ; divisor-square test gives−8degD², not−4degD²; raw exceptional divisor has no global ordered-support map at a triple-point cusp.
056|Reordered incidence nonvanishing repair|Preserve all six operations and the two-step elimination ofβ2,β3 beforeβ=τ*β1, using−2incidence; final equations A=0 and2A+6C=0. A source correction, not an unexplained theorem-number replacement.
057|Conditional Kuga–Satake recovery1.1|Primitive K3 cohomology dimension21 with full orthogonal Hodge group; exact equivalence between one nonzero actual algebraic input, specified surface-cover trace condition and prescribed full Clifford correspondences. All premises retained; fresh source audit pending.
058|Conditional Kuga–Satake specialization1.2|Very-general existence in the polarized component implies prescribed Kuga–Satake algebraicity for every member, with Picard jumps/change-of-data mechanisms. No unconditional existence asserted.
059|Global conditional Kuga–Satake consequence1.3|Only if the very-general initial existence premise holds in every degree/component does the statement give every complex projective K3. This remains conditional.
060|Proposed regular p_g=q=0 zero-cycle theorem|The supplied OpenAI manuscript proposes degree CH0(S)→Z isomorphism. Its inherited PASS/proposed-proof labels are not a current proof. Preserve as proposed pending full proof/primary audit.
061|Proposed p_g=0 integral Albanese formulation|Integral Albanese isomorphism is conditional on the proposed zero-cycle theorem and its irregular extension. Do not reclassify as a published settled theorem.
062|Conditional motivic consequences of proposed Bloch theorem|t2=0, finite-dimensionality and regular pure-Tate/all-powers/Hilbert-scheme claims retain the proposed zero-cycle premise and any separate motivic input.
063|Quot/localization coefficient checks|Length-two expression gives6 per weight order and c_mid=12; low-K² parameter choices give v>p+2,N=0,mH=0,mT=p. Finite coefficients do not establish two-output universality/localization or Bloch’s conjecture.
064|Finite quotient rational Albanese section C|Finite free action on an abelian variety over an algebraically closed field, actual-point marks with torsion translations; rational degree-one Albanese torsor parametrization and section of sets. Not an additive/integral section or an arbitrary quotient theorem.
065|Earlier pure-even full-motive criterion|Complex X, Hodd=0, full h(X), exterior^(d+1) and finite rational orbit tests. Retain reductive ordinary-GL proof separately from the reduced-motive unconditional theorem.
066|Earlier parity-assisted full-motive criterion|Full motive plus separately chosen algebraic parity; mixed tensor/reductive-super setting and specified finite tests. Not automatically covered by A’s pure covariant lemma.
067|Earlier arbitrary-Weil parity-assisted extension|Retain exact base/coefficient conditions, algebraic parity and graded orbit formulation. No silent rational-table or Betti-only substitution.
068|Finite-field algebraic sign|Known algebraicity of the even/odd Künneth projector over a finite field via the exact Katz–Messing realization scope; do not identify this with membership in the narrow diagram category.
069|Mixed-projective tensor lemma|Specified mixed tensor objects and projectivity/character conditions; separate from fixed pure-covariant semisimplicity. Preserve the exact finite-dimensional evaluation hypotheses and later Chapter6 reuse if needed.
070|Minimal full-motive rectangle and C+ versus Kimura|Exact minimal rectangle together with algebraic parity/C+ implies the stated Kimura conclusion; distinguish full motive from reducedV, and retain the separate source’s auxiliary line convention.
071|Earlier finite-criterion scope commentary|Three mechanisms—pure-even, algebraic parity, and unconditional reduced-motive route—have distinct hypotheses and proofs. A stronger theorem does not erase the earlier witness.
072|Unconditional criterion limitations|Keep the n=0 exception, no forced diagrammatic parity, finite existence versus computability, and absence of an algorithm deciding Chow vanishing.
073|Known Hua ungraded formal model and tables|Six atomic clauses: commutative finite model; low-factor table; multigraph theorem; coarse join; arbitrary marked join; one-factor coordinate operations. Source explicitly excludes odd graded signs, geometric excess, full external generation and unspecified extraordinary pullbacks.
074|Chapter1 bivariant equivalence reuse|The exact pointed bivariant/Poincaré definitions and equivalence already belong to Chapter1. Preserve these source occurrences and cross-reference; no new Chapter3 proof admission.
075|Editorial N01–N14 obligations|Definitions at first use, non-full generated category, parity/Kimura conventions, tensor types, notation, exact bibliographic and archival locators, proof-record locators, vocabulary and spacing. Fourteen separate editorial rows, not fourteen theorems.
076|Cancelled and unfinished manuscript material|Preserve the cancelled extraordinary-pullback paragraph and final unfinished fragment as documentary observations; no theorem reconstructed from cancellation or a blank Relations heading.
077|Spink padded small-diagonal relations|Known integer linear kernels among fixed-m padded symmetric classes in rational Chow, governed by hyperoctahedral groups. Distinct from all point-and-diagonal ring relations. Repair the literal no-relation boundary to G_(m+1)=0.
078|O’Grady higher modified-diagonal antecedent|Canonical introduction names definition/results/conjectures without a precise theorem in the result ledger. Retain as bibliography/scope gate until exact cited statements are opened; do not invent one theorem from this general mention.
079|Moonen–Yin abelian and curve antecedents|Canonical introduction claims resolution of O’Grady’s abelian conjecture and sharp curve results. Exact individual statements/conditions require primary matching; no broad inheritance from the current geometric receipts.
080|Voisin sufficiently-high diagonal antecedent|Canonical introduction explicitly claims sufficiently high modified diagonals vanish for every smooth projective X and every point. Exact primary statement and scope must be matched before citation/admission.'''
F={}
for line in DATA.splitlines():
 n,title,scope=line.split('|',2);fid='CH03-F'+n
 F[fid]={'family_id':fid,'title':title,'retained_scope':scope,'mathematical_home':'Chapter3','disposition':'pending current clause-by-clause proof/literature review; source status retained, no admission','current_tex_labels':'','evidence_available':'','distinct_methods_or_limits':scope}
for n in [1,3]:F[f'CH03-F{n:03}']['disposition']='definition/notation; expository completeness to review, not a theorem proof pass'
for n in [22,26,29,31,35,36,40,42,45,52,68,73,77]:F[f'CH03-F{n:03}']['disposition']='known result/consequence candidate; exact primary scope and credit retained; chapter placement not yet admitted'
for n in [46,47,48,49,50,51,53,54,57,58,59]:F[f'CH03-F{n:03}']['disposition']='supplied recent-source assertion; exact version/proof audit remains a gate unless separately receipted; conditional premises retained'
for n in [60,61,62,63]:F[f'CH03-F{n:03}']['disposition']='proposed/conditional source route; not established by inherited PASS or finite checks'
F['CH03-F074']['mathematical_home']='Chapter1, with Chapter3 reuse';F['CH03-F074']['disposition']='previously admitted exact Chapter1 scope only; no new admission'
F['CH03-F075']['disposition']='editorial obligation, not a mathematical theorem'
F['CH03-F076']['disposition']='documentary cancelled/unfinished source; no mathematical reconstruction'
for n in [78,79,80]:F[f'CH03-F{n:03}']['disposition']='unmatched exact literature scope; explicitly pending source verification'
labels={1:'eq:ch03-all-power-injectivity',2:'sec:ch03-diagonal-graphs',3:'def:ch03-pointed-partitions',4:'prop:ch03-graph-product;prop:ch03-chow-graph-reduction',5:'prop:ch03-coordinate-operations',6:'prop:ch03-contraction-matrix',8:'prop:ch03-projective-abelian-matrices',9:'eq:ch03-reduced-motive;lem:ch03-marked-augmentation;lem:ch03-modified-diagonal',10:'prop:ch03-pure-tensor-input',11:'lem:ch03-covariant-lifting',12:'thm:ch03-finite-criterion',13:'cor:ch03-finite-power',14:'lem:ch03-elimination-bound',15:'thm:ch03-uniform-bound',16:'cor:ch03-presented-coefficient-bound;rem:ch03-finite-bound-scope',19:'prop:ch03-pairing-presentation',20:'prop:ch03-pairing-presentation;cor:ch03-pairing-dimensions',21:'sec:ch03-pairing-relations',72:'rem:ch03-finite-bound-scope'}
labels.update({22:'known:ch03-distinguished-abelian',23:'known:ch03-distinguished-abelian;cor:ch03-hyperelliptic-marks',24:'thm:ch03-abelian-marks',25:'thm:ch03-curve-criterion',26:'cor:ch03-hyperelliptic-marks',32:'lem:ch03-seven-term-contractions',33:'lem:ch03-even-dimension-threshold',34:'thm:ch03-regular-surface-criterion',64:'thm:ch03-quotient-albanese;prop:ch03-picard-norm-invariants',65:'thm:ch03-pure-even-criterion',66:'thm:parity-assisted-finite-criterion',67:'thm:parity-assisted-weil-criterion',68:'prop:ch03-finite-field-parity',69:'lem:mixed-projective-tensors',70:'prop:ch03-minimal-rectangle-kimura'})
for n,s in labels.items():F[f'CH03-F{n:03}']['current_tex_labels']=s
for n in [9,10,11,12,13,14,15,16,17,18]:F[f'CH03-F{n:03}']['evidence_available']='records/derivations/ch03_theorems_ab_comparison.md;records/CH03_AB_PRIMARY_RECEIPTS.json;records/CH03_AB_PREFERRED_LATEX_ADDENDUM.json; separate A/B first-save and exact-control records; root approval still separate'
F['CH03-F006']['evidence_available']='records/CH03_MATRIX_FERMAT_SEPARATE_FIRST_SAVE.json;records/CH03_MATRIX_FERMAT_SEPARATE_COMPARISON.json;records/CH03_MATRIX_FERMAT_SEPARATE_CHECKS.json'
F['CH03-F031']['evidence_available']=F['CH03-F006']['evidence_available']+'; root Ellenberg–Logan–Srinivasan2024 primary opening (Cor4.6 p13), separately recorded in the extra known-input receipt'
for n in [19,20,21,22,23,24,25,26,27,28,32,33,34,35,36,37,38,39,40,41,43,44]:F[f'CH03-F{n:03}']['evidence_available']='records/CH03_GEOMETRIC_BIVARIANT_FIRST_SAVE.json;records/CH03_GEOMETRIC_BIVARIANT_COMPARISON.json;records/CH03_GEOMETRIC_BIVARIANT_PRIMARY_RECEIPTS.json; exact scope only, not a blanket family proof pass'
F['CH03-F064']['evidence_available']='records/derivations/ch03_quotient_albanese_comparison.md;records/CH03_QUOTIENT_ALBANESE_PRIMARY_RECEIPTS.json;records/CH03_QUOTIENT_ALBANESE_EXACT_CONTROLS.json'
F['CH03-F065']['evidence_available']='records/research/CH03_PURE_EVEN_FIRST_SAVE.json;records/derivations/ch03_pure_even_primary_comparison.md'
F['CH03-F024']['distinct_methods_or_limits']='Retain both complete finite-Fourier-log arguments and the arbitrary-characteristic Fourier transfer, with torsion translations separately proved. Known inputs remain cited at exact scope; no priority claim.'
F['CH03-F064']['distinct_methods_or_limits']='Retain the invariant-morphism/averaging Albanese proof and the separate Picard-norm proof. Both use the complete finite free quotient setup and yield only the rational section of sets at actual-point marks.'
for n in [66,67,69]:F[f'CH03-F{n:03}']['evidence_available']='records/derivations/ch03_parity_mixed_bivariant_statement_first.md;records/CH03_PARITY_MIXED_BIVARIANT_COMPARISON_PRIMARY.json;records/CH03_PARITY_MIXED_BIVARIANT_CHECKS.json; worker-reported exact closure, root admission remains separate'

# Exact source-ID maps; no semantic keyword promotion.
def fs(*ns):return [f'CH03-F{n:03}' for n in ns]
result_map={
'B-CH:low-powers':fs(2),'E:IIIA_08_CHOW:prop-chow-graph-rule':fs(4),'B-CH:structural-maps':fs(5),'E:IIIA_08_CHOW:prop-chow-matrix-presentation':fs(6),'E:IIIA_08_CHOW:prop-chow-other-dimensions':fs(8),'E:IIIA_08_CHOW:prop-chow-modified-diagonal':fs(7),'B-CH:augmentation-and-bending':fs(9),'E:IIIA_08_CHOW:lem-chow-covariant-polynomial-lifting':fs(11),'B-CH:pure-tensor-theorems':fs(10),'B-CH:young-normalization':fs(17),'E:IIIA_08_CHOW:thm-chow-finite-unconditional-criterion':fs(12),'E:IIIA_08_CHOW:cor-chow-finite-power-cutoff':fs(13),'E:IIIA_08_CHOW:lem-chow-recursive-elimination-bound':fs(14),'E:IIIA_08_CHOW:thm-chow-uniform-arity-bound':fs(15),'B-CH:coefficient-qualification':fs(16),'B-CH:small-bound-counts':fs(18),
'B-CG:local-pairing':fs(19),'E:IIIA_08_CHOW:prop-chow-pair-ranks':fs(20),'B-CG:four-slot-block':fs(21),'CLASSICAL:OSULLIVAN:SYM-DIST':fs(22),'E:IIIA_08_CHOW:prop-chow-chow-positive':fs(23),'E:IIIA_08_CHOW:prop-chow-abelian-point-classification':fs(24),'E:IIIA_08_CHOW:prop-chow-curve-chow-criterion':fs(25),'CLASSICAL:GROSS-SCHOEN:HYPERELLIPTIC':fs(26),'E:IIIA_08_CHOW:prop-chow-product-parity':fs(27,28),'CLASSICAL:BLOCH:FERMAT-CERESA':fs(29),'B-CG:Bloch-delta19':fs(30),'E:IIIA_08_CHOW:ex-chow-fermat-counterexample':fs(31),
'B-SK:contractions':fs(32),'B-SK:pure-even':fs(33),'E:IIIA_08_CHOW:prop-chow-surface-chow-criterion':fs(34),'CLASSICAL:BV:K3-MARK':fs(35),'CLASSICAL:BV:SMALL-DIAGONAL':fs(36),'E:IIIA_08_CHOW:prop-chow-k3-gate':fs(37),'E:IIIA_08_CHOW:cor-chow-k3-transcendental-gate':fs(38),'E:IIIA_08_CHOW:cor-chow-k3-stable-range':fs(39),'CLASSICAL:FLV:DIVISOR-RING':fs(40),'B-SK:Kummer-example':fs(41),'CLASSICAL:JANNSEN:ALL-POWERS':fs(42),'B-SK:critical-projector':fs(43,44),'CLASSICAL:VOISIN:KS-FAMILY':fs(45),
'FIELD:MORETTI:A':fs(46),'FIELD:MORETTI:B':fs(47),'FIELD:MORETTI:C':fs(48),'FIELD:MORETTI:D':fs(49),'FIELD:MORETTI:E':fs(50),'FIELD:MORETTI:F':fs(51),'CLASSICAL:DCM:HILBERT-MOTIVE':fs(52),'FIELD:FLOCCARI-FU:9.7':fs(53),'FIELD:FLOCCARI-FU:9.8':fs(54),'B-SK:incidence-source-correction':fs(55),'B-SK:incidence-repair':fs(56),'FIELD:OPENAI-KS:1.1':fs(57),'FIELD:OPENAI-KS:1.2':fs(58),'FIELD:OPENAI-KS:1.3':fs(59),'FIELD:OPENAI-BLOCH:1.1':fs(60),'FIELD:OPENAI-BLOCH:1.2':fs(61),'FIELD:OPENAI-BLOCH:1.3':fs(62),'B-SK:Quot-coefficient':fs(63),
'A050':fs(1),'A051':fs(12),'A052':fs(15),'A053':fs(2,4),'A054':fs(9),'A055':fs(13),'A056':fs(77)}
idea_map={'IIB-CH01':fs(1,2,3),'IIB-CH02':fs(4,5,9),'IIB-CH03':fs(6,8,10,11,12),'IIB-CH04':fs(14,15,16,18),'B-CG:pairing-relations':fs(19,20,21),'B-CG:abelian-marks':fs(22,24),'B-CG:curve-criterion':fs(25,26),'B-CG:products-and-parity':fs(27,28),'B-CG:Fermat-failure':fs(29,30,31),'B-SK:regular-surface':fs(32,33,34),'B-SK:canonical-K3-mark':fs(35,36),'B-SK:K3-dimension':fs(37,38,39,40),'B-SK:geometric-splittings':fs(41,42,43,44,45),'B-SK:integral-incidence':fs(46,47,48,49,50,51),'B-SK:Hilbert-cube':fs(52,53,54,55,56),'B-SK:conditional-KS':fs(57,58,59),'B-SK:pg-zero-Quot':fs(60,61,62,63)}
label_map={}
for k,v in result_map.items():
 if k.startswith('E:IIIA_08_CHOW:'):label_map[k.split(':',2)[-1]]=v
label_map.update({'def-chow-def-pointed':fs(3),'thm-chow-quotient-albanese':fs(64),'lem-chow-super-projective-tensors':fs(69),'rem-chow-uniform-arity-scope':fs(16),'def-chow-bivariant-def':fs(74),'thm-chow-bivariant-equivalence':fs(74)})
research_map={'finite-criterion-scope':fs(71),'finite-even-criterion':fs(65),'finite-field-sign':fs(68),'finite-super-criterion':fs(66),'finite-unconditional-scope':fs(72),'finite-weil-criterion':fs(67),'super-criterion-scope':fs(70),'super-projective-tensors':fs(69),'uniform-arity-scope':fs(16)}
for lab,v in label_map.items():
 for pre in ['prop-chow-','thm-chow-','cor-chow-','lem-chow-','ex-chow-','rem-chow-']:
  if lab.startswith(pre):research_map.setdefault(lab[len(pre):],v)
# Mapping applies to exact preexisting source IDs only.
def idx_families(r):
 sid=r['source_id'];rid=r['row_id']
 if rid.startswith('IDEA-'):
  if sid in idea_map:return idea_map[sid]
  return idea_map[next(k for k in idea_map if sid.endswith(':'+k))]
 if rid in ['IDX-00005','IDX-00006']:return fs(2)
 if rid=='IDX-05404':return fs(73,4,5)
 if sid.startswith('E:RESEARCH_SA05:c:'):return research_map[sid.split('c:',1)[1]]
 if re.fullmatch(r'E:VOL_III_A_MOTIVES:N\d+',sid):return fs(75)
 label=sid.split('#')[-1] if '#' in sid else sid.rsplit(':',1)[-1]
 if label in label_map:return label_map[label]
 raise KeyError((rid,sid))

inv=table(ROOT/'INVENTORY.tsv');invby={r['row_id']:r for r in inv}
base=table(OUT/'CH03_INDEX_SCOPE_CENSUS.tsv')
extra_ids=['ADD-7c43d9ab3094bba0','ADD-d0424d0da49e05a4','ADD-952c685b03622ba6']+[f'IDX-{i:05}' for i in range(6468,6482)]
for rid in extra_ids:
 r=invby[rid];base.append({'row_id':rid,'source_id':r['source_id'],'kind':r['kind'],'statement':clean_statement(r['statement']),'statement_locator':'TOME_II_B/INVENTORY.tsv:'+rid+':statement','inclusion_basis':'additional explicit source/label/editorial obligation read in full','current_place':r['place'],'current_printed_label':r['printed_label']})
leaves=table(OUT/'CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv')
leaf_family={i:fs(2) for i in range(1,8)}
leaf_family.update({8:fs(3),9:fs(2,76),10:fs(3),11:fs(3),12:fs(4),13:fs(3,4),14:fs(4),15:fs(4),16:fs(4),17:fs(3,4),18:fs(4),19:fs(4),20:fs(4),21:fs(4),22:fs(4),23:fs(5),24:fs(5),25:fs(5),26:fs(5),27:fs(76),28:fs(5),29:fs(5),30:fs(76)})
by_leafrow=defaultdict(set)
for r in leaves:
 n=int(r['clause_id'].rsplit('-',1)[1]);r['scope_families']=';'.join(leaf_family[n]);r['chapter_admission']='not admitted by census'
 for rid in re.findall(r'IDX-\d+',r['inventory_rows']):by_leafrow[rid].update(leaf_family[n])
for r in table(OUT/'CH03_OMITTED_MANUSCRIPT_INDEX_ROWS.tsv'):
 m=invby[r['row_id']];base.append({'row_id':r['row_id'],'source_id':r['source_id'],'kind':m['kind'],'statement':r['exact_statement'],'statement_locator':r['exact_index_locator'],'inclusion_basis':'paired manuscript clause census; previously omitted existing index row','current_place':m['place'],'current_printed_label':m['printed_label']})
assert len(base)==len({r['row_id'] for r in base})==139

semantic=[]
for r in base:
 rid=r['row_id'];fam=sorted(by_leafrow[rid]) if rid in by_leafrow and rid not in ['IDX-05404'] else idx_families(r)
 m=invby[rid]
 source_limit='Exact index/ledger statement read; no missing original body reconstructed and no inherited check promoted.'
 if rid.startswith('IDEA-'): source_limit='This exact IDEA occurrence is retained independently from the equal aggregate/unit/version occurrence; mathematical parts are joined separately.'
 if 'N0' in r['source_id'] or re.fullmatch(r'.*:N1[0-4]',r['source_id']):source_limit='Editorial source record, not a mathematical result; exact individual text retained.'
 if rid=='IDX-07925':source_limit='Earlier extracted library statement lacked setup/proof; complete canonical1033–1046 plus preceding setup is available and the C proof packet restores only that exact scope.'
 semantic.append({'row_id':rid,'source_id_as_census':r['source_id'],'master_source_id_unchanged':m['source_id'],'kind':r['kind'],'exact_statement':r['statement'],'statement_locator':r['statement_locator'],'scope_families':';'.join(fam),'individual_scope_reason':' | '.join(F[x]['title']+': '+F[x]['retained_scope'] for x in fam),'proposed_mathematical_homes':';'.join(dict.fromkeys(F[x]['mathematical_home'] for x in fam)),'source_witness_limit':source_limit,'current_master_status_unchanged':m['status'],'current_master_label_unchanged':m['printed_label'],'proposed_tex_targets':';'.join(dict.fromkeys(l for x in fam for l in F[x]['current_tex_labels'].split(';') if l)) or 'not yet assigned','current_disposition':' | '.join(F[x]['disposition'] for x in fam),'evidence_available':';'.join(dict.fromkeys(F[x]['evidence_available'] for x in fam if F[x]['evidence_available'])),'admission':'none; root clause approval required'})
write('CH03_SEMANTIC_INDEX_CENSUS.tsv',semantic)
write('CH03_MANUSCRIPT_SCOPE_JOINS.tsv',leaves)

# Preserve both collections, unit/aggregate duplicates, and the incoming version.
unitresults=table(OUT/'CH03_RESULT_LEDGER_STATEMENTS.tsv');selected={r['id'] for r in unitresults}
res=[]
paths=[NEW/'RESULTS_CITED.tsv']+[NEW/'work/book'/u/'RESULTS_CITED.tsv' for u in ['b_chow_relations','b_chow_geometric_cases','b_chow_surfaces_k3']]+[UPD/'RESULTS_CITED.tsv',OLD/'RESULTS_CITED.tsv']
for p in paths:
 for i,r in enumerate(table(p),2):
  if r['id'] not in selected and not(p==OLD/'RESULTS_CITED.tsv' and r['id'] in result_map):continue
  fam=result_map[r['id']];ver='incoming current aggregate' if p.is_relative_to(UPD) else ('older collection retained witness' if p.is_relative_to(OLD) else ('superseded aggregate version, retained' if p==NEW/'RESULTS_CITED.tsv' else 'current unit occurrence'))
  res.append({'occurrence_id':'CH03-RESULT-OCC-'+sha((str(p)+':'+str(i)).encode())[:16],'source_file':str(p),'source_line':i,'source_record_sha256':sha(json.dumps(r,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()),'source_id':r['id'],'statement':r['statement'],'inherited_status':r.get('status',''),'recorded_paper':r.get('paper',''),'recorded_locator':r.get('theorem') or r.get('locator',''),'version_role':ver,'scope_families':';'.join(fam),'current_judgment':' | '.join(F[x]['disposition'] for x in fam),'scope_limit':' | '.join(F[x]['retained_scope'] for x in fam),'proof_key_step_emitted':'no','current_admission':'none'})
assert len(res)==184
write('CH03_ALL_RESULT_OCCURRENCES.tsv',res)

ideas=[];idea_old={};ideasources=[NEW/'IDEAS.tsv']+[NEW/'work/book'/u/'IDEAS.tsv' for u in ['b_chow_relations','b_chow_geometric_cases','b_chow_surfaces_k3']]+[UPD/'IDEAS.tsv']
master_idea={r['source_id']:r['row_id'] for r in inv if r['row_id'].startswith('IDEA-')}
for p in ideasources:
 for i,r in enumerate(table(p),2):
  if r['id'] not in idea_map:continue
  fam=idea_map[r['id']];key=sha(json.dumps(r,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
  if p==NEW/'IDEAS.tsv':idea_old[r['id']]=(key,i,master_idea.get(str(p).removeprefix('source/')+':'+str(i)+':'+r['id'],''))
  master=master_idea.get(str(p).removeprefix('source/')+':'+str(i)+':'+r['id'],'')
  if p.is_relative_to(UPD):
   assert idea_old[r['id']][0]==key;master=idea_old[r['id']][2]
  version='incoming identical aggregate occurrence' if p.is_relative_to(UPD) else ('older aggregate version retained' if p==NEW/'IDEAS.tsv' else 'current unit occurrence')
  ideas.append({'occurrence_id':'CH03-IDEA-OCC-'+sha((str(p)+':'+str(i)).encode())[:16],'source_file':str(p),'source_line':i,'source_id':r['id'],'statement':r['what_the_reader_learns'],'example':r['example_and_what_it_computes'],'cotes_scans':r['cotes_scans'],'source_record_sha256':key,'version_role':version,'existing_master_occurrence':master,'scope_families':';'.join(fam),'individual_reason':f"Exact {r['id']} occurrence at {p}:{i}; "+' | '.join(F[x]['retained_scope'] for x in fam),'mathematical_admission':'none; equal record bytes are documentary identity, not proof'})
assert len(ideas)==51 and len({r['source_id'] for r in ideas})==17
write('CH03_ALL_IDEA_OCCURRENCE_DECISIONS.tsv',ideas)

# All72 historical transfer records remain linked individually.
trans=[]
for r in table(OUT/'CH03_CH01_TRANSFER_OBLIGATIONS.tsv'):
 rid=[x for x in re.findall(r'(?:IDX-\d+|IDEA-[a-f0-9]+|ADD-[a-f0-9]+)',r['inventory_rows']) if x in invby]
 fam=sorted(set(x for row in semantic if row['row_id'] in rid for x in row['scope_families'].split(';')))
 if r['source_id'] in idea_map:fam=idea_map[r['source_id']]
 if r['source_id'].startswith('HUA11:'):fam=fs(73)
 assert fam,r
 trans.append({'decision_id':r['decision_id'],'source_id':r['source_id'],'original_inventory_rows':r['inventory_rows'],'exact_statement':r['exact_statement'],'original_source_locator':r['source_file']+':'+r['source_lines'],'scope_families':';'.join(fam),'original_limit_preserved':r['missing_clause_or_limit'],'current_tex_targets':';'.join(dict.fromkeys(t for x in fam for t in F[x]['current_tex_labels'].split(';') if t)) or 'not yet assigned','current_disposition':'Exact transfer retained; no chapter admission from this join'})
assert len(trans)==72
write('CH03_TRANSFER_SEMANTIC_JOINS.tsv',trans)

# Family list and exact occurrence joins.
familyjoins=[]
for kind,rows,key in [('inventory',semantic,'row_id'),('result',res,'occurrence_id'),('idea',ideas,'occurrence_id'),('leaf',leaves,'clause_id'),('transfer',trans,'decision_id')]:
 for r in rows:
  for f in r['scope_families'].split(';'):familyjoins.append({'family_id':f,'occurrence_type':kind,'occurrence_id':r[key],'join_judgment':'explicit scope mapping; no semantic deduplication/admission'})
counts=Counter(r['family_id'] for r in familyjoins)
for f in F.values():f['occurrence_links']=counts[f['family_id']]
write('CH03_FAMILY_SCOPE_PLAN.tsv',list(F.values()))
write('CH03_FAMILY_OCCURRENCE_JOINS.tsv',familyjoins)

# Literal library survivor chains are documentary, not mathematical equivalence.
lib={r['eid']:r for r in table(Path('source/index/LIBRARY.tsv'))}
units={}
for i,l in enumerate(read(Path('source/index/LIBRARY_UNITS.jsonl')).splitlines(),1):
 r=json.loads(l);units[r['id']]=(i,r)
librows=[]
for r in semantic:
 sid=r['master_source_id_unchanged']
 if sid not in lib:continue
 cur=sid;chain=[]
 while cur in units and units[cur][1].get('same_as'):
  ln,u=units[cur];assert u.get('clean',{}).get('action')=='merge',(cur,'ambiguous alias');nxt=u['same_as'];assert nxt not in chain;chain.append(cur);cur=nxt
 assert cur in lib,cur
 lr=lib[cur]
 librows.append({'row_id':r['row_id'],'source_eid':sid,'source_library_number':lib[sid]['library_number'],'surviving_eid':cur,'surviving_library_number':lr['library_number'],'surviving_url':lr['url'],'exact_alias_chain':' -> '.join(chain+[cur]),'library_unit_locator':';'.join(f'source/index/LIBRARY_UNITS.jsonl:{units[x][0]}' for x in chain+[cur] if x in units),'scope_families':r['scope_families'],'proposed_tex_targets':r['proposed_tex_targets'],'status':'documentary survivor resolution only; no printed backlink or admission created'})
write('CH03_LIBRARY_SCOPE_PROPOSAL.tsv',librows)

# Incoming version audit of the selected exact records; current TeX replacements checked by path.
oldagg={r['id']:r for r in table(NEW/'RESULTS_CITED.tsv') if r['id'] in selected};newagg={r['id']:r for r in table(UPD/'RESULTS_CITED.tsv') if r['id'] in selected}
assert oldagg==newagg and len(oldagg)==59
changed=[]
for u in ['b_chow_relations','b_chow_geometric_cases','b_chow_surfaces_k3']:
 assert not (BASE/UPD/'work/book'/f'{u}.tex').exists()
report={'saved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'counts':{'semantic_master_occurrences':len(semantic),'original_index_census':105,'omitted_manuscript_master_rows':17,'additional_editorial_master_rows':14,'additional_existing_ADD_rows':3,'raw_paired_leaf_clauses':len(leaves),'result_occurrences_all_versions':len(res),'distinct_result_ids':len({r['source_id'] for r in res}),'idea_occurrences_all_versions':len(ideas),'distinct_idea_ids':17,'original_idea_occurrences':34,'incoming_identical_idea_occurrences':17,'Chapter1_transfer_occurrences':len(trans),'scope_groups_not_theorems':len(F),'library_occurrence_joins':len(librows)},'source001_impact':{'selected_result_rows_old_aggregate':59,'selected_result_rows_incoming_aggregate':59,'full_record_changes':0,'selected_idea_rows_old_aggregate':17,'selected_idea_rows_incoming_aggregate':17,'full_idea_record_changes':0,'three_current_chow_unit_tex_replaced':False,'mathematical_promotion':False},'source_reading':'All selected statement and IDEA/example fields and all105 original full index strings read, plus17 omitted manuscript strings,14N editorial strings,3ADD fields, paired11/051,053,055,057 in both languages and both K11-04 notes. Older fragment527–617 read completely. No missing original source body reconstructed.','master_mutations':False,'counts_are_occurrences_not_distinct_results':True,'program_sha256':sha(Path(__file__).read_bytes()),'source_hashes':hashes}
(OUT/'CH03_SEMANTIC_CENSUS_RECEIPT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report['counts'],ensure_ascii=False))
