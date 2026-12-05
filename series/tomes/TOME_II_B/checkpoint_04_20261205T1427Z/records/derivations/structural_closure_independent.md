# Independent derivation: coordinate closure and kernel normal forms

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `TOME_II_B/recent_sources`.
Date: 5 December 2026 (Europe/Berlin).
Independence: this derivation starts from the statement supplied in the task message. The worker has not read `b_correspondences.tex`, the root derivations, or the chapter audits. No separate numeric effort value is exposed by the runtime. No novelty is claimed.

## 1. Precise setting and verdict

Let X be a smooth projective variety of pure dimension d. Let H be a Weil cohomology with coefficient field k of characteristic zero. All geometric pushforward degree shifts are multiples of 2. Use the usual functoriality, Künneth compatibility, Poincaré trace, projection formula, and Fubini/base-change identity for product projections. The latter identities are part of the ordinary Weil-cohomology calculus, not extra geometric conjectures. The notation H(X^I) means the total graded cohomology of the power indexed by the finite set I; X^∅ is the point.

For each n≥0, let C_n be a unital k-subalgebra of H(X^n), stable under homogeneous components and permutations. Assume that coordinate-projection pullback and pushforward preserve C and that the pushforward of an embedding obtained by repeating one existing coordinate also preserves C.

**Verdict A: valid.** Every finite-set coordinate map preserves C under both pullback and pushforward. All C-kernel actions, compositions, transposes, and external products preserve C. These closure arguments require neither evenness nor gradedness of the subalgebras, so they also apply to the ungraded extension used below.

**Verdict B: valid with the following precise interpretation.** The extension is required to be closed under products, or equivalently under external products and C-kernel actions, as well as k-linear combinations. Its normal form is the k-linear span of C-kernel actions on finite ordered external tuples of seeds, including the empty tuple. This gives:

1. A possibly ungraded minimal stable unital subalgebra extension when C has only even-degree classes and the seeds are arbitrary total classes.
2. A graded minimal stable unital subalgebra extension when C is graded and all seeds are homogeneous.

If the first version is required to be graded, one must also include the homogeneous components of its seeds, or separately assume that C-kernels can extract them. Evenness of C alone does not provide graded closure for arbitrary seeds. If C contains odd classes and seeds are inhomogeneous, the displayed normal form can fail to be an algebra. Section 6 gives an actual abelian-fourfold counterexample, not merely a formal sign objection.

Here a stable extension D means a family of unital k-subalgebras D_n containing C_n, stable under permutations, projection pullback/pushforward, and repeated-coordinate pushforward. In the graded version, each D_n must also be graded. A family required only to be a k-linear C-kernel module, with no product or external-product closure, has a different minimality problem: finite tuples of seeds need not be minimal for that weaker problem.

## 2. Kernel conventions

For K∈H(X^I×X^J), define the action with the input on the left:

\[
T_K(a)=(p_J)_*\bigl(p_I^*a\smile K\bigr).
\]

For K∈H(X^I×X^J) and L∈H(X^J×X^Q), define

\[
L\circ K=(p_{IQ})_*\bigl(p_{IJ}^*K\smile p_{JQ}^*L\bigr).
\]

Projection pullback, multiplication, and projection pushforward give T_K(C_I)⊂C_J and L∘K∈C_{I⊔Q} whenever the inputs and kernels belong to C. Product-projection base change and the projection formula give

\[
T_{L\circ K}=T_L\circ T_K.
\]

In this convention there is no missing composition sign: the factors in the triple product occur in the order input, K, L. Pushforward changes parity by an even number. The same calculation works term by term for nonhomogeneous classes.

The transpose of a kernel belongs to C because it is obtained by a coordinate permutation. The external product of two C-classes belongs to C because it is a product of two coordinate pullbacks.

## 3. Proof of A through graph classes

A coordinate map f:X^I→X^J is specified by a set map φ:J→I, with f((x_i))=(x_{φ(j)}). This definition matters for the empty set: if I=∅, such a map exists only when J=∅. A chosen point of X is not a finite-set coordinate map.

The graph embedding

\[
\gamma_f:X^I\longrightarrow X^{I\sqcup J},\qquad
x\longmapsto(x,f(x))
\]

is a sequence of repeated-coordinate embeddings followed by a permutation. Consequently its graph class Γ_f=(γ_f)_*1 belongs to C_{I⊔J}. For a map to the point no coordinate is appended, so this also covers that case. The identity map gives the diagonal class Δ_I∈C_{I⊔I}; the empty power gives 1∈C_0.

The projection formula applied to the graph shows

\[
T_{\Gamma_f}(a)=f_*a,\qquad
T_{\Gamma_f^t}(b)=f^*b.
\]

Indeed, p_I∘γ_f=id and p_J∘γ_f=f. Since graph classes have even geometric degree, the two expressions do not create a graded commutation sign. Thus every such pullback and pushforward preserves C. Together with Section 2, this proves A.

An alternative factorization check is useful: a coordinate map is a projection onto the coordinates it actually uses, followed by an iterated repeated-coordinate embedding and a permutation. This gives its pushforward directly. The graph calculation supplies its pullback without assuming repeated-coordinate pullback in advance.

## 4. Proof of B and the exact Koszul sign

Let S be the seed collection. A finite ordered tuple (s_1,…,s_t), where s_i∈H(X^{m_i}), determines

\[
\alpha_{\mathbf s}=s_1\boxtimes\cdots\boxtimes s_t
\in H(X^m),\qquad m=\sum_i m_i.
\]

The empty tuple has m=0 and α_∅=1. Define

\[
N_n=\operatorname{span}_k\{T_K(\alpha_{\mathbf s}):
K\in C_{m+n},\ \mathbf s\text{ a finite ordered seed tuple}\}.
\]

This is a finite-sum span, even if S itself is infinite. Repeated seeds are allowed. Coefficients cause no ambiguity because C_0=k and every C_n is a k-subalgebra.

### 4.1 Contains the initial data and is stable under kernels

The empty tuple gives all of C_n: a kernel from the point to X^n acts on 1 as itself. The diagonal kernel Δ_m acts as the identity, so N contains every seed. Composition shows that each C-kernel sends N to N. In particular, A gives stability under all coordinate pullbacks/pushforwards and permutations.

### 4.2 External products

Let K∈H(X^m×X^n) and L∈H(X^p×X^q). Let M be the external product K⊠L transported to the order

\[
X^m\times X^p\times X^n\times X^q
\]

by the appropriate coordinate permutation. Then M∈C_{m+p+n+q} if K,L∈C. For homogeneous K and homogeneous β, the exact identity is

\[
T_M(\alpha\boxtimes\beta)
=(-1)^{|K||\beta|}
\bigl(T_K(\alpha)\boxtimes T_L(\beta)\bigr).
\tag{1}
\]

Only parity is used in this exponent. It is the sign from moving the second input past the first kernel. To verify it on decomposable classes, write K=k_A⊠k_B and L=l_C⊠l_D. The permutation and subsequent regrouping contribute

\[
(-1)^{|k_B||l_C|+|\beta||k_A|}.
\]

Any nonzero trace in the C-variable has |l_C|≡|β| modulo 2, because the top degree of a power of X is even. The displayed exponent therefore equals |β|(|k_A|+|k_B|)=|β||K|. Künneth linearity proves (1).

If C is even, the sign is 1 for every homogeneous component of K, and the formula extends to arbitrary inhomogeneous α and β. If the seeds are homogeneous and C is graded, decompose K and L into homogeneous components; each seed tuple is homogeneous, and each required sign is one scalar ±1 that is absorbed in the span. In either case N is closed under external products.

### 4.3 Products, grading, and minimality

For a,b∈N_n, their cup product is Δ_n^*(a⊠b). External-product closure and the C-kernel action of the transpose diagonal therefore give ab∈N_n. The unit is already in C_n. All original stability operations follow from their graph-kernel actions, so N is a stable unital subalgebra system.

In the homogeneous-seed version, each generator T_K(α_s) with homogeneous K is homogeneous of degree

\[
\deg\alpha_{\mathbf s}+\deg K-2dm.
\]

Hence N is graded. In the arbitrary-seed version, this conclusion does not follow and is not asserted.

Let D be any stable extension of the specified type that contains C and the seeds. It contains every finite external tuple of seeds, because external products are products of coordinate pullbacks. Its kernel-action closure from A then contains every T_K(α_s), since K∈C⊂D. Thus N⊂D. Since N itself is such an extension, N is exactly the minimum. This also proves uniqueness without an appeal to a choice of generators or normal-form uniqueness. The representation of an element as a sum of actions is generally highly nonunique.

## 5. Control for the repeated-coordinate assumption in A

Let X have positive dimension and nonzero cohomological orientation. Set C_n=k·1 for every n≥0. These are permutation-stable graded unital subalgebras. Coordinate-projection pullback preserves them. Pushforward along a projection forgetting a positive number of factors sends 1 to 0, by degree, and hence also preserves them; an isomorphism projection preserves 1.

But Δ_*1∈H^{2d}(X^2) is not in C_2. It is nonzero because projection to either factor sends it to 1. Thus the finite-set coordinate map Δ:X→X^2 fails pushforward preservation. This is a direct negative control showing why repeated-coordinate pushforward, or an equivalent diagonal-class assumption, cannot simply be dropped.

## 6. Counterexample when odd C and inhomogeneous seeds are unrestricted

### 6.1 An actual stable kernel subtheory

Take X=E^4 over C, where E is an elliptic curve, and use rational Betti cohomology. Thus dim_C X=4 and

\[
H^*(X;\mathbb Q)=\Lambda(V),\qquad \dim_{\mathbb Q}V=8.
\]

Choose a nonzero u∈V. For a partition π of {1,…,n}, let Δ_π:X^{|π|}→X^n repeat one coordinate along each block. Let C_n be the span of

\[
(\Delta_\pi)_*
\Bigl(\mathop{\boxtimes}_{B\in\pi} u^{\epsilon_B}\Bigr),
\qquad \epsilon_B\in\{0,1\}.
\tag{2}
\]

Order the blocks, for example by their least vertex; changing the order changes only the usual graded sign. Put C_0=Q. In particular C_1=span{1,u}, and C includes odd classes.

For completeness, the stability assertions in this example can be checked directly in the exterior algebra. For a basis v_1,…,v_8 of V, the diagonal class associated to an edge i—j is, up to the fixed orientation sign,

\[
\prod_{a=1}^8(v_{a,i}-v_{a,j}).
\]

A partition diagonal is the product over any spanning forest within its blocks. When two such products are multiplied, a cycle in the union of the forests makes the incidence differences linearly dependent, so the wedge product is zero. When the union is a forest, its product is the diagonal for the joined partition. Decorations u can be moved to any vertex in their block after multiplication by that diagonal. Two u-decorations in a joined block give u²=0; otherwise the result has form (2), up to a sign. Therefore C_n is a graded subalgebra. The singleton partition with every ε_B=0 gives the unit.

Permutations preserve (2). Projection pullback adds undecorated singleton blocks. When a coordinate is forgotten by pushforward, a block with a remaining coordinate gives the smaller decorated diagonal. A block which disappears contributes ∫_X1 or ∫_Xu, both zero because the top degree is 8. Repeated-coordinate pushforward adds a vertex to the corresponding block. Thus C satisfies every assumption of A.

This is also the usual clean-intersection calculation for diagonals on an abelian variety: a cycle in the forest diagram has positive excess with trivial tangent bundle and therefore contributes a zero Euler class. The explicit exterior-algebra argument above removes any dependence on that terminology.

### 6.2 An inhomogeneous seed

Extend u to independent vectors u,v_1,…,v_7 in V, and define

\[
e=v_1v_2,\qquad o=v_3v_4v_5,\qquad s=e+o.
\]

The class e has degree 2, the class o has degree 3, and s is inhomogeneous. Let S={s}. All these classes lie in the exterior algebra of the six-dimensional space W=span{u,v_1,…,v_5}. Hence every product of copies of s and u has zero trace on X: its degree is at most 6, below the top degree 8.

Consider the claimed normal form N_1. A basis kernel of C_{m+1} is a decorated partition diagram with m seed inputs and one output. Any block not containing the output is completely integrated. Its contribution is a trace of products of s and u, possibly with a graded sign; this is zero by the preceding dimension bound. Consequently every surviving diagram has a single block containing all inputs and the output. The projection formula evaluates that diagram as s^m u^ε with ε∈{0,1}, with the input convention of Section 2.

Since e²=o²=0, we have s²=2eo and s³=0. Therefore

\[
N_1=\operatorname{span}_{\mathbb Q}
\{1,u,s,su,s^2,s^2u\}.
\tag{3}
\]

These six displayed classes are linearly independent. In particular su=eu+ou is the only one with components supported on the monomials eu and ou. But graded commutation gives

\[
us=eu-ou.
\]

The class us is not in the span (3): its coefficients on eu and ou are incompatible with a scalar multiple of su, and the other five generators have neither of these monomial supports. Yet u∈C_1⊂N_1 and s∈N_1. Thus N_1 is not closed under cup product.

This counterexample satisfies the geometric hypotheses, all closure assumptions on C, characteristic zero, and even geometric degree shifts. Its failure is exactly the unrestricted combination of odd kernels and an inhomogeneous seed. It disproves that unrestricted version of B.

### 6.3 Positive and negative controls

If the u-decorations are omitted from C, the resulting subtheory is even. For the same inhomogeneous seed the target-one normal form is span{1,s,s²}, which is an algebra. This controls the even-C clause.

If the seeds are instead the two homogeneous classes e and o, retaining the odd decorated C, the target-one normal form contains the eight monomials

\[
1,u,e,o,eu,ou,eo,eou.
\]

Their span is closed under multiplication and contains us=eu−ou. This controls the homogeneous-seed clause.

The even-C example also shows why the arbitrary-seed version cannot promise graded closure: span{1,s,s²} contains s=e+o but contains neither e nor o. A graded extension must contain both. Similarly, for the weaker problem of closure only under C-kernel actions and linear combinations, its target-one part is span{1,s}, whereas external-tuple closure also adds the nonzero class s². Thus the precise closure/minimality convention must be stated.

## 7. Exact computational control and scope

The companion script `code/structural_closure_independent_test.py` uses rational exterior algebra and exact Gaussian elimination. It checks the six-dimensional span (3), verifies that adjoining us raises its dimension, checks closure in each repaired version, and checks that the eight-dimensional torus diagonal is nonzero, integrates to 1, and has square zero. Its output is `records/STRUCTURAL_CLOSURE_INDEPENDENT_TEST.json`.

The computation is a finite check of the explicit counterexample and its controls. The general proofs of A and B are the arguments above, not an extrapolation from finite examples. This independent derivation does not establish a new theorem or priority claim. It does identify the exact sign and grading hypotheses that an exposition of the standard kernel calculus must retain.

## 8. Subsequent scope and action-convention check

This section was added after the initial independent derivation was saved, in response to the main worker's request to make the morphism category explicit and compare the kernel-left action convention. It does not replace the input-left convention fixed in Section 2.

### 8.1 Exact morphism category of the counterexample

The geometric counterexample in Section 6 is a statement about powers of X=E^4 with **finite-set coordinate morphisms**, namely maps defined solely by selecting and repeating coordinates, including permutations and maps to the point. Its kernels are the explicitly defined decorated-partition subtheory C. It is not asserted to be stable under every algebraic morphism between these powers. In particular, maps involving addition or multiplication in the abelian variety are not included merely because X is an abelian variety.

This is a material restriction. For n=2, the decorated-partition definition has degree-eight part

\[
C_2^8=\mathbb Q[\Delta_X].
\]

The discrete partition contributes only degrees 0, 1, and 2, while the single-block partition contributes degrees 8 and 9. The graph of [2]:X→X is not in C_2. If it were, gradedness would force its class to be c[Δ_X] for a scalar c; by permutation stability, its transpose would then induce c times the identity. But [2]^* acts as the identity on H^0 and as multiplication by 2 on H^1. This is impossible for a single c.

The same map illustrates why the counterexample must not be transported to a larger morphism category without a new proof. If an extension were required to preserve [2]^*, then for s=e+o it would also contain t=[2]^*s=4e+8o, and consequently

\[
e=(8s-t)/4,\qquad o=(t-4s)/4.
\]

Thus that enlarged stability condition would itself separate the two homogeneous components. Here [2]^* acts by 2^r on H^r because H^*(E^4) is the exterior algebra on H^1 and multiplication by 2 induces multiplication by 2 on H^1.

More generally, if a theorem specifies a chosen morphism category and assumes every graph and transpose graph in that category belongs to C, the proof of B applies to that category once its tensor and product assumptions hold. The present counterexample supplies the coordinate category only; it makes no claim about an enlarged C containing all algebraic graph classes.

### 8.2 Kernel-left convention

For comparison, define

\[
U_K(a)=(p_J)_*\bigl(K\smile p_I^*a\bigr).
\]

For homogeneous K and a, this is related to the earlier convention by

\[
U_K(a)=(-1)^{|K||a|}T_K(a).
\]

For inhomogeneous a there is generally no single sign, which is exactly why the convention cannot be suppressed in the counterexample.

For the kernel-left action, the composition representing U_L∘U_K is

\[
L\circ_U K=(p_{IQ})_*
\bigl(p_{JQ}^*L\smile p_{IJ}^*K\bigr).
\tag{4}
\]

The later kernel L is on the left. If one instead uses the product K then L, an additional (-1)^{|K||L|} is required for homogeneous kernels. Projection base change and the projection formula give (4) directly with factors ordered L, K, input.

Let M still denote K⊠L transported to source-source-target-target order, with K preceding L as in Section 4. For homogeneous α and L the tensor identity is now

\[
U_M(\alpha\boxtimes\beta)
=(-1)^{|L||\alpha|}
\bigl(U_K(\alpha)\boxtimes U_L(\beta)\bigr).
\tag{5}
\]

The sign in (5) differs from the sign in (1). In the kernel-left calculation the second kernel must pass the first input. Even pushforward degree shifts introduce no further parity term. A decomposable Künneth calculation, or substitution of the relation between U and T into (1), gives the same exponent.

### 8.3 The same counterexample under kernel-left action

Retain precisely X, the coordinate morphism category, the decorated-partition C, and the seed s of Section 6. Every block of a kernel diagram which contains no output still has zero trace, since all its seed and decoration factors lie in Λ(W), dim W=6<8. For the sole surviving block, the projection formula with the kernel on the left now gives u^ε s^m. Therefore the target-one kernel-left normal form is

\[
N_1^U=\operatorname{span}_{\mathbb Q}
\{1,u,s,us,s^2,us^2\}.
\]

It has dimension six. The product us=eu−ou is included, while su=eu+ou is excluded: only us in this displayed spanning family has monomial supports eu and ou, and its two coefficients have the wrong relative sign for su. Yet both s and u belong to N_1^U. Hence N_1^U is not an algebra. Switching the action convention changes which ordered product supplies the failure; it does not repair the missing hypothesis.

The original exact test now records this kernel-left rank control as well. A separate exact test, `code/structural_kernel_sign_conventions_test.py`, checks (1) and (5) on all homogeneous basis inputs and kernels for elliptic-curve cohomology and checks both composition conventions. Its deliberately reversed odd-kernel composition is required to fail in a nonzero example. Output: `records/STRUCTURAL_KERNEL_SIGN_CONVENTIONS_TEST.json`.
