# Primary-source audit of the later local obstruction-theory reconstruction

**Reader:** `/root/blind_surface_final`. **Date:** 2026-12-05 UTC.

**Model disclosure supplied for this work:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. No human check is claimed.

## 1. Status and exposure boundary

This is a new, source-exposed audit of the auxiliary obstruction-theory package. It is not a new statement-only attempt at the main surface theorem. The original main-theorem attempt remains unsuccessful. Its strongest unresolved general-type gate, and the exposure states of both later local reconstructions, are unchanged.

No project chapter, candidate project proof, or other worker's derivation was read for this audit. Two expressly permitted bibliographic/exposure receipts were read as leads: `records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json` and `records/CH03_BLOCH_BASIC_PRIMARY_BIVARIANT_RECEIPTS.json`. Their records of somebody else's source opening were not counted as my own reading. The original source passages listed below were opened and read separately.

The audit supports the required map-level conclusions (A)–(D), with the precise scope and the additional applicability arguments below. Several convenient citations alone would have been insufficient:

- The printed determinant-tangent proposition of Schürg–Toën–Vezzosi is stated at a complex point. A family-level argument is supplied in Section 6.
- The inspected FGA Quot statement explicitly uses locally noetherian test schemes. The arbitrary-base extension is explained in Section 5.
- The original Behrend–Fantechi and Graber–Pandharipande formulations have global-resolution or embedding hypotheses. Section 8 checks them here.
- The fixed cotangent complex is not the invariant restriction of the ambient cotangent complex. Section 10 uses the actual canonical morphism between them.
- A smooth-proper duality statement inspected in the Stacks Project assumes a noetherian base. Section 9 gives a direct arbitrary-base proof of the particular Ext vanishings needed for the rank-one construction.

An identification of an entire derived fixed-point functor is not separately established in this audit. It is unnecessary for (B): an actual direct-sum derived morphism, its tangent comparison, and the printed fixed-obstruction-morphism theorem suffice. This limitation must not be erased when the audit is cited.

## 2. Source verification matrix

Page numbers in the table are PDF page numbers unless a printed page is expressly identified. Attached LaTeX line ranges identify the exact immutable source version; they are not line references to a project proof. The separate JSON receipt records hashes.

| Import | Original passage personally read | What the passage supplies; applicability boundary |
|---|---|---|
| Perfect-object and arrow moduli | Toën & Vaquié (2007), pp. 36, 45–47, 54; Theorem 3.6, Corollaries 3.17 and 3.19, Definition 3.18, smooth-proper specialization in §3.5 | A locally geometric derived moduli stack, source/target morphisms for arrows, and the endomorphism tangent calculation. The short proofs of Corollaries 3.17 and 3.19 were read; the entire geometricity proof was not re-proved. |
| Derived open substacks and truncation obstruction maps | Schürg et al. (2011, v4), pp. 7–9, Proposition 1.2, §1.2, Proposition 2.1, Definition 2.2 | A classical open lifts to a derived open; truncation gives an actual cotangent morphism with cone in degrees at most −2. Proposition 1.2 applies to a derived geometric stack, so a separate derived-DM recognition assertion is not needed here. |
| Derived determinant | Schürg et al. (2011, v4), pp. 14–15, Definition 3.1 and Proposition 3.2 | A natural determinant morphism of derived stacks. The printed trace assertion is pointwise. It does not by itself identify a map over a nonreduced base. |
| Determinants of complexes | Knudsen & Mumford (1976), selected OCR passage covering printed pp. 22–29 (extraction lines120–520; p.29 only in part); printed pp. 24–25 also visually inspected | Exact-sequence and base-change compatibility, the determinant-functor theorem, and invariance for homotopic quasi-isomorphisms. The theorem's entire construction was not re-proved. No claim is made that this source states the rank-one cofactor lemma used below. |
| Trace, strict resolutions, relative perfection | SGA 6, Exp. I §8, lines 3574–3698; Exp. II 2.2.8–2.2.9, lines 4121–4185; Exp. III 4.3–4.6.2, lines 6079–6207 | Actual supertrace and its descent; global strict perfect representatives on schemes with an ample family; finite-presentation flat sheaves over a smooth relative surface are perfect, with the indicated amplitude bounds. |
| Perfect pushforward and derived base change | SGA 6, Exp. III 4.8–4.9.2, lines 6237–6287; Exp. IV 3.1.0–3.1.1, lines 6975–7040 | The needed pushforward and base-change isomorphisms. The finiteness reservation in III 4.8 is discharged because the projection from the surface is projective. The Tor-independence in IV 3.1.0 follows because that projection is flat. |
| Flatness, including nonreduced/arbitrary bases | EGA IV, 11.3.7, lines 1702–1776, including proof; 11.2.6, lines 647–704; 11.2.7, lines 832–897, including proof | Fiber injection into a flat finitely presented target is equivalent to injection with flat cokernel; the locus is open. Flat finite-presentation data descend to a noetherian finite-type stage. Only the displayed initial portion of the longer 11.2.6 proof was read. |
| Ordinary Quot and projectivity | FGA, Exp. 221, lines 460–660; attached erratum, lines 1–52 | Quot representability/projectivity and its natural Grassmannian map, including the locally noetherian test-base restriction. The beginning of Lemma 3.3's proof was read; the full representability proof was not re-proved. |
| Perfect obstruction morphisms and virtual classes | Behrend & Fantechi (1996, v1), pp. 34, 37–38, Definitions 4.4, 5.1–5.2, Proposition 5.3 | The cohomological conditions on an actual morphism and the original global-resolution formulation of the virtual class. |
| Fixed obstruction morphism | Graber & Pandharipande (1997, v2), pp. 4–7, including the full proof of Proposition 1; pp. 9–10 also read | The fixed morphism is the invariant obstruction morphism followed by the canonical cotangent map. Global two-term and ambient equivariant embedding requirements are checked in Section 8. The whole localization proof was not re-proved. |
| Compatible triples and virtual pullback | Manolache (2011, v2), pp. 28–32, including Definition 4.5, the entire proof of Theorem 4.8, and Corollary 4.9 | A compatible triangle of actual obstruction morphisms gives the virtual pullback identity. DM-type, quotient-stratification, and pure-dimensional-base requirements are checked in Section 11. |
| Serre duality and finite morphisms | Stacks Project, Tags 0FVV, 0AX2, 0BRT, 0B6S, 0G81, 02LS, 00NX | The local statements and proofs were read. These are primary reference-work pages, not historical original papers. The noetherian hypothesis in 0BRT is retained. The arbitrary-base argument below does not depend on deleting it. |
| Additional descent cross-check | Stacks Project, Tag 02JO | Statement and the beginning of its proof were read; EGA IV 11.2.7 is the preferred source actually used. |
| Numerical Riemann–Roch | SGA 6, Exp. 0 §1, lines 172–215; reproduced Riemann–Roch statement, lines 1610–1668; Exp. VIII Theorem 3.6, lines 12445–12495 | The proper smooth Chow-valued formula and the projective lci formulation were checked. The long Riemann–Roch proof was not re-proved. |

## 3. Precise scope of the conclusion

Let \(X\) be a connected smooth projective complex surface. Fix a point \(o\in X(\mathbb C)\), line bundles \(L_1,L_2\), and \(V=L_1\oplus L_2\). All derived Homs and restrictions below are total derived operations. All families of quotients are finitely presented and flat over the classical test scheme. “Torsion quotient” means fiberwise rank zero, not merely a set-theoretic support condition on the total space.

Write \(\pi:X\times S\to S\). A point of the ordinary Quot functor is an exact sequence

\[
0\longrightarrow F\longrightarrow V_S\longrightarrow Q\longrightarrow0
\]

with \(Q\) flat over \(S\). A fixed determinant means equality as a morphism \(S\to\operatorname{Pic}(X)\), including infinitesimal directions. It does not mean merely that every geometric fiber has the same determinant class.

The determinant is rigidified at \(o\):

\[
\det_o(Q)=\det(Q)\otimes\pi^*\det(Li_o^*Q)^{-1}.
\]

The chosen class \(D\) is represented by its similarly rigidified line bundle. Quotient Chern data fix a Hilbert polynomial, so the ordinary moduli schemes used for virtual classes are finite-type projective schemes over \(\mathbb C\). Arbitrary, including nonnoetherian, test bases are allowed in their functors of points. These are different assertions and are kept distinct.

The conclusions verified are:

1. The derived arrow construction has the full ordinary Quot functor as classical truncation. Its tangent and its based determinant differential are the actual natural complexes and maps described in Section 6.
2. The determinant fiber has an actual perfect obstruction morphism when \(p_g=q=0\), and when \(p_g=q=1\), \(K_X\) is ample, and \(K_XD>2K_X^2\).
3. Every rank-one family in the stated flat finite-presentation scope has the unique, base-change-compatible form \(F=L(-C)I_Z\), with \(C\) a relative effective Cartier divisor and \(Z\) finite flat.
4. The torus-fixed and relative theories are compatible actual obstruction morphisms, as opposed to just equal classes in \(K\)-theory. The virtual pullback conclusion uses the unrestricted arrow-Quot theory on the remaining rank-one factor.

## 4. The flat-sheaf locus is open on arbitrary classical bases

Here is the applicability proof missing from a bare citation of a “derived Quot stack.”

**Lemma.** Let \(p:Y\to S\) be proper and finitely presented, with \(Y\) flat over \(S\), and let \(E\) be a perfect complex on \(Y\). The set of \(s\in S\) for which \(Li_s^*E\) is a sheaf in degree zero is open. Over that open set, \(E\) itself is a finitely presented \(S\)-flat sheaf in degree zero.

**Proof.** Work near a point of a fiber and choose a bounded finite-free representative. If the highest nonzero degree is positive, vanishing of the highest fiber cohomology makes the last differential surjective on the fiber. Its cokernel is finitely generated, so Nakayama gives surjectivity near the point. Since the target is locally free, this surjection locally splits and the top two terms can be replaced by their kernel. Repeat until all positive terms have disappeared.

At the left end, a negative-degree term now maps injectively on the fiber into the following term. Apply EGA IV 11.3.7: the map is injective near the point and its cokernel is flat over \(S\). Replace the two terms by this cokernel. It is still finitely presented. Iterate; every new target needed in this procedure is \(S\)-flat. The result is a single finitely presented \(S\)-flat module in degree zero near the point.

Perform this around every point of the chosen fiber. The resulting open set \(W\subset Y\) contains that fiber. Properness makes the image of \(Y\setminus W\) closed and disjoint from \(s\); removing that image from \(S\) gives the required neighborhood. No reduction of \(S\), no assumption that \(S\) is noetherian, and no pointwise-to-sheaf identification without flatness was used. The exact hypotheses of EGA IV 11.3.7 are satisfied at every step: the structural morphism is finitely presented, both modules are finitely presented, and the target is flat. \(\square\)

Apply the lemma to the universal source and the universal cone in the arrow stack. Rank and the specified Hilbert polynomial give the usual open-and-closed restrictions on the flat locus. Schürg et al., Proposition 2.1, then lifts the resulting classical open substack to an actual derived open substack. The proposition supplies this lift; it does not supply the flatness lemma, which was proved above.

This proof also establishes a fact used later: a perfect complex on \(X_S\) whose derived fibers are sheaves in degree zero is itself a flat sheaf. It is valid over nonreduced bases.

## 5. Perfection and equality with the full Quot functor

### 5.1 Relative and absolute perfection

Since \(Q\) is flat and finitely presented over \(S\), SGA 6, III 4.3.1 makes it relatively perfect of amplitude \([0,0]\). The smooth relative dimension-two bound in III 4.4 makes it perfect on \(X_S\) of amplitude contained in \([-2,0]\). In the exact sequence above, \(F\) is also \(S\)-flat. The triangle with the locally free \(V_S\) improves its absolute amplitude to \([-1,0]\).

One can check that improvement after tensoring with any module: negative cohomology of \(F\otimes^{\mathbf L}M\) is shifted negative cohomology of \(Q\otimes^{\mathbf L}M\), and degree-one cohomology vanishes because \(V_S\otimes M\to Q\otimes M\) is still surjective. Thus no unproved assertion about double duals commuting with a nonflat base change is needed.

The complex

\[
\mathbb T_S=R\pi_*R\mathcal Hom(F,Q)
\]

is perfect and commutes with arbitrary derived base change. Here SGA 6, III 4.8 applies because \(\pi\) is projective; its printed finiteness reservation is therefore satisfied. In IV 3.1.0, \(X_S\) and any new base are Tor-independent over \(S\), because \(X_S\to S\) is flat. The input complex is relatively perfect. These check the actual derived base-change hypotheses.

### 5.2 The classical arrow functor

For a classical test scheme \(S\), an arrow \(F\to V_S\) in the chosen locus has a sheaf source and a sheaf cone in degree zero. The long exact cohomology sequence therefore gives a monomorphism of sheaves and the displayed short exact sequence. Conversely, every flat finitely presented quotient gives such an arrow by §5.1.

An automorphism of the source preserving its injection into \(V_S\) is the identity. Higher negative Ext groups between these sheaves vanish. Consequently the classical groupoid is the discrete Quot functor, not a stack with an extra scalar stabilizer. This argument works on a nonreduced \(S\), since it uses an actual injection of sheaves, not its values at closed points.

### 5.3 Why FGA's test-base restriction causes no residual gap

The original FGA passage inspected is expressly formulated on locally noetherian test schemes. It would be inaccurate to cite it alone as a theorem on every ring.

For an arbitrary affine \(S=\operatorname{Spec}A\), write \(A\) as a filtered colimit of finitely generated \(\mathbb C\)-algebras. Finite-presentation sheaves, their morphisms and gluing data on the fixed projective \(X\) descend along a finite affine cover. EGA IV 11.2.6–11.2.7 permits the descended quotient to be chosen flat after increasing the stage. Surjectivity descends as well: its finitely presented cokernel becomes zero and therefore becomes zero at a sufficiently large stage. The given Hilbert polynomial is selected on the appropriate open-and-closed flat component. The FGA representing scheme then supplies the classifying morphism; uniqueness descends from the finite-presentation morphism data. These local statements glue on \(S\).

This is an extension argument using the printed EGA finite-presentation and flatness results. It is not a claim that the noetherian restriction is absent from FGA. The direct arbitrary-base construction in Section 9 does not need to route every rank-one family through a universal noetherian Quot scheme.

## 6. Actual determinant maps and their differentials

### 6.1 The target and its based version

Schürg et al., Definition 3.1, constructs the natural derived determinant morphism. Mapping out of \(X\) gives

\[
R\operatorname{Perf}(X)\longrightarrow R\operatorname{Pic}(X).
\]

Evaluation at \(o\) maps \(R\operatorname{Pic}(X)\) to \(B\mathbb G_m\). Its homotopy fiber at the trivial line is the based derived Picard stack, denoted \(\mathfrak P\). Twisting by the inverse of the evaluation line is a natural map into this fiber, with its canonical trivialization at \(o\). Perfectness permits the derived restriction \(Li_o^*\); Knudsen–Mumford's base-change and exact-sequence compatibilities ensure the formula commutes with arbitrary base change.

The tangent is

\[
P=\operatorname{fib}\{R\Gamma(O_X)[1]\to\mathbb C[1]\}
  =R\Gamma(I_o)[1].
\]

The unit \(\mathbb C\to R\Gamma(O_X)\) splits evaluation. Thus \(H^0(P)=H^1(O_X)\), \(H^1(P)=H^2(O_X)\), and no scalar automorphism remains in degree \(-1\). Over \(S\), use \(P\otimes O_S\). The classical truncation is the based Picard scheme: an automorphism of a line bundle trivial at \(o\) is trivial, because \(\pi_*O_{X_S}=O_S\). This equality follows from the same derived base change and \(H^0(O_X)=\mathbb C\).

### 6.2 The family trace calculation, not just a pointwise citation

The following argument is additional work in this audit. Proposition 3.2 of Schürg et al. is only cited for what it actually states, namely the complex-point formula.

For a family of perfect complexes \(E\), loop the moduli functor at \(E\). Its formal automorphisms at the identity are infinitesimal endomorphisms of \(E\). The proof of Toën–Vaquié Corollary 3.17 identifies this loop tangent by the endomorphism complex; the same calculation with coefficients in a base algebra and a square-zero module is relative over that base. It is a calculation of the functor on square-zero extensions, not an inference from all its geometric fibers.

Choose a strict perfect representative locally. On a vector-bundle term, an infinitesimal automorphism \(1+a\), with square-zero coefficients, has determinant \(1+\operatorname{tr}(a)\). On a complex, the alternating tensor product of determinant lines makes the infinitesimal character

\[
\operatorname{str}(a)=\sum_i(-1)^i\operatorname{tr}(a^i).
\]

The supertrace is a chain map: the trace of the graded commutator with the differential is zero. It is invariant under adding a contractible summand and under homotopy of the quasi-isomorphism used to compare resolutions. These are exactly the trace compatibilities in SGA 6, I 8.1.2 and 8.4–8.5, together with the determinant homotopy and base-change compatibilities in Knudsen–Mumford.

The calculation is valid with an arbitrary square-zero module, including its shifts in the derived test category: only total-degree-zero infinitesimal automorphisms are used, and the resulting linear operation is the same chain map \(R\mathcal Hom(E,E)\to O\) tensored with that module. The local operations glue by the just-checked comparison invariance. Applying \(R\pi_*\) gives the relative trace map. Equivalently, one can compute on a Čech resolution: alternating traces of the degree-zero transition corrections give the determinant transition correction, while commutators and changes of local lifts give coboundaries. This checks arbitrary coefficient modules, not just tangent vectors over \(\mathbb C\).

Unlooping shifts this relative map by one. Since derivations against all square-zero modules characterize the cotangent differential, the differential of the actual determinant morphism is the relative trace. This supplies the family statement that the printed pointwise proposition alone would not have supplied.

### 6.3 The arrow boundary and the quotient sign

The endomorphism complex of an arrow is the homotopy fiber of

\[
R\mathcal Hom(F,F)\oplus R\mathcal Hom(V,V)
\longrightarrow R\mathcal Hom(F,V).
\]

Shift by one and take the homotopy fiber fixing the target \(V\). The resulting tangent is

\[
\mathbb T_S\simeq
\operatorname{cofib}\{R\pi_*R\mathcal Hom(F,F)
              \to R\pi_*R\mathcal Hom(F,V)\}
\simeq R\pi_*R\mathcal Hom(F,Q).
\]

The derivative of the source-forgetting map is the canonical boundary

\[
\partial:R\pi_*R\mathcal Hom(F,Q)
\longrightarrow R\pi_*R\mathcal Hom(F,F)[1].
\]

Determinant additivity for \(F\to V\to Q\), with \(V\) fixed, gives the quotient sign. With that convention the actual based differential is

\[
d_o=-\operatorname{pr}_o\circ\operatorname{tr}\circ\partial:
\mathbb T_S\longrightarrow P\otimes O_S.
\]

Choosing the kernel determinant reverses the fixed sign and changes none of the fiber or surjectivity conclusions. The based projection is essential; omitting it would retain the scalar direction of the Picard stack.

## 7. The actual perfect obstruction morphism and its amplitude

Let \(\mathfrak Q\) be the derived arrow open and let

\[
\mathfrak B=\mathfrak Q\times^h_{\mathfrak P}\{D\}.
\]

By Sections 5–6 its classical truncation is the full ordinary determinant-fixed Quot scheme \(B\), including its nonreduced structure. The tangent restricted to \(B\) is the actual fiber

\[
\mathbb T_{\mathfrak B}|_B
=\operatorname{fib}\{\mathbb T_B\xrightarrow{d_o}P\otimes O_B\}.
\]

This complex is perfect by §5.1. For a geometric quotient, Serre duality gives

\[
\operatorname{Ext}^2(F,Q)
\cong\operatorname{Hom}(Q,F\otimes K_X)^*=0,
\]

because a torsion sheaf has no nonzero map to a torsion-free sheaf on the integral smooth surface. There are no negative Ext groups. The unrestricted arrow tangent therefore has amplitude \([0,1]\). The only new possible upper cohomology of the determinant fiber is

\[
H^2(\mathbb T_{\mathfrak B})
=\operatorname{coker}\{\operatorname{Ext}^1(F,Q)\to H^2(O_X)\}.
\]

### 7.1 The actual dual obstruction map

Serre duality and naturality of the boundary identify the dual of the displayed map with

\[
H^0(K_X)\longrightarrow\operatorname{Ext}^1(Q,F\otimes K_X),
\qquad s\longmapsto\partial(s\,\mathrm{id}_F),
\]

up to the fixed determinant sign. The trace pairing in SGA 6, I §8 is what makes the trace dual to scalar multiplication. This is a map calculation, not a dimension comparison.

Its kernel consists exactly of those \(s\) satisfying \(sQ=0\). Indeed, vanishing of the boundary means that \(s\,\mathrm{id}_F\) extends to \(a:V\to F\otimes K_X\). After composing with \(F\otimes K_X\hookrightarrow V\otimes K_X\), the difference from \(s\,\mathrm{id}_V\) factors through \(Q\). Such a map \(Q\to V\otimes K_X\) is zero, so the composite equals \(s\,\mathrm{id}_V\), which is equivalent to \(sQ=0\). Conversely, \(sQ=0\) gives this factorization and extension.

If \(Q\) is a quotient of a rank-\(r\) bundle and \(sQ=0\), localize at a prime divisor. The local ring is a DVR. If the vanishing order of \(s\) is \(m\), the localized \(Q\) is a quotient of \((A/(t^m))^r\), hence has length at most \(rm\). Consequently

\[
D_Q\le r\,\operatorname{div}(s)
\]

as effective divisor cycles. For nef \(K_X\), this implies \(K_XD_Q\le rK_X^2\). Therefore the strict inequality \(K_XD_Q>rK_X^2\) forces the obstruction-trace map to be onto.

For \(p_g=q=0\), \(P=0\). For the stated rank-two \(p_g=q=1\) case, the strict bound with \(r=2\) applies. Thus the determinant fiber has tangent amplitude \([0,1]\) in both cases. Perfect-complex amplitude is detected by residue-field fibers: locally cancel invertible end differentials in a finite-free representative and use Nakayama. This last step is valid on a nonreduced \(B\).

### 7.2 From this complex to a morphism into \(L_B\)

Toën–Vaquié supplies locally geometric stacks. The truncation assertion can be applied on their geometric open charts and then glued, since it is a statement about the natural global cotangent morphism. Alternatively, the classical scheme \(B\) is quasi-compact and has the same open topology as its derived extension; finitely many such charts cover it, giving a uniform geometric bound on the locus in question. No passage from a pointwise tangent formula to an unconstructed global obstruction morphism is being made.

Set \(E_B=j^*L_{\mathfrak B}\). The geometricity input and the actual truncation inclusion \(j:B\hookrightarrow\mathfrak B\) give

\[
E_B\longrightarrow L_B
\]

by Schürg et al., Proposition 1.2. Its cone has no cohomology in degrees at least \(-1\), so it is an isomorphism on \(H^0\) and a surjection on \(H^{-1}\). The preceding amplitude calculation makes \(E_B\) perfect in \([-1,0]\). These are the Behrend–Fantechi conditions on an actual obstruction morphism.

This argument uses Proposition 1.2 plus the checked amplitude. It does not quietly use the stronger hypothesis “derived Deligne–Mumford” from the differently stated Corollary 1.3 without verifying it.

### 7.3 Expected dimension

Let \(l_i=c_1(L_i)\), \(a=\int_X\operatorname{ch}_2(Q)=n+l_1D-D^2/2\). Riemann–Roch, applied to the perfect class \(F^\vee\otimes^{\mathbf L}Q\), gives

\[
\begin{aligned}
\chi(F,Q)
&=2a-(l_1+l_2-D)D-K_XD\\
&=2n+(l_1-l_2-K_X)D=v.
\end{aligned}
\]

Since \(\chi(P)=q-p_g=1-\chi(O_X)\), the determinant-fixed virtual dimension is

\[
v+\chi(O_X)-1.
\]

For \(\chi(O_X)=1\), including both cases at issue, this is exactly \(v\).

## 8. Global two-term representatives and equivariant embeddings

The original formulations being cited are not invoked on a hypothetical stack lacking global resolutions.

The FGA Quot scheme is projective. Its usual sufficiently positive-twist construction gives the natural morphism to a Grassmannian of quotients of \(H^0(V(m))\). FGA Lemma 3.3 supplies the immersion on the bounded family; properness makes it closed. This construction is natural in automorphisms of \(V\). Hence the torus action with weights \(+1,-1\) gives an equivariant closed immersion into a smooth Grassmannian. The determinant fiber is an invariant closed subscheme, so the same ambient embedding works for \(B\). The Plücker bundle restricts to an ample linearized line bundle.

SGA 6, II 2.2.8–2.2.9, gives a global bounded locally free representative for a perfect complex on a scheme with an ample family. Its amplitude assertion gives two terms when the amplitude is \([-1,0]\).

For completeness, the equivariant adaptation has an actual reason. If \(G\) is a coherent equivariant sheaf on the projective scheme, a sufficiently positive twist is globally generated. The evaluation surjection from \(H^0(G(m))\otimes O(-m)\) is equivariant; this finite-dimensional space is a torus representation. Iterating this construction gives the resolution in the equivariant category. Taking torus invariants is exact, so equivariant lifts are obtained whenever the ordinary resolution argument requires a lift. Perfection and the amplitude bound make the final kernel locally free. Thus a global equivariant two-term representative exists.

The determinant, arrow, boundary, trace, and truncation maps were all constructed naturally, and so define an equivariant morphism in the derived category. Graber–Pandharipande formulate their obstruction theory using just such a derived-category morphism. Their simplifying choice of an actual map of two-term complexes can also be made using the enough-locally-free construction they state on p. 4; the equivariant argument above supplies the corresponding setting here.

These observations discharge the global-resolution and equivariant-embedding conditions relevant to their Proposition 1 and to the cited virtual-class constructions. They are applicability checks specific to projective Quot schemes, not a blanket claim about every derived moduli stack.

## 9. Rank-one determinant/minor construction over arbitrary bases

Let \(L\to Q\) be a flat finitely presented fiberwise torsion quotient on \(X_S\), and \(F\) its kernel. The construction below is local on \(S\) and is canonical on overlaps; no noetherian assumption on \(S\) is imposed.

### 9.1 The canonical cofactor morphism

By §5.1, \(F\) has locally a two-term finite-free presentation

\[
0\longrightarrow A\xrightarrow{u}B\longrightarrow F\longrightarrow0,
\qquad\operatorname{rk}B=\operatorname{rk}A+1.
\]

Write \(r=\operatorname{rk}A\), and \(\lambda=\det B\otimes(\det A)^{-1}\). The morphism

\[
B\longrightarrow\lambda,\qquad
b\longmapsto(u(a_1)\wedge\cdots\wedge u(a_r)\wedge b)
                      \otimes(a_1\wedge\cdots\wedge a_r)^{-1}
\]

annihilates \(u(A)\), and therefore descends to \(F\to\lambda\). Use this displayed convention consistently; any initial choice of a different wedge-order convention changes a single harmless overall sign.

This is more than a fiberwise double-dual prescription. Basis changes transform the exterior powers and the determinant line by exactly the same determinant factors. Adding an identity presentation \(C\xrightarrow{1}C\) leaves the map unchanged under the determinant trivialization of that contractible summand. Any two finite-projective resolutions admit comparison maps; their mapping cylinders are related by split contractible summands locally. Homotopic comparison maps differ on the middle term by a map through \(A\), which the displayed cofactor map annihilates. The determinant identification is itself unchanged by a homotopy, by Knudsen–Mumford Proposition 2. These checks show that the cofactor maps glue to the canonical map

\[
\eta_F:F\longrightarrow\det(F).
\]

All operations are exterior powers of finite locally free modules and the comparison is canonical. Pulling back a presentation remains exact because \(F\) is \(S\)-flat. Thus the construction commutes with arbitrary base change. The cofactor lemma and these comparison checks are supplied here; they are not falsely attributed as a printed theorem in Knudsen–Mumford.

### 9.2 Injection, finite flat residual scheme

On each geometric fiber, \(F_s\) is rank-one torsion-free on the integral smooth surface. The cofactor map is generically an isomorphism and hence is injective. At codimension-one points, \(F_s\) is free over a DVR; a split presentation shows that the cofactor map is an isomorphism there. Its cokernel is therefore zero-dimensional.

Apply EGA IV 11.3.7 to \(F\to\det(F)\). The target is \(S\)-flat and both modules are finitely presented. It follows that the map is injective on \(X_S\), with an \(S\)-flat finitely presented cokernel. Twisting by \(\det(F)^{-1}\) gives an ideal \(I_Z\subset O_{X_S}\) and an \(S\)-flat \(O_Z\). The support is proper over \(S\) and has finite fibers. Stacks Tag 02LS makes the resulting morphism finite. Finite presentation and flatness give finite locally free pushforward by Tag 00NX. Hence \(Z\to S\) is finite flat, and

\[
F=\det(F)\,I_Z.
\]

### 9.3 The Ext vanishings without extending a noetherian duality theorem

We need the actual sheaf equalities

\[
\mathcal Hom(O_Z,O_{X_S})=0,
\qquad
\mathcal Ext^1(O_Z,O_{X_S})=0.
\]

The inspected smooth-proper duality lemma, Stacks Tag 0BRT, explicitly assumes a noetherian base. The following direct proof avoids removing that hypothesis.

Because \(O_Z\) is flat and finitely presented over \(S\), it is perfect on the smooth relative surface, by SGA 6, III 4.3.1 and 4.4. Its derived dual commutes with base change. Over any geometric fiber, a finite-length module on a regular local surface has Ext into the local ring only in degree two: a residue field has its two-parameter Koszul resolution, and a finite-length filtration plus the long exact Ext sequence proves the assertion for every finite-length module.

It follows that

\[
R\mathcal Hom(O_Z,O_{X_S})[2]
\]

is a perfect complex whose derived fibers are sheaves in degree zero. Section 4, applied locally (and hence at every point), makes it an \(S\)-flat sheaf in degree zero. Therefore the required degree-zero and degree-one Ext sheaves vanish over the arbitrary base. This proves precisely the part of relative duality needed here, using verified flatness and perfection inputs.

### 9.4 Recovering the Cartier divisor and proving uniqueness

Apply sheaf Hom into \(O_{X_S}\) to \(0\to I_Z\to O_{X_S}\to O_Z\to0\). The two vanishings identify

\[
O_{X_S}\xrightarrow{\sim}\mathcal Hom(I_Z,O_{X_S}).
\]

After tensoring by the appropriate line bundles, restriction therefore gives a canonical isomorphism

\[
\mathcal Hom(\det(F),L)\xrightarrow{\sim}\mathcal Hom(F,L).
\]

The original injection \(F\hookrightarrow L\) extends uniquely to a line-bundle morphism \(\det(F)\to L\). It is nonzero on each integral fiber, so it is fiberwise injective. A second application of EGA IV 11.3.7 makes it injective on \(X_S\), with flat cokernel. Its defining section is a nonzerodivisor and defines a relative effective Cartier divisor \(C\). Consequently

\[
\det(F)=L(-C),\qquad F=L(-C)I_Z.
\]

The determinant, cofactor ideal, and unique extension show uniqueness. Arbitrary pullback preserves the flat short exact sequences and the cofactor map; the unique extension pulls back to the unique extension. Hence \(C\), \(Z\), and the factorization commute with arbitrary base change.

This conclusion identifies the classical functor. It does not identify an arrow-Quot obstruction theory with the smooth obstruction theory of a Hilbert scheme or a divisor space.

## 10. The torus-fixed obstruction morphism

Let \(\mathbb G_m\) act on \(V\) with weights \(+1,-1\). A fixed quotient over any classical base has a canonically invariant kernel inside \(V_S\). A diagonalizable-group action is a grading, and taking a fixed weight is exact over every base. Since the ambient bundle has only these two weights, the kernel and quotient decompose

\[
F=F_1\oplus F_2,\qquad Q=Q_1\oplus Q_2.
\]

The summands are flat because they are direct summands of flat modules. This proves the fixed-functor decomposition even on nonreduced bases. It is not an inference from fixed closed points.

There is an actual direct-sum morphism of derived arrow moduli. Determinant additivity makes it a morphism from the derived determinant-fixed rank-one pair

\[
\mathfrak F=\{(Q_1,Q_2):\delta_1(Q_1)+\delta_2(Q_2)=D\}^{h}
\longrightarrow\mathfrak B.
\]

Its classical truncation is the fixed component just identified. Its tangent is

\[
\operatorname{fib}\{\mathbb T_1\oplus\mathbb T_2\to P\},
\qquad\mathbb T_i=R\pi_*R\mathcal Hom(F_i,Q_i).
\]

The differential of direct sum identifies this with the invariant tangent summand of \(\mathfrak B\). The other two summands are

\[
R\pi_*R\mathcal Hom(F_1,Q_2)\quad(\text{weight }-2),
\qquad
R\pi_*R\mathcal Hom(F_2,Q_1)\quad(\text{weight }+2).
\]

The determinant target has weight zero, so the moving summands map to zero. At a fixed rank-one factor, tensoring the rank-zero perfect quotient with its torus character changes its determinant by that character raised to virtual rank zero. Rigidification also removes any line pulled back from the parameter base. Thus there is no hidden character in the based target. The vanishing follows from equivariance of the actual differential.

Let \(i:F\hookrightarrow B\) denote the classical fixed inclusion. Graber–Pandharipande Proposition 1 constructs the fixed obstruction morphism as

\[
(Li^*E_B)^{\mathbb G_m}
\longrightarrow (Li^*L_B)^{\mathbb G_m}
\longrightarrow L_F.
\]

Its proof uses exact invariants and the ambient fixed embedding to prove the required cohomological conditions. Section 8 checked those hypotheses here. Naturality of truncation for the direct-sum derived morphism gives a commuting cotangent square. The differential identification above identifies its source with \((Li^*E_B)^{\mathbb G_m}\), and the resulting morphism to \(L_F\) is exactly the displayed composition. This establishes compatibility of the actual obstruction morphisms.

No equality \((Li^*L_B)^{\mathbb G_m}=L_F\) is asserted. No equality of virtual ranks or \(K\)-classes is used as a replacement for this commuting diagram. A stronger equivalence between \(\mathfrak F\) and an entire derived fixed-point functor was not source-verified and is not required for this argument.

## 11. The relative determinant square and virtual pullback

Assume now \(p_g=q=1\), \(K_X\) ample, and \(D=3K_X\). On each fixed component write \(D=D_a+D_b\). Since \(K_X^2>0\), at least one index \(a\) satisfies

\[
K_XD_a>K_X^2.
\]

Choose this index componentwise. The degrees are locally constant, so this is a componentwise choice of theories, not an ill-defined varying choice inside a family.

Let \(\mathfrak Q_i\) be the unrestricted rank-one derived arrow moduli, and \(\delta_i:\mathfrak Q_i\to\mathfrak P\) their based determinant morphisms. There is an actual homotopy Cartesian square

\[
\begin{array}{ccc}
\mathfrak F&\longrightarrow&\mathfrak Q_a\\
\downarrow&&\downarrow\delta_a\\
\mathfrak Q_b&\xrightarrow{\ D-\delta_b\ }&\mathfrak P.
\end{array}
\]

Therefore the projection \(\mathfrak F\to\mathfrak Q_b\) has relative tangent

\[
\mathbb T_f=\operatorname{fib}\{\mathbb T_a\to P\}.
\]

The rank-one annihilator calculation in §7.1, with the strict \(K_XD_a>K_X^2\) bound, gives amplitude \([0,1]\). There is an actual transitivity triangle

\[
\mathbb T_f\longrightarrow\mathbb T_{\mathfrak F}
\longrightarrow f^*\mathbb T_{\mathfrak Q_b}
\longrightarrow\mathbb T_f[1].
\]

Dualizing and restricting to the classical truncations gives the triangle

\[
f^*E_b\longrightarrow E_F\longrightarrow E_{F/Q_b}\longrightarrow f^*E_b[1]
\]

and a morphism to the classical cotangent transitivity triangle. The morphism of triangles comes from the actual derived square and truncations, as in Schürg et al., §1.2. It is not constructed by choosing complexes with the same ranks.

For clarity, the relative obstruction condition does not require the base derived scheme to be underived. The cones of the two absolute truncation maps lie in degrees at most \(-2\). Their derived pullbacks have the same upper bound. The cone of the relative map, obtained from the morphism of transitivity triangles, also has that upper bound. Thus the relative map is an isomorphism in degree zero and a surjection in degree \(-1\). The amplitude just checked makes it a relative perfect obstruction theory.

This is Manolache's compatible triple. Every classical morphism here is a morphism of schemes, hence DM-type. The schemes admit stratifications by global quotients, with trivial groups already sufficient. The ultimate base is \(\operatorname{Spec}\mathbb C\), of pure dimension zero. The vector-bundle-stack and cone construction is available from the checked perfect obstruction theories. These are precisely the relevant hypotheses of Definition 4.5 and Corollary 4.9 in the inspected version.

Consequently

\[
[F]^{\mathrm{vir}}=f^![Q_b]^{\mathrm{vir}}.
\]

The right-hand virtual class is the class from the unrestricted rank-one **arrow Quot** theory \(E_b\). A classical isomorphism to a Hilbert/divisor product does not authorize replacing it with a different obstruction theory.

## 12. Negative controls retained and rechecked

| Control | Result and reason |
|---|---|
| Set-theoretic determinant fixing | Rejected. A nontrivial infinitesimal Picard deformation over dual numbers can have the same geometric fiber determinant. The classical homotopy fiber fixes the actual map to the Picard scheme. |
| Underived restriction at \(o\) | Rejected. If the quotient meets \(o\), underived restriction loses Tor. The determinant construction requires \(Li_o^*Q\). |
| Threshold equality | It is not a uniform substitute for the strict inequality. If \(\Sigma=\operatorname{div}(s)\), then \(Q=V|_\Sigma\) has divisor cycle \(2K_X\) and is killed by \(s\), so the trace obstruction map can fail to be onto at equality. |
| Support inside a canonical divisor | Insufficient. \(L|_{2\Sigma}\) is set-theoretically supported in \(\Sigma\) but multiplication by its defining section need not vanish. The proof uses the actual annihilator \(sQ=0\). |
| The dual-number ideal \((x^2,xy-\epsilon)\) | It is not an allowed counterexample to rank-one factorization: the quotient fails base flatness. The EGA step cannot be applied without that hypothesis. |
| Classical Hilbert identification versus obstruction theory | Distinct. For \(O_X\to k_p\), the arrow tangent has tangent dimension two and a one-dimensional obstruction space. The classical \(X^{[1]}=X\) is smooth. Thus a classical scheme isomorphism does not identify the two obstruction theories. |
| Invariant ambient cotangent versus fixed cotangent | Distinct. For \(\operatorname{Spec}\mathbb C[x,y]/(xy)\) with weights \(+1,-1\), the invariant restricted cotangent retains the weight-zero relation in degree \(-1\), whereas the reduced fixed point has zero cotangent complex. The canonical morphism used in §10 is still defined. |
| Pointwise trace equality | Insufficient on its own over a nonreduced base. A map multiplied by a nilpotent can vanish on every geometric fiber. Section 6 computes the natural differential on arbitrary square-zero coefficient modules. |
| Global resolution omitted | Not permitted in the printed original formulations used here. Projectivity, the ample linearization, and the equivariant construction in §8 supply the missing hypotheses. |
| Arbitrary-base duality by deleting “noetherian” | Not permitted. Section 9 uses an explicit fiberwise-Koszul and flat-perfect-complex argument for the needed Ext vanishings. |
| Relative virtual identity from ranks | Insufficient. Section 11 supplies the homotopy square, the actual transitivity triangle, and its morphism to the classical cotangent triangle. |

The earlier universality negative controls and the unsuccessful main-theorem routes remain in their frozen files. They are neither replaced nor retroactively validated by this audit.

## 13. What remains imported, and what remains unclaimed

The targeted applicability issues have been resolved in the scope stated in Section 3, by the opened theorems plus the explicit local arguments in Sections 4–11. In particular, no additional flatness hypothesis on the classical test base itself, no reduction of that base, and no unmentioned smoothness of the Quot scheme is used.

This is still a mathematical proof using substantive foundations. The whole geometricity theorem of Toën–Vaquié, the foundations of derived mapping stacks and cotangent transitivity, all antecedents of the determinant construction, the construction and independence of intrinsic normal cones, and all antecedents of duality and Riemann–Roch were not re-proved from axioms. The exact needed formulations and the applicability checks are distinguished above. Reading the printed proof of a theorem that cites an antecedent is not represented as a personal verification of every antecedent.

The full derived fixed-point-functor identification is not asserted. The required fixed obstruction morphism and moving complex do not depend on it. If a later use requires that stronger functorial equivalence, it needs its own precise statement and verification.

Nothing in this audit establishes the missing cycle-theoretic step of the main surface theorem. The strict main attempt remains unsuccessful. Later source exposure cannot change that historical result.

## 14. Reproduction and bounded-reading policy

The accompanying script `ch03_blind_surface_primary_read_repro.py` has an explicit source allowlist and SHA-256 checks. It does not search project proofs. PDF downloads, HTML snapshots, extractions, OCR files, renders, and its execution journal remain outside `TOME_II_B`, in `tmp_sources/blind_surface_obstruction_primary_audit` or the already existing external source paths. Attached original LaTeX is read in place.

Examples, run from the workspace root:

```bash
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py TV2007 --pages 36,45-47,54
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py STV2011v4 --pages 7-9,14-15
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py BF1996v1 --pages 34,37-38
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py GP1997v2 --pages 4-7,9-10
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py Manolache2008v2 --pages 28-32
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py EGAIV11 --lines 647-704,832-897,1702-1776
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py SGA6 --lines 3574-3698,4121-4185,6079-6207,6237-6287,6975-7040
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py SGA6 --lines 172-215,1610-1668,12445-12495
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py FGA221 --lines 460-660
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py FGA221erratum --lines 1-52
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py KM1976 --ocr-pages 4-11
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py KM1976 --render 6
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py KM1976 --render 7
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py Stacks_0FVV --html-articles
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py Stacks_02LS --html-articles
python TOME_II_B/code/ch03_blind_surface_primary_read_repro.py Stacks_00NX --html-articles
```

The OCR batch originally produced pages1–14; the bounded reading was the material recorded in the source matrix, not a claim to have read every OCR page. Formulas on printed pp. 24–25 were additionally checked against the scans. OCR is a reading aid, not an authoritative alteration of the source.

The journal records execution, extraction and display. It expressly does not turn extraction into an automatic substantive-reading claim. The JSON audit receipt separately records actual reading scope. If a future HTTP response has different bytes, the script fails instead of silently substituting a new version. The Stacks snapshots are dated byte versions; no unrecorded repository commit is claimed.

## 15. References

Behrend, K., & Fantechi, B. (1996). *The intrinsic normal cone* (arXiv:alg-geom/9601010v1). https://arxiv.org/pdf/alg-geom/9601010v1

Berthelot, P., Grothendieck, A., & Illusie, L. (Eds.). (1971). *Théorie des intersections et théorème de Riemann–Roch (SGA 6)* (Lecture Notes in Mathematics, Vol. 225). Springer. https://doi.org/10.1007/BFb0066283

Graber, T., & Pandharipande, R. (1997). *Localization of virtual classes* (arXiv:alg-geom/9708001v2). https://arxiv.org/pdf/alg-geom/9708001v2

Grothendieck, A. (1961). *Techniques de construction et théorèmes d'existence en géométrie algébrique IV: Les schémas de Hilbert* (Séminaire Bourbaki, Exposé221). https://www.numdam.org/item/SB_1960-1961__6__249_0/

Grothendieck, A., & Dieudonné, J. (1966). *Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, troisième partie*. Publications Mathématiques de l'IHÉS, 28, 5–255. https://numdam.org/item/PMIHES_1966__28__5_0/

Knudsen, F. F., & Mumford, D. (1976). The projectivity of the moduli space of stable curves I: Preliminaries on “det” and “Div.” *Mathematica Scandinavica, 39*, 19–55. https://journals.msp.org/mscand/article/download/2000/1999/2031

Manolache, C. (2011). *Virtual pull-backs* (arXiv:0805.2065v2, August 9 revision). https://arxiv.org/pdf/0805.2065v2

Schürg, T., Toën, B., & Vezzosi, G. (2011). *Derived algebraic geometry, determinants of perfect complexes, and applications to obstruction theories for maps and complexes* (arXiv:1102.1150v4). https://arxiv.org/pdf/1102.1150v4

The Stacks Project Authors. (2026). *The Stacks Project*, Tags 00NX, 02JO, 02LS, 0AX2, 0B6S, 0BRT, 0FVV, and 0G81. Retrieved December 5, 2026, from https://stacks.math.columbia.edu/

Toën, B., & Vaquié, M. (2007). Moduli of objects in dg-categories. *Annales scientifiques de l'École Normale Supérieure, 40*(3), 387–444. https://www.numdam.org/item/ASENS_2007_4_40_3_387_0.pdf

