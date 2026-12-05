# Chapter 1: revised mathematical referee pass

Date: 2026-12-05. Reviewer: /root/proof_structure, GPT-6 Astra Pro, ChatGPT Pro mode; numeric reasoning effort is not exposed.

Reviewed snapshot: chapters/01_correspondences.tex, 921 lines, SHA256

6b507b4fcddf468188db9037097c203b3a87946ebd21f75371d281046e883148.

This is an **exposed local referee pass**, not an independent proof of the whole chapter. The reviewer previously read the inherited correspondence material, wrote the first CH01_REFEREE report, and supplied the independent primitive-divisor test. For the new tensor and decorated-partition material, the revised statements and proofs were read before the checks below. No independence label is appropriate for this pass.

## Verdict

**R1–R4 from the first report are resolved.** The new ordinary-product-trace tensor formula, its odd-trace example, and the complete \(E^4\) finite-set-coordinate counterexample pass this mathematical review. No new mathematical blocker was found in the reviewed repairs.

This verdict covers the named repairs and new material, rather than certifying an unreviewed future insertion. The bivariant-equivalence insertion remains pending and must retain that status until its statement, proof, and label exist. No layout or PDF review is claimed here.

## 1. Previously required repairs

| First-report issue | Current locator | Result |
|---|---|---|
| R1: resolution domains missing from the category | prop:cycle-class-generation; ex:resolution-domain, lines 642–670 | Resolved. The hypothesis now requires a smooth projective resolution of generic degree one with both domain and map in the allowed category. The proof gives both inclusions for the coefficient-linear image of cycles. The abelian-power counterexample correctly preserves codimensions divisible by \(g\) and excludes a polarization divisor. |
| R2: meaning of stability and allowed graph maps | thm:seed-extension, lines 377–432 | Resolved. The specified morphism category is explicit, contains finite-set coordinate maps, and is closed under products and composition. Graph and transposed-graph classes are required. Stability includes unital algebra closure and both pullback and pushforward for every specified morphism. The two parity/homogeneity regimes are separately stated. |
| R3: degree versus Chow self-intersection | cor:primitive-intersection-sign, lines 889–909 | Resolved. Trivial normal bundles justify \(F_i^2=0\) in the Chow group, and \(F_1F_2=[(0,0)]\) is distinguished from its degree. The calculation proves exactly the primitive divisor counterexample. |
| R4: even geometric traces in tensor reconstruction | prop:finite-set-reconstruction, lines 245–270 | Resolved. The surrounding convention explicitly imposes Koszul symmetry and even-degree traces. The strong external-product isomorphisms are retained; singleton data alone are not substituted for them. |

The generation counterexample is sound even when all geometric maps between the selected powers \(A^n\) are allowed: their pushforward codimension shifts are integral multiples of \(g\). Existence of resolutions outside this category cannot change that arithmetic obstruction.

## 2. Ordinary product traces

For prop:ordinary-tensor-trace and eq:ordinary-tensor-trace, the stated convention gives

\[
(f\times g)_!(a\otimes c)
=(-1)^{(D_B-D_A)(D_C-|c|)}\,f_!a\otimes g_!c.
\]

I recomputed the two left-test pairings. Their Koszul exponents differ by
\((D_B-D_A)|d|\); on nonzero trace support \(|d|=D_C-|c|\). This is exactly the displayed correcting sign. The proof also handles zero pairings without cancelling trace values, so it remains valid over the stated commutative coefficient ring.

The asymmetric appearance of the shift for \(f\) follows from the chosen order of the two tensor factors. It is not a missing shift for \(g\). If the tensor of the pushforward maps is itself evaluated as a graded tensor map, the additional sign described after the proposition must be included. The text correctly separates these conventions.

In ex:odd-tensor-trace-sign, \(f^*:\bigwedge(x)\to\mathbb Q\) is augmentation and \(f_!1=x\). The source product trace pairs the unit with \(y\) positively. The output \(-x\otimes1\) pairs positively with \(1\otimes y\), while \(x\otimes1\) pairs negatively. On input \(1\otimes y\), the sign changes and \(x\otimes y\) is correct. Thus the example detects both omission of the sign and replacement by a constant negative sign.

## 3. Kernel order and tensor sign

For prop:oddseed-kernel-left-sign, the later kernel on the left gives
\(T_{L\circ_TK}=T_LT_K\). For decomposable kernels, moving from factor order \(A,B,C,D\) to \(A,C,B,D\), then moving the inputs to their source factors, gives the exponent

\[
|k_B|(|l_C|+|\beta|)+|\alpha|(|l_C|+|l_D|).
\]

The first term vanishes on the even trace support over \(C\), leaving
\(|L||\alpha|\), as claimed. Thus even kernels permit an inhomogeneous input without decomposition, whereas an odd kernel generally gives different signs on its even and odd components. This supports precisely the two regimes in thm:seed-extension.

## 4. Full finite-set-coordinate counterexample

The proof of ex:oddseed-coordinate-counterexample was checked at its stated category scope.

### The decorated-partition subtheory

The graph-diagonal formula in the exterior cohomology algebra of \(E^4\) is correct up to the fixed orientation sign. If two spanning forests produce a cycle in their union, the corresponding differences are linearly dependent, so the exterior product vanishes. If their union is a forest, its product represents the joined partition diagonal. Decorations move along a diagonal block; two \(u\)-decorations in one block give zero. This proves multiplication closure.

The four coordinate operations are also correctly treated: permutations; projection pullback adding an undecorated singleton; projection pushforward either retaining a smaller diagonal or integrating a whole block; and repetition pushforward adding a vertex to its block. A wholly integrated block carries only \(1\) or \(u\), so its trace on the fourfold is zero. The general elementary-coordinate criterion then supplies repeated-coordinate pullback and all finite-set morphisms. Kernel actions and compositions follow by the displayed pull–multiply–push construction. No perfectness of the trace restricted to \(C_I\) is needed.

### Exact one-output span

All seed and decoration monomials lie in a six-dimensional subspace of \(H^1(X)\), while the top degree of \(X\) is eight. Consequently every input-only block has zero trace. The only surviving block on one output contains all inputs and that output, giving \(u^\epsilon s^m\) with the decoration on the left. With \(s=e+o\), \(e^2=o^2=0\), \(s^2=2eo\), and \(s^3=0\), the span is exactly

\[
\operatorname{span}_{\mathbb Q}\{1,u,s,us,s^2,us^2\}.
\]

Each listed class is realized, and their exterior-monomial supports prove linear independence. The identities

\[
us=eu-ou,\qquad su=eu+ou
\]

show that \(su\) cannot be in this six-dimensional span: only \(us\) contains either of these two monomials, and it has the wrong relative sign. Since \(s,u\) themselves belong to the span, this is a genuine failure of subalgebra closure.

### Hypothesis controls

Removing the odd decorations produces the algebra spanned by \(1,s,s^2\), which need not contain the individual homogeneous components \(e,o\). Prescribing \(e\) and \(o\) separately instead produces the stated eight-dimensional algebra. Both controls agree with the theorem's corrected hypotheses.

Finally \(C_2^8=\mathbb Q[\Delta_X]\), whereas the graph of multiplication by two has non-scalar action on cohomology. It is therefore absent from \(C_2\). The displayed formulas extracting \(e\) and \(o\) from \(s\) and \([2]^*s=4e+8o\) are correct. The counterexample does not claim stability under this larger category, and its finite-set restriction is mathematically necessary.

## 5. Milne version and divisor conventions

I read records/MILNE_HTS_VERSION_RECEIPTS.json and the corresponding bibliography entries, then compared their scopes with cor:primitive-intersection-sign. The chapter now distinguishes:

- The frozen version dated 4 December 2026, SHA256 3256d932fcfa6c0495bdf39b88fcd6e15c9bda9c2b80b4d9bbbd6a81017c36a9, containing the unsigned display.
- The author version dated 5 December 2026, SHA256 48ec29354695e1188bb16efbe10065dd132228709f7d80851e9b8c1a96de07b7, containing the sign and range.

The text does not claim that the author changed the paper during this run. It identifies the version-specific formula and does not present the explicit divisor test as a disproof of the surrounding standard-conjecture theorem. The primary PDF readings recorded in the receipt belong to the source-checking worker; this recheck does not add a fresh full-PDF reading.

The divisor paragraph now specifies \(e_\ell^{\phi_L}(a,b)=e_\ell(a,T_\ell(\phi_L)b)\) and \(c_1(L)=-e_\ell^{\phi_L}\), rather than leaving the alternating-form convention implicit. The mixed Néron–Severi formula has a proof using normalization on the axes, the Poincaré universal property, rigidity, and the product formula for \(\operatorname{Pic}^0\). Its proof identifies the quotient kernel instead of relying only on a dimension count. The version-specific primary locators are supplied in the chapter and bibliography.

## 6. Boundary of this pass

The bivariant-equivalence insertion is not part of this snapshot's reviewed proof. Its indexed rows remain pending until the promised label and argument are inserted. The chapter's remaining old source-cohomology passages and exterior-lattice statements were examined in the first referee pass; this report does not inflate that prior reading into a new independent review of them. The placement-candidate file will separately identify any stronger indexed scope not covered by the current labels.

## 7. Subsequent insertion recheck and placement pass

This supplement records a later, exposed local referee pass, after the snapshot in Sections 1–6. It is not a statement-first or independent proof. The later inspected snapshot of chapters/01_correspondences.tex has 1,215 lines and SHA256 598a86e05b64804da644d3e3754f82ea56e5479b615cbd331058a31db6be6879. Root is continuing to edit: conclusions and line numbers below refer to that snapshot; subsequent additions are not silently included. I did not edit the chapter, master inventory, or independent derivation files.

### New product and gauge propositions

**prop:gauged-tensor-product passes.** The ambient category is explicit: graded-commutative unital algebras with homogeneous gauges, degree-zero unital pullbacks, and homogeneous pushforwards satisfying the left projection formula and trace compatibility. These imply left-test adjunction. The product assertion includes arbitrary degenerate source cones, which is the stronger scope of SA05-1024 and SA05-C1030.

The proof uses perfectness of \(A\otimes B\) to represent \(z\mapsto\kappa_E(h^*z\,e)\). It neither assumes nor needs finite projectivity or nondegeneracy of \(E\). Testing the representing element proves its projection formula; testing against \(1\) proves trace compatibility. The factorization equalities follow from uniqueness of adjoints with perfect targets \(A\) and \(B\). The ordinary-product trace and earlier tensor-sign convention cover odd trace degrees; no unsigned formula for the projection adjoints is inserted. For a noncommutative source, graded commutation of the two factor images is the additional algebra-map condition.

**prop:gauge-isomorphism passes.** The left projection formula gives \(f_!a=(f^*)^{-1}(a)c\), \(c=f_!1\). Invertibility of the pair is equivalent to invertibility of multiplication by \(c\), hence to \(c\) being a unit. The displayed inverse pair is correctly typed and satisfies the projection and trace axioms. The condition \(c=1\) says that the constituent maps are mutual inverses, a stronger assertion than invertibility of the pair.

The proposition retains perfectness of the target pairing when identifying trace-preserving pullback with \(c=1\). Without injectivity of that pairing, trace preservation gives only \(\kappa_B(b(c-1))=0\) for every \(b\). The zero-trace, twice-identity example detects exactly this missing implication. It is not a counterexample to the paired-isomorphism criterion.

These insertions replace the previous missing/partial placements for IDX-02660, IDX-02930, IDX-02657 and IDX-02926. The candidate table records their new labels and this exposed recheck.

### Expanded special-system kernel proof

The new proof under thm:special-bivariant-equivalence was read in full. Its morphisms are the pairs specified by def:special-bivariant-system, not algebra-and-coalgebra homomorphisms. The finite-dimensional, characteristic-zero field and even trace-degree scope is explicit. Pure dimension is repeated in the geometric example, without adding connectedness.

The signed dual-basis calculation is correct. If \(\kappa_F(e_i e^j)=\delta_i^j\) and the trace dimension is even, then
\[
\Delta_F=\sum_i(-1)^{|e_i|}e_i\otimes e^i
        =\sum_i e^i\otimes e_i
\]
is the trace adjoint of multiplication applied to \(1\). The expansion \(a=\sum_i\kappa_F(e_i a)e^i\) is compatible with this choice of right dual basis. The kernel action
\[
T_{x\otimes y}(a)=(-1)^{|y||a|}\kappa_F(xa)y
\]
and the graded tensor-map convention give the stated inverse
\[
K_T=\sum_i(-1)^{(1+t)|e_i|}e_i\otimes T(e^i)
\]
for a homogeneous map of degree \(t\). On trace support its sign contributions cancel; finite dimensionality supplies the converse inverse.

For \(K=x\otimes y\) and \(M=u\otimes v\), the later-left convolution exponent is correctly \((|u|+|v|)|x|+|v||y|\). Adding the action sign and the two trace-support parity conditions gives \(|y||a|+|v||y|\), the exponent of \(T_MT_K\). Thus the kernel–operator isomorphism proves associativity and both units in this special-system case. It does not infer equality of arbitrary Chow kernels from a nonfaithful realization.

### Inventory read scope and conservative statuses

Complete statement/problem strings of 218 directly selected cote entries were read from source/index/ENTRIES_TOME.tsv. The interleaved Mumford GIT and documentary material was screened out of Chapter 1 theorem settlement. The two additional indexed bivariant theorem statements at LIBRARY_UNITS.jsonl lines 2463 and 3229, and the relevant Hua finding, were read in full. No inherited proof body was opened for this placement pass. A broader statement-only discovery search exposed some later Chow-relation statements; they were not used as proofs or marked settled here.

CH01_INDEX_PLACEMENT_CANDIDATES.tsv contains 138 proposed joins. Each preserves the full retained indexed statement/problem (or explicitly identifies the ID-only fragment), actual row/EID, original source locators, the current label or missing/later placement, assessment and remaining scope. It proposes dispositions to the root editor and does not mutate final inventory status.

After the product/gauge update and ID-fragment completeness check its statuses are: 42 covered by a current argument, 4 covered by a cited known result, 17 corrected, 31 partial, 13 mapped to the new bivariant insertion, 7 formulation-pending, 4 missing, 9 with the source statement missing, and 11 explicitly outside Chapter 1. Mapping to the new insertion is deliberately not independent-proof credit.

The later placements include cycle-equivalence compatibility, the algebraic-equivalence degree endpoint, additive/idempotent/Tate completion, derived kernels, standard-conjecture normalization, Jannsen's theorem and the de Rham/Dieudonné comparison. Proximity to correspondence pages is not evidence that Chapter 1 proves them.

The nine additional source-statement gaps are SA06-103, SA06-205, SA06-206, SA06-297, SA06-298, SA06-299, SA06-300, SA06-301 and SA06-302. Their entire retained index texts consist only of their IDs. Explicit items-array links in the fully read atomic claims connect them to the Chapter 1 subjects; those links do not establish that the missing original items have exactly the atomic claims' scope. The original exact-origin checkpoint paths are absent. They therefore receive source_statement_missing, not the associated atomic claims' mathematical verdicts. The similarly linked SA05-54 stub belongs to the later standard-conjecture dictionary.

CH01_REMAINING_STATEMENTS_ONLY.tsv contains five complete definition/statement packets, without proof bodies: the degenerate-cone product property, gauge-isomorphism criterion, graph nonadditivity versus additive \(H^1\), the \(+1/-1\) Tate-pairing types, and the additive/biproduct formulations. It distinguishes the \(H^1\)-action graph component of bidegree \((1,2h-1)\) from mixed divisor classes.

## 8. Own-result labels and statement-placement precision

This environment check concerns the same 1,215-line snapshot. Known results printed in proposition environments remain known results, not new research claims.

| Printed label | Indexed scope / placement assessment |
|---|---|
| prop:correspondence-category | Numbered known Chow result. General abstract bivariant scope and descent to every adequate equivalence remain separate. |
| cor:graph-variance | Numbered correction joining IDX-00001/00002 and SA05-1030/C1004, with correct domain and target. |
| ex:nonfaithful-cycle-realization | Numbered explanatory elliptic example. No exact index theorem join was identified; it prevents inferring equality of Chow kernels from realized operators. |
| prop:trace-adjoint | Numbered finite-projective coefficient-ring theorem. A homogeneous pullback of nonzero degree remains outside its degree-zero unital-map scope. |
| prop:ordinary-tensor-trace | Numbered convention-specific resolution of MP1008/C1022. Its exact all-parity formula is more precise than the damaged source display. |
| ex:odd-tensor-trace-sign | Numbered negative control for the rejected tensor formula; not claimed to be in the manuscript. |
| prop:gauged-tensor-product | Numbered; now covers the full degenerate-source-cone quantifier of SA05-1024/C1030. |
| prop:gauge-isomorphism | Numbered; now covers SA05-1021/C1027 with the necessary nondegeneracy qualification for trace preservation. |
| ex:cartesian-trace-exchange | Numbered counterexample joining SA05-1011/C1024/MP1002, including dimension balance. |
| prop:finite-set-reconstruction | Numbered classical object reconstruction; specialness and perfect product traces are required. |
| def:special-bivariant-system | Numbered definition with the paired-morphism and even-trace conventions stated. |
| thm:special-bivariant-equivalence | Numbered theorem joining IDX-05510/07923. Full faithfulness is proved for the stated special-to-special paired category; nonspecial-source natural transformations are not implicit. |
| ex:partition-singleton | Numbered counterexample to forgetting specialness, joining SA05-1025/C1032. |
| ex:dual-number-kernels | Numbered exact computation joining SA05-1034: matrix, diagonal and convolution are explicit. |
| prop:coordinate-closure | Numbered theorem joining SA05-1026/C1033/MP1012, with actual destination subalgebras and elementary maps. |
| prop:stable-family-characterization | **Bare prose label at line 661.** No distinct theorem number. The abstract same-object-subcategory converse is still being developed by the bivariant worker. |
| thm:seed-extension | Numbered theorem. The even-kernel or homogeneous-seed alternatives are necessary and must qualify SA05-1019 and its operation formulation. |
| prop:oddseed-kernel-left-sign | Numbered sign calculation in the geometric even-trace setting, with later-left order retained. |
| ex:oddseed-coordinate-counterexample | Numbered current counterexample. Its full finite-set-coordinate category is essential; adding multiplication-by-two changes the conclusion. |
| prop:cycle-class-generation | **Bare prose label at line 939.** The repaired resolution-domain/map and coefficient-span hypotheses are present, but a numbered statement is needed for a precise printed theorem placement. |
| ex:resolution-domain | Numbered current negative control, not a purported counterexample to resolution of singularities. |
| ex:site-relative-acyclicity | Numbered explanatory example for C-SA06-207; the published acyclicity criteria are separate known-source paragraphs. |
| prop:abelian-exterior-push | Numbered theorem joining C-SA06-278/281 and MP-SA06-154. Complementary degree and twist are explicit; arbitrary-isogeny projection formula is implied but not separately displayed. |
| prop:abelian-image-recognition | Numbered theorem joining C-SA06-279/280 and MP-SA06-155. Rational image recovery and integral-lattice limitations are both proved. |
| cor:primitive-intersection-sign | Numbered current version-specific formula correction. No exact indexed theorem was located for this new frozen/live-version check; it does not settle broader standard-conjecture rows. |

### Numbering and hypothesis blockers

The two prop: labels above are outside theorem-like environments. A bare label does not step a theorem counter and cannot identify a distinct numbered result; the compiled reference can inherit an unrelated current counter. Converting these to genuine numbered propositions with their full definitions and proofs is required before assigning them an inventory printed-theorem number.

The labels known:cech-comparison, known:relative-acyclicity, known:module-cohomology, known:direct-image-acyclicity and known:tate-injectivity are also prose labels. The inventory may describe them as named source paragraphs; they should not be represented as distinct numbered theorems without an environment. The equation eq:mixed-divisors has an actual equation number and a surrounding proof, so it has a precise target even though it is not a proposition environment.

Unresolved scope boundaries in this snapshot include arbitrary coefficient systems and selected-map kernels, the larger same-object-subcategory converse, unfinished monoid axioms, the exact site-functor covering/fibre-product package, the terminal scalar algebra \(A(e)\), and the \(K_0\)/Euler/Todd example. Root and the bivariant worker have their relevant rows. Their forthcoming work has not been pre-certified here.

## 9. New statements and the fifty explicit admission decisions

This addendum reviews the eight additions requested by root, the complete fifty-row GROUPS list in code/admit_ch01.py, and the corresponding full index statements. The initial inspected chapter had 1,397 lines and SHA256 229c922b191c20d338799b5fb8d43471963aee117803268bac2786d7138b17c1. Two localized wording issues were reported to root and then repaired. The repair recheck used chapter SHA256 afc82b9fd08fb271f735d4ca667e1c83849dd0b4d197f331b2145a6484a27678. The inspected admission script has SHA256 c0db513c559766f0e13227b75ab26d8cad3e85a0592b7f22aee8b76803b9d81a.

This is a further exposed local referee pass, not an independent proof. No chapter, master-inventory or admission-script edits were made by this worker. The forthcoming abstract-kernel and stable-subcategory expansions were left to the assigned bivariant worker.

### Mathematical checks

| Label | Verdict and exact scope |
|---|---|
| lem:homogeneous-trace-adjoint | Pass. A homogeneous linear map of degree \(i\) gives a left-test adjoint of degree \(i+D_B-D_A\). The trace-support calculation is correct. The statement expressly withholds algebra-map and projection-formula conclusions for a general linear map. |
| cor:degree-zero-unit | Pass after the reported wording repair. The statement now explicitly assumes a nonzero nonnegatively graded unital algebra, displays \([1,d(A)]\to[0,d(A)]\), and distinguishes the mathematical endpoint from an adjudication of handwriting. A degree-zero unit alone would not have excluded negative graded pieces; that premise is now visible. |
| cor:diagonal-coproduct | Pass. With \(\mu:A\otimes A\to A\) multiplication, the left projection formula gives \(\mu_!(\mu(a\otimes1)\cdot1)=(a\otimes1)\mu_!1\). This is correctly typed and yields the displayed formula. Adjoints of associativity, the Koszul commutativity identity and the unit identities give coassociativity, cocommutativity and counits. The preceding even-trace hypothesis removes the relative tensor-adjoint signs used here. |
| prop:cycle-class-generation | Pass. The formerly bare label is now a numbered proposition. Both inclusions are proved: cycle classes form a stable family, and each fundamental class is the pushforward of a unit along an allowed degree-one resolution. Coefficient-linear span and the requirement that the resolution domain/map belong to the allowed category are explicit. |
| prop:abelian-additivity | Pass. The biproduct proof, torsion-level addition, Tate-module direct sum and dual \(H^1\) assertions are correct; faithfulness is a separately cited input. The transposed-graph action on \(H^0\) proves nonadditivity of full graph classes. The exact graph component is \(H^1(A)\otimes H^{2h-1}(B)(h)\), not a mixed divisor component unless \(h=1\). |
| prop:dual-abelian-pairing-twists | Pass. Dualizing the perfect Tate pairing with values in \(\mathbf Z_\ell(1)\) gives the pairing on the dual \(H^1\) lattices with values in \(\mathbf Z_\ell(-1)\). The temporary basis/generator calculation is independent of those choices. The separate divisor paragraph supplies self-duality of \(\phi_L\), alternation and the fixed \(c_1=-e\) convention required by the fuller indexed row. |
| prop:cycle-map-compatibility | Pass. Pullback, intersection and proper pushforward compatibility are explicitly identified as the cycle-map axioms. The displayed Pontryagin compatibility follows from their external-product consequence and proper addition. Algebraic-cycle parity is correctly even. |
| lem:stable-intersections | Pass. An operation applied to elements of an intersection lies in every stable family. The ambient stable family makes the collection containing the seeds nonempty. This existence argument needs no parity hypothesis and is distinct from the more restrictive single-kernel formula for generated extensions. |

For the graph-component assertion, the Hom identification is the chapter's transposed-graph/kernel-action identification. Explicitly, a component \(\sum_j a_j\otimes b_j\) acts by
\[
x\longmapsto\sum_j a_j\int_B b_jx.
\]
This order follows from multiplying the graph class by \(p_B^*x\) before pushing to \(A\). Reversing the two odd factors inside the trace would change its sign. The printed statement is correct with its graph-action convention. If \(h=0\), the \(H^1(B)\) statement is vacuous.

### Primary input rechecks

The published author-hosted Włodarczyk PDF was reopened directly:
https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf .
The ground-field convention and complete Theorems 1.0.2–1.0.3 were read on printed pp.781–782 (PDF pages 3–4; web reference turn112139735view0). Theorem 1.0.2 supplies smooth-centre blowups, a smooth strict transform, and no modification over the original smooth locus in characteristic zero. In the projective situation this gives the projective, generic-degree-one resolution used in the chapter. This is a check of the cited theorem's scope, not a fresh audit of the full resolution proof. The bibliography gives the matching JAMS 18(4), 779–822 publication and DOI 10.1090/S0894-0347-05-00493-5.

Stacks Project Tag 0FGS was reopened directly:
https://stacks.math.columbia.edu/tag/0FGS .
Data, axioms (A)–(C), Remark 45.7.2 and the nearby trace/diagonal lemmas were visible (web reference turn112139735view1). The cited (C)(a)–(c) are precisely the pullback, proper pushforward and intersection compatibilities. Remark 45.7.2 gives the external-product equivalence. The published definition uses an algebraically closed base and characteristic-zero coefficient field; Chapter 1 uses the axioms of its stipulated Weil realization rather than deriving existence over a more general base from that citation.

### Review of the exact admitted rows

All fifty admitted index IDs are distinct and exist. Their printed labels exist in the inspected chapter. Read-only inspection of the current inventory found the intended label on every admitted row, a retained_previous_checks field in every corresponding checks object, and the matching placement-event reference. The script keeps prior checks inside that field while adding the current reconciliation event. This check is limited to the explicit admitted rows and the inspected script; it is not a newly invented history of prior verification.

The complete statement strings for the fifty rows were compared with the relevant printed statements and explanatory clauses. The following two initial issues were communicated and repaired before this addendum was finalized:

1. **IDX-00004 and IDX-02668:** the admission reason said the printed correction explicitly distinguished mathematical correction from handwriting adjudication, while the initial text lacked that sentence and did not display the old interval. The repaired correction now supplies both, together with the nonnegative-grading premise.
2. **IDX-02925:** its full scope does not require the source pairing to be perfect or the source module to be projective. The initial weakened-adjoint paragraph did not expressly release the source from the earlier standing hypotheses. The repaired paragraph now allows any graded source algebra with homogeneous trace. Injectivity of \(\phi_B\) plus image containment defines the unique adjoint; if target injectivity is dropped, the separate lifting/projectivity qualification remains correct.

No remaining mathematical mismatch was found in the fifty explicit admission decisions after these repairs. Several decisions properly rely on adjacent printed clauses, and those clauses must remain attached to their scope:

- IDX-02644 includes both the kernel degree and the homogeneous linear-adjoint degree; the new lemma covers the latter and the kernel-action convention covers the former.
- IDX-00544's arbitrary-isogeny clause is now explicitly supplied by the displayed projection-formula deduction \(f_*f^*=\deg(f)\), with scheme-theoretic degree.
- IDX-00463 and IDX-03309 settle the normalized divisor quotient, while explicitly retaining the missing arbitrary mixed-\(H^1\) algebraicity criterion as unspecified.
- IDX-00464 includes the line-bundle self-duality/alternation clause, supplied in the divisor paragraph rather than in the opposite-twist proposition alone.
- IDX-02645 and IDX-02914 include the failure of the literal set-of-individual-images assertion; the subsequent point example supplies this correction, while the numbered generation proposition proves the span formulation.
- IDX-05510 and IDX-07923 are printed once with the precise paired-morphism category and the explicit same-result alias disposition. This reconciliation does not enlarge the theorem to arbitrary nonspecial or degenerate finite-set systems.

The known-result paragraph labels retain their earlier classification as source paragraphs, rather than distinct newly numbered theorems. The remaining bare stable-family-characterization label was expressly excluded from this pass because its replacement is being supplied by the bivariant worker.

## 10. Abstract kernels and the represented-cover acyclicity argument

This is an exposed review of the complete proposed fragment records/derivations/abstract_kernel_proposed.tex, SHA256 dbd22f97a14ea841e3f8390188b61680b0dd767a08be6965290eea15b7bef479, and the integrated site subsection at the labels prop:site-acyclicity-full, lem:represented-covering-nerve and prop:site-functor-acyclicity-full. The site subsection was first read in chapter snapshot afc82b9fd08fb271f735d4ca667e1c83849dd0b4d197f331b2145a6484a27678 and reread after the abstract insertion in snapshot 6638d86235f4f0691145998899faa72aa5c68103479be709e49bc44104cc347b. In the latter snapshot, the site propositions occur at lines 1646–1806. The complete proposed abstract proof was read before these checks; this review makes no blind or independent-proof claim. It does not audit uninspected changes elsewhere in the later chapter snapshot.

**Verdict:** no substantive mathematical gap was found in the named constructions under their displayed hypotheses. Two minor precision suggestions are recorded at the end. Neither changes the argument or its intended scope. No chapter or master-inventory edit was made by this worker.

### Exact exchanges and existence of the abstract category

Definition def:abstract-push-pull-data separates arbitrary pullbacks from pushforwards specified only on the class \(\mathcal P\). The stipulated product squares suffice for every exchange used in associativity, the identity calculation, external products and graph restriction. No general base-change theorem is being smuggled into those proofs.

For composable kernels \(K,L,M\), the two expansions give the identical fourfold expression
\[
 p_{XW*}\bigl(p_{ZW}^*M\,p_{YZ}^*L\,p_{XY}^*K\bigr).
\]
The exchange pulling an integration to this fourfold product is a product exchange after a canonical coordinate shuffle: the integrated factor is separate from all retained coordinates. Projection formula and functorial pushforward then combine the integrations. This proves equality of kernels directly, with no faithfulness assumption on their actions.

For the right unit, product exchange gives
\[
 p_{XX}^*\Delta_{X*}1=(\Delta_X\times\mathrm{id}_Y)_*1.
\]
Projection formula restricts the other factor to the diagonal, and the outer projection composed with that diagonal embedding is the identity. The left unit uses the corresponding diagonal on \(Y\). The action-composition formula uses the same exchanges and preserves the order of its integrand. These arguments apply to commutative multiplicative monoids and set-valued pushforwards: additive inverses, additive pushforward, perfectness and a Künneth isomorphism are unnecessary.

The exterior-pushforward formula is correctly derived by factoring a product map into its two one-factor maps. It does not assume multiplicative pushforward. Product-diagonal compatibility, the interchange law, graph images of product isomorphisms and the terminal object give the asserted symmetric monoidal structure. Transpose reverses composition in this ungraded setting.

The warning about the selected class is correct. If \(\mathcal P\) contains projections and diagonals and is also stable under every existing base change, the graph of any map belongs to \(\mathcal P\), since it is the pullback of a diagonal. Factoring the map through its graph then forces every map into \(\mathcal P\). The displayed limited exchange axioms avoid that unnecessary premise.

### Arbitrary graph restriction and the specified pushforward scope

For every map \(f:X\to Y\), the canonical kernel
\[
 G_f=(f\times\mathrm{id}_Y)^*\delta_Y
\]
is defined without requiring \(f\in\mathcal P\). Pulling the kernel identity \(K=K\star\delta_Y\) in its source factor gives, by product exchange,
\[
 K\star G_f=(f\times\mathrm{id}_Z)^*K
 \qquad(K:Y\rightsquigarrow Z).
\]
This proves graph functoriality. Transposition gives output-factor restriction; specializing its remaining source to the terminal object gives \(T_{G_f^t}=f^*\).

The extra graph-diagonal exchange is used exactly where needed: for \(f\in\mathcal P\), it identifies \(G_f\) with \(\Gamma_{f*}1\). Projection formula then proves \(T_{G_f}=f_*\). For \(f\notin\mathcal P\), the forward graph action is a derived canonical transfer, not an already specified pushforward. The fragment states that distinction explicitly. There is no scope enlargement of the initial datum disguised as a use of an unavailable pushforward.

### Stable families, bending, subrings and terminal scalars

The multiplicative-family/subcategory equivalence in prop:abstract-stable-kernel-families has enough hypotheses in both directions. Starting from a stable family, pullback, multiplication and projection pushforward give composition closure. Diagonal pushforward supplies identities; swap pullback and external products supply the other required closures and all canonical graphs.

Conversely, from a wide tensor- and transpose-closed subcategory containing all canonical graphs, the point kernels contain \(1_X=G_{\pi_X}^t\). Multiplication is composition of an external product with \(G_{\Delta_X}^t\). Composition with \(G_f^t\) gives arbitrary pullback, and composition with \(G_f\) gives the specified pushforward for \(f\in\mathcal P\).

The full-Hom claim is stronger than point-kernel closure, and the proof supplies the missing step. The diagonal cups and caps
\[
 \eta_X=G_{\Delta_X}\star G_{\pi_X}^t,\qquad
 \varepsilon_X=G_{\pi_X}\star G_{\Delta_X}^t
\]
are both the diagonal element in \(A(X\times X)\), with different source/target interpretations. Expanding either bending identity restricts along product pullbacks of two diagonals, after which the corresponding projections are inverse to the diagonal embeddings. This proves literal equality of the resulting kernels, not merely equality of their actions. Thus every kernel in the subcategory yields the corresponding point kernel and conversely. No nondegenerate pairing or Künneth inversion is used.

The additive refinements are correctly separated. Additive subgroup Hom sets give stable unital subring families. They do not force every element of \(A(e)\) into those subrings. Requiring \(\operatorname{End}_{\mathsf D}(e)=A(e)\) additionally gives the full terminal scalar action and hence \(A(e)\)-subalgebra families. In the ambient ring setting, the category is preadditive and \(A(e)\)-linear; biproducts are not supplied by these axioms. The alternative requirement of containing both graph orientations, instead of demanding every transpose at the outset, is sufficient: the same caps and cups permit bending, and the swap graph then gives all transposes.

### Graded signs and scope

The even-shift hypothesis is substantive and is kept visible. Coherent shifts satisfy
\[
 |f_*|=d_Y-d_X,\qquad d_X=-\delta(\pi_X),\qquad
 d_{X\times Y}=d_X+d_Y,
\]
with every \(d_X\) even. The regrading
\[
 \operatorname{Hom}^r(X,Y)=A^{d_X+r}(X\times Y)
\]
therefore makes convolution degree-additive and the diagonal degree zero.

The three displayed signs check directly. Separating \(K_2L_2K_1L_1\) requires precisely the interchange of \(L_2\) and \(K_1\). Separating the action integrand requires moving the input \(a\) past \(L\). Reversing convolution by transpose requires interchanging \(K\) and \(L\). Even pushforward shifts introduce no further parity sign. Associativity and action composition retain later-left order, so neither requires an additional sign.

Canonical graph kernels have underlying degree \(d_Y\), hence are even. Their earlier graph-restriction identities remain unchanged. The external-action assertion is explicitly limited to external-product inputs and makes no unproved assertion that such inputs span. Odd terminal scalars satisfy graded centrality, with the displayed factor \((-1)^{|L||r|}\) when the scalar is moved past the later kernel. Stable graded families require homogeneous-component closure; this is not silently imposed on arbitrary inhomogeneous subrings.

The cup and cap have correspondence degrees \(d_X\) and \(-d_X\). A category retaining only degree-zero morphisms needs shifts or Tate objects for those duality maps. The fragment correctly excludes arbitrary odd graded-monoid data and odd pushforward shifts, for which the displayed unsigned monoid axioms alone would not define the needed signs.

### Site acyclicity and the represented nerve

Proposition prop:site-acyclicity-full correctly distinguishes the vanishing of the positive-degree cohomology presheaves themselves from the vanishing of their sheafifications. Its equivalence follows from SGA 4, V, 3.2 and 3.4: objectwise higher derived vanishing collapses the covering-sieve spectral sequence; all-cover vanishing implies vanishing in the filtered Čech colimit; the successive edge isomorphisms give the reverse implication by induction. The module assertion uses V, 3.5. Acyclicity remains relative to the chosen generating site; intrinsic flasqueness is a separate specialization.

Lemma lem:represented-covering-nerve correctly uses exactly the represented fibre products in its actual nerve, including repeated indices. At a test object \(V\), the proposed augmented resolution decomposes by \(f\in R_{\mathcal U}(V)\). The factorizations of a fixed \(f\) through the covering family form a nonempty set \(S_f\), and the corresponding summand is the augmented free complex of \(S_f^{p+1}\). Choosing a single element contracts that summand. Only objectwise exactness is required; these choices need not be natural in \(V\). Free abelian representables are projective because evaluation is exact, and their coproducts remain projective. Applying Hom therefore gives the stated Čech complex. No unstated existence of unrelated fibre products is needed.

### Source-cover cofinality and the conditional geometric morphism

In prop:site-functor-acyclicity-full, the good families refine every covering sieve on the **source** object \(X\). This is the correct cofinality direction. The comparison maps are canonical, so their being isomorphisms matches the nerve differentials as well as its terms.

Continuity does imply that the image family covers \(uX\). For any target set-sheaf, separatedness of its restricted source sheaf gives the required injectivity on sections. Sheafified Yoneda turns this into joint epimorphy of the family of sheafified representables, hence the covering condition. Target acyclicity now kills the target generated-sieve cohomology. The represented-nerve lemma transfers that vanishing to each good source covering sieve. Such sieves are cofinal and directed under refinement: apply the hypothesis to the intersection of two covering sieves. Their filtered colimit therefore gives source Čech vanishing, and the preceding equivalence gives source acyclicity. No cofinality among target covers of \(uX\) is needed, and the family itself need not be finite.

The final geometric-morphism paragraph is explicitly conditional. If \(u_s=f_*\) for a geometric morphism \(f:E'\to E\), adjunction and sheafified Yoneda give \(f^{-1}jX\simeq j'uX\). This has the correct orientation for SGA 4, V, 4.9(2): inverse images of source generators lie among the target generators, so direct image preserves the corresponding acyclicity. Merely having a continuous site functor supplies a left adjoint to restriction but does not assert its left exactness. The nerve proof does not need such a geometric morphism. The separate flatness premise of V, 4.9(3) concerns preservation of injective modules and is correctly absent from the acyclicity assertion.

### Primary-locator receipts and two minor suggestions

The following French SGA 4 online text editions were reopened and the cited passages read; this was not a new inspection of the original facsimile:

| Primary text | Exact passages checked |
|---|---|
| https://grothendiecksga.com/read/sga4/fr/V-4.html | V, 4.1–4.3; full statement and proof of 4.9, especially (2) and (3). |
| https://grothendiecksga.com/read/sga4/fr/V-3.html | V, 3.2, 3.4 and 3.5: sieve spectral sequence, inductive comparison, underlying abelian cohomology. |
| https://grothendiecksga.com/read/sga4/fr/V-2.html | V, 2.3.1, 2.3.3–2.3.4 and 2.4.5: projectives, nerve resolution and filtered Čech convention. |
| https://grothendiecksga.com/read/sga4/fr/III-1.html | III, 1.1–1.3 and 1.6: continuity, left adjoint, additional left-exactness conditions and cover preservation. |

III, 1.2 contains the construction of the left adjoint cited by the chapter; III, 1.3(1) states it explicitly and 1.3(5) records additional hypotheses for left exactness. The chapter's present locator is acceptable.

1. **Minor notation:** in the final graded paragraph, write \(\deg_{\mathrm{Corr}}(\eta_X)=d_X\) and \(\deg_{\mathrm{Corr}}(\varepsilon_X)=-d_X\). Earlier \(|K|\) denotes underlying \(A\)-degree; both cap and cup have underlying degree \(d_X\), although their correspondence degrees differ.
2. **Minor hypothesis wording:** in lem:represented-covering-nerve, replace “nonempty finite intersection” by “intersection indexed by a nonempty finite tuple.” All tuples must be included, even if an intersection is geometrically empty. The later transfer proposition already uses the unambiguous tuple formulation.

These are precision repairs rather than unresolved proof gates. The named abstract and site results have no further mathematical blocker identified by this exposed pass.

## 11. Final-placement scope bridges and generator repair

The following additions were read and checked in chapter snapshot 333313cfbe8465cd74a0d505ed9e8208440599c28525a2f93bc5886aa149f035, 2,307 lines. This is another exposed referee pass. It supplies the proof-review basis for the corresponding explicit proposals in records/CH01_FINAL_PLACEMENT_DECISIONS.tsv; it does not edit or bulk promote the master inventory.

| Label | Result and reason |
|---|---|
| known:additive-envelope-corners | Pass. Formal finite lists and matrix arrows give an additive enlargement. The empty list is zero; concatenation has the usual inclusion/projection biproduct identities. Multiplication by the two orthogonal projections isolates exactly the lower-left entry. The compatible three-object blocks multiply as convolution. The corner is an identification of Hom groups, not an assertion that an arbitrary off-diagonal Hom group is itself an endomorphism ring. The paragraph correctly distinguishes formal sums from existing geometric biproducts. |
| ex:abstract-diagonal-transposes-insufficient | Pass. In FinSet opposite, no arrow runs from the empty object to a positive cardinal. The proposed wide subcategory therefore contains every forward graph and every transposed diagonal, and it is composition- and tensor-closed, but it contains no positive-object point kernel. Its recovered family is not unital. The singleton coefficient monoid satisfies every displayed push-pull axiom. |
| prop:abstract-minimal-generators-with-units | Pass. Adding the actual unit point kernels gives both the diagonal cup and cap. Bending a kernel, applying the swap graph, and bending back proves full transpose closure. The theorem is ungraded and makes no unjustified degree-zero duality assertion. |
| cor:abstract-terminal-trace-adjunction | Pass. The two pairings expand, in their fixed orders, to the terminal traces of \(p_Y^*b\,K\,p_X^*a\) and \(K\,p_Y^*b\,p_X^*a\). Their difference is the asserted traced commutator. Graded commutativity gives exactly \((-1)^{|b||K|}\). No pairing is inverted. The noncommutative comparison assumes both projection formulas and does not claim that the earlier commutative kernel-category theorem automatically extends to arbitrary noncommutative systems. |
| prop:stable-quotient-kernel-descent | Pass. Its hypothesis already requires quotient rings and well-defined stipulated pulls and pushes. Every equality of composite operations then descends on representatives. This closes the conditional compatible-quotient scope without claiming compatibility of each named cycle relation. |
| cor:target-trace-identification | Pass. The output of \(f_!\) belongs to \(B\), and its test functional is on \(B\), so the appropriate map is \(\phi_B\). The source-index emendation is now explicit, and the proof separates the mathematical type correction from a handwriting decision. The degree follows from the already proved homogeneous linear-adjoint lemma. |
| cor:diagonal-coproduct, added coefficient-ring sentence | Pass. Finite projectivity and perfect tensor traces over a commutative coefficient ring suffice. The multiplication map, its adjoint and the adjoints of the unit and associativity identities give the same diagonal, counits and coassociativity. Even trace degrees remove the tensor-adjoint signs. No field or basis is needed for this extension. |
| prop:coordinate-kernel-converse | Pass. The proposition now starts with permutation-stable \(R\)-submodules, not already graded algebras. Both elementary graph orientations give their pulls and pushes. The terminal transposed graph applied to \(1\in C_0\) supplies the units. External product followed by diagonal pullback supplies multiplication. Composition of elementary maps and permutation stability supplies all finite-set coordinate operations. The proof explicitly withholds homogeneous-component closure unless it is separately assumed. |

The two minor precision repairs from Section 10 are present in this snapshot: the cap/cup paragraph uses correspondence degree rather than the earlier underlying-degree bars, and the represented-nerve hypothesis is stated through nonempty finite tuples.

### Primary Hua recovery used only for the separate later placement

The primary French source was recovered at the pinned repository commit b59e1c7dd680e01764435b4a917c73f4bb98e3d1. The source subsection at tmp_sources/hua11_b59e1c7.tex, lines 76–133, and its complete theorem/proof at lines 81–102 were read. Adjacent article metadata and the compiled PDF were then opened to verify the title and numbering.

Hua, M. (2026, November). *Annexe. Énoncés des lectures modernisées démontrés* [Repository manuscript, pinned commit b59e1c7dd680e01764435b4a917c73f4bb98e3d1]. Theorem 1.2(1), printed/PDF p. 21; proof pp. 21–22. Corollary 1.3 and Counterexample 1.4 occur on p. 22; the special-target remark and the unspecified wider diagonal-axiom request occur on p. 23.

The checked known result concerns ungraded commutative gauged systems on nonempty finite sets over an arbitrary field. For a special target \(B\), a singleton morphism extends uniquely from an arbitrary source \(A\). The proof inverts only the target's Künneth map, uses the source's forward external multiplication, and obtains the direct maps by target trace duality. Thus source perfectness and source specialness are unnecessary. This is a wider source-object scope than the chapter's special-to-special graded theorem, and it must receive its own exact known-result placement rather than be inferred from that theorem.

Primary local receipts:

- tmp_sources/hua11_b59e1c7.tex: SHA256 367c0822428db37f99fb7338669135fdda45bb7c27d08070d8ddb573aea86401.
- tmp_sources/hua_b59e1c7_article.tex: SHA256 fd88d890bc47e2eb099775d9f61bab365e6b71e51ae51114b48c1e0852ff094f. Title/author/date are at lines 105–107.
- tmp_sources/hua_b59e1c7_article.pdf: SHA256 38088cb40d1ec05a93e41cfefd428585b2c1f54949f8e4e450ba2be5e0242a6c.
- https://raw.githubusercontent.com/Commutator-IO/grothendieck-project/b59e1c7dd680e01764435b4a917c73f4bb98e3d1/docs/lean/article.pdf .
- The adjacent GitHub commit record gives author and committer dates on 2026-11-15. This establishes the snapshot date, not the first-circulation date. No journal publication or DOI was established.

This source was read after the present chapter proofs. No fresh independent proof, priority claim, Lean compilation or Lean-proof audit is implied. The primary argument was checked mathematically in its stated ungraded scope; the chapter insertion of this separate result remained forthcoming at the snapshot reviewed in this section.

## 12. Final inserted clauses and exact 138-row reconciliation

This exposed pass read the final epsilon subsection, the actual arbitrary-source/special-target statement, the partition-diagonal corollary, dual functoriality, the local-effacement formula, the target-trace corollary and the final degenerate-diagonal subsection. The reviewed chapter snapshot is SHA256 9270a01d54dc1114cefe67ab2c9d2244c01ea5242eae05999a6111dde8fab37b, 2,718 lines. It includes the root editor's immediately subsequent smooth-proper and singular-cycle clarifications, also read in this pass. It does not certify a later odd-pushforward theorem that is not present in this snapshot. No chapter or master-inventory edit was made by this reviewer.

### Epsilon monoids: pass at the stated even-shift scope

Definition def:epsilon-graded-bivariant-monoid gives enough structure for prop:epsilon-monoid-kernel-calculus. The terminal element epsilon is central of degree zero, has square one, and pulls back coherently. Applying the right projection formula to that scalar proves pushforward equivariance; it is not an extra unproved axiom. If a pushforward has degree shift delta, graded commutation gives

\[
 f_*(f^*b\,a)=\varepsilon^{\delta |b|} b\,f_*a.
\]

The printed even-shift premise makes this the unsigned left projection formula. It is exactly what permits the fourfold associativity calculation to retain the order M,L,K. Diagonals and graph kernels are even, so the earlier identity and graph-restriction proofs continue to apply without additional signs. These steps require no additive structure.

The three displayed signs have the asserted sources: interchange moves L2 past K1; external action moves the first input past the second kernel; transpose reverses the order of the two kernels. Pushforward equivariance transports their epsilon factors through the integrations. A global grading involution sigma(a)=epsilon raised to |a| times a is multiplicative across degrees and commutes with the stipulated even-shift pushes. The text correctly does not call an individual odd graded component a monoid.

The balanced tensor product of graded sets with central C2 action supplies the stated sign enrichment. The root editor added the known ambient construction's citation to Bertram (2021), Theorems 0.4 and 0.6, and Definition 1.2. This reviewer checked the displayed balancing, symmetry and kernel formulas but did not independently open that newly cited primary paper; its opened-source receipt belongs to the root editor. Restriction to even correspondence degrees, or quotient by epsilon, removes the interchange factor and gives the stated ordinary symmetric monoidal category. Neither is silently substituted for the full signed theory.

The model ex:epsilon-exterior-monoid is also valid. It retains a separate zero in every degree, so linear maps of nonzero shift descend to genuinely typed set maps. For H equal to the exterior algebra on two degree-one generators, the top trace degree is even. The inserted dual-basis computation checks the actual graph-diagonal square, while factorization of even adjoints checks product exchange. Forgetting addition therefore preserves the required identities. The displayed pair of odd kernels gives transpose values -10/21 and +10/21; its even output is negated by epsilon but fixed by the parity involution. This is a genuine control on those two different operations. The absolute-value trace fails epsilon-equivariance and hence the scalar projection formula, as the text explicitly says; it is not falsely presented as satisfying all other axioms.

**Scope disposition:** a concrete sufficient theorem with odd components and even pushes is proved. The historical unspecified involutions do not uniquely define its global epsilon action. Arbitrary odd pushes remain a separately named formulation/convention issue; this is not a missing step in the theorem just checked.

### Hua's stronger target hypothesis and the partition diagonal: pass

Proposition known:hua-special-target now expressly requires its pullback to be a unital k-algebra homomorphism. The source system may be degenerate, infinite-dimensional and nonspecial. Only the target tensor-product maps are inverted; singleton pullbacks followed by source multiplication define the higher pullbacks. Perfect target pairings define the direct maps and prove their naturality. This is precisely the ungraded, nonempty-finite-set, arbitrary-field scope of the opened Hua Theorem 1.2(1), not an unjustified extension of the chapter's graded special-to-special equivalence.

The immediately following paragraph separately places Theorem 1.2(2), the ungraded tensor-power equivalence over an arbitrary field. This closes the field-scope omission in IDX-02931. The source's constant-system Counterexample 1.4 obstructs extension of a singleton morphism; the chapter correctly says it refutes fullness and reconstruction, not faithfulness alone. Accordingly IDX-05403 retains the index's literal word “faithfulness” in its original-statement column but gives the corrected mathematical disposition. No Lean certificate is claimed.

Corollary cor:partition-diagonal-not-tensor is correct. With the two coordinates ordered as discrete and indiscrete partitions, fold pullback evaluates the second coordinate. Its trace adjoint sends one to (0,1), while external products of singleton values have image {(r,r)}. Thus the fold pushforward has no preimage in the singleton tensor product. The example establishes the missing ambient-diagonal issue directly, before any choice of further diagonal axioms.

### The degenerate-diagonal formulation boundary: pass

The final subsection sec:degenerate-diagonal-formulation now distinguishes the page-042 diagonal-axiom request from the page-036 unnamed universal construction. Its two contraction identities imply that

\[
 \phi:A\longrightarrow A^*,\qquad
 \phi(a)(b)=\kappa(ba)
\]

has inverse lambda mapping to the sum of lambda(u_i)v_i. One contraction proves the inverse on A and the other proves the inverse on A*. The first is also a finite dual-basis expression, proving finite generation and projectivity over the coefficient ring. Consequently these particular axioms force the perfect-pairing case; they do not supply a theorem about genuinely degenerate gauges.

Together with the finite-projective coefficient-ring version of cor:diagonal-coproduct, this handles all retained precise diagonal/Frobenius assertions and honestly identifies the wider unspecified request. The exact item IDX-02663 only asserts the special finite-projective Frobenius scope, so its proposed disposition is admission without an invented additional degenerate obligation. The broader clauses in IDX-02195, 02934 and 02935 retain their explicit formulation residual.

### Smaller scope and type repairs: pass

| Location | Final check |
|---|---|
| prop:trace-adjoint | The root editor made “degree-zero unital algebra homomorphism” explicit after this reviewer flagged that projection formulas require multiplicativity. The proof uses exactly that premise. No open defect remains. |
| thm:special-bivariant-equivalence, geometric sentence | The statement now retains pure-dimensional smooth proper varieties under stipulated Künneth, duality, trace and compatible push-pull axioms. Smooth projective varieties in a chosen Weil theory are a particular case. No connectedness or H0=k premise is added. This closes the exact smooth-proper scopes of IDX-02664 and 02936. |
| known:cech-comparison | The local-effacement consequence explicitly states Cech H0 of the positive derived-cohomology presheaf is zero. Its associated sheaf vanishes by SGA 4, V, Proposition 3.1; the Cech-H0 presheaf is separated, giving the conclusion used in the proof of Corollary 3.4. The present precise citation is pp.26–27. The original higher-derived presheaf is not falsely asserted to vanish. |
| prop:abelian-additivity and the following dual-functor paragraph | Pullback of algebraically trivial line bundles gives f-dual:B-dual to A-dual. Pullback composition proves reversal of arrows and preservation of identities, with natural biduality cited to Milne. This fills the actual exact-ID editorial SA06-297 clause; it does not prove or import the separately linked zero-cycle quotient. |
| known:singular-cycle-class | The newly added known-result paragraph has the correct support-purity range: the singular locus has codimension at least r+1 in the smooth ambient variety, so its support groups in degrees 2r and 2r+1 vanish. This gives the asserted extension isomorphism. The paragraph correctly distinguishes a fundamental trace on a singular cycle from ordinary Poincare duality and cites the actual rational-equivalence/product results instead of deriving them from trace uniqueness alone. The root editor owns the fresh SGA 4½ source verification. |

### Correction to Section 11's historical source-alarm wording

The mathematical target pairing is phi_B, and cor:target-trace-identification now correctly states that this is the typing on the supplied page 036. **The supplied French and English transcriptions already print phi_B.** Thus Section 11's reference to a source-index emendation must not be read as a claim that the current manuscript transcription prints phi_A or that a new manuscript error was discovered.

The older allegation is locatable: IDX-02667 / SA05-1031 at source/index/ENTRIES_TOME.tsv:2668 records phi_A and cites the old MPL_11_002-042 transcription, lines1152–1161, witness #51. IDX-02927 / SA05-C1028 repeats that alarm at index line2928, old transcription lines1148–1161. The supplied old reading note source/notes/MPL_11_002-042_unzipped__MPL_11_002-042_notes.md:671–677, RQ02, also records it. In contrast, source/his_french/11/11_scan036.tex:12–16 and source/his_english/11/11_scan036.tex:12–16 both have phi_B at line16.

| Directly compared witness | SHA256 |
|---|---|
| Current French page036 transcription | d485ed93b4960c47d0eca73bc5949252847330394124b51bf5d5ea2e4af75df7 |
| Current English page036 transcription | 8562cf08802df89530cb3b7152540af3a75e0cb71c8317aad836308ffa4d366e |
| Earlier supplied MPL reading note | 52ed541d20184f5ad9f6d57d9c2c7e8a630c407afe08430883c2c75aae2ab842 |

The final table reconciles this as an older-witness discrepancy. It adds no reading flag and claims no facsimile inspection.

### Final proposal validation and disposition

The final table has exactly the original 138 unique row IDs. It preserves all 54 baseline explicit admissions, including their recorded labels/statuses and the existing same-result alias. The other actions are 49 exact-scope admission proposals, 10 qualified formulation-boundary rows, eight recovered editorial-scope admissions, three unspecified universal-construction requests, two mathematical-indexing choices with documentary residuals, and 12 later-chapter rows. Every current target label exists; no PENDING target or concrete insertion gate remains.

The ten exact-ID alternate leads retain their full text and weaker editorial evidence grade. In particular original SA06 bodies are not said to have been recovered. The later Fourier determinant-versus-traces diagram is not included in the opposite-twist normalization admission.

The table generator, explicit update packet, frozen reviewed inputs, earlier candidate builder and statement-only builder are now under code/ and records/. The two earlier builders were rerun and reproduced their original output hashes exactly. No fetched original Hua file or other original paper was copied into the deliverable. This is a reproducible exposed editorial reconciliation, not a bulk mathematical promotion or a new independent-proof certificate.

## 13. Final odd-trace obstruction and frozen mathematical snapshot

After Section12, the root editor inserted ex:odd-trace-kernel-obstruction and announced stable labels for known:central-sign-balanced-tensor, known:dual-abelian-functor and ex:point-pontryagin, plus additional classical locators in the primitive example. These additions were read at chapter SHA256 c6bc2f07c70c0874ae6d9b6649d859c5f7efb89137fcffd88e40ea73df0c33c5, 2,835 lines. The following is an exposed calculation after reading the proposed result, not an independent proof certificate.

**Odd-trace counterexample: pass.** For H=Lambda(x), |x|=1, with trace extracting x, ordinary scalar product traces and the displayed left-test adjoints give p2!(x tensor1)=-1 and p2!(x tensor x)=x. The multiplication adjoint sends one to delta=1 tensor x minus x tensor1. Consequently kernel-left action by delta fixes one and negates x. This is already a failure of the proposed unchanged diagonal identity.

The middle integration formula is also correct:

\[
 p_{13!}(r\otimes s\otimes t)
 =(-1)^{1-|t|}\kappa(s)\,r\otimes t.
\]

Expanding the two diagonal factors gives the three printed terms; their integrations are -a, zero and +b, hence delta star delta=-delta. With u=1 tensor1 and b=x tensor1, the integrand for b star u is 1 tensor x tensor1, which integrates to -u. The integrand for b star b is -x tensor x tensor1, which integrates to b. Bilinearity then gives b star(b star u)=u whereas (b star b) star u=-u. This verifies the actual failure of associativity, including the correspondence degrees asserted in the text.

The failed unsigned product square is expressly acknowledged: p2!p1*(x)=-1 while pi*pi!(x)=1. Thus the example is not misrepresented as a model of every unsigned even-shift axiom. It refutes the proposed extension that keeps the entire specified convention package unchanged.

The separate trace-symmetry obstruction correctly assumes a **field of characteristic different from two**. For a homogeneous top-degree h of odd degree with nonzero trace, the Koszul flip negates h tensor h, while the ordinary scalar product trace has value kappa(h) squared, which is nonzero over that field. This argument would not justify an unrestricted coefficient-ring statement, and the chapter does not make one.

The alternative input-left diagonal action does give the identity. The stated signed product-square comparison is forced by the earlier ordinary tensor-adjoint formula: its exponents on the two routes are (dT-dS)(dV-|c|) and (dT-dS)(dU-|c|). Their difference is exactly (dT-dS)(dV-dU). The paragraph therefore exhibits concrete convention changes without claiming a completed universal odd-shift theory.

The six rows IDX-02183, 02188, 02653, 02898, 02902 and 02909 now explicitly target this counterexample as well as their positive even-shift results. Their remaining F-ODD-PUSH qualification concerns differently specified odd-shift theories, not an unanswered question whether the unchanged ordinary-trace package works. Its failure is proved. SA06-297 now also targets the stable label known:dual-abelian-functor directly. The new point-Pontryagin and primitive-example citations do not enlarge those mathematical assertions.

The final table's reviewed hash is frozen in records/CH01_PLACEMENT_REVIEW_SNAPSHOT.json. The root editor subsequently announced layout-only reflow; the structural validation observed SHA256 682d2e4aab56e38a02b7ce95d6c92a2c11d371b5e34333f56f6db11e41b6c0da with the same 105 labels. This later hash is **not** silently stamped as a fresh mathematical read. The proposal builder records both hashes and keeps the table's review hash fixed. All 138 row decisions remain validated, with no pending insertion target.

## 14. Exposed referee pass on the finite-perfect odd-shift repair

The root editor requested a separate recalculation of the optional operator-transport repair. This pass read the full addendum and proposed insertion after their derivation and source comparison. It is an exposed review, not a blinded reproof. No additional primary literature was opened, and no chapter or master-inventory edit was made.

| Reviewed derivative | SHA256 |
|---|---|
| records/derivations/odd_shift_operator_transport_addendum.md, 272 lines | f55c61c1a384ea4ee5291cd4898019371d279b8a1f6587c7360dfcf30a25927c |
| records/derivations/odd_shift_operator_transport_proposed.tex, 89 lines | cb2c6b203abf0327f3c6eab549ab1c073cbd6ac385d7d796ea2800c20c1b0c33 |

**Verdict: pass in the stated finite-dimensional perfect-pairing scope.** The action normalization, composition factor, identity and normalized operator adjoint all check. There are two minor exposition suggestions: name the common coefficient field explicitly (the addendum uses Q; the same calculation works over any fixed field), and explicitly say that Delta_X! in this algebraic statement is the trace adjoint of multiplication. Neither changes the derived equations. The result must retain its scope exclusions concerning raw graph/tensor conventions and nonperfect or addition-free systems.

### The normalized action is a graded kernel/operator isomorphism

Write d=d_X, e=d_Y, K=u tensor v, alpha=|u|, beta=|v|, and r=alpha+beta-d. For a homogeneous input a of degree p, ordinary product traces give

\[
 S_K(a)=(-1)^{d(e-\beta)}\kappa_X(au)v,
 \qquad U_K(a)=(-1)^{rp}S_K(a).
\]

The first formula follows by testing the adjoint of the second projection: moving the target test class past the integrated source factor gives exactly d(e-beta) on trace support. The basic contraction u tensor v mapping to the operator a mapping to kappa_X(au)v is an isomorphism by finite-dimensional perfectness. Multiplication by the output parity operator and, separately on each degree-r summand, precomposition by input parity, are invertible. Thus U is indeed a graded linear isomorphism when the kernel is assigned degree |K|-d_X. The normalization U_K(a)=(-1)^{d_X p}T_K(a) follows because moving a past K contributes (-1)^{|K|p}.

### Direct comparison of composition signs

For L=w tensor z, put gamma=|w|, eta=|z| and f=d_Z. Multiplying the pulled-back simple tensors contributes

\[
 (\gamma+\eta)\alpha+\eta\beta.
\]

The left-test adjoint of middle integration contributes e(f-eta), giving precisely the proposed formula for old later-left convolution. When the middle contraction is nonzero, gamma+beta=e. Converting kappa_Y(wv) to kappa_Y(vw), and comparing S on the composed kernel with S_L S_K, leaves the exponent

\[
 (\gamma+\eta)\alpha+\eta\beta+\gamma\beta
   +d(f-\eta)-d(e-\beta)
 \equiv |L|r+df \pmod2.
\]

If s=|L|-e, the input-parity conversions add rs. Since |L|+s has the parity of e, this gives

\[
 U_{L\star K}=(-1)^{er+df}U_LU_K.
\]

Consequently the proposed factor (-1)^{d_Y r+d_X d_Z} in diamond is correct. The calculation is termwise; terms off contraction support vanish on both sides. Linearity therefore proves the identity on all kernels. Associativity is then transported from ordinary operator composition through the proved isomorphism. No associativity of the failed old star operation is assumed.

### Identity normalization

For delta_X=mu_X!1, the raw kernel degree is d_X, hence its correspondence degree is zero and U_delta=S_delta. The left projection formula gives mu_X!(a)=(a tensor1)delta. Since multiplication composed with the second-factor unit inclusion is the identity, functoriality of ordinary trace adjoints gives p2! mu_X!=id. Thus U_delta=id, and injectivity of U proves both diamond unit laws. When all d_X are even, both the action factor and the composition factor are one, recovering exactly the earlier convention.

### The normalized adjoint, its variance and double adjunction

Put t=r+d-e. The proposed kernel is

\[
 K^\dagger=(-1)^{r+e}(P_Y^t\otimes\mathrm{id}_X)(\tau K).
\]

A separate simple-tensor check verifies the claimed pairing identity. Let q=|b|. Express both sides using kappa_X(au)kappa_Y(bv). The exponent on kappa_Y(U_K(a)b) is

\[
 E_1=rp+d(e-\beta)+\beta q.
\]

For kappa_X(a U_{K-dagger}(b)), the exponent is

\[
 E_2=r+e+\alpha\beta+t\beta+tq+e(d-\alpha).
\]

On nonzero support p+alpha=d and q+beta=e, both reduce modulo two to r+alpha beta+de+e beta. Off support both pairings vanish. This proves the adjoint formula without relying on the checker or on an unexpanded sign assertion.

The adjoint is the ordinary adjoint of operators for the two specified bilinear trace pairings. Therefore it reverses ordinary composition without a further sign, and the U isomorphism proves (L diamond K)-dagger=K-dagger diamond L-dagger. This conclusion does not identify dagger with the old Koszul factor flip.

Applying the displayed kernel formula twice gives

\[
 (K^\dagger)^\dagger=(P_X^r\otimes P_Y^t)K.
\]

The two constant factors cancel, while the two first-factor parity operations land in their respective original factors. In particular, if d and e are even and r is odd, double adjunction is -K. The proposed insertion correctly says that this ordinary operator adjoint need not be an involutive transpose. Its distinction from the existing signed-transpose convention is substantive and must be retained.

### Checks and limits of this review

The author's existing exact-check receipt records 49 kernel/operator cases, 1,029 composition pairs, 49 adjoint comparisons, 98 unit checks and all 64 odd-model associativity triples, together with the three omitted-normalization controls. The receipt is records/ODD_SHIFT_OPERATOR_TRANSPORT_CHECKS.json, SHA256 4421f726ff72e95294245950deddbb67840073ea0f4f92360967dc5ad23337ae. This reviewer read that receipt and the first 150 lines of the checker; the checker was not rerun or represented as a new independent test history. The symbolic calculations above provide the present review's mathematical basis.

This is a finite-perfect repair using the full kernel/operator isomorphism. It does not repair ordinary tensor-trace invariance under the raw Koszul flip, and it does not assert unchanged raw graph, external-product or symmetric-monoidal formulas. Those would require their own normalization statements. It also does not establish a general nonperfect or addition-free odd-shift axiom system. There is no new literature-priority assertion or new primary-source attribution in this review.

The six odd-shift placement rows may acquire the additional target prop:odd-trace-operator-normalization once the checked statement is actually integrated. Their F-ODD-PUSH qualification should then explicitly mean the remaining nonperfect/addition-free or unspecified graph/tensor formulation, not the finite-perfect category construction now proved. The prior counterexample remains valid for the unchanged formulas.
