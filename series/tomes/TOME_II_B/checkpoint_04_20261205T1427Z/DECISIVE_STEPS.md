# Decisive steps and adversarial checks

All current events below are dated 5 December 2026 and performed by GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed, TOME_II_B. Separate-worker events use the same inherited model configuration. No finite computation substitutes for a general proof.

## Stable seed extension — thm:seed-extension

**Decisive step.** A product of two kernel actions must flatten to one action on disjoint tuples of seeds. The kernel product has to remain in the specified theory, and the Koszul sign must be a scalar on the expression being spanned. Even kernels suffice for arbitrary seeds; homogeneous seeds suffice in a graded kernel theory. The chosen category must supply the graph and transposed-graph kernels for every morphism whose stability is asserted.

**Independent re-proof.** `records/derivations/structural_closure_independent.md`, saved before the worker read the inherited source or this chapter. The later category/convention clarification is separately marked there. The root's statement-first derivation is in `records/derivations/ch01_trace_and_finite_sets.md`.

**Could fail.** The worker constructed an explicit E^4 decorated-partition kernel theory and an inhomogeneous seed. For kernel-left action the proposed span in target one has basis 1,u,s,us,s²,us² and excludes su. Exact exterior-algebra ranks are 6 and 7 after adjoining su. Thus the span need not be an algebra when neither parity hypothesis holds. This example permits only finite-set coordinate morphisms. Multiplication-by-two is deliberately outside that category and would split the seed's degrees.

**Known answer and negative controls.** Even kernels and homogeneous seeds recover closure in the stated cases. Exact tensor tests cover 4,096 cases for each action convention, with 256 nonzero cases; omitting the Koszul sign fails in 64 cases per convention. Exact composition tests cover 1,024 cases per convention; using the wrong order for odd kernels fails in 16 nonzero cases. See the two structural test scripts and their JSON outputs.

## Elementary-coordinate closure — prop:coordinate-closure

**Decisive step.** For a repeated-coordinate embedding d and p with pd=id, the projection formula gives d*α=p_*(αd_*1). This supplies the operation missing from the hypotheses.

**Control.** If the repeated-coordinate pushforward condition is removed, the family of constant classes is stable under projections and permutations but does not contain the diagonal class. The general derivation and independent worker comparison identify this precise omitted operation.

## Primitive intersection sign — cor:primitive-intersection-sign

**Decisive step.** On E×E, D=F₁−F₂ is primitive for L=F₁+F₂ and deg(D²)=−2. This contradicts the unsigned positive-definiteness assertion; the standard sign (−1)^r gives +2.

**Checks.** `code/primitive_sign_independent.py` and `code/recent_source_sign_test.py` compute the fibre ring by exact intersection matrices and an independent squarefree/exterior multiplication. The latter checks all 49 polarizations aF₁+bF₂ with 1≤a,b≤7. Unsigned positivity fails in every case. The signed form on the nonprimitive ample class is negative, so dropping primitivity is a negative control too.

**Source boundary.** The proof is independent of the citation dispute. The live 5 December 2026 PDF now has the sign. Any correction attribution must identify the earlier exact frozen version and record that the live version is corrected.

## Bivariant reconstruction — thm:special-bivariant-equivalence

**Decisive step.** External-product algebra isomorphisms force each system's
pullbacks from its singleton algebra. A singleton algebra map extends by
tensor powers, and taking adjoints of pullback naturality gives exactly
the required pushforward naturality. An extra cross-variance condition
would change this category.

**Independent re-proof.** A fresh same-model worker saved the complete
statement-only proof before reading any existing chapter or source proof.
See `records/derivations/bivariant_statement_only.md`, original SHA256
`8ef6fe6619497be26ae28cc3bb0a0ad92f4cf7fcaa41f1e31daa168f00422f3e`,
and the separately saved comparison. The root's earlier derivation is
recorded with its limited statement/hint exposure, without inflating
that record into another completely blind proof.

**Falsifiable tests.** In the exterior algebra on two degree-one generators,
the signed diagonal acts identically and its unsigned substitute acts by
parity. Two odd kernels compose with the required later-left order;
reversing that order changes -1 to +1. Trace rescaling preserves the
allowed same-variance morphism identities while failing diagonal
preservation and both forbidden cross-variance conditions. The independent
program has four positive checks and five intended failures. A separate
720-case bivariant morphism calculation also includes noninvertible
singleton pullbacks. These are exact finite checks of the identified
steps, not exhaustive tests of all Frobenius algebras.

## Ordinary tensor traces — prop:ordinary-tensor-trace

**Decisive step.** The relevant parity cancellation holds on trace support,
where |d|+|c|=D_C. Off that support both pairings vanish. Cancelling a
possibly zero trace factor would be an invalid argument.

**Tests.** `code/odd_trace_checks.py` solves for the adjoint directly by
rational Gaussian elimination and separately checks 1,458 pairing
identities on small integral vectors. With augmentation from an odd
one-generator exterior algebra, the two inputs require opposite signs.
The unsigned first output and a constant-negative second output each
pair to -1 instead of +1. The even-degree control is unsigned as expected.

## Degenerate source cones and gauge elements

**Decisive steps.** The product construction needs perfectness of its
target tensor pairing, not of the source pairing. The gauge calculation
uses the projection formula to identify the pushforward as inverse
pullback followed by multiplication by c=f_!1. Invertibility requires c
to be a unit; mutual inverseness requires c=1. Equivalence of the latter
with pullback trace preservation additionally requires nondegeneracy.

**Control.** On Q with zero trace, identity pullback and multiplication
by 2 as pushforward satisfy the projection and trace identities. The
pullback preserves trace but c is not 1. This falsifies the unqualified
degenerate version of the good-isomorphism criterion. The printed
proposition retains precisely the needed qualification.

## Integral cycle-cylinder implication — next chapter, not yet admitted

**Decisive step.** The torsion cycle in the parameter ideal is a sum of correspondence images. Its summands need not be torsion. Specialize the entire witnessed relation, including the equation ℓ^v x=0, to a finite residue field. Control the specialized Albanese through its lisse integral H¹ realization. The prime-to-characteristic Albanese theorem then annihilates each parameter contribution's ℓ-primary component, and the torsion relation forces the whole specialized sum to vanish.

**Independent re-proof.** `records/derivations/cylinder_independent.md` was saved before the worker read inherited lines 513–610. The later comparison in `cylinder_comparison.md` finds that the inherited proof already handles this delicate step correctly.

**Falsifiable controls.** The exact finite-field elliptic-curve example distinguishes integral from rationalized point groups. The rationalized integral-family condition is too weak to imply the asserted integral cylinder vanishing; a diagonal acts identically on H¹. The control is not a counterexample to the actual integral theorem. The chapter proof and full known-dependency placement remain to be written.


## Version reconciliation completed, 5 December 2026

The frozen 4 December v3 remains unsigned; the live 5 December author PDF already has the sign and range. Both were freshly fetched and their formula images inspected. See records/MILNE_HTS_VERSION_RECEIPTS.json for exact hashes and timestamps. The earlier supplied sign diagnostic already gives the same E×E argument. The text and bibliography now distinguish both versions, without a novelty claim or an assertion that the live URL changed during this run. Earlier pending statements above record the chronology and are superseded by this resolution.


### Epsilon-monoid kernels — prop:epsilon-monoid-kernel-calculus

**Decisive step.** A coherent central scalar epsilon of degree zero,
epsilon squared equal to one, supplies the operation which a bare
multiplicative monoid lacks. The relation ab=epsilon^(|a||b|)ba
then carries the Koszul calculations without addition. Full projection
formula implies epsilon-equivariance; the latter is not an independent
axiom when full projection formula is already assumed. The parity
involution sigma(a)=epsilon^|a| a is different from the global epsilon
action: sigma fixes even components, while epsilon can act nontrivially
on an even output.

**Exposure and proof.** The root supplied candidate sufficient axioms.
The worker had already read cote 11:019 in the earlier abstract
comparison, then saved graded_monoid_epsilon_before_source.md before
opening any new inherited epsilon-monoid proof. This is not a blind
reproof. The subsequent comparison and
GRADED_MONOID_EPSILON_PROVENANCE.json preserve that chronology.

**Controls and credit.** The degree-tagged homogeneous exterior-monoid
model has ten successful checks and five intended failures in
code/graded_monoid_epsilon_checks.py and
records/GRADED_MONOID_EPSILON_CHECKS.json. Replacing the trace coefficient
by its absolute value breaks epsilon-equivariance and full projection
formula; this is a coherence fault, not an independence countermodel.
The root's later primary-source comparison identifies the ambient
balanced central-C2 graded-set category, symmetry and parity involution
with Bertram (2021), especially definitions 0.2–0.3, theorems 0.4/0.6,
Definition 1.2 and Lemma 1.4. The conditional kernel application is proved
here; no priority is claimed for the known framework or the application.

### Explicit unit kernels — ex:abstract-diagonal-transposes-insufficient

**Decisive step.** A wide tensor-closed subcategory containing all
forward coordinate graphs and transposed diagonals can still omit every
point unit e->X. In C=FinSet^op with A(n)={1}, retain the unique kernel
n->m exactly when n>0 or n=m=0. This satisfies those closures, but
Hom(0,m) is empty for m>0, so it cannot recover a unital stable family.

**Repair and exposure.** Add u_X=1 in A(X), regarded as e->X. Then
eta_X=G_Delta_X composed with u_X and
epsilon_X=G_pi_X composed with G_Delta_X^t supply bending, hence every
transpose. The root proposed this explicit counterexample after the
worker's margin-summary warning; the worker verified it after seeing
the proposal. See abstract_kernel_minimal_generators_root_exposure.md
and abstract_kernel_minimal_generators_correction.tex. This is a general
definition-level verification, not a fresh blind discovery or a finite
enumeration. It clarifies a literal weak generator package without
adjudicating manuscript ink or asserting a literature error.

### Odd trace obstruction — ex:odd-trace-kernel-obstruction

**Decisive step.** For H=Lambda_Q(x), |x|=1, kappa(x)=1, ordinary tensor
traces and current left-test adjoints force
delta=1 tensor x-x tensor 1 and p_2!(x tensor 1)=-1.
Kernel-left T_delta is parity and delta star delta=-delta.
With u=1 tensor 1 and b=x tensor 1,
b star (b star u)=u whereas (b star b) star u=-u.
The unchanged convolution is genuinely nonassociative.

**Scope and verification.** This disproves only the combined unchanged
ordinary-trace/left-test/kernel-left/later-left package in odd trace
dimension. The model fails the unsigned product-square hypothesis; it
is not a counterexample to the abstract theorem with its stated axioms.
The derivation was saved at 13:18:35 UTC before further inherited
comparison, with prior exposure disclosed. The adjoints were solved
directly from exact pairings. Ten positive checks and six false-extension
controls are preserved in ODD_SHIFT_TRACE_OBSTRUCTION_CHECKS.json; the
same code passes all 4096 even-control basis associativity triples.
The ordinary product trace also fails flip invariance for any nonzero
odd self-tensor trace. No universal odd-shift nonexistence or priority
claim is made.

### Finite-perfect repair — prop:odd-trace-operator-normalization

**Decisive step.** With r=|K|-d_X, normalize
U_K(a)=(-1)^(d_X|a|)T_K(a) and
L diamond K=(-1)^[d_Y r+d_X d_Z](L star K).
Perfectness and the tensor/kernel identification prove
U_(L diamond K)=U_L U_K and U_delta=id, hence associativity and diagonal
units. The normalization reduces to the printed convention for even
trace dimensions.

**Validation boundary.** odd_shift_operator_transport_addendum.md was
saved at 13:26:59 UTC **after** the obstruction source comparison; it is
not a blind derivation. The exact mixed-dimension checks cover 1029
composition pairs, 49 operator adjoints, 98 unit laws and all 64 odd-model
basis associators, with three omitted-normalization controls failing.
The result uses finite perfect pairings and tensor products. It does not
assert an arbitrary-odd, nonperfect, addition-free theory or unchanged
raw graph/tensor/trace-symmetry formulas. The reviewed TeX was integrated after checkpoint03. The root reran the
exact checker and obtained the same timestamp-free output; the separate
exposed referee independently recalculated both composition and adjoint
signs. Neither event is called a blinded proof.

## Chapter2 printed proof gates,5December2026

**Integral cylinder.** The proof stands on specializing a finite sum together with its torsion witness, rather than taking torsion of its summands. The specialized Albanese map is controlled through its H1 isomorphism; no unproved identification of special Albanese schemes is used. Bloch3.8 gives the actual Ql/Zl specialization isomorphism. A matrix coefficient with finite l-adic valuation is detected at a sufficiently deep torsion denominator, and perfect integral abelian duality gives the transpose. The Fbar5 diagonal fails the weakened rationalized premise. Root reran code/cylinder_controls.py.

**Morphic sixfold.** The two needed facts about gamma are distinct: its integral Betti class is zero and its first Lawson suspension is rationally nonzero. The cap-product identity recovers that suspension from every nonzero elliptic H1 vector. Countable periods then give nontorsion values for a fixed family; no finite-dimensional representability is inferred. Root reran code/sixfold_independent_controls.py, including the wrong projector-sign, zero-suspension and nonzero ordinary-class controls.

**Effective construction,not yet printed.** The independently rerun code/sixfold_effective_bound.py verifies m_Q≤1, the Nagel inequalities and the degree8/degree9 range needed for a unique lift; degree10 fails the sufficient bound, and degree11 does not give the unnecessary larger range. Exact arithmetic agrees with the full source comparison. A second worker's statement-only effective application check is in progress. This is not yet a completed printed effective theorem.
