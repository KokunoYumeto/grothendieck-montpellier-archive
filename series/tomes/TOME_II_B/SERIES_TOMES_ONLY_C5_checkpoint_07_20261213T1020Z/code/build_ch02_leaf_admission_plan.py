#!/usr/bin/env python3
"""Build proposal-only placements for the explicitly read 90-leaf-clause packet.

No inventory, check-event, amendment, chapter, or bibliography writes occur.
The chapter is pinned: a changed draft requires another human/agent reading.
"""
import argparse, csv, hashlib, json, re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REC=ROOT/'records'
args=argparse.ArgumentParser()
args.add_argument('--chapter',type=Path,default=ROOT/'chapters/02_cycle_equivalence.tex')
CH=args.parse_args().chapter
PIN='5ee24dd2d23b085518236c04f0cdcb782eeaae8b61a756cc8b0ff16b5b0fb0cc'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
if sha(CH)!=PIN:
    raise SystemExit('Chapter snapshot changed. Re-read the new text and revise explicit placements before rerunning.')
masters=[ROOT/'INVENTORY.tsv',ROOT/'CHECK_EVENTS.tsv',REC/'INVENTORY_AMENDMENTS.jsonl']
before={str(p.relative_to(ROOT)):sha(p) for p in masters if p.exists()}
read=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
clauses=read(REC/'CH02_MANUSCRIPT_CLAUSE_CENSUS.tsv')
links=read(REC/'CH02_MANUSCRIPT_INDEX_LINKS.tsv')
inventory={r['source_id']:r for r in read(ROOT/'INVENTORY.tsv')}
labels=set(re.findall(r'\\label\{([^}]+)\}',CH.read_text()))

# Each entry was set after reading the exact leaf, notes, index and pinned chapter.
# P = exact mathematical scope printed, still awaiting mathematical admission.
# R = only a restricted/subclause scope printed. M = absent in present chapter.
# L = identified later mathematical home. D = documentary disposition only.
plans={}
def p(n,state,anchor,span,observed,residual):
    plans[n]=(state,anchor,span,observed,residual)
p(1,'D','ch:cycle-equivalence','1–8','Chapter heading and subject identify the cycle-equivalence programme.','Title sheet has no theorem to admit.')
p(2,'M','','','No raw Poincare/zero-section intersection example is printed in this snapshot.','Retain full Theta0²=-2, zero-section trace -2d construction and both allowed signs; no primitive positivity inference.')
p(3,'M','','','The raw-intersection construction is not yet printed.','Print the corrected A×Y→A×X inclusion and {0}×P support when the construction is added; frozen ink is not adjudicated.')
p(4,'M','','','No diagonal self-pairing comparison is printed.','The refined diagonal pullback/proper pushforward identity must accompany the scalar calculation.')
for n in range(5,10):
    p(n,'L','','','Reused affine-reflection sheet is outside the present mathematical chapter.','Appendix for affine homogenization/reflections/chambers; preserve this exact clause and its hypotheses, without a completed Chapter2 status.')
p(10,'P','eq:albanese-quotient-definition','56–105','The projective parameter category, integral Chow evaluation, K_T, N, A_Alb and P are explicitly defined.','No independence from nonproper parameters is asserted here; its canonical theorem is a separate occurrence join.')
p(11,'P','prop:albanese-correspondence-ideal','56–64;98–101;223–229','Algebraically closed/projective conventions and the separate quasiprojective-target extension are explicit.','The nonproper-parameter question remains outside these conventions and is not admitted from the target extension.')
p(12,'P','prop:albanese-correspondence-ideal','103–105;164–175','Finite sums are realized on a product parameter and both degree-zero cross terms are explicitly killed.','Mathematical review must retain actual Chow composition/refined intersections; this is a placement proposal only.')
p(13,'P','prop:albanese-correspondence-ideal','107–145;223–229','Ideal, correspondence, graph-pullback/pushforward, and quasiprojective-target scopes are explicit.','Endpoints keep projectivity; properness of the parameter projection is not lost for quasiprojective targets.')
p(14,'R','eq:albanese-family-evaluation','85–90;128–145','The chapter replaces good-position evaluation by refined Chow fibres.','The manuscript explicitly left simultaneous moving to verification; retain that original unfinished route in the comparison rather than attributing its completion to the source.')
p(15,'P','prop:albanese-correspondence-ideal','109–110;128–132','Containment N in CH_alg is stated and proved through degree-zero parameter classes.','No new independent validation is created by this source crosswalk.')
p(16,'P','prop:albanese-correspondence-ideal','177–183','Projective-space and complete-flag examples are explicitly stated using projective-bundle bases and complementary intersection.','The projective-bundle/flag input needs an exact known-result inventory occurrence and opened source; no new cycle theorem is claimed for that classical input.')
p(17,'P','prop:albanese-correspondence-ideal','114–124;151–162','N^n=K_X, P^n=Alb(k), and the base-point splitting of the full quotient are explicit.','Keep the base point and the degree component in the full quotient.')
p(18,'P','prop:albanese-correspondence-ideal','114–124;146–150','The divisor endpoint is proved via the reduced Picard identity component and Albanese factorization.','Do not suppress Picard reduction in positive characteristic.')
p(19,'D','prop:albanese-correspondence-ideal','151–162','The needed endpoint theorem has a complete current formulation.','The blank source citation remains unidentified; the matching later52 Cor1.2 is not documentary recovery of that blank.')
p(20,'M','prop:albanese-rectangle','239–244','The current paragraph says that a rectangle need not vanish in Chow, but gives no Mumford/nonzero-box construction here.','Add the precise counterexample/input before admitting the rational-versus-Albanese question; specified independent coordinates are a separate canonical strengthening.')
p(21,'P','prop:albanese-rectangle','188–221','Divisibility, the rectangle, square-zero product and alg×usual-tau vanishing are stated with the correct source division argument.','No cancellation in P and no substitution of numerical triviality for usual tau.')
p(22,'P','ex:albanese-numerical-factor','858–876','The sixfold supplies an algebraically trivial factor and a homologically/numerically trivial factor with nontorsion quotient product.','This answers the literal numerical-factor question; the effective specified family is a distinct canonical result.')
p(23,'R','prop:albanese-parameter-multiplier','249–258;114–124','Degree-zero evaluation factors through Alb_T, and the full zero-cycle endpoint has its degree splitting.','The general full degree-graded family factorization A_T*→A_Alb^i is not separately displayed; preserve constant part when admitting that full source clause.')
p(24,'P','prop:albanese-parameter-multiplier','262–269;300–314','Dependence only on usual-tau class is proved in two ways, with domain divisibility in the second.','Both inherited proof methods remain printed; neither divides an integral correspondence canonically.')
p(25,'P','prop:albanese-parameter-multiplier','260–299','A fixed Alb_T family is realized after a positive integral multiplier using finitely many Jacobians and an isogeny splitting.','The multiplier need not be prime to the characteristic and is not claimed to be one.')
p(26,'L','known:regular-representative-dimension','372–375','The current chapter distinguishes miniversal multiplication from a universal identity cycle.','The general multiplier-one question and Voisin2025 counterexample lead have Chapter8 scope; no fresh primary-proof verification is supplied by the leaf audit.')
p(27,'P','prop:albanese-parameter-multiplier','293–299','The equality is explicitly made only in the Albanese quotient, with a sentence excluding equality in unquotiented Chow.','Do not restore the cancelled raw-cycle equality.')
p(28,'P','prop:albanese-parameter-multiplier','66–78;249–258','The known ordinary abelian-parameter theorem supplies every algebraically trivial class, and the abelian-family map is explicitly additive in P.','Credit the ordinary parameter theorem; it does not identify N-ideals generated by curve parameters.')
p(29,'P','ex:integral-point-division','329–335','The adjacent unnumbered paragraph explicitly orders Albanese factorization before positive-multiple cycle representation.','A dedicated definition anchor would distinguish this clause from the preceding division counterexample; group/functor claims are separate rows.')
p(30,'R','ex:integral-point-division','329–335','The nonconstant P1→E[2] counterexample is explicit and the correct ambient factorization condition is stated.','Positive saturation within that ambient group is not expressly stated/proved; add the elementary multiplier argument if admitting C-SA06-91 or the full refined C-SA06-40.')
p(31,'M','','','No subgroup/parameter-contravariance/target-correspondence-covariance theorem for the defined point maps is printed.','Prove all three clauses using factorization and a common multiplier; the basic multiplier theorem alone is not the whole claim.')
p(32,'R','ex:integral-point-division','329–331','The text describes constant plus Albanese homomorphism.','The exact group product isomorphism for based algebraic families is not stated, including its correctly typed constant A_Alb versus pointed P factors.')
p(33,'M','','','No definition/composition assertion for arbitrary Hom(P^j(X′),P^i(X)) after an integer is printed.','State the general category and multiply the two actual correspondence multipliers; do not substitute the narrower abelian-parameter theorem.')
p(34,'P','ex:integral-point-division','315–327','The half-diagonal obstruction is stated and proved using nonzero elliptic 2-torsion.','Individual divisibility is not additive division.')
p(35,'M','','','The arbitrary-P inverse-closure question is not yet printed.','Retain it as a distinct unresolved question unless a correctly scoped proof/counterexample is provided; abelian isogeny duality does not settle it.')
p(36,'M','','','Only the cohomological transpose is printed; the complementary P-group transpose has not yet been integrated.','The saved worker integral-family derivation supplies a proposed narrower result, not a current placement or arbitrary-P theorem.')
p(37,'M','','','Neither the announced P-group transpose bijection nor its restricted theorem and ordinary-Frobenius boundary is printed.','Split actual integral-family independence, failure of injectivity, and the false unrestricted additive extension; retain the general P-to-P residual.')
p(38,'M','','','General representative-independence for arbitrary P-to-P maps is not printed.','The realized abelian-source/Picard-valued case is narrower and cannot admit this entire two-part question.')
p(39,'P','thm:integral-albanese-cylinder;lem:bloch-kills-albanese-ideal','398–599','The integral cylinder and torsion-kernel lemma are printed with both uniform-specialization and characteristic-zero AJ proofs.','The historical source proof was unfinished. Current proof checks are separate records and must not be retroactively attributed to it.')
p(40,'R','thm:integral-albanese-cylinder','568–586','The proof distinguishes the torsion-free lattice W from torsion coefficients and uses an explicit integral matrix test.','The exact general equivalence f_Ql=0 iff torsion image iff zero map on torsion-free quotients is not separately stated; do not silently identify a Z_l lattice with its Q_l span.')
p(41,'P','eq:integral-albanese-cylinder','401–409','The complementary cohomological degree and Tate twist are explicit.','Do not reintroduce the shortened erroneous exponent from the manuscript.')
p(42,'R','prop:albanese-parameter-multiplier','272–280','A product of Jacobians surjecting to Alb_T replaces point-surjectivity in the multiplier proof.','The source single generating-curve/J(C) correction and its attempted cylinder reduction are not explicitly retained; C(k)→A(k) is false for dim A>1.')
p(43,'R','thm:albanese-sixfold-family','793–806','The elliptic middle Chow projector is explicitly used on degree-zero cycles.','The general pointed-curve three-projector decomposition and original curve-reduction method are not printed; no inference from cohomological summand membership to P-family vanishing is valid.')
p(44,'P','thm:albanese-sixfold-family','742–756;796–845','A zero integral ordinary class with nonzero rational family map refutes the literal converse.','This is sufficient for the historical yes/no question. Effective degree14 and prescribed-point clauses of other source results remain separate.')
p(45,'P','prop:morphic-albanese-detection;eq:morphic-walker-ordinary','526–553;658–713','Correspondence naturality kills N and the current chain reaches the ordinary algebraic intermediate Jacobian.','No injectivity or representability of P is inferred from this quotient factorization.')
p(46,'L','','','The restricted modern Tate-module embedding theorem is not a displayed current input.','Place separately in Chapter2/8 if needed; retain i=1,2,dimX, ell invertible and ell not dividing the miniversal degree. No fresh primary match was made in this leaf pass.')
p(47,'L','','','The canonical threefold autoduality result is outside the present draft.','Chapter8; retain geometrically stably rational/perfect-field scope and the characteristic-zero polarization comparison, without a fresh verification claim.')
p(48,'L','','','No characteristic-primary Picard-scheme comparison is asserted by the invertible-ell cylinder.','Chapter11; retain full possibly nonreduced Picard scheme and exact Oda source scope.')
p(49,'M','','','The literal letter group C_alg and its rational cycle-class image have not yet been introduced.','Keep C_alg, its rational image, and its entire Q_l span distinct in the historical-counterexample section.')
p(50,'M','','','No quintic cycle-Lefschetz counterexample is present in this snapshot.','Add the literal algebraic-equivalence failure; do not recast it as a refutation of the modern cohomological standard conjecture.')
p(51,'L','','','The letter’s qualified Lefschetz reductions are not used in the present proof sequence.','Chapter4 exact conditional reduction, including nonclosed-field/descent caveat; the current supplied continuation045–047 is available.')
p(52,'M','','','Affine cohomological dimension and weak Lefschetz are not stated in this snapshot.','When used for the later counterexample section, credit their exact known prime-to-characteristic/smooth-ample scope.')
p(53,'M','','','The literal hyperplane-pushforward assertion A′ and its counterexample are not yet printed.','Keep codimension shift one and rational cycles modulo algebraic equivalence.')
p(54,'L','','','The conditional Kunneth-projector implication is outside the current text.','Chapter4; retain the explicitly retracted converse as a withdrawal, not an admitted equivalence.')
p(55,'L','','','No characteristic-polynomial consequence is asserted here.','Chapters4/15; specify correspondence, coefficient ring, independence and possible p-denominators rather than universal shorthand.')
p(56,'M','','','The literal primitive-positivity warning and zero-kernel example are not yet printed.','Chapter2 quotient warning plus Chapter4 corrected positivity; raw sign and primitive-kernel examples have different hypotheses.')
p(57,'L','','','The letter’s conditional A/B consequences are outside the current text.','Chapter4 for exact implications; Chapter2 counterexamples to unconditional equivalence/rank claims are not a refutation of every conditional implication.')
p(58,'L','','','No semisimple pure-motive theorem is asserted in this chapter snapshot.','Chapter5; keep adequate-equivalence and realization assumptions.')
p(59,'L','','','No semisimple image-detection theorem is asserted here.','Chapter5; faithful compatible realization and algebraic splitting are material, not supplied by cohomological solvability alone.')
p(60,'L','','','The motivic/Galois semisimplicity programme is not asserted here.','Chapters6/11; require precise Tannakian and realization hypotheses.')
p(61,'R','known:regular-representative-dimension','337–375','The known criterion for regular representatives is explicit.','It does not prove or restate the letter’s tentative construction from A/B or a proposed route back to positivity; retain that programme separately.')
p(62,'M','','','No affine A″ counterexample or localization reduction is printed yet.','Retain the actual hyperplane complement and its localization argument; a general push-to-infinity procedure is not a theorem.')
p(63,'M','','','No printed homological-versus-usual-tau counterexample yet answers the all-smooth-variety question.','A smooth projective counterexample suffices for the universal quantifier; preserve the absent singular-variety formulation as absent.')
p(64,'M','','','The bounded K0 section is not yet present.','State the bounded-family criterion with a common source and finitely many Hilbert polynomials; the polynomials alone do not suffice.')
p(65,'M','','','The bounded-kernel shift argument is not yet present.','Use a new sufficiently large uniform twist for kernels; do not repeat D16-2081/D16-2283’s same-twist claim.')
p(66,'M','','','The five source conditions and live arrow chain are not yet present.','Retain (ii)⇒(i)⇔(iv)⇒(iii)⇒(v) and the missing definition of K-equivalence; do not restore the deleted five-way equivalence.')
p(67,'M','','','The fixed-effective-translate bounded-cycle argument is not yet present.','Keep multiplicities, fixed translation, numerical class finiteness, and bounded representative conclusion as distinct data.')
p(68,'M','','','The factorial Chern comparison is not yet present.','Retain (-1)^(i−1)(i−1)! and the precise support filtration; cancellation in numerical groups does not transfer to integral Chow.')
p(69,'M','','','No definition closes the integral K-equivalence/bounded-lifting bridge.','This remains a genuine source gate. A surface CH0≅F²K0 theorem is a stated special case, not recovery of an absent general definition.')
p(70,'L','','','The entirely cancelled transporter sheet is not Chapter2 cycle-equivalence mathematics.','Group-scheme appendix: contracted product requires quotient hypotheses; tangent dimension inequalities do not imply smoothness; no conclusion is invented for incomplete Lemma1.1.')
p(71,'P','prop:albanese-rectangle','194–211;239–244','The rectangle vanishes in the stronger Albanese quotient, hence algebraically, and the text distinguishes Chow vanishing.','The algebraic-versus-rational decorations remain source reading limits; a nonzero Chow example is a separate outstanding clause020.')
p(72,'R','prop:albanese-rectangle','231–244','Additivity and the product decomposition are proved in the Albanese quotient.','The source conditional statement in unquotiented CH0—additivity of delta iff inverse to Alb—is not yet stated. The quotient identity does not admit that stronger conditional lemma by itself.')
p(73,'D','prop:albanese-rectangle','231–244','The current product and addition formulas are typed with their actual varieties.','The frozen X/Alb(A) mismatch, questioned diagonal and cancelled Weil labels remain documentary readings; no ink correction is claimed.')
p(74,'R','known:regular-representative-dimension;lem:bloch-kills-albanese-ideal','337–375;429–441','Regular targets are distinguished and prime-to-characteristic zero-cycle torsion is explicitly cited.','The full all-torsion row C-SA06-250 is stronger than the opened Bloch4.2 input; no characteristic-primary injectivity is admitted. Point-group and family-functor counterexamples remain distinct.')
p(75,'L','','','No quotient-sheaf section theorem is asserted here.','Chapter10/descent appendix; retain torsor-lifting scope and do not infer a theorem about the cycle quotient from the isolated margin.')
p(76,'D','','','Rotated isolated formulas remain in the leaf audit.','No complete additional cycle theorem is inferred from these jottings.')
p(77,'M','','','The generic-pencil theorem is not yet printed.','Use exceptional codimension shift1, rational-base and descent hypotheses, and the field k(S), not its algebraic closure.')
p(78,'M','','','The generic-pencil closure/blow-up/base-change argument is not yet printed.','All three steps are required; no uniformity across closed fibres follows.')
p(79,'D','','','The fragment and drawings contain no complete source assertion at the supplied reading level.','Keep uncertain symbols documentary; no theorem or mathematical check is fabricated.')
p(80,'M','','','Only usual-tau and numerical equivalence are defined; their divisor theorem and higher-codimension counterexamples are not yet printed.','Use the exact Matsusaka divisor scope and separate Bloch/Clemens obstruction; the manuscript’s tau definition remains unstated.')
# The 14:33:22 UTC appended sections were read in full after checkpoint04.
p(36,'P','prop:integral-family-transpose','1193–1260','The complementary transpose is defined on precisely the group of actual integral family homomorphisms, with i+j=n+1; representative-independence is proved via the cylinder and divisor correspondences.','No arbitrary P-to-P statement after an integer is included in this theorem.')
p(37,'R','prop:integral-family-transpose;prop:pointgroup-algebraic-multiple;ex:ordinary-frobenius-duality;prop:supersingular-pointgroup-duality','1205–1382','Integral-family independence and failure of injectivity are printed, together with the point-group divisibility criterion, ordinary-Frobenius obstruction and supersingular elliptic positive case.','The announced unrestricted Hom_alg bijection is not a valid general conclusion. Arbitrary P-to-P transpose and inverse-closure questions remain distinct; abelian point-group results do not settle them.')
p(38,'R','prop:integral-family-transpose','1205–1260','The first, realized abelian-source/Picard-valued representative-independence clause is now printed.','The general P-to-P representative-independence clause remains unprinted/unresolved at this snapshot; an after-multiple extension is not inferred.')
p(44,'P','thm:albanese-sixfold-family;thm:effective-albanese-sixfold','742–756;1113–1191','The existential family and the specified degree14/every-transcendental-point family both refute the historical converse.','The current index proposal admits only this historical question. Exact effective Library401.1/401.5 scopes are checked in the canonical worker join, not automatically by this leaf link.')
# The full delta through the 2482-line snapshot was read at 14:52 UTC.
p(10,'P','eq:albanese-quotient-definition;thm:all-albanese-parameters','56–105;1417–1668','The initial projective definition is followed by the integral comparison of all stated smooth parameter classes, with both transfer and point-lift methods.','This reads the source projectivity question at the explicit algebraically closed-field and ordinary Albanese scope; no arbitrary-base-field extension is inferred.')
p(11,'P','prop:albanese-correspondence-ideal;thm:all-albanese-parameters','56–64;223–229;1417–1668','The field conventions, quasiprojective-target extension and independent nonproper-parameter comparison are all explicit.','Target extension and parameter independence remain separately proved assertions, even though both are now printed.')
p(37,'P','prop:integral-family-transpose;cor:general-p-transpose-fails;prop:pointgroup-algebraic-multiple;ex:ordinary-frobenius-duality;prop:supersingular-pointgroup-duality','1207–1406','The actual integral-family direction is proved; its failure of injectivity refutes the announced unrestricted bijection, and the general P-to-P representative-independence is explicitly disproved even rationally. The ordinary and supersingular point-group boundaries remain separate.','This is a negative disposition of the broad source claim, not admission of that claimed bijection. The different inverse-closure question remains pending in clause035.')
p(38,'P','cor:general-p-transpose-fails','1269–1288','The precise arbitrary P-to-P question is answered negatively: R=Z^t acts as zero on P3(X)→P1(E), whereas its transpose acts nontrivially P1(E)→P4(X), even after rationalization.','Do not transfer this failure to the valid realized abelian-source/Picard-valued direction. Provenance: CH02_GENERAL_P_MAPS_COVERAGE.tsv and the explicitly exposed current derivation/comparison.')
p(64,'P','prop:bounded-k-classes','1897–1967','All three bounded K0 criteria are stated and proved through corrected FGA boundedness, Quot loci and a separate bounded family of kernels.','Finite Hilbert polynomials alone are not asserted to imply boundedness; FGA necessity/sufficiency erratum is cited.')
p(65,'P','prop:bounded-k-classes','1939–1960','The proof explicitly takes one further uniform Serre bound for the kernel/direct-sum family.','The same original n is not claimed to generate those kernels; both indexed fault occurrences remain distinct witnesses.')
p(66,'R','prop:bounded-cycle-consequences;eq:integral-leading-chern;cor:leading-k-surface','1969–2064','The fixed-effective-translate implication and the bounded factorial-Chern/numerical implication are printed, with the correct integral filtration formula and surface special case.','The five source conditions and surviving full arrow display are not yet all printed; the undefined general K-equivalence and bounded lifting arrow remain unresolved.')
p(67,'P','prop:bounded-cycle-consequences','2026–2043','A fixed effective translate and finite numerical classes give bounded degree and bounded cycle representatives, exactly as stated.','The imported Chow-parameter-space input is now matched to Kollár2017 Definition3.21/(3.21.2), p119, at geometric-cycle scope; mathematical admission is still root-owned.')
p(68,'P','eq:integral-leading-chern;prop:bounded-cycle-consequences','1978–1991;2044–2058','The integral leading-Chern sign/factorial, bounded filtered-lift consequence and cancellation only in the torsion-free numerical group are explicit.','This is not integral factorial cancellation in Chow; the Stacks denominator-ideal display error is separately documented.')
p(69,'R','cor:leading-k-surface','1994–2013;2060–2064','The precisely defined surface CH0≅F2K0 special case is printed with inverse −c2. The chapter retains a separate remaining-definition warning.','The intended general K-equivalence and bounded lifting theorem are still absent; this surface result does not recover them.')
p(77,'P','prop:rational-base-pencil','2065–2086;2108–2125','The generic-pencil theorem has the product exceptional divisor over a rational base and the corrected codimension shift i−1.','The manuscript i−j agrees only for j=1. The target is over k(S), not its algebraic closure, and the product identification is essential.')
p(78,'P','prop:rational-base-pencil','2088–2108','Cycle closure, exceptional localization, generic restriction and purely transcendental descent are all printed; an elliptic-base counterexample explains the rationality hypothesis.','No closed-fibre uniformity or arbitrary parameter function-field surjectivity is inferred.')
p(81,'M','','','The finite-family numerical-zero premise and its Mumford counterexample are not yet printed in this snapshot.','Retain the finite-type interpretation and source’s unsupported premise; the later known Mumford theorem must have its exact distinct placement.')
p(82,'M','','','The historical conditional arrows from finite families to numerical=usual-tau and finite generation have not yet been displayed.','Falsity of the universal premise alone does not refute every conditional arrow; retain the declared usual-tau convention.')
p(83,'R','known:regular-representative-dimension;prop:albanese-rectangle','188–244;337–375','The chapter distinguishes the regular representative from the whole Chow group and proves products vanish in the Albanese quotient.','The source conditional full rational-Chow representability and product claims are not thereby proved. Its weak algebraic rectangle relation cannot be upgraded to rational equivalence.')
p(84,'R','prop:albanese-rectangle','231–244','The based product and point-addition formulas in the Albanese quotient are explicit.','The source’s conditional unquotiented degree-zero Chow bijections and uncertain decorations remain separate; no admission by already-quotiented identity.')
p(85,'D','','','The exact later-letter lead is preserved in the census and source notes.','Grothendieck’s20November1968 letter p151 was not freshly opened. No new letter verification or change to frozen manuscript decorations is asserted.')
p(86,'L','','','The cancelled incidence/contracted-product construction is outside Chapter2 cycle-equivalence mathematics.','Group-scheme appendix; retain fpqc quotient/flatness hypotheses and interrupted fibre description; internal order124 before122.')
p(87,'L','','','The cancelled Cartan regular-locus theorem belongs to the group-scheme appendix.','Missing repeated hypotheses3.1 and the notes’ SGA3 XIII3.1/3.2 match still require their own primary audit; no Chapter2 result is admitted.')
p(88,'L','','','The generic-Cartan-field assertion and deleted-affineness fault are retained individually for the appendix.','Do not infer affineness for unrestricted G; the abelian-variety obstruction and separately restored affine zero-unipotent-rank scope must remain distinct.')
p(89,'L','','','The retained torus-unirationality result and interrupted norm proof are identified as a classical appendix obligation.','Credit Chevalley with a later exact source audit; norm proves unirationality, not rationality, and the explicit retention margin overrides a blanket cancellation reading.')
p(90,'D','','','Internal transporter/Cartan page order and the actual algebraic normalizer context are preserved.','No arithmetic procyclic-normalizer theorem follows from this vocabulary; source ordering is documentary, not a mathematical admission.')
# The full 2880-line snapshot and its delta were read on 5 December2026.
# Retained earlier span endpoints are relocated across unchanged text blocks;
# exact printed labels, validated below, remain the primary current locators.
import difflib
old_lines=(ROOT.parent/'tmp_sources/ch02_admission_snapshot_ff13f0b7.tex').read_text().splitlines()
new_lines=CH.read_text().splitlines()
blocks=difflib.SequenceMatcher(None,old_lines,new_lines,autojunk=False).get_opcodes()
def moved(n):
    n=int(n)-1
    for tag,a,b,c,d in blocks:
        if a<=n<b:
            return c+min(n-a,max(0,d-c-1))+1
    return len(new_lines)
def relocate(span):
    return re.sub(r'\d+',lambda m:str(moved(m.group())),span)
plans={n:(state,anchor,relocate(span),obs,res) for n,(state,anchor,span,obs,res) in plans.items()}
p(23,'P','prop:albanese-parameter-multiplier;prop:algebraic-multiple-family-category','249–258;1460–1535','The degree-zero evaluation factors through Alb_T, and the general family theorem now explicitly preserves the full degree–Albanese factorization and constant component.','The constant factor is A_Alb^i(X), whereas the pointed component is P^i(X); no identification of these two groups is made.')
p(29,'P','prop:algebraic-multiple-family-category','1455–1477','The two defining conditions are explicit: respect degree–Albanese relations, then require a positive integral cycle multiple.','This is a definition of algebraic-multiple families, not a regular-homomorphism definition or a freely divisible Chow correspondence.')
p(30,'P','lem:divisible-domain-multiplier;prop:algebraic-multiple-family-category','1425–1450;1526–1548','Saturation is proved in the actual relation-respecting ambient group, and the nonconstant P1→E[2] set-map counterexample disproves unrestricted saturation.','Actual homomorphisms are retained; a rational correspondence fraction defines one only under the torsion-annihilation condition.')
p(31,'P','prop:algebraic-multiple-family-category','1460–1538','Subgroup closure, contravariant parameter functoriality and covariance under integral target correspondences are each stated and proved.','The target actions preserve N; no covariance under arbitrary set maps is asserted.')
p(32,'P','prop:algebraic-multiple-family-category','1460–1477;1495–1527','The exact based family group is A_Alb^i(X) times Hom_alg(Alb_Y(k),P^i(X)), with a unique constant-plus-pointed decomposition.','Generation by point differences replaces an incorrect assertion that Y(k) surjects onto Alb_Y(k).')
p(33,'P','prop:algebraic-multiple-family-category','1451–1494','Arbitrary P-to-P maps are defined by saturation in the actual Hom group. The typed correspondence-degree calculation proves composition, and common multiples prove preadditivity.','Finite sums are adjoined formally; the variety objects alone are not incorrectly asserted to contain all biproducts.')
p(35,'R','prop:algebraic-multiple-inverses','1549–1587','Inverse closure is proved for algebraic-multiple bijections of abelian point groups and for bijective endomorphisms satisfying a rational polynomial relation.','The original question for arbitrary pairs of higher P groups remains unresolved. The formal saturation countermodel is not claimed to be a geometric counterexample.')
p(42,'R','prop:albanese-parameter-multiplier;prop:algebraic-multiple-inverses','272–280;1580–1587','The text now explicitly corrects curve-point surjectivity to a Jacobian surjection and explains the dimension obstruction for the curve itself.','This closes the false point-surjectivity clause. The historical single-curve projector reduction and its unfinished cylinder route remain separately recorded in clause043.')

assert set(plans)==set(range(1,91))

status={'P':'printed at stated clause scope; mathematical admission pending root',
        'R':'restricted or partial clause printed; residual remains',
        'M':'not yet printed; retain pending',
        'L':'separate later mathematical home; retain pending there',
        'D':'documentary disposition; no theorem admission'}
out=[]
for c in clauses:
    n=int(c['clause_id'].rsplit('-',1)[1]); state,anchor,span,obs,res=plans[n]
    for label in anchor.split(';'):
        if label and label not in labels:raise ValueError((n,label))
    out.append(dict(c,proposal_state=state,proposal_status=status[state],
        current_anchor_labels=anchor,current_chapter_lines=span,
        observed_current_scope=obs,remaining_clause_or_limit=res,
        proposal_evidence='Full paired supplied leaf transcription, listed notes, exact indexed statement/lead, and pinned current chapter read by /root/inventory.',
        current_mathematical_pass='none conferred by this placement plan',
        root_approval='required before any mathematical admission',chapter_sha256=PIN))
by_clause={r['clause_id']:r for r in out}
expanded=[]
for link in links:
    c=by_clause[link['clause_id']]
    expanded.append(dict(link,proposal_state=c['proposal_state'],proposal_status=c['proposal_status'],
        current_anchor_labels=c['current_anchor_labels'],current_chapter_lines=c['current_chapter_lines'],
        exact_clause_reason=c['statement_summary']+' — '+c['observed_current_scope'],
        remaining_clause_or_limit=c['remaining_clause_or_limit'],
        witness_limit=link['evidence_grade'],mathematical_admission='not applied'))

# Exact indexed statements occasionally have a narrower or broader scope than
# the union of manuscript clauses with which they are editorially associated.
overrides={
 'E:DOSSIER_MOTIFS:C-SA06-39':('P','prop:albanese-parameter-multiplier','249–299','The exact row asks that an actual integral family satisfy the two algebraicity conditions; the Alb factorization and fixed positive multiplier are both printed.','This does not admit the separate subgroup/functor/composition assertions.'),
 'E:DOSSIER_MOTIFS:SA06-61':('P','ex:integral-point-division','329–335','The exact-ID alternate editorial lead is the unrestricted-set-map saturation counterexample; that counterexample is explicitly printed.','Original item body absent. Only this editorial lead is recovered; the positive restricted saturation theorem has its own row.'),
 'E:DOSSIER_MOTIFS:MP-SA06-16':('P','ex:integral-point-division','329–335','The general saturation question has an explicit negative set-map answer in the printed paragraph.','The answer uses the literal unrestricted reading; the corrected restricted saturation clause is separate.'),
 'E:DOSSIER_MOTIFS:C-SA06-91':('P','prop:algebraic-multiple-family-category','1460–1538','The exact positive saturation statement is now stated and proved in the relation-respecting ambient group.','Unrestricted set-map saturation remains false; no such wider assertion is admitted.'),
 'E:DOSSIER_MOTIFS:C-SA06-250':('R','lem:bloch-kills-albanese-ideal','429–441','Only prime-to-characteristic Roitman/Bloch torsion is asserted and sourced.','The indexed row says all torsion. Characteristic-primary injectivity is not supplied by Bloch1979 Theorem4.2 and is not admitted here.'),
 'E:DOSSIER_MOTIFS:SA06-247':('P','lem:bloch-kills-albanese-ideal','429–441','The exact row has prime-to-characteristic scope, which matches the opened and printed Bloch4.2 statement.','No full Albanese injectivity or characteristic-primary extension follows.'),
 'E:DOSSIER_MOTIFS:SA06-246':('R','known:regular-representative-dimension;ex:zero-fibres-nonzero-family','337–397','The chapter distinguishes regular representatives and gives a family-functor failure.','The indexed discussion of a universal regular quotient versus its entire point-group source is not proved by the fibrewise-zero functor example alone.'),
}
groups=defaultdict(list)
for row in expanded:groups[row['eid']].append(row)
roll=[]
for eid,rows in groups.items():
    first=rows[0]; states=sorted(set(r['proposal_state'] for r in rows))
    anchor=';'.join(dict.fromkeys(l for r in rows for l in r['current_anchor_labels'].split(';') if l))
    spans=';'.join(dict.fromkeys(r['current_chapter_lines'] for r in rows if r['current_chapter_lines']))
    reasons=' | '.join(r['clause_id']+': '+r['exact_clause_reason'] for r in rows)
    residual=' | '.join(r['clause_id']+': '+r['remaining_clause_or_limit'] for r in rows)
    aggregate=states[0] if len(states)==1 else 'MIXED['+','.join(states)+']'
    exact_override=''
    if eid in overrides:
        aggregate,anchor,spans,reason,residual=overrides[eid]
        exact_override=reason; reasons=reason+' | Linked clause detail remains in CH02_LEAF_INDEX_CLAUSE_PLAN.tsv.'
    master=inventory.get(eid,{})
    roll.append(dict(row_id=first['row_id'],eid=eid,index_line=first['index_line'],
        exact_indexed_statement=first['index_statement'],alternate_exact_id_editorial_lead=first['alternate_exact_id_lead'],
        alternate_lead_locator=first['alternate_lead_locator'],witness_grade=first['evidence_grade'],
        clause_ids=';'.join(r['clause_id'] for r in rows),proposal_state=aggregate,
        current_anchor_labels=anchor,current_chapter_lines=spans,statement_specific_reason=reasons,
        remaining_clause_or_limit=residual,exact_row_scope_override=exact_override,
        existing_master_status=master.get('status',''),existing_master_place=master.get('place',''),
        existing_master_printed_label=master.get('printed_label',''),
        proposed_action='root reviews exact statement and residual; no automatic mathematical promotion',
        current_mathematical_pass='none conferred by this source-placement audit',chapter_sha256=PIN))

def write(name,rows):
    p=REC/name
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
    return p
paths=[write('CH02_LEAF_CLAUSE_ADMISSION_PLAN.tsv',out),write('CH02_LEAF_INDEX_CLAUSE_PLAN.tsv',expanded),write('CH02_LEAF_INDEX_ADMISSION_PLAN.tsv',roll)]
after={str(p.relative_to(ROOT)):sha(p) for p in masters if p.exists()}
assert before==after,'A master changed during proposal generation; inspect concurrency before accepting receipt.'
receipt=dict(created_utc=datetime.now(timezone.utc).isoformat(),chapter_sha256=PIN,chapter_read_path=str(CH),chapter_snapshot_last_modified_utc=datetime.fromtimestamp(CH.stat().st_mtime,timezone.utc).isoformat(),
    clause_rows=len(out),clause_state_counts=dict(Counter(r['proposal_state'] for r in out)),
    index_clause_rows=len(expanded),distinct_index_rows=len(roll),
    index_state_counts=dict(Counter(r['proposal_state'] for r in roll)),
    exact_row_overrides=len(overrides),editorial_only_exact_id_witnesses=sum(bool(r['alternate_exact_id_editorial_lead']) for r in roll),
    mathematical_admissions_applied=0,new_check_events=0,masters_unchanged=before,
    outputs={p.name:sha(p) for p in paths},
    interpretation='P means printed clause scope proposed for root review, never a mathematical pass. Mixed rows retain each clause residual. Original bodies of 38 exact-ID editorial leads remain absent.')
(REC/'CH02_LEAF_ADMISSION_PLAN_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(receipt,indent=2,ensure_ascii=False))
