# Bounded primary checks of the four-dimensional concordance inputs

Read on 4 December 2026 while completing the concordance section. These checks supplement, rather than retrospectively expand, the previously recorded reading scope. Earlier v2 notes named the following works as dependencies; their indicated proof passages had not then been read. The parent reader confirmed that no shared reading covered these particular arguments.

## Gabai–Gay–Hartman–Krushkal–Powell

Primary text: source/library/arXiv_2311.11196/pseudo-isotopy-AAM.tex. Read introduction lines 187–270, proof roadmap 303–315, all mathematical text of §§2–4 (322–667), and all §5 (676–747). Figure commands and their captions were read as part of these passages; the separate graphical files were not visually inspected. The bounded check does not claim reading §6's second topological proof or §7's complete analysis of the failed replacement criterion.

The published work is *Pseudo-isotopies of simply connected 4-manifolds*, Forum of Mathematics, Pi 14, e9 (2026), DOI 10.1017/fmp.2026.10026. The introduction separates three statements:

1. Theorem 1.1 makes a **given smooth pseudo-isotopy** of a compact simply connected smooth four-manifold isotopic to the identity after sufficiently many product \(S^2\times S^2\) stabilizations. It fixes the bottom and spatial side.
2. Theorem 1.3 is \(\pi_4(\mathrm{TOP}(4)/O(4))=0\). The text recalls Quinn's deduction from the stable theorem and identifies this as the missing step in Freedman–Quinn 8.7A, the five-connectivity of the rank-four stabilization. The full separate smoothing-theoretic deduction in Quinn was not re-read here.
3. Theorem 1.5 makes a given TOP pseudo-isotopy of **every compact simply connected topological four-manifold**, including those with boundary, TOP isotopic to the identity relative to bottom and spatial side. No stabilization occurs in this statement.

An isotopy of the upper endpoint alone is insufficient for the stable statement and hence for the cited deduction of Theorem 1.3. The authors explicitly distinguish Gabai's endpoint theorem and Perron's topological method from the stable pseudo-isotopy theorem.

The repaired stable proof begins with a family of generalized Morse functions whose Cerf graphic has nested index-\(2/3\) eyes, no handle slides, and fixed ascending spheres \(A_i\). Finger discs \(V_k^{ij}\) and Whitney discs \(W_l^{ij}\) encode the moving descending spheres \(B_j\). Quinn's valid remaining step closes an innermost eye after stabilization when its boundary arcs satisfy the arc condition and every \(V^{11}\)-\(W^{11}\) interior intersection number vanishes. The invalid replacement criterion is bypassed.

Whitney spheres near the finger discs are framed and embedded. Tubing consecutive ones gives spheres \(T_l\) algebraically dual to the \(W_l^{11}\). If \(J_{kp}=-V_k^{11}\cdot W_p^{11}\), tubing \(V_k^{11}\) into \(J_{kp}\) copies of \(T_p\) creates \(\widetilde V_k^{11}\) with
\[
\widetilde V_k^{11}\cdot W_l^{11}
=V_k^{11}\cdot W_l^{11}-\sum_p(V_k^{11}\cdot W_p^{11})\delta_{pl}=0.
\]
The disjointness argument uses neighborhoods of the old finger discs and the boundary arc condition. Extra product sphere summands supply geometric duals, not merely algebraic ones.

Insert a cancelling Whitney–finger pair guided by \(\widehat V\), splitting the motion \(V\cdot W\) into \(V\cdot\underline{\widehat V}\) and \(\widehat V\cdot W\). The second factor has vanishing intersections and loses its innermost eye. In the first factor all other moves cancel identically; no same-index trajectories allow the innermost eye to be moved outward and all other eyes removed. The remaining finger/Whitney boundary circles must be changed to arcs. Framed sum squares perform this change. Stabilization provides mutually disjoint geometric dual spheres to the squares and Whitney discs, so tubing removes their intersections and the squares' self-intersections without changing the necessary disjointness from \(A,B,V\). Quinn's valid final step then removes the last eye. Induction completes the proof.

For Theorem 1.5, §5 supplies an alternative deduction using Perron's theorem. First join distinct boundary components by disjoint arcs; homotopy implies isotopy for these arcs in dimension four, allowing the pseudo-isotopy to be fixed near their product traces. Removing the neighborhoods reduces to connected boundary. Boyer's classification gives a collar, finitely many two-handles, and a contractible cap. The decomposition lemma replaces the cap by a contained topological four-ball: double the contractible cap to a homotopy four-sphere, embed a second copy into an interior ball, and use Boyer's classification to identify the two complements. Intersection/linking data and the boundary spin invariant are unchanged by attaching the contractible pieces. Perron's cocore argument then fixes the two-handles, leaving support in the four-ball product. The Alexander coning contraction finishes. Perron's cocore lemma and Boyer's classification remain named prior inputs; their original complete proofs are not claimed as read.

**Use in POST:** rank-four connectivity is cited with this bounded scope in the sphere computation; Theorem 1.5, including its boundary version, is the operative input converting a supported block realization to an ordinary loop trace.

## Orson–Powell–Randal-Williams

Primary supplied text: source/library/arXiv_2507.16984/smoothing_pseudo_isotopies.tex. Read §2 (456–582), the complete smoothing equivalence theorem and proof at 785–812, and all §5 through its conclusion (966–1410), in bounded nontruncated batches. This includes the structure-set interpretation, normal-invariant compatibility, the Taylor–Williams splitting calculation, and the final Bockstein realization. It does not claim reading the later stable realization construction or every smoothing foundation in §3.

The needed theorem is the **printed Theorem 2.3(D)**. The source's internal label ends in C, but its enumeration explicitly advances the counter to print D. The hypothesis is orientability and vanishing of the \(H_2(\pi;\mathbb Z_{(2)})\) assembly summand. The theorem display uses a superscript \(s\); Definition 5.8 and the actual proof specify the **quadratic** summand \(I_2\). The chapter states that exact operative map and records the notation discrepancy.

The invariant is attached to a TOP pseudo-isotopy whose upper map is smooth, modulo a further block pseudo-isotopy with smooth upper face. Its group \(Q(X)\) is the component group of the homotopy fibre of the block smooth-to-TOP comparison. A block loop maps into \(Q(X)\). The invariant is the relative Kirby–Siebenmann obstruction on the six-manifold \(X\times I^2\), with its boundary smoothing altered on the last face; duality makes it an element of \(H_2(X;\mathbb F_2)\).

The surgery construction uses the six-dimensional simple structure set. The connecting homomorphism sends its representative to a block loop; the normal invariant's universal Kirby–Siebenmann image agrees with the pseudo-isotopy invariant. The proof checks this by a relative \(s\)-cobordism trivialization, homotopy of the two inverse markings as maps of pairs, and additivity of the tangent/normal Kirby–Siebenmann class.

After two-localization, Ranicki–Sullivan duality and the Taylor–Williams splitting identify the relevant normal-invariant group with
\[
H_0(X;\mathbb F_2)\oplus H_2(X;\mathbb Z_{(2)})
\oplus H_4(X;\mathbb F_2).
\]
The universal obstruction is \(\operatorname{red}_2(l_4^q)+k_2^2\). The proof determines both coefficients from the five-stage Postnikov invariant of \(G/\mathrm{PL}\); a zero coefficient would give either the wrong \(\pi_3\) or an impossible splitting of the nonzero operation \(\delta\operatorname{Sq}^2\). For \(Y=X\times I^2\), the quotient \(Y/\partial Y\) is a double suspension. Its positive-degree cup products vanish. The ordinary and \(L\)-theory dualities differ by characteristic-class terms, but the degree-four coordinate is unchanged. Consequently the homology-valued obstruction is exactly
\[
\Psi(a,b,c)=\operatorname{red}_2(b).
\]
If \(\delta u=0\), the coefficient exact sequence supplies \(u'\in H_2(X;\mathbb Z_{(2)})\) reducing to \(u\). The normal invariant corresponding to \((0,u',0)\) has surgery obstruction \(I_2(t_*u')=0\). Surgery exactness gives a two-local structure representative; multiplication by an odd denominator gives an integral representative without changing its mod-two invariant. The connecting map gives the required block loop.

The smoothing equivalence theorem uses that the cylinder has dimension five and the extra smoothing concordance dimension six. A zero obstruction extends the boundary smoothing; relative concordance-implies-isotopy then supplies an isotopy \(G_t\) with \(G_1^*\sigma=F^*\sigma\). Hence \(F G_1^{-1}\) is smooth with the required boundary values. This is a fixed-boundary statement and is stronger than merely changing the upper map.

**Source formula qualifications.** The general displayed \(\Phi\) formula near line 1304 places its cohomological Bockstein term in the second coordinate, although the module identity immediately below places \(\delta^*(r\wedge k)\) in \(m^*l^q\), the integral coordinate. The written pullback characteristic classes in the proof of \(\Psi\) also use relative groups where the unit and characteristic classes belong to absolute cohomology. These are display/typing issues in the supplied text. The dimension-six specialization required here is checked directly: the Bockstein correction has degree at least eight and cannot affect it, and \(\ell_1\) only corrects degree six. Thus the needed middle-coordinate formula and the \((0,u',0)\) argument do not depend on either erroneous general placement. A separate endpoint formula in the smoothing proof writes \(f_1f_0\) after precomposing by \(f_0^{-1}\); the resulting endpoint is \(f_1f_0^{-1}\). The present use starts at the identity, so that slip is inoperative.

These are source-reading clarifications, **not claims of new mathematical results or priority**. They are retained in the check record and the precise proof is written using the well-typed specialization.
