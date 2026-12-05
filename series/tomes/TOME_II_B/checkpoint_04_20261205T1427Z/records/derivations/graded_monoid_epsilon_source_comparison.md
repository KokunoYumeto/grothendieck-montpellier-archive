# Epsilon-graded monoids: source comparison and updated scope

## Outcome

A concrete sufficient addition-free theorem is now proved for odd graded components and even pushforward shifts. It supplies explicit global sign data, coherent degreewise parity involutions, both projection formulas at this scope, kernels and identities, graph actions, epsilon-interchange, transpose, actions and scalar compatibility.

This advances the earlier “missing sign data” boundary. It does not assert that the manuscript's unspecified involutions uniquely determine these axioms, and it does not settle arbitrary odd pushforward shifts.

The proposed subsection is records/derivations/graded_monoid_epsilon_proposed.tex. The complete proof is records/derivations/graded_monoid_epsilon_before_source.md. Neither the chapter nor the master was edited.

## 1. Chronology and exposure

The parent supplied the candidate central-epsilon formulation. Prior reading of scan 11:019 and the abstract comparison is already recorded; this is not described as an entirely blind discovery.

The new derivation was saved at **2026-12-05 13:03:31 UTC** before reopening the epsilon-monoid source passages, with SHA-256:

**66f358b6d0be643b421e7e59728641eff580e656986f09fcfe2ab446d6f71009**

The exact model checks ran at **2026-12-05T13:05:07.033761+00:00**. At **2026-12-05 13:06:50 UTC**, the comparison revisited the already exposed supplied French transcription and the relevant indexed statement fields.

A peer message about Hua's separate special-target naturality theorem arrived during derivation. Its file was not opened, and the message was disclosed in the proof record as incidental exposure to an unrelated theorem. No inherited epsilon-monoid proof was read before the saved derivation.

No external literature was opened, no historical-priority claim is made, and no new facsimile reading is certified.

## 2. Source statements and the exact addition

The supplied source is source/his_french/11/11_scan019.tex, SHA-256:

**05944bd8eafb3b10e5291e75d2c86468b16ba54d5beecd34dac3a500fd9e29d4**

Its line 2 observes that the preceding calculations used multiplication rather than addition. Line 6 proposes graded sets, cross-degree products, involutive bijections \(\sigma^i\), identity involutions in even degrees, and a dimension difference for pushforward. It explicitly raises the problem of reconciling left and right projection formulas with signs.

The new sufficient formulation adds a single central scalar
\[
\varepsilon\in A^0(e),\qquad \varepsilon^2=1,
\]
pulled coherently to every object. It requires
\[
ab=\varepsilon_X^{|a||b|}ba.
\]
It then defines
\[
\sigma_X(a)=\varepsilon_X^{|a|}a.
\]
The proof establishes, rather than assumes without explanation, that this global map is involutive, even-fixed and multiplicative, and commutes with pullback and even pushforward.

This is consistent with the indexed warning that a single degree component is not itself a monoid. The asserted multiplicativity is the typed cross-degree equation
\[
\sigma_X(ab)=\sigma_X(a)\sigma_X(b).
\]
It is not a claim that each isolated odd-degree component has its own multiplication-preserving map.

### Why the global epsilon is additional data

On an even component, the prescribed parity involution is the identity. Epsilon can nevertheless act nontrivially on that component. In the exterior model, two odd factors have an even product, and interchanging them still changes its sign.

The exact control using an even output of a transposed convolution demonstrates this distinction. Replacing epsilon action by the parity involution on that output gives a false equation. Therefore the proof does not pretend that an unspecified family \(\sigma^i\) already uniquely supplies the global epsilon action.

## 3. Projection-formula coherence

A useful precision is that epsilon-equivariance is forced by the full right projection formula:
\[
f_*(a f^*\varepsilon_Y)=(f_*a)\varepsilon_Y,
\qquad f^*\varepsilon_Y=\varepsilon_X.
\]
Thus
\[
f_*(\varepsilon_Xa)=\varepsilon_Yf_*a.
\]
The formulation displays this as a coherence check; it does not count it as a logically independent hypothesis.

For a pushforward shift \(\delta\), epsilon-commutativity then gives
\[
f_*(f^*b\,a)=\varepsilon_Y^{\delta|b|}b f_*a.
\]
For even \(\delta\), both projection formulas have the unsigned form needed by the ordered kernel proof. This settles the left/right problem at the stated scope.

For odd \(\delta\), the displayed factor is a genuine remaining term. The new proof does not erase it or infer a complete odd-shift tensor convention from the even case.

## 4. The categorical statement is explicitly signed

The full total Hom sets form an ordinary category under composition. Their tensor operation obeys
\[
(K_2\boxtimes L_2)\star(K_1\boxtimes L_1)
=
\varepsilon^{|L_2||K_1|}
(K_2\star K_1)\boxtimes(L_2\star L_1).
\]
It is therefore not an ordinary unsigned bifunctor on all arrows when the sign action is nontrivial.

The proof supplies an explicit enrichment in graded \(C_2\)-sets, using the balanced tensor product
\[
(M\times N)/((\varepsilon m,n)\sim(m,\varepsilon n))
\]
and symmetry
\[
[m,n]\longmapsto\varepsilon^{|m||n|}[n,m].
\]
The kernel operations are balanced and satisfy the corresponding enriched interchange law. Restricting to even correspondence-degree arrows, or quotienting by epsilon action, gives an ordinary symmetric monoidal category. These modifications are stated rather than silently assumed.

Selected pushforwards retain the exact product/graph square formulation. Universal stability under all diagonal base changes still forces every map to be allowed. The scalar monoid is \(A(e)=\mathrm{End}(e)\); graded scalar centrality uses epsilon, and a signed subtheory must retain epsilon among its terminal scalars.

## 5. Updated exact index dispositions

The separate update file is **records/GRADED_MONOID_EPSILON_INDEX_UPDATE.tsv**. It is a chronological supplement to the earlier abstract comparison; the earlier records are not rewritten to claim that this result had already been proved then.

| Row | Identifier | New mathematical disposition |
|---|---|---|
| IDX-02188 | MP-SA05-1006 | A precise sufficient epsilon-graded monoid axiom system and theorem are now given, including odd components and coherent degreewise involutions, with even pushforward shifts. |
| IDX-02653 | SA05-1017 | The addition-free proposal now has an explicit signed realization and general conditional kernel proof at that scope. |
| IDX-02908 | SA05-C1010 | The previously completed ungraded theorem remains valid and is extended by the explicit signed formulation. |
| IDX-02909 | SA05-C1011 | A sufficient coherent completion is proved; it is not a uniqueness theorem for arbitrary unspecified involution data or a recovery of uniquely intended source axioms. |
| IDX-02183 | MP-SA05-1001 | The even-shift convention is now available without addition. Arbitrary odd pushforward shifts remain a separately stated convention problem. |

The primary printed targets are:

* def:epsilon-graded-bivariant-monoid;
* prop:epsilon-monoid-kernel-calculus;
* eq:epsilon-kernel-interchange;
* eq:epsilon-kernel-action;
* eq:epsilon-kernel-transpose;
* ex:epsilon-exterior-monoid.

The source's lack of a completed axiom system is a documentary fact about the supplied passage. The new theorem supplies one current sufficient system; no claim that it is absent from the literature, or historically first, follows from that fact.

## 6. Positive model and exact controls

The positive model is the homogeneous multiplicative part of tensor powers of
\[
H=\Lambda_{\mathbb Q}(x,y),\qquad |x|=|y|=1,\qquad \kappa(xy)=1.
\]
Every homogeneous element carries an explicit degree tag, including zero. Thus \(x^2=0_2\), \(0_2\ne0_0\) as typed elements, and a degree-\(-2\) trace sends \(0_2\) to \(0_0\). This removes the zero-degree ambiguity that would arise by taking an untagged union of homogeneous subspaces.

The model uses \(\varepsilon=-1\), coordinate pullbacks and even trace-adjoint pushforwards. Its graph-square compatibility is verified directly in the saved proof by pairing the pulled diagonal against homogeneous tests.

The executable check is **code/graded_monoid_epsilon_checks.py**. Outputs are:

* **records/GRADED_MONOID_EPSILON_CHECKS.json**;
* **records/GRADED_MONOID_EPSILON_CHECKS.stdout.txt**.

It uses exact rational coefficients, nine homogeneous sample elements including tagged zeros, and all 81 ordered sample pairs for epsilon-commutativity and parity multiplicativity. There are ten positive checks and five required failing controls.

### Observed positive results

All ten checks pass: epsilon squares to one; parity is involutive, even-fixed and multiplicative; epsilon-commutativity holds; even integration commutes with epsilon and parity; the tested scalar projection formulas hold; scalar pullback preserves epsilon; zero products and zero pushforwards retain the correct tags; and the kernel interchange and transpose identities hold with epsilon.

### Observed controls

All five controls fail as required:

1. Omitting epsilon makes the nonzero products \(xy\) and \(yx\) incorrectly equal.
2. Choosing \(+1\) as the object sign while pulling \(-1\) from the terminal object violates coherence.
3. Absolute-value trace, \(\kappa_{\rm bad}(cxy)=|c|\), violates epsilon-equivariance and necessarily also the full projection formula at epsilon.
4. Using that non-equivariant middle integration breaks the signed transpose law.
5. Substituting the parity involution for epsilon on an even convolution output loses the nonzero sign.

For
\[
F=\tfrac23(1\otimes x),\qquad G=\tfrac57(y\otimes1),
\]
the correct transposed convolution is
\(-\frac{10}{21}(1\otimes1)\); the uncorrected opposite product is
\(+\frac{10}{21}(1\otimes1)\). The discrepancy is exact and nonzero.

The bad trace is explicitly a fault-injection control. Because full projection formula already implies equivariance, it is not represented as a model of every other axiom while violating only an independent sign-equivariance axiom.

## 7. Checkable identities and remaining gate

The saved proof remains unchanged after source comparison:

| Artifact | SHA-256 |
|---|---|
| graded_monoid_epsilon_before_source.md | 66f358b6d0be643b421e7e59728641eff580e656986f09fcfe2ab446d6f71009 |
| graded_monoid_epsilon_proposed.tex | 787924466b7072d3342b777e5f528e046d1f994cd331f54c4ab2541066161d66 |
| graded_monoid_epsilon_checks.py | 89be0227568a51f607e7465ba9080237ee372df24e32da2b7ac8324e3eb2a512 |
| GRADED_MONOID_EPSILON_CHECKS.json | a94226cf6ec48a8b088164a98061f417d2e915e906c483e24c64cdef82bfdb19 |

The precise remaining mathematical gate is arbitrary odd pushforward shifts: the altered left projection formula, tensor interchange of shifted maps, and base-change signs must be coordinated in a separate axiom system. This result neither asserts impossibility nor claims that gate solved.

At the stated even-shift scope, the odd-component monoid formulation is now concrete, proved, and supported by nontrivial positive and negative checks.

