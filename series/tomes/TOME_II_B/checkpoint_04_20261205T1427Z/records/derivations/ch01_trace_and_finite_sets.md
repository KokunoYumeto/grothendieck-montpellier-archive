# Statement-first derivations for Chapter 1

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root. Date: 5 December 2026.

Exposure boundary: the writer has read the statement map and the first 150 lines of the inherited correspondence unit, including its classical correspondence-category proof sketch and graph example. No independent-before-reading claim is made for those two passages. The derivations below were written before opening the inherited unit after line 150. The statement map supplies titles and scopes, not the proofs. These are mathematical derivations to compare with the inherited text, not yet claims that every source dependency has been verified.

## 1. Trace adjoints and projection formula

Let A and B be finite projective graded-commutative R-algebras. Let κ_A and κ_B be perfect homogeneous traces of even degrees −D_A and −D_B. Fix a degree-zero unital algebra map f*:B→A. Define θ_B:B→B∨ by θ_B(z)(b)=κ_B(bz), with the degree shift understood. For a∈A, the functional b↦κ_A(f*(b)a) has a unique representing element f_!a because θ_B is an isomorphism. This proves existence and uniqueness. If a has degree q, the functional is supported in degree D_A−q, so its representing element has degree q+D_B−D_A. Thus the pushforward degree is D_B−D_A with this variance; switching the names of the source and target switches the written difference.

For b,c∈B and a∈A, we have κ_B(c f_!(f*(b)a))=κ_A(f*(c)f*(b)a)=κ_B(cb f_!a). Perfectness gives f_!(f*(b)a)=b f_!a. This proof keeps the test factor c on the left throughout; no parity interchange is hidden. For a second algebra map g*:C→B, the composite adjoint satisfies κ_C(c(g_!f_!)a)=κ_B(g*(c)f_!a)=κ_A(f*g*(c)a), so uniqueness gives (f*g*)_!=g_!f_!.

Without perfectness, the exact condition for a to have an adjoint image is that b↦κ_A(f*(b)a) lie in im θ_B. Uniqueness is equivalent to ker θ_B=0 on the relevant degree, and existence on all A means inclusion of the entire transpose image in im θ_B. Merely having a trace does not imply either property.

## 2. Cartesianity does not imply trace base change

Take a square of four copies of the algebra Q, with every algebra map the identity. It is Cartesian as a square of algebras. Give its four vertices perfect traces κ(x)=w x with nonzero rational weights. An identity algebra map from a vertex of weight w_0 to one of weight w_1 has trace adjoint multiplication by w_1/w_0, with the direction fixed by the adjoint identity. Choose weights 1 at three vertices and 2 at the fourth. The two base-change composites containing the two opposite pushforwards are respectively multiplication by 1 and by 2. Hence the base-change equation fails on 1, although each trace is perfect and each individual projection formula holds.

This example tests only the proposed inference from an abstract Cartesian algebra square and trace adjunction. A geometric cohomology theory has additional base-change axioms. The failure does not challenge geometric proper/smooth base change.

## 3. Reconstruction on finite sets

Fix a finite projective graded Frobenius algebra A with even trace degree D. For a finite set S put H(S)=A^{⊗S}, with H(∅)=R and the tensor trace. A map f:S→T gives a coordinate map X^T→X^S in the geometric analogy. Its pullback H(S)→H(T) multiplies the tensor factors indexed by each fibre f^{-1}(t), using the unit for an empty fibre; reorderings use the graded symmetry. Associativity and the unit law imply functoriality. The pushforward H(T)→H(S) is its unique trace adjoint and has degree (|S|−|T|)D. Functoriality and the projection formula follow from Section 1.

Conversely, if a finite-set system has specified external-product isomorphisms H(S)⊗H(T)≅H(S⊔T), compatible with the structural maps, then all its objects identify with tensor powers of H({*}). The fold {1,2}→{*} gives multiplication, ∅→{*} gives the unit, and the adjoint of the unit gives the trace. Every set map is a permutation followed by multiplication along fibres and unit insertions. Thus these operations determine every pullback, and perfect traces determine every pushforward. External-product compatibility and perfectness are actual hypotheses in this argument.

The associated comultiplication is the adjoint of multiplication. It need not obey μΔ=id. In A=Q[x]/(x²) with deg x=2, κ(1)=0 and κ(x)=1, trace duality gives Δ(1)=1⊗x+x⊗1 and Δ(x)=x⊗x. Therefore μΔ(1)=2x and μΔ(x)=0. The tensor-power construction is still valid. This calculation distinguishes the external-product property from the different convention “special Frobenius algebra.”

## 4. A singleton does not determine a nonspecial system

For a finite set S let Π(S) be its set of partitions, and put H(S)=Q^{Π(S)}, the algebra of rational-valued functions. Its trace is the sum of the values, a perfect pairing. A map f:S→T induces restriction of equivalence relations r_f:Π(T)→Π(S). Set f*(a)=a∘r_f and let f_! sum functions over fibres of r_f. The trace-adjoint equation follows by interchanging two finite sums. Composition follows from composition of restriction and fibre sums. The projection formula is checked pointwise.

Both Π(∅) and Π({*}) have one element, so H(∅)=H({*})=Q with normalized trace. But Π({1,2}) has two elements, so H({1,2})=Q². This differs from the constant tensor-power system generated by Q, although both have the same singleton trace algebra. The external product is induced by restriction of a partition of S⊔T to the two factors; it exists, but for two singleton sets is Q→Q² and is not an isomorphism. The example establishes the precise need for the external-product hypothesis. It does not assert arbitrary geometric base change for this partition system.

## 5. Elementary-coordinate closure

Let C_n be permutation-stable unital subalgebras of a cohomology theory of X^n. Assume closure under coordinate projection pullbacks and pushforwards and under pushforward along a map that repeats one coordinate. The latter condition supplies the relevant diagonal class δ_*1. For a projection p with pδ=id, the projection formula gives δ*β=p_*(β·δ_*1). Thus diagonal pullback also preserves the C_n. Every finite-set structural map factors into projections, repeated-coordinate maps and permutations. Its pullback and pushforward therefore preserve the family.

For c∈C_{m+n} and a∈C_m, the kernel action p_{n*}(c·p_m*a) lies in C_n by the same closure conditions. External products lie in C_{m+n} because they are products of projection pullbacks. Composition of two kernels is preserved because it is a product of projection pullbacks followed by a projection pushforward. The converse follows by choosing graph and diagonal kernels and external products. This gives a finite list of kinds of operations, not a finite set of individual cycles generating the entire theory.

## 6. Seed-generated stable extensions

Let C be a stable subtheory as in Section 5, and let specified seeds ξ_j live in cohomology of finite powers of X. Take the additive span of all C-kernel actions on external products of finite tuples of seeds, allowing the empty tuple, which supplies C itself. The seed ξ is obtained from the diagonal identity kernel. A further C-kernel action composes with the old kernel, so remains in the span. An external product of two such expressions is represented by the exterior product of their kernels. A product in one target is the diagonal pullback of that exterior product; Section 5 makes it another allowed kernel expression.

If all kernels are even, these operations introduce no signs that depend on the unknown homogeneous components of an inhomogeneous seed. If kernels and seeds are homogeneous, all Koszul signs are scalars ±1, which additive closure handles. For a graded closure one may then include the specified homogeneous components. For arbitrary inhomogeneous seeds and odd kernels, a derivation cannot silently replace a seed by its even and odd components: the minimal ungraded additive span need not contain those components. The two stated parity regimes are therefore retained. Minimality follows because every stable additive extension containing C and the seeds must contain all the displayed expressions.

## 7. Abelian pushforward in exterior powers

Let A and B have dimensions g and h, and write V_A=T_ell(A)⊗Q_ell. Assuming the standard exterior-cohomology theorem and trace orientation, H^i(A,Q_ell)≅Λ^i V_A∨≅Λ^{2g−i}V_A(−g). A homomorphism f:A→B induces pullback Λ^i(T_ell f)∨. Its trace adjoint is pushforward. Under the displayed Poincare identifications the target H^{i+2h−2g}(B,Q_ell)(h−g) becomes Λ^{2g−i}V_B(−g). Natural exterior duality therefore identifies pushforward with Λ^{2g−i}(T_ell f).

Known-answer checks: for multiplication by m on A, pullback on degree i is m^i, while pushforward is m^{2g−i}; their composite is m^{2g}=deg[m]. If g>h then f_*1 has negative cohomological degree and vanishes, consistently with Λ^{2g}V_B=0. For a homomorphism finite onto a g-dimensional image, f_*1 is a nonzero decomposable Plucker vector times its degree. Its annihilator under exterior multiplication recovers the rational image subspace. This recovery does not reconstruct the integral lattice: the sublattices ell Z_ell⊕Z_ell and Z_ell⊕ell Z_ell have the same top exterior line and volume but are different. Nor does an ell-index determine a prime-to-ell isogeny degree: [3] and [5] on an elliptic curve have the same index on the 2-adic Tate lattice but degrees 9 and 25.

The graph's rational Tate subspace is more informative than the image subspace. Its projection to V_A is an isomorphism, so it determines T_ell f as a rational linear map. Injectivity of Hom(A,B)⊗Z_ell→Hom(T_ell A,T_ell B) then determines f. This uses the exact injectivity theorem and does not assume Tate surjectivity over an arbitrary algebraically closed field.

## 8. Divisor correspondence variance

A line bundle on A×B, rigidified on both axes, gives a homomorphism A→B∨ by its restrictions to fibres; conversely a homomorphism pulls back the Poincare bundle. Removing the two axis restrictions separates this mixed term from the two factor Neron–Severi groups. For u:A→B∨, the associated symmetric homomorphism A×B→A∨×B∨ has off-diagonal entries u and u∨. Self-duality of that homomorphism is compatible with the alternating degree-one Tate form: the latter includes the alternating Weil pairing, so the two uses of symmetry concern different identifications. Exact literature locators remain to be opened before this standard theorem is cited.

## Comparison state

The derivations above are now saved. The inherited proof paragraphs after line 150 may be opened for comparison. Any disagreement, missing hypothesis or genuinely different method will be recorded in a separate comparison file; this document is not retrospectively rewritten to hide exposure or failed attempts.
