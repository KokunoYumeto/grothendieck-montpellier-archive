# Chapter 1 bivariant record integration fragment

Prepared 2026-12-05 for root integration. **No shared aggregate, chapter,
inventory, check-event table, admission state, or report was edited.**

The actual destination names were inspected:
DECISIVE_STEPS.md; NOTATION.md; records/HOW_THE_RUN_WORKED.md;
NEW_FINDINGS.md. The fragments below are exact proposed additions,
not a new validation event or a claim that integration has occurred.

Configuration for the worker events is the existing aggregate wording:
**GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately
exposed; same inherited configuration, no override.** Earlier proof
exposure and parent-supplied statements are distinguished below.

## A. DECISIVE_STEPS.md — append the following four sections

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

### Finite-perfect repair — saved post-comparison addendum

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
raw graph/tensor/trace-symmetry formulas. The proposed TeX is separate;
its label is not present in the auxiliary files inspected for this
fragment, so a printed admission must not yet be inferred.

## B. NOTATION.md — insert these rows in the existing concordance table

| Concept | Tome convention | Source reconciliation |
|---|---|---|
| Global epsilon action | epsilon in A(e)^0 is central, epsilon^2=1, and its pullback acts on every degree; ab=epsilon_X^(|a||b|)ba | Explicit sufficient extra data for cote 11:019; the ambient central-C2 graded-set product and symmetry are credited to Bertram (2021) |
| Parity involution | sigma_X(a)=epsilon_X^|a| a | Identity on even components; it must not be substituted for global epsilon action on an even output |
| Homogeneous zeros in the model | (q,0) belongs to A^q(X), with its degree tag retained | Different zero tags are not collapsed in the disjoint-union graded monoid |
| Point unit versus categorical identity | u_X=1 in A(X)=Hom(e,X); the identity of X is delta_X in A(X times X) | Transposed diagonals alone need not supply u_X; the corrected generator theorem explicitly includes it |
| Trace dimension versus kernel degree | kappa_X has degree -d_X; a kernel K has raw degree |K| and correspondence degree |K|-d_X | The abstract theorem permits odd kernels with even d_X; odd trace dimension is a separate issue |
| Finite-perfect odd-trace normalization | U_K(a)=(-1)^(d_X|a|)T_K(a); L diamond K=(-1)^[d_Y(|K|-d_X)+d_Xd_Z](L star K) | Saved post-comparison addendum with changed conventions; not an unrestricted nonperfect monoid assertion |
| Ordinary operator adjoint versus factor flip | For r=|K|-d_X and t=r+d_X-d_Y, K^dagger=(-1)^(r+d_Y)(P_Y^t tensor id_X)(tau K), P_X(a)=(-1)^|a| a | This represents the ordinary left-test operator adjoint in the finite-perfect normalization; it need not be an involutive transpose |

Editorial note: the literal vertical bars in mathematical degrees must
be escaped as \| if this table is integrated as raw Markdown.

## C. NEW_FINDINGS.md — exact new rows and one explicitly unprinted addendum

Insert the following rows into its existing four-column table:

| Printed label | Result | Mathematical state | Attribution and comparison |
|---|---|---|---|
| def:epsilon-graded-bivariant-monoid | Explicit central-epsilon data give a sufficient odd-component monoid formulation with even pushforward shifts. | Definition and hypotheses printed; no recovery of uniquely intended missing source axioms claimed. | Parent-proposed candidate data; source 11:019 already exposed; ambient graded central-C2 framework credited to Bertram (2021). |
| prop:epsilon-monoid-kernel-calculus | Kernel category, epsilon-signed tensor/action/transpose identities and coherent parity involution follow without addition. | Complete conditional derivation and source comparison saved; full projection formula implies epsilon-equivariance. | A checked application of known sign-category structure, with no historical or literature-priority claim. |
| ex:epsilon-exterior-monoid | Typed homogeneous exterior elements give a nontrivial epsilon model; parity and global epsilon differ on even outputs. | Ten positive checks and five deliberately failing controls preserved with exact code. | An explicit validation model, not an independence theorem for equivariance versus full projection formula. |
| ex:abstract-diagonal-transposes-insufficient | Forward graphs, tensor closure and transposed diagonals do not alone imply unital recovered subsets. | Complete FinSet^op counterexample verified from definitions. | Root proposed the explicit example; worker verified after exposure. No blind-discovery, ink-adjudication or priority claim. |
| prop:abstract-minimal-generators-with-units | Adding point units supplies cups/caps and hence all transposes. | Complete bending proof with explicit extra hypothesis. | Clarifies the weak generator reading without attributing a false theorem to an undecided manuscript passage. |
| ex:odd-trace-kernel-obstruction | The unchanged ordinary-trace/left-test/kernel-left/later-left package fails in odd trace dimension, including associativity. | Complete proof, exact pairing-derived computations, and even-dimensional control saved. | Convention-specific obstruction; no universal nonexistence or priority claim. The printed even-shift theorem is unaffected. |

Add separately unless and until the proposed label is actually printed:

**Saved conditional addendum, not yet a printed admission.**
records/derivations/odd_shift_operator_transport_addendum.md proves the
finite-perfect operator normalization for arbitrary trace dimensions,
with proposed label prop:odd-trace-operator-normalization. It was derived
after source comparison. Exact mixed-dimension checks and negative
controls are preserved. It changes the action, composition and ordinary
operator-adjoint normalization; it does not claim the general nonperfect
graded-monoid extension. No priority claim is made.

## D. records/HOW_THE_RUN_WORKED.md — append the following dated section

### 2026-12-05 — unit generators and the odd-trace boundary

The abstract comparison exposed a gap between a stable unital family
and a wide category containing only forward graphs and transposed
diagonals. After the worker reported the missing point-unit issue, the
root proposed the FinSet^op singleton-theory example. The worker checked
that it satisfies every stated weak closure while Hom(0,m) is empty for
m>0. Adding the point units makes the cup/cap bending argument available.
The record distinguishes the root's proposal from the worker's subsequent
verification and makes no claim to a second blind discovery.

The epsilon derivation had already supplied a sufficient odd-component
monoid formulation with even shifts. The later credit comparison located
the ambient central-C2 graded-set framework in Bertram (2021), and the
chapter credits it. This supersedes the earlier merely provisional
odd-monoid boundary without retrospectively rewriting the exposure
chronology or asserting novelty.

For odd trace dimensions, the worker then tested the unchanged actual
trace convention on the smallest perfect exterior algebra. Pairing-derived
pushforwards gave a failed diagonal action and a genuine associator, not
just an unexplained sign. The obstruction was saved at 13:18:35 UTC before
further inherited comparison, with earlier source exposure acknowledged.
MP-SA05-1001 asks for one coherent convention; the printed even-shift
theorem already supplies one, including odd kernels. Cote 11:019 explicitly
contemplates different handedness for the projection formulas. The new
counterexample proves why those conventions cannot be combined silently.

Only after that comparison did the worker derive a finite-perfect repair
by transporting composition through a parity-normalized kernel/operator
isomorphism. The 13:26:59 addendum gives exact action, composition and
operator-adjoint factors, and reduces to the printed convention in even
trace dimension. It uses perfectness and tensor products, so it does not
stand in for a general nonperfect or addition-free odd-shift theory.

## E. Exact evidence packets for these additions

- Epsilon: records/derivations/graded_monoid_epsilon_before_source.md;
  graded_monoid_epsilon_source_comparison.md;
  records/GRADED_MONOID_EPSILON_PROVENANCE.json;
  code/graded_monoid_epsilon_checks.py;
  records/GRADED_MONOID_EPSILON_CHECKS.json.
- Missing units: records/derivations/abstract_kernel_minimal_generators_root_exposure.md;
  abstract_kernel_minimal_generators_correction.tex;
  records/ABSTRACT_KERNEL_COMPARISON_PROVENANCE.json.
- Odd obstruction: records/derivations/odd_shift_trace_obstruction_before_source.md;
  odd_shift_trace_obstruction_source_comparison.md;
  records/ODD_SHIFT_TRACE_OBSTRUCTION_PROVENANCE.json;
  code/odd_shift_trace_obstruction_checks.py;
  records/ODD_SHIFT_TRACE_OBSTRUCTION_CHECKS.json.
- Finite-perfect repair: records/derivations/odd_shift_operator_transport_addendum.md;
  odd_shift_operator_transport_proposed.tex;
  records/ODD_SHIFT_OPERATOR_TRANSPORT_PROVENANCE.json;
  code/odd_shift_operator_transport_checks.py;
  records/ODD_SHIFT_OPERATOR_TRANSPORT_CHECKS.json.

## F. Safe library-link refresh

The existing two rows for stable library number 442.109 still say
theorem 1.20, page 17. Both current auxiliary files give
thm:special-bivariant-equivalence as **theorem 1.28, page 24**.

The narrowly scoped code/refresh_ch01_library_links_only.py was run
only in its read-only default mode. The report is
records/CH01_LIBRARY_LINK_REFRESH_PLAN.json. It preserves row count,
EIDs, stable number, URL and every field except theorem_number/page.
It never imports an admission script or reads/writes admission state,
inventory, check events, chapter, master or report.

The dry-run source hashes are:

- TOME.aux: e873a276a92607651cd17bc7fb2833547b099bb0d978e45bad65563bdd271efd.
- TOME_WITH_HIS_TEXT.aux: 4d7c14114cf96f3678ecda70a14a7070caa06f1a212a3c8fc1d8d6a44bdbd036.
- Existing LIBRARY_LINKS.tsv: 6f2b58dc22e8815147143638a20a700ef0035fca368c19cd9249934e95db07cb.
- Proposed LIBRARY_LINKS.tsv: 311f70c1080b089d57bdfc402a3019129aaa46f634ac97b7b1abc9a8a1303535.

Root may run the following after reviewing the plan; it was **not run**
by this worker:

    python TOME_II_B/code/refresh_ch01_library_links_only.py --apply --expected-links-sha256 6f2b58dc22e8815147143638a20a700ef0035fca368c19cd9249934e95db07cb

The old admit_ch01.py is unsafe for this isolated task: lines 179–180
write inventory/check events, and line 204 rewrites
CH01_ADMISSION_STATE.json from its older group census. This new script
cannot reset that admission count.

