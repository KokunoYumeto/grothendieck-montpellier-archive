# Checked findings in the written chapter

These are corrected statements and explicit realizations of earlier material. The topological mechanisms and the author's own marginal corrections are credited to their human sources. No priority claim is made. Page numbers are obtained from the compiled auxiliary files and shown by the corresponding references in the PDF.

| Label | Status and exact result | Human basis and limit |
|---|---|---|
| `lem:sieve-cover-nerve` | Proved: categorical and simplicial sieve-cover pushouts, with a CW homotopy-pushout realization. | Grothendieck's cover setup; Thomason's nerve-cover method; Hatcher Proposition 0.16 and Section 4.G. |
| `prop:forward-sieve-gluing` | Proved: forward cube and opposite-edge gluing for \(W_\infty\). | Hatcher's Whitehead and gluing theorems. |
| `lem:finite-acyclic-noncontractible-nerve` | Proved: \(35\) objects, \(159\) morphisms, a connected acyclic nerve with nontrivial fundamental group, and a \(249\)-object face poset. | Hatcher Example 2.38; finite assembly already reported by prior AI material and reconstructed here. |
| `prop:finite-failure-reverse-excision` | Proved: contractible pieces and union with noncontractible intersection; full XII \(W(7)\) and \(W(7\mathrm{bis})\) fail for \(W_\infty\). | Hatcher Section 4.2 Exercises 8–9, realized as a finite categorical cover; exact scope of Grothendieck XII Theorem 2 visually verified. |
| `cor:sieve-equivalence-nonaspherical-comma` | Proved: a sieve weak equivalence with a one-object complement and a nonaspherical comma category. | The conditional XII criterion retains its explicit extra axiom; the unqualified converse fails. |
| `prop:homological-reverse-excision` | Proved: the full cube and opposite-edge assertions hold for \(W_R\). | Normalized-chain Mayer–Vietoris, valid also for empty pieces and for the zero ring. |
| `prop:corrected-axiom-dependencies` | Known source implications, explicitly checked, with proved \(W_\infty\) status distinctions. | Grothendieck XVI Proposition 3.1. The accessibility part of XVI Theorem 5.4 is separate and is not refuted. |
| `prop:reverse-excision-dwyer` | Proved: reverse failure can occur in a finite-poset pushout whose four edges are Dwyer maps. | Thomason Proposition 4.2; its forward preservation theorem is fully respected. |
| `prop:four-object-sphere` | Known source correction, proved explicitly: \(BZ\cong S^2\), with no retraction to the parallel-arrow circle. | Grothendieck's own correction in the appendix, scan 346. |
| `cor:four-object-integral-chains` | Proved: ranks \((4,6,4)\), differential ranks \((3,3)\), and Smith diagonal \((1,1,1,0)\). | Direct boundary matrix of the author's finite category. |
| `prop:six-object-pushout` | Proved: the categorical pushout has \(6\) objects and \(20\) arrows, and classifying space \(S^3\). | Grothendieck's fork-square construction, with the pushout and suspension calculation made explicit. |
| `prop:grid-boundary-noncofibration` | Proved: the boundary of the explicit \(25\)-object grid does not preserve weak equivalences by pushout. | Grothendieck's construction and Thomason Corollary 4.4. A separate direct nerve proof also checks the transfer. |
| `cor:corner-comma-categories` | Proved: the five comma categories have sizes \((2,2,1,1,1)\) and specified initial objects. | Exact corner adjoints in the source construction. |
| `lem:total-asphericity-final-targets` | Proved: XII totality is equivalent to asphericity of every ordinary-final target. | Grothendieck XII Definition 1 and its connected-component factorization. |
| `prop:terminal-total-asphericity` | Known source result, proved explicitly for representable presheaves and terminal-object categories. | Grothendieck XII Proposition 9(a), with the Yoneda argument. |
| `prop:fork-final-presheaf` | Proved: the fork is ordinary final in \(Z\), its representable-span pushout is terminal, and its exceptional comma category is a circle. | Grothendieck appendix scan 347 and the component formula. |
| `prop:fork-total-asphericity-failure` | Proved: the union/retraction assertion fails for \(W_\infty\) and every nonzero \(W_R\). | The author's withdrawn claim; the homology case retains the full excision premise. |
| `prop:kan-monomorphism-failure` | Proved: ordinary left Kan extension identifies two distinct elements and fails the required intersection. | The failure already noted by Grothendieck on manuscript p.99, with the exact pointwise calculation supplied. |

The 20 inherited open questions remain separate. The reverse-excision counterexample does not settle the reversible-localizer classification, arbitrary bare-derivator enhancement, or infinite-fibre strict-bifibration existence problems.

## Homotopy Kan extensions

Eight checked statements form Chapter2. Groth's Proposition1.26 is proved with only Der2 and Der3; the unused Der1 hypothesis is accounted for. The explicit empty-corner square distinguishes mate orientations. All eight labels, exact human credits and scoped EID matches are in the provenance and inventory. No novelty is claimed.


## Checkpoint02 update

Chapter2 expands the canonical-map proofs for adjunctions, comma exactness and fibration base change; the equivalence uses Der2 and Der3. Chapter3 establishes support and equivariant obstructions even for proper classes of allowed intervals, the total simplicial classification, and an integral-homology obstruction under both \(TC_{\rm cell}\) and \(TC_{\rm lift}\). These statements have no priority claim. Full proofs and exact credits are in the chapters and PROVENANCE.tsv.

## Admitted checkpoint04 additions — 2026-12-10T03:48:25.885330+00:00

The current PDFs print the free-bifibration groupoid comparison and two countercontrols in Propositions4.10–4.12; the sphere-nullity separator, finite RP2 model, stable discrepancy and operation theorem in5.17–5.23; and the two exact historical span comparisons in5.24–5.25. Proposition2.8 now includes both Kan failures with stable coefficients. These are distinct from the unresolved general existence and zero-finite-stable-part questions. Exact source and review records accompany every statement.

## Admitted checkpoint05 scope — 2026-12-10T04:34:03.489271+00:00

The numbered additions are Theorem2.9, Statements3.24–3.27, Proposition4.13 and Statements5.26–5.33. They cover coherent recollement, proper-class detector/size boundaries, cone contraction, reversible minima and operations, bounded enlargement, countable primary sphere-null enlargement and explicit GEM suspension bounds. The eleven corollaries in RESULTS_REGISTRY.tsv are consequences of these methods at their complete original scopes. No new priority claim follows from this consolidation.

## Checkpoint 06 printed additions — 2026-12-10T05:20:05.767035+00:00

- 2.10 — The two universal strict base-change formulas (`thm:smooth-proper-universal-base-change`), p. 24.
- 2.11 — The left projection formula (`prop:smooth-left-projection-formula`), p. 25.
- 2.12 — The internal formula needs its hypothesis (`prop:internal-projection-counterexample`), p. 26.
- 2.13 — The right projection formula and its restrictions (`prop:right-projection-formula-restrictions`), p. 26.
- 2.14 — Internal Hom and exchange by adjunction (`prop:internal-hom-and-exchange-mates`), p. 27.
- 2.15 — Indexing opposition and coefficient opposition (`prop:opposition-and-kan-directions`), p. 28.
- 2.16 — Finite ordinal adjunctions and their stable continuation (`thm:ordinal-adjoint-strings`), p. 29.
- 2.17 — Unpointed fracture and the pointedness boundary (`thm:unpointed-fracture`), p. 32.
- 4.14 — Higher connecting maps for equivalent transports (`prop:equivalence-transport-obstruction`), p. 77.
- 4.15 — The sphere-base obstruction (`cor:rectangular-equivalence-transport-obstruction`), p. 78.
- 4.16 — The free rectangular-band transports are not equivalences (`prop:free-rectangle-nonequivalent-transports`), p. 78.
- 5.34 — Nullification on the stable localizing class (`prop:primary-spectral-nullification-truncation`), p. 105.
- 5.35 — Successive infinite-loop generators (`prop:primary-infinite-loop-chain`), p. 106.
- 5.36 — Zero stable class and a nonzero class without finite spectra (`cor:zero-stable-class-and-finite-free-example`), p. 108.
- 5.37 — Reconstruction from the zero space (`lem:connective-spectrum-from-zero-space`), p. 109.
- 5.38 — No sufficiently connected infinite-loop null witness (`prop:no-primary-infinite-loop-null-witness`), p. 110.

The actual original-status changes are recorded in REPORT.md. These counts imply no novelty or priority claim.

## Checkpoint 07 printed additions — 2026-12-10T06:07:06.225421+00:00

- 2.18 — Ordered categories and a skeleton qualification (`prop:editorial-ordered-categories`), p. 34.
- 2.19 — The indices of the opposite prederivator (`prop:editorial-opposite-indices`), p. 35.
- 2.20 — Restriction preserves both sorts of Kan extension (`prop:editorial-restriction-exactness`), p. 36.
- 4.17 — Precomposition with an adjoint pair (`lem:comma-precomposition-adjunction`), p. 81.
- 4.18 — The ordinary free total category as a homotopy fibre (`prop:free-adjoint-homotopy-fibre`), p. 81.
- 4.19 — Extension of degree-two cocycles (`prop:free-adjoint-cocycle-extension`), p. 84.
- 4.20 — Degree two for the rectangular band (`cor:rectangular-free-adjoint-pi-two`), p. 85.
- 5.39 — Desuspending the test on sufficiently connected H-spaces (`prop:hspace-desuspends-nullification-test`), p. 118.
- 5.40 — A size bound for countable nullification data (`lem:countable-nullification-continuum-bound`), p. 118.
- 5.41 — Finite-loop normal forms for strictness tests (`prop:finite-loop-primary-chain-tests`), p. 119.
- 5.42 — A primary loop of an H-space with finitely generated cohomology (`prop:primary-loop-h-finite-postnikov`), p. 121.
- 5.43 — Finite generation excludes the sufficiently connected null witness (`cor:finite-generation-excludes-primary-null-witness`), p. 122.

The actual original-status changes are recorded in REPORT.md. These counts imply no novelty or priority claim.

## Restored two-connectivity addition after checkpoint 08

The admitted v2 packet has been reconstructed from its surviving exact source. The section title is **Connectivity of the ordinary free total**. The expected numbering, determined by insertion immediately after Corollary 4.20, is:

- 4.21 — Passage to the homotopy category (`lem:homotopy-category-two-connected`), a known connectivity statement with an explicit bar argument.
- 4.22 — Two-connectivity of the ordinary free total (`prop:ordinary-free-total-two-connected`), giving a three-connected free-adjoint comparison.

The degree-three cokernel in Corollary 4.20 is zero. Injectivity in degree three and the higher comparison remain open. This is restoration of previously admitted work, not a new original-status decision or new qualifying progress movement. Page numbers and the reconstructed production build remain to be verified. The old PDFs retain their checkpoint 07 content until rebuilt.

## Chapter II editorial verification — 2026-12-10T08:12:32.817709+00:00

The exact answers II.1 and II.2 have complete routine proofs in the verification registry. We confirm the human edition’s functor-letter correction and limit-membership correction, together with the essential contravariance of the coefficients. The first-page comma arrow conflicts with the later proof; the discrepancy is recorded in READING_FLAGS.tsv without a claim about an unseen autograph.

## Finite Moore retracts through iterated loops and covers — 2026-12-10T08:25:59.295390+00:00

Lemma 5.46 carries a stabilization section through loops and connected covers. Proposition 5.47 gives the precise increased-exponent odd-primary finite retract from Amelotte–Cohen–Luo. Proposition 5.48 extends the stable-class conclusion to every prime and every positive finite loop number, and exhibits a pointed Moore retract after the prescribed suspension. Full proofs, human source loci, the pre-exposure independent reconstruction and its subsequent comparison are retained. This excludes the specified family from a zero-finite-part witness; it does not solve the general existence question.

## Action tests, exactness and the filteredness question — 2026-12-10T09:11:17.015058+00:00

- Proposition 1.19 [prop:total-comprehensive-factorization] — known, cited. The component description gives the final and discrete-fibration factors and their unique comparison, in the dual of the corrected Street–Walters theorem. Kelly1982Enriched: Theorem 4.67 and §4.7 pp. 70, 73–75; corrected component argument, dualized. Original Street–Walters paper not directly consulted. GrothendieckDerivateursIIEdition: Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23.

- Lemma 1.20 [lem:total-filtered-final-image] — known, cited. The image of a filtered domain under an ordinary final functor is filtered, by the finite zigzag criterion for equality. SGA4IAction: Exposé I, Lemma 2.8.1, Proposition 2.8, Corollaries 2.9–2.10 and Proposition 8.1.3(b).

- Proposition 1.21 [prop:total-action-collage] — proved. The cone attached by the action projection gives the actual homotopy pushout, including the empty action and the variance of the new arrows. GrothendieckDerivateursIIEdition: Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23. Hatcher2002: Proposition 0.16 and §4.G, CW gluing; Theorem 4.32, pp. 366–367, Hurewicz.

- Corollary 1.22 [cor:total-action-suspension] — proved. The mapping cone reduces to an unreduced suspension under the stated hypotheses; this tests every connected action component with integral or nonzero ring coefficients. Hatcher2002: Proposition 0.16 and §4.G, CW gluing; Theorem 4.32, pp. 366–367, Hurewicz. GrothendieckDerivateursXII: Chapter XII, cote 157-3, scans 139–144; final-target formulation.

- Lemma 1.23 [lem:total-action-inheritance] — proved. Disjoint unions over fibres turn actions on an action component back into actions on the base, with an isomorphism of the element categories. Quillen1973: §1, Proposition 1 and Theorem A, covering actions and comma comparison. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A.

- Lemma 1.24 [lem:total-action-cyclic-covers] — proved. A cyclic subgroup of the fundamental group gives another connected action; first homology detects the subgroup even when the original abelianization vanishes. Quillen1973: §1, Proposition 1 and Theorem A, covering actions and comma comparison. Hatcher2002: Proposition 0.16 and §4.G, CW gluing; Theorem 4.32, pp. 366–367, Hurewicz.

- Lemma 1.25 [lem:total-homological-final-comparison] — proved. The homological variant of Quillen's comparison gives an isomorphism below \(d\) and surjectivity in degree \(d\), by both a cone filtration and the edge map. Quillen1973: §1, Proposition 1 and Theorem A, covering actions and comma comparison. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A.

- Theorem 1.26 [thm:total-homology-action-criterion] — proved. The nonzero commutative coefficient criterion requires both a nonempty connected base and acyclicity of every covariant action component. GrothendieckDerivateursIIEdition: Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23. GrothendieckDerivateursXII: Chapter XII, cote 157-3, scans 139–144; final-target formulation. Quillen1973: §1, Proposition 1 and Theorem A, covering actions and comma comparison. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A.

- Theorem 1.27 [thm:total-integral-action-criterion] — proved. Integral and weak totality coincide with the two connected action tests. Inheritance gives totality of each individual action component. GrothendieckDerivateursIIEdition: Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23. GrothendieckDerivateursXII: Chapter XII, cote 157-3, scans 139–144; final-target formulation. Quillen1973: §1, Proposition 1 and Theorem A, covering actions and comma comparison. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A. Hatcher2002: Proposition 0.16 and §4.G, CW gluing; Theorem 4.32, pp. 366–367, Hurewicz.

- Corollary 1.28 [cor:total-simplicial-colimits] — proved. For a nonempty connected base the simplicial replacement comparison is tested degreewise on discrete actions. Objectwise weak equivalences are also preserved under the stated hypothesis. GrothendieckDerivateursXII: Chapter XII, cote 157-3, scans 139–144; final-target formulation. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A.

- Corollary 1.29 [cor:total-module-exact-sufficient] — proved. Exact module colimits kill positive derived colimits of the free action module; the bar resolution gives the same conclusion by dimension shifting. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A. SGA4IAction: Exposé I, Lemma 2.8.1, Proposition 2.8, Corollaries 2.9–2.10 and Proposition 8.1.3(b).

- Proposition 1.30 [prop:total-integral-exact-sufficient] — proved. The component criterion gives weak totality from exact integral colimits on a nonempty connected base; extension along the action projection also proves inherited exactness. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A. Quillen1973: §1, Proposition 1 and Theorem A, covering actions and comma comparison.

- Counterexample 1.31 [ex:total-disconnected-exact] — proved. Two discrete points and the empty category have exact abelian colimits. Their degree-zero augmentations disprove unrestricted totality. Michel Hua, Counterexample 73.4, gives the related presheaf example. GrothendieckDerivateursIIEdition: Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23. SGA4IAction: Exposé I, Lemma 2.8.1, Proposition 2.8, Corollaries 2.9–2.10 and Proposition 8.1.3(b).

- Theorem 1.32 [thm:total-affine-exactness] — proved. We extend the integral affine argument to every nonzero commutative unital ring, including disconnected bases. Kernels and explicit finite relations give two equalizer constructions. Isbell1968Exact: §1 pp. 569–571, integral finite-family equalization; not the general coefficient statement. Mitchell1973Oberwolfach: Abstract pp. 9–10, integral affine criterion and ordered injections; attribution to the joint work with Isbell. SGA4IAction: Exposé I, Lemma 2.8.1, Proposition 2.8, Corollaries 2.9–2.10 and Proposition 8.1.3(b). AKR1981Action: §§A.4–A.5 p. 370, quasi-filteredness and the Isbell–Mitchell example.

- Proposition 1.33 [prop:total-parallel-pair-homology] — proved. For the action quotient of a representable by a parallel pair, the first group is the quotient by the augmentation ideal of equalizers. The second group is the kernel on the colimit of relations. WeibelKBook: IV.3.5–3.7, chapter pp. 28–30, simplicial replacement and the bisimplicial proof of Theorem A. Isbell1968Exact: §1 pp. 569–571, integral finite-family equalization; not the general coefficient statement.

- Lemma 1.34 [lem:total-directed-affine] — proved. Vanishing of first homology alone gives successors, commutative squares and individual integral affine equalizers. Compare the common-target obstruction of Michel Hua, Theorem 73.5(1), with opposite variance. AKR1981Action: §§A.4–A.5 p. 370, quasi-filteredness and the Isbell–Mitchell example. SGA4IAction: Exposé I, Lemma 2.8.1, Proposition 2.8, Corollaries 2.9–2.10 and Proposition 8.1.3(b). Isbell1968Exact: §1 pp. 569–571, integral finite-family equalization; not the general coefficient statement. Hatcher2002: Proposition 0.16 and §4.G, CW gluing; Theorem 4.32, pp. 366–367, Hurewicz.

- Lemma 1.35 [lem:total-coordinate-interpolation] — known, cited. Coordinate interpolation is the graded coordinate-ideal specialization of the distributive-lattice congruence theorem. The two explicit constructions preserve homogeneous degree. MaszczykCRT: §3 Corollary 5, diagram (38), distributive-lattice interpolation.

- Lemma 1.36 [lem:total-ordinal-affine-cones] — proved. Two integral recurrences construct simultaneous cones for increasing injections with target \([2^{n+1}-2]\). This is an explicit bound, with no assertion of optimality. MaszczykCRT: §3 Corollary 5, diagram (38), distributive-lattice interpolation. Isbell1968Exact: §1 pp. 569–571, integral finite-family equalization; not the general coefficient statement. Mitchell1973Oberwolfach: Abstract pp. 9–10, integral affine criterion and ordered injections; attribution to the joint work with Isbell.

- Theorem 1.37 [thm:total-ordered-injections] — proved. The Isbell–Mitchell category has exact colimits but is not filtered. We deduce totality and compute all three components of the marked-point cospans, excluding siftedness. Isbell1968Exact: §1 pp. 569–571, integral finite-family equalization; not the general coefficient statement. Mitchell1973Oberwolfach: Abstract pp. 9–10, integral affine criterion and ordered injections; attribution to the joint work with Isbell. AKR1981Action: §§A.4–A.5 p. 370, quasi-filteredness and the Isbell–Mitchell example. GrothendieckDerivateursIIEdition: Chapter II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23.

## Strict bifibrations — 2026-12-10T09:43:19.684884+00:00

- Lemma 4.23 [lem:seven-element-sphere] — known, cited. Sweeney computes the three-sphere by a projective resolution. The indexing and sign conversion give exactly this seven-element monoid. Definition 2.3 and discussion p. 4; Example 8.2 pp. 13–14. First version only. Lemma, pp. 33–34, rectangular band with identity. Theorem 4.32 and Corollary 4.33, pp. 366–368, Hurewicz and homology criterion.

- Theorem 4.24 [thm:seven-bifibration-section] — proved. Eight simplices forced by cartesian and cocartesian division give a section up to homotopy on each component over \(C_3\). Definition 2.3 and discussion p. 4; Example 8.2 pp. 13–14. First version only. Theorem 4.32 and Corollary 4.33, pp. 366–368, Hurewicz and homology criterion.

- Lemma 4.25 [lem:rectangular-secondary] — proved. The explicit primitive for \(\omega\smile\omega\) gives a natural secondary class independent of the chosen primitive for the pullback of \(\omega\). Lemma, pp. 33–34, rectangular band with identity.

- Theorem 4.26 [thm:rectangular-no-bifibration] — proved. Over the five-element band with identity the two lifting properties force either a nonzero class of degree two or an integral period of one in degree three. No total is weakly contractible. Lemma, pp. 33–34, rectangular band with identity. Theorem 1.3 p. 8 and proof pp. 11–13, only for the alternative finite-dimensional obstruction. §1, proof of Theorem A p. 95 and Theorem B with corollary pp. 96–97, opposite formulation.

- Lemma 4.27 [lem:strict-total-invariant] — known, cited. Grothendieck gives the equivalence tests and base change for \(W_\infty\); the homotopy colimit formula follows from the theorem of Thomason. We include the comma calculation for arbitrary maps. Chapter XI, Theorems 1 and 2, Montpellier 157-3, ms. 127 and 131, scans 40 and 44, edition pp. 1 and 4. Total/fibre and base-change statements. Chapter XII, Montpellier 157-3, scans 102–104, ms. 51–53, Theorem 3, Definition 4 and \(W(4\mathrm a)\). §1, proof of Theorem A p. 95 and Theorem B with corollary pp. 96–97, opposite formulation. IV.3.6.1(i), diagonal comparison. Theorem 26.8 and Corollary 26.9, pp. 59–63, alternative proof.

- Theorem 4.28 [thm:strict-local-system-negative] — proved. The path systems on both finite bases answer Grothendieck negatively: essential surjectivity fails after fibrewise localization, even with \(W(4\mathrm a)\). The obstruction persists for coherent diagrams. Chapter VI, Montpellier 157-2, ms. 186, scan 240, archive footer 239, strict presentation question. Chapter XI, Theorems 1 and 2, Montpellier 157-3, ms. 127 and 131, scans 40 and 44, edition pp. 1 and 4. Total/fibre and base-change statements. Definition 2.3 and discussion p. 4; Example 8.2 pp. 13–14. First version only. Lemma, pp. 33–34, rectangular band with identity. §1, proof of Theorem A p. 95 and Theorem B with corollary pp. 96–97, opposite formulation. IV.3.6.1(i), diagonal comparison. Proposition 4.2.8, pp. 109–110, simplicial path fibration. Appendix A.2.7, Kan model structure, right properness. Theorem 26.8 and Corollary 26.9, pp. 59–63, alternative proof.

## Projection of the forced sphere — 2026-12-10T09:53:14.534295+00:00

- Lemma 4.29 [lem:strict-central-hopf] — proved. The central projection realizes the Hopf map. Inserting a central arrow into a bounding chain fixes the integral orientation. Lemma pp. 33–34, rectangular band with identity.; Theorem B and corollary pp. 96–97 for the central comparison.; Theorem 3.2 p. 195; Theorems 4.5 p. 346, 4.32 p. 366; Examples 4.45 pp. 377–378 and 4.51 p. 380; Theorem 4.57 pp. 393–394 and 402.

- Theorem 4.30 [thm:strict-rectangular-hopf] — proved. Every component over the five-element base carries a sphere projecting by a Hopf generator. It is a homotopy retract if the degree-two class dies on that component. Lemma pp. 33–34, rectangular band with identity.; Theorem B and corollary pp. 96–97 for the central comparison.; Theorem 3.2 p. 195; Theorems 4.5 p. 346, 4.32 p. 366; Examples 4.45 pp. 377–378 and 4.51 p. 380; Theorem 4.57 pp. 393–394 and 402.; Version 3, §§1.2, 1.5, 1.7 pp. 9–10, 14 and 18; Theorem 1.17 pp. 20–21.

- Proposition 4.31 [prop:strict-free-finite-homs] — proved. Counting unary derivations bounds each free hom set by \(5\cdot10^{|A|+|B|}\); every vertical endomorphism has zero central coordinate. Version 3, §§1.2, 1.5, 1.7 pp. 9–10, 14 and 18; Theorem 1.17 pp. 20–21.

- Corollary 4.32 [cor:strict-free-comparison] — proved. For both sphere monoids the free-adjoint comparison kills every homotopy group from degree three on. Its target has zero third homotopy group. Lemma pp. 33–34, rectangular band with identity.; Definition 2.3 p. 4, Example 8.2 pp. 13–14.; Version 3, §§1.2, 1.5, 1.7 pp. 9–10, 14 and 18; Theorem 1.17 pp. 20–21.; Theorem 3.2 p. 195; Theorems 4.5 p. 346, 4.32 p. 366; Examples 4.45 pp. 377–378 and 4.51 p. 380; Theorem 4.57 pp. 393–394 and 402.

- Corollary 4.33 [cor:strict-free-products] — proved. Each ordinary free total splits up to homotopy as a three-sphere times a loop space. Only the sphere factor is needed to describe the projection to the base. Lemma pp. 33–34, rectangular band with identity.; Definition 2.3 p. 4, Example 8.2 pp. 13–14.; Version 3, §§1.2, 1.5, 1.7 pp. 9–10, 14 and 18; Theorem 1.17 pp. 20–21.; Theorem 3.2 p. 195; Theorems 4.5 p. 346, 4.32 p. 366; Examples 4.45 pp. 377–378 and 4.51 p. 380; Theorem 4.57 pp. 393–394 and 402.

## Size of tests and existence of transports — 2026-12-10T10:34:55.395442+00:00

- Lemma 4.34 [lem:bounded-patches-type] — proved. The category of nonempty contractible patches recovers the value even before Kan replacement. Theorem A p. 93; Theorem B and its corollary pp. 96–97.; IV.3.6.1(i), diagonal comparison.

- Proposition 4.35 [prop:bounded-patches-representation] — proved. A category of at most \(2^\lambda\) arrows represents maps to a Kan complex of size at most \(\lambda\) on tests with at most \(\lambda\) arrows. IV.3.6.1(i), diagonal comparison.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.; Theorem 2.2 p. 215; Proposition 3.4 and Theorem 3.5 pp. 219–220.

- Proposition 4.36 [prop:raptis-bounded-representation] — known, cited. Raptis supplies the enlarged class of cofibrant categories. The five-object cylinder identifies the induced comparison with zigzags of transformations. Theorem 2.2 p. 215; Proposition 3.4 and Theorem 3.5 pp. 219–220.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.

- Corollary 4.37 [cor:bounded-patches-filtration] — proved. The inclusions at all cardinal bounds present the global functor as a filtered colimit in a larger universe. IV.3.6.1(i), diagonal comparison.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.

- Proposition 4.38 [prop:patch-integration] — proved. Integrating patches gives cocartesian transport. A trivial Kan fibration on each edge gives the other lifts by pullback. Theorem A p. 93; Theorem B and its corollary pp. 96–97.; IV.3.6.1(i), diagonal comparison.

- Counterexample 4.39 [ex:patch-no-adjoint] — proved. A missed vertex in an equivalence of contractible Kan complexes prevents both adjoints to patch transport. Theorem A p. 93; Theorem B and its corollary pp. 96–97.

- Lemma 4.40 [lem:patch-reversal] — proved. Two strict reversals of transport admit natural comparisons by factoring the legs of spans or by subdividing all spans. Theorem 26.8 and Corollary 26.9, pp. 59–63.; IV.3.6.1(i), diagonal comparison.

- Theorem 4.41 [thm:patch-mono-epi] — proved. Every locally constant system admits an ordinary bifibration on a base of monomorphisms or of epimorphisms, in particular on any poset. Appendix A.2.7 on properness and Proposition A.2.8.2, pp. 830–832 on diagram structures.; Theorem A p. 93; Theorem B and its corollary pp. 96–97.; IV.3.6.1(i), diagonal comparison.; Theorem 26.8 and Corollary 26.9, pp. 59–63.

- Proposition 4.42 [prop:patch-one-type-values] — proved. Truncation of the values at degree one allows groupoid fibres, with functorial comparison on strict models. Theorem A p. 93; Theorem B and its corollary pp. 96–97.; IV.3.6.1(i), diagonal comparison.

- Proposition 4.43 [prop:patch-one-type-base] — known, cited. Over a base of homotopy type truncated at degree one, strict isomorphisms of categories suffice for all transports. Theorem A p. 93; Theorem B and its corollary pp. 96–97.; IV.3.6.1(i), diagonal comparison.; Theorem 26.8 and Corollary 26.9, pp. 59–63.

- Proposition 4.44 [prop:finite-test-filtered] — proved. On finite tests all targets admit filtered presentations by finite categories, by a finite integral of a diagram with four vertices or by two cylinders. Theorem 26.8 and Corollary 26.9, pp. 59–63.; IV.3.6.1(i), diagonal comparison.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.

- Theorem 4.45 [thm:finite-test-sequential] — proved. A sequential presentation exists exactly for countable values on finite tests, equivalently for a countable locally finite representative there. Theorem 26.8 and Corollary 26.9, pp. 59–63.; IV.3.6.1(i), diagonal comparison.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.

- Lemma 4.46 [lem:patch-torus] — proved. For each nonzero higher homotopy group, torus restrictions distinguish the images of an arbitrarily large family of parallel arrows. Theorem 4.32 and Corollary 4.33 pp. 366–368; Theorem 4.57 pp. 393–394; §4.3, sequences (2) and (3), pp. 398–399.

- Theorem 4.47 [thm:patch-size] — proved. A small colimit of representables suffices globally precisely for \(1\)-types. Higher homotopy also prevents a finite representative on finite tests. Theorem 4.32 and Corollary 4.33 pp. 366–368; Theorem 4.57 pp. 393–394; §4.3, sequences (2) and (3), pp. 398–399.; IV.3.6.1(i), diagonal comparison.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.

- Corollary 4.48 [cor:patch-two-examples] — proved. On finite tests \(K(\mathbb Z/2,2)\) admits a countable locally finite representative, although no finite one works. Theorem 4.32 and Corollary 4.33 pp. 366–368; Theorem 4.57 pp. 393–394; §4.3, sequences (2) and (3), pp. 398–399.; 1984, §4 closing example p. 323; 2002, unnumbered lemma pp. 33–34.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp. 12–13.

- Proposition 4.49 [prop:small-base-types] — proved. The first monoid base with higher homotopy is unique in order five. We compare the two counting conventions and certify all proper corner reductions. Theorem A p. 93; Theorem B and its corollary pp. 96–97.; Version 1: Theorem 7.3 and Lemma 7.4 p. 11. Version 2: Theorem 2.7 and Corollary 2.8 p. 7, §4 p. 15 and Table 3 p. 27.; 1984, §4 closing example p. 323; 2002, unnumbered lemma pp. 33–34.; Appendix A.3, Table A.18 p. 140.

## Word cycles and countability — 2026-12-10T11:08:01.980244+00:00

- Lemma 4.50 [lem:word-table] — proved. Assigning the extra letters row and column zero gives a common multiplication law with trivial universal group. Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.; Lemma pp. 33–34, the four-element band with identity adjoined.

- Lemma 4.51 [lem:word-monoid-ring] — proved. Two complementary idempotents separate the integral monoid ring into a split quotient and a cube-zero ideal. Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.

- Proposition 4.52 [prop:word-monoid-resolution] — proved. A word-indexed resolution gives free integral homology of rank \(r^{n-2}\) in degree \(n\geq2\). Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.

- Proposition 4.53 [prop:word-sweeney-periodic] — proved. The integral kernels in Sweeney’s six-element resolution persist over arbitrary commutative coefficient rings. Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.

- Proposition 4.54 [prop:word-branching] — proved. Before cancellation each parent receives \(r\) successor blocks and the tensor differential has exactly \(r\) unit invariant factors per parent. Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.

- Lemma 4.55 [lem:word-monoid-duals] — proved. Chronological bar cycles and their dual indicator functions give primitive integral bases. Theorem 3.2 p. 195; Theorem 4.32 and Corollary 4.33 pp. 366–368.; Simplicial Methods §14.23, Tags 019A, 0FKI and 019C.

- Theorem 4.56 [thm:word-monoid-wedge] — proved. Every word gives an explicit sphere, and the wedge of the maps is an equivalence. Examples 5.2 and 5.3, pp. 16–17, multiplication and the integral resolutions.; Lemma pp. 33–34, the four-element band with identity adjoined.; Theorem 3.2 p. 195; Theorem 4.32 and Corollary 4.33 pp. 366–368.; Height p. 154 and Theorem A p. 155; proof §4 pp. 157–162.; Simplicial Methods §14.23, Tags 019A, 0FKI and 019C.

- Proposition 4.57 [prop:word-monoid-auxiliary] — proved. The band retract splits, phantom maps vanish, and the first rational syzygy for one letter is the other simple module. Lemma pp. 33–34, the four-element band with identity adjoined.; Proposition 4A.2 p. 422 and Proposition A.1 p. 520.

- Proposition 4.58 [prop:word-monoid-karoubi] — proved. Splitting the band idempotent gives a two-object category with the same homotopy type. Theorem A, p. 93, applied to the inclusion of the original object.

- Proposition 4.59 [prop:word-monoid-cohomology] — proved. The word classes have zero positive products and zero triple Massey products, with integral primitives. §4.L pp. 489–490, the two naturality rules and Bockstein.; Theorem 3.2 p. 195; Theorem 4.32 and Corollary 4.33 pp. 366–368.

- Proposition 4.60 [prop:word-domination] — proved. Finite domination controls mapping classes, and an \(n\)-type sees only the \((n+1)\)-skeleton. Theorems 2C.1, 2C.5 pp. 177, 182; §4.1 Exercises 20, 22 p. 359.; Proposition 4A.2 p. 422 and Proposition A.1 p. 520.

- Proposition 4.61 [prop:words-return-degree] — proved. Nonvanishing return degrees in infinitely many dimensions detect continuum many free classes into the three-sphere. Proposition 0.16 p. 15; Theorem 4.8 p. 349; Examples 4.44–4.45 pp. 377–378; Proposition 4.48 p. 379; Theorem 4.57 p. 393.

- Proposition 4.62 [prop:words-orbits] — proved. The support of a family of higher homotopy classes survives every free change of basepoint. Proposition 4A.2 p. 422 and Proposition A.1 p. 520.; Example 1.18 pp. 29–30 and Theorem 1.28 p. 40.

- Theorem 4.63 [thm:word-target-groups] — proved. For targets with countable fundamental groups, a single test detects countability on every finite category. Theorems 2C.1, 2C.5 pp. 177, 182; §4.1 Exercises 20, 22 p. 359.; Proposition 4A.2 p. 422 and Proposition A.1 p. 520.

- Corollary 4.64 [cor:word-target-list] — proved. Spheres above dimension one and the complex projective plane give continuum many values on the same test. Example 1.18 pp. 29–30 and Theorem 1.28 p. 40.; Proposition 0.16 p. 15; Theorem 4.8 p. 349; Examples 4.44–4.45 pp. 377–378; Proposition 4.48 p. 379; Theorem 4.57 p. 393.; Theorems 2C.1, 2C.5 pp. 177, 182; §4.1 Exercises 20, 22 p. 359.

- Lemma 4.65 [lem:words-five-arrows] — proved. Through five arrows only the rectangular band with adjoined unit has more than one class into the two-sphere. Theorem A p. 39, read with correction pp. 605–609.; Lemma pp. 33–34, the four-element band with identity adjoined.; Theorem 2.7 and Corollary 2.8 p. 7, §4 p. 15.

- Theorem 4.66 [thm:word-least-counterexample] — proved. Six arrows are necessary and sufficient for uncountably many maps to the two-sphere, precluding sequential presentation. Example 1.18 pp. 29–30 and Theorem 1.28 p. 40.; Theorem A p. 39, read with correction pp. 605–609.; Lemma pp. 33–34, the four-element band with identity adjoined.

## Free classes and bounded restrictions — 2026-12-10T11:24:59.950263+00:00

- Theorem 4.67 [thm:word-finite-envelope] — proved. One finite simply connected source suffices for all free classes acting trivially on fundamental groups when integral homology is finite in extent and finitely generated. Hatcher 4.40 p. 374, 4.73 p. 417 and 4C.1 pp. 429–430; Quillen plus property, Weibel IV Theorem 1.5(2) and Lemma 1.6 p. 5.; Propositions 1.33 and 1.39 pp. 61, 71; Example 4.46 p. 378; Propositions 4.22 and 4.66 pp. 357, 408.; Theorem 3 p. 163, proof §3 pp. 183–187.

- Theorem 4.68 [thm:word-countable-model] — proved. Countability on all finite categories is equivalent to a countable model on finite CW tests with separately truncated components. Theorems 2C.1 and 2C.5 pp. 177 and 182; Proposition A.1 p. 520.; Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.

- Lemma 4.69 [lem:word-anchor] — proved. Finite generation on either side of each matched pair of components suffices for free tests to detect weak equivalences. MathOverflow answer 55428, item (2), 14 February 2011.; Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.

- Proposition 4.70 [prop:free-compact] — proved. A two-arrow category already violates compactness, although the fundamental groups of finite-category nerves are finitely presented. Theorems 2C.1 and 2C.5 pp. 177 and 182; Proposition A.1 p. 520.; Theorem 3.19 p. 220, real projective space.

- Proposition 4.71 [prop:free-permutation] — proved. Finite supports and parity correction identify all finitely generated source tests for two infinite finitary alternating groups. Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.; arXiv:1910.04141v3, Theorem 2.1 and proof, pp. 4–5.

- Theorem 4.72 [thm:free-permutation-failure] — proved. The two set-valued restrictions fail conservativity, faithfulness and fullness. Montpellier 157-2, Chapter V, manuscript pp. 51–52, scans 053–054.; arXiv:1910.04141v3, Theorem 2.1 and proof, pp. 4–5.; Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.

- Theorem 4.73 [thm:free-no-set] — known, cited. Arlin and Christensen prove that no small set of unpointed tests jointly reflects isomorphisms. arXiv:1910.04141v3, Theorem 2.1 and proof, pp. 4–5.

- Theorem 4.74 [thm:split-finite-representative] — proved. Finite representatives correspond precisely to finite unions of classifying spaces of finite groups. Proposition 1B.9 p. 90, Propositions 4A.1–2 pp. 421–422.; MathOverflow comment 315895 on 122643 and answer 122693; related finiteness and groupoid tests.

- Theorem 4.75 [thm:compact-flat] — proved. Products and one lifting condition on parallel pairs characterize invariant restrictions on bounded categories. Theorem 26.8 and Corollary 26.9, pp. 59–63.; Remark 4.22.4, Tag 05PW.

- Theorem 4.76 [thm:compact-invariant-ind] — proved. Localization identifies the bounded restrictions above the finite domain and gives the enlarged-universe equivalence. Corollary 1.2.6 p. 11 and Theorem 1.2.10(ii) p. 13; Theorem 3.6.7 pp. 98–99 for the geometric argument.; Theorem 26.8 and Corollary 26.9, pp. 59–63.; Remark 4.22.4, Tag 05PW.

- Proposition 4.77 [prop:compact-uniform] — proved. A common finite bound on all stages forces a constant finite presentation with the same bound. Remark 4.22.4, Tag 05PW.

- Proposition 4.78 [prop:split-bounded-tests] — proved. For stage bound \(\mu\), invariance below \(\kappa\) forces global ind-groupoid completion exactly when \(\mu^+<\kappa\). Brown §3 pp. 144–148; Henry Construction 4.2, Proposition 4.4, Lemma 4.6 pp. 11–14.; Corollary 1.2.6 p. 11 and Theorem 1.2.10(ii) p. 13; Theorem 3.6.7 pp. 98–99 for the geometric argument.; Remark 4.22.4, Tag 05PW.

## Coherent tests — 2026-12-10T13:02:34.312912+00:00

- Theorem 4.79 [thm:height-freyd] — known, cited. No small family of set-valued tests is faithful even on simply connected CW types of dimension at most four. Reprint, pp. 1, 3–5, 7, 9.

- Proposition 4.80 [prop:height-telescope] — proved. The degree-two telescope has a class of infinite order invisible on finite-category nerves. Its finite stages are not jointly epic. Propositions 1B.9 p. 90, A.1 p. 520; Examples 3F.7, 3F.9 and Theorem 3F.8 pp. 314–315, Theorem 4.57 p. 393.

- Proposition 4.81 [prop:height-dense] — proved. Both families are dense for space-valued tests. Only finite CW types among these two families give the indicated Ind-completion. Corollary 5.3.4.15, Remark 5.3.4.16, p. 329; Proposition 5.3.5.11 p. 333; Lemma 5.1.5.2 p. 263 and Corollary 5.1.5.8 p. 265.; Propositions 1B.9 p. 90, A.1 p. 520; Examples 3F.7, 3F.9 and Theorem 3F.8 pp. 314–315, Theorem 4.57 p. 393.

- Theorem 4.82 [thm:height-reflect] — known, cited. Spheres already reflect equivalences with fundamental groupoid values. Theorem 4.3, p. 12.

- Proposition 4.83 [prop:height-top] — proved. The missing class can be in the highest retained homotopy group, not only above it. Corollary 5.3.4.15, Remark 5.3.4.16, p. 329; Proposition 5.3.5.11 p. 333; Lemma 5.1.5.2 p. 263 and Corollary 5.1.5.8 p. 265.; Propositions 1B.9 p. 90, A.1 p. 520; Examples 3F.7, 3F.9 and Theorem 3F.8 pp. 314–315, Theorem 4.57 p. 393.

- Theorem 4.84 [thm:height-cardinal] — proved. Each successor cardinal of cells costs one further degree in the guaranteed finite CW comparison range. Theorem 4.2.4.1 & Proposition 4.2.4.4 pp. 212–213, A.2.8.2 & A.2.8.7 pp. 654, 656–657; Theorem 2.1 pp. 1–2.; Propositions 1B.9 p. 90, A.1 p. 520; Examples 3F.7, 3F.9 and Theorem 3F.8 pp. 314–315, Theorem 4.57 p. 393.

- Theorem 4.85 [thm:height-sharp] — proved. Twisted rational classes give sharp source cardinalities for failure of injectivity and surjectivity in every retained degree on finite CW tests. Corollary 6.10(2), p. 21 with p. 4; cocycle model §5, pp. 14–15 with correction to Proposition 5.9 p. 23.; Corollary 5.3.4.15, Remark 5.3.4.16, p. 329; Proposition 5.3.5.11 p. 333; Lemma 5.1.5.2 p. 263 and Corollary 5.1.5.8 p. 265.

- Proposition 4.86 [prop:height-composition] — proved. At every finite height coherent tests can miss the failure of associativity and of the involution identity. Corollary 6.10(2), p. 21 with p. 4; cocycle model §5, pp. 14–15 with correction to Proposition 5.9 p. 23.; Propositions 1B.9 p. 90, A.1 p. 520; Examples 3F.7, 3F.9 and Theorem 3F.8 pp. 314–315, Theorem 4.57 p. 393.; Corollary 5.3.4.15, Remark 5.3.4.16, p. 329; Proposition 5.3.5.11 p. 333; Lemma 5.1.5.2 p. 263 and Corollary 5.1.5.8 p. 265.

## Strict retractions and homotopies — 2026-12-10T13:02:59.839112+00:00

- Lemma 4.87 [lem:rigid-back] — proved. A transformation pointing back to the initial restriction extends along a sieve by keeping the complement fixed. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.

- Proposition 4.88 [prop:rigid-stage] — proved. Finite object sets suffice for full unions, but the restricted functor of components does not determine even whether its value comes from a point up to categorical homotopy. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Categories, Remark 4.22.4, Tag 05PW.

- Proposition 4.89 [prop:rigid-filtered] — proved. Taking filtered colimits preserves Thomason fibrancy and objectwise weak equivalences, and sequences admit strict fibrant replacements. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Proof of Proposition 5.3.3.3, pp. 323–324.

- Theorem 4.90 [thm:rigid-ind] — proved. A shift on a union of finite full local fibrant categories acts as the ind-identity but fails to induce a weak equivalence on the fibrant union. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Categories, Remark 4.22.4, Tag 05PW.; Proof of Proposition 5.3.3.3, pp. 323–324.

- Proposition 4.91 [prop:rigid-ind-strict] — proved. Bounded functors on unions describe strict ind-morphisms, and representability detects constant ind-objects. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Categories, Remark 4.22.4, Tag 05PW.

- Proposition 4.92 [prop:rigid-space] — proved. For a fibrant target a retraction can be made strict in its ordinary homotopy class, and also in its categorical class if the target is local. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Proposition 4.93 [prop:rigid-finite-local] — proved. A finite local poset can fail to retract even along a trivial Thomason cofibration. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; §4, Theorems 2–4, pp. 329–330.

- Lemma 4.94 [lem:rigid-relative] — proved. An \(n\)-simplex comparison relative to its boundary takes \(4(n+1)\) alternating transformations. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Corollary 4.95 [cor:rigid-path] — proved. Four-edge paths with fixed endpoints represent fundamental paths, with eight comparisons for equal classes. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Theorem 4.96 [thm:rigid-pad] — proved. For one stage of attachments up to dimension \(N\), prescribed fences extend by a factor at most \(4N+5\); the bounds multiply over finitely many stages. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Corollary 4.97 [cor:rigid-finite-presentation] — proved. Every cofibration finitely presented under its source admits prescribed extension into every fibrant category. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Proposition 4.98 [prop:rigid-collage] — proved. Universal strict retraction in the given categorical class is equivalent to forward endpoint extension. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.

- Proposition 4.99 [prop:rigid-extra] — proved. One extra edge suffices with a terminal object along a sieve or an initial object along a pseudo-Dwyer inclusion. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.

- Proposition 4.100 [prop:rigid-corner] — proved. A square corner already distinguishes extension with and without padding in a fibrant three-point order. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.

- Theorem 4.101 [thm:rigid-uniform] — proved. Along all Thomason cofibrations, filtered targets and pushout targets need no padding; pullback targets require at most twice the length. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.

- Proposition 4.102 [prop:rigid-finite] — proved. A connected finite fibrant poset without an up beat point has a least element, and every finite fibrant component has a one-point core. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; §4, Theorems 2–4, pp. 329–330.; Lemma 7.1 pp. 17–18; compare Proposition 7.9 pp. 20–21 with the extra partial model hypothesis.

- Proposition 4.103 [prop:rigid-tree] — proved. In countable orders with finite principal ideals, one family of well-foundedness tests and the absence of down beat points characterize isolation of the identity. §4, Theorems 2–4, pp. 329–330.

- Lemma 4.104 [lem:rigid-horn] — proved. Simultaneous horn attachments preserve old ideals, old upper-bound tests, finite principal ideals and absence of down beat points. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; §4, Theorems 2–4, pp. 329–330.

- Theorem 4.105 [thm:rigid-countable] — proved. A countable bifibrant poset can have contractible realization and isolated identity. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; §4, Theorems 2–4, pp. 329–330.; Theorem 4.5 p. 346.

- Corollary 4.106 [cor:rigid-cylinder] — proved. Prescribed arrows can fail to extend along a trivial cofibration of fibrant posets, and a product with a cofibrant poset can destroy the endpoint cofibration. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Lemma 1.1.12 p. 6, Lemma 3.1.8 p. 77, Proposition 3.2.2 p. 79, Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Theorem 4.107 [thm:rigid-retract] — proved. For a trivial cofibration of contractible fibrant posets, strict retractions can all lie outside the prescribed categorical homotopy class. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Counterexample pp. 228–229; definition p. 230; Lemma 4, Proposition 2 p. 231.; Theorem 4.5 p. 346.

- Proposition 4.108 [prop:rigid-two] — proved. A single forward step on the ends of a four-edge path can require more than two steps in a contractible fibrant target. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.

- Proposition 4.109 [prop:rigid-six] — proved. A six-object category with twenty-two arrows detects failure of injectivity into ordinary homotopy classes with a fibrant poset target. Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Theorem 4.5 p. 346.

- Theorem 4.110 [thm:rigid-length] — proved. Trees of comparable labels force unbounded homotopy lengths into one fixed countable fibrant target. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; §4, Theorems 2–4, pp. 329–330.

- Theorem 4.111 [thm:rigid-lengths] — proved. Full suborders of this target realize every finite length as the exact minimum for the restrictions of two fixed endofunctors. Montpellier 157-2 Chapter V ms. 44–50, scans 046–052, esp. ms. 47–49.; Definitions 2.1–3, Propositions 2.4–6 pp. 309–312, 4.2–3 pp. 313–314, 4.6–10 pp. 317–321; Raptis 2.2 p. 215 with horns in positive dimensions.; Definition 4.1 and 4.2 p. 273.

## Local representatives — 2026-12-10T13:03:01.935999+00:00

- Proposition 4.112 [prop:relations-unit] — known, cited. The unit of a reflection is invertible at an object as soon as it has a retraction. Montpellier 157-2, Chapter V, ms. 37–42, scans 039–044, Propositions 1 and 2 and the intervening corollary.; Categories, Lemma 4.3.5, Tag 001P.

- Proposition 4.113 [prop:relations-ind] — known, cited. For an ind-object one can test ordinary units by taking a limit over its source index. Montpellier 157-2, Chapter V, ms. 37–42, scans 039–044, Propositions 1 and 2 and the intervening corollary.; Categories, Remark 4.22.4, Tag 05PW.; Categories, Lemma 4.3.5, Tag 001P.

- Proposition 4.114 [prop:relations-descend] — proved. The image of every representing diagram represents the descended presheaf; no right adjoint is required. Montpellier 157-2, Chapter V, ms. 37–42, scans 039–044, Propositions 1 and 2 and the intervening corollary.; Section 1, Theorem A p. 93, used in the proof of the last-vertex comparison.; Categories, Lemma 4.3.5, Tag 001P.; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.

- Proposition 4.115 [prop:relations-local] — proved. The local categories are the groupoids up to categorical homotopy, and the reflector is fundamental groupoid completion. Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.; Categories, Lemma 4.3.5, Tag 001P.

- Corollary 4.116 [cor:relations-converses] — proved. The inclusion of local categories has no right adjoint, and even a contractible fibrant category can fail locality. Montpellier 157-2, Chapter V, ms. 37–42, scans 039–044, Propositions 1 and 2 and the intervening corollary.; Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99; Lemma 4.2.2 p. 108 and Proposition 4.2.8 pp. 109–110.; Proposition A.1 p. 520; Proposition 1B.9 p. 90, Theorem 4.57 pp. 393–394.

- Corollary 4.117 [cor:relations-original] — proved. Every small invariant ind-object has a presentation by groupoids on its original index. Montpellier 157-2, Chapter V, ms. 44–49, scans 046–051; the local stages and the unions.; Categories, Remark 4.22.4, Tag 05PW.; Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.

- Theorem 4.118 [thm:arbitrary-bound] — proved. With \(\mu\) bounding the stages, tests through \(\mu^+\) detect the canonical groupoid comparison for colimits of arbitrary shape, and the bound is sharp. Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.; Categories, Lemma 4.3.5, Tag 001P.; Section 1, Theorem A p. 93, used in the proof of the last-vertex comparison.; Proposition A.1 p. 520; Proposition 1B.9 p. 90, Theorem 4.57 pp. 393–394.

- Corollary 4.119 [cor:relations-larger] — proved. For a larger localizer the remaining conditions are extension and eventual equality of conjugacy classes of group maps. Categories, Remark 4.22.4, Tag 05PW.; Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.; Categories, Lemma 4.3.5, Tag 001P.

- Proposition 4.120 [prop:relations-union] — proved. An ind-isomorphism coming from a functor on full unions gives an isomorphism modulo natural transformations if both unions are local. Montpellier 157-2, Chapter V, ms. 44–49, scans 046–051; the local stages and the unions.; Categories, Remark 4.22.4, Tag 05PW.; Proposition 2.4 with the preceding identification of the fundamental groupoid, p. 310, Theorem 4.9 p. 321.

## Large groups — 2026-12-10T13:30:09.573582+00:00

- Lemma 4.121 [lem:lg-eval] — proved. If all actions are trivial, evaluation on the group category is an isomorphism of ordinary functor categories. Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.; Categories, Lemma 4.3.5, Tag 001P.

- Proposition 4.122 [prop:lg-acyclic] — proved. A group embeds in a simple acyclic group of any prescribed infinite size at least its own. Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.; Löh, Corollary 1.3 p. 2 and Definition 4.1 p. 11, Theorem 4.2 p. 12.; Theorem 3A.3 p. 264; Theorem 3B.6 pp. 275–276 and Corollary 3B.7 p. 276.

- Theorem 4.123 [thm:lg-sphere] — proved. A perfect group of prescribed infinite size can model the integral homology of a specified higher sphere while admitting no nontrivial map to a smaller group. Theorem A(i), p. 2, Kan–Thurston construction p. 3; Theorem 5.1 pp. 12–14 and Theorem B.8 p. 28.; Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.; Löh, Corollary 1.3 p. 2 and Definition 4.1 p. 11, Theorem 4.2 p. 12.; Theorem 3A.3 p. 264; Theorem 3B.6 pp. 275–276 and Corollary 3B.7 p. 276.

- Lemma 4.124 [lem:lg-map] — known, cited. A simply connected space is local for integral homology equivalences; taking homotopy fibres of evaluation gives the pointed version. Chapter 7, Example 7.9.2, p. 323.; Theorem 3.2 p. 195, Theorem 4.57 pp. 393–394, Corollary 4.68 and Theorem 4.69 pp. 411–412.

- Theorem 4.125 [thm:lg-essential] — proved. Each prescribed nonzero higher class is detected by a group of arbitrary infinite size invisible to smaller groups. Propositions 1.30 p. 60, 4.1 p. 342 and 4A.2 p. 422.; Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.; Theorem 3.2 p. 195, Theorem 4.57 pp. 393–394, Corollary 4.68 and Theorem 4.69 pp. 411–412.; Theorem A(i), p. 2, Kan–Thurston construction p. 3; Theorem 5.1 pp. 12–14 and Theorem B.8 p. 28.; Chapter 7, Example 7.9.2, p. 323.

- Proposition 4.126 [prop:lg-alt] — proved. A fixed four-letter cycle controls the integral second homology of finitary alternating groups of all infinite sizes. arXiv:2012.02464v2 equation (35), Proposition 20 p. 13; Corollary 21 p. 14.; Theorem 3A.3 p. 264; Theorem 3B.6 pp. 275–276 and Corollary 3B.7 p. 276.

- Corollary 4.127 [cor:lg-k2] — proved. The two classes on a finitary alternating group already rule out the proposed envelope for \(K(\mathbb Z/2,2)\). arXiv:2012.02464v2 equation (35), Proposition 20 p. 13; Corollary 21 p. 14.; Montpellier 157-2, ms. 37–44, scans 039–046; question on representatives.; Theorem 3.2 p. 195, Theorem 4.57 pp. 393–394, Corollary 4.68 and Theorem 4.69 pp. 411–412.; Theorem 4.9 p. 321, categorical model for the localization.

- Lemma 4.128 [lem:lg-epi] — proved. The fold of the two legs joined along an acyclic map is a weak equivalence, giving epimorphy on free homotopy classes. Lemma 6.1.3.14(1), arXiv HTT p. 442.; Theorem 2C.5 p. 182; Theorem 4.32 p. 366; Corollary 4.33 p. 367; Proposition A.1 p. 520.; Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.; Theorem 1.3 p. 8 and naturality with respect to the identity fibration p. 19.

- Theorem 4.129 [thm:lg-kt] — proved. The kernel of a Kan--Thurston map can be made invisible to all groups up to a prescribed cardinal, either by one amalgam or by replacing the simplices. Theorem A(i), p. 2, Kan–Thurston construction p. 3; Theorem 5.1 pp. 12–14 and Theorem B.8 p. 28.; Proposition 1B.9 p. 90, Theorem 1B.11 and Examples 1B.12–13 pp. 92–93; Theorem 1.20 p. 43.; Theorem 3A.3 p. 264; Theorem 3B.6 pp. 275–276 and Corollary 3B.7 p. 276.; Theorem 2C.5 p. 182; Theorem 4.32 p. 366; Corollary 4.33 p. 367; Proposition A.1 p. 520.; Theorem 1.3 p. 8 and naturality with respect to the identity fibration p. 19.

## Classes of intervals — 2026-12-10T13:37:12.583398+00:00

- Proposition 3.28 [prop:cofinal-bound-one-factorization] — proved. A cofinal bound on the homotopy types over the base detects whether one factorization works against the entire interval class. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Corollary 3.29 [cor:two-absolute-stage-tests] — proved. A bound for the two terminal factorizations suffices to put a given left map in the localizer. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Lemma 3.30 [lem:filtered-minimum-test-set] — proved. A set of tests depending only on the presheaf category forces closure under all small filtered colimits. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55. Cisinski, Lemma 1.3.32 pp. 36–37, Corollary 1.4.24 pp. 62–63, Proposition 1.4.28 pp. 64–65; Hovey, Lemma 1.1.12 p. 6.

- Proposition 3.31 [prop:least-five-hypotheses-localizer] — proved. The least class satisfying the five axioms is the union of the small-stage localizers after adjoining the fixed tests. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55. Cisinski, Lemma 1.3.32 pp. 36–37, Corollary 1.4.24 pp. 62–63, Proposition 1.4.28 pp. 64–65; Hovey, Lemma 1.1.12 p. 6.

- Theorem 3.32 [thm:small-interval-presentation] — proved. A uniformly bounded range in one variable of a natural binary operation gives a set of interval generators. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Corollary 3.33 [cor:linear-sieves-intervals] — proved. Linearly ordered sieves or complemented sections give a bound of two. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Proposition 3.34 [prop:two-values-converse] — proved. A component test on pairs characterizes two values; for all intervals this is equivalent to linear order of sieves. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Proposition 3.35 [prop:hexagon-binary-obstruction] — proved. Wedges of pointed hexagons admit a single generator for the lifting problem but no uniform bound on those operations. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Lemma 3.36 [lem:fixedpoint-orthogonal] — proved. Every left map splits after evaluation with the automorphism action, even on a base without degrees. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Theorem 3.37 [thm:ordinal-fixedpoint] — proved. On a base with ordinal degrees the two minimum classes use all subgroups and finitely generated subgroups respectively. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

- Theorem 3.38 [thm:relative-ordinal-sieve] — proved. Outside a sieve one can adjoin all new orbits of a left map by weak monomorphisms if the complement has ordinal degrees. Examples 1.3.8–9 pp. 26–27, Theorem 1.4.3 pp. 53–54, Corollary 1.4.7 p. 55.

## Diagram comparisons — 2026-12-10T14:13:12.944169+00:00

- Proposition 4.130 [prop:diagram-localizer] — known, cited. Nerve equivalences form the minimal fundamental localizer. Relative slices suffice to identify naturally transformed functors. Corollaries 4.2.19 and 4.2.22 pp. 187–188; Theorem 5.2.12 p. 224; Proposition 2.3.20 pp. 116–117.; Theorem 26.8 and Corollary 26.9 pp. 59–63.; Proposition 2 and Corollary 1 p. 92; Theorem A p. 93.

- Proposition 4.131 [prop:diagram-cylinder] — known, cited. The subdivision cylinder realizes the precise equivalence relation on functors with replaced source and target. Proposition 2.4 p. 310; Theorem 4.9 p. 321.; Lemma 4 and Proposition 2 p. 231.; Corollaries 4.2.19 and 4.2.22 pp. 187–188; Theorem 5.2.12 p. 224; Proposition 2.3.20 pp. 116–117.; Theorem 2.6 p. 217, Remark 4.9 p. 224; cosimplicial resolution.; Definition 1.2.4 pp. 8–9, Corollary 1.2.6 p. 11; Theorem 1.2.10 p. 13; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99.

- Proposition 4.132 [prop:diagram-escape] — proved. A single finite source and countable fibrant target can fail both the component comparison and fibrancy of the functor category. Construction 1.2 pp. 7–9 and Theorem 1.5 p. 10.; Theorem 2.6 p. 217, Remark 4.9 p. 224; cosimplicial resolution.; Definition 1.2.4 pp. 8–9, Corollary 1.2.6 p. 11; Theorem 1.2.10 p. 13; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99.

- Corollary 4.133 [cor:diagram-interval] — proved. For a single arrow evaluation gives the correct total space; an endpoint fibre can still be wrong. Proposition 2 and Corollary 1 p. 92; Theorem A p. 93.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.; Definition 1.2.4 pp. 8–9, Corollary 1.2.6 p. 11; Theorem 1.2.10 p. 13; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99.

- Proposition 4.134 [prop:diagram-actual] — proved. A genuine filtered colimit has the type of the total category. Isomorphic diagrams of homotopy types can give colimits with fundamental groups of different sizes. Corollaries 4.2.19 and 4.2.22 pp. 187–188; Theorem 5.2.12 p. 224; Proposition 2.3.20 pp. 116–117.; Theorem 26.8 and Corollary 26.9 pp. 59–63.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.; Theorem 1B.11 and Examples 1B.12–13 pp. 92–95; Theorems 4.32 p. 366 and 4.57 pp. 393–394.

- Theorem 4.135 [thm:diagram-maps] — proved. With rectification on the shapes in use, the external hom between constants is represented by the derived mapping space. Remark 1.2.2.5 p. 33, Corollary 4.2.1.8 p. 201, Lemma 4.2.4.3 proof p. 212, Corollary 4.4.4.9 p. 247, Proposition 5.1.3.2 p. 260.; Remark 1.1.2.8 and following display p. 24, Remark 1.3.4.2 p. 108, Propositions 1.3.4.20 and 1.3.4.25 pp. 117 and 119.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.

- Proposition 4.136 [prop:tiny-shapes-independent] — proved. One group of successor cardinality makes the set of coherent classes strictly larger than the set of strict classes whenever a mapping space has a nonzero higher group. Theorem 1B.11 and Examples 1B.12–13 pp. 92–95; Theorems 4.32 p. 366 and 4.57 pp. 393–394.; Remark 1.2.2.5 p. 33, Corollary 4.2.1.8 p. 201, Lemma 4.2.4.3 proof p. 212, Corollary 4.4.4.9 p. 247, Proposition 5.1.3.2 p. 260.

- Theorem 4.137 [thm:two-letters] — proved. A fixed group on two generators detects higher homotopy by at least continuum many classes and tests every presentation of size less than the continuum. Theorem 4.7 p. 233; integer-indexed relators.; Theorem 1B.11 and Examples 1B.12–13 pp. 92–95; Theorems 4.32 p. 366 and 4.57 pp. 393–394.; Section 4.2, p. 15.; Remark 1.2.2.5 p. 33, Corollary 4.2.1.8 p. 201, Lemma 4.2.4.3 proof p. 212, Corollary 4.4.4.9 p. 247, Proposition 5.1.3.2 p. 260.

- Proposition 4.138 [prop:diagram-forward] — proved. Finite products and the ordinary component category pass through the indicated functors, but restricted sets of tests do not reflect equality or invertibility. Proposition 2 and Corollary 1 p. 92; Theorem A p. 93.; Categories Lemma 4.19.2, Tag 002W; Remark 4.22.4, Tag 05PW.; Exposé I, Proposition 2.8 pp. 15–16, formula (8.2.5.1) p. 72, Corollary 8.9.3 pp. 111–112.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.

- Proposition 4.139 [prop:diagram-discrete] — proved. The initial finite segments of the natural numbers have a colimit in the homotopy category without defining a constant ind-object. Categories Lemma 4.19.2, Tag 002W; Remark 4.22.4, Tag 05PW.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.

- Proposition 4.140 [prop:diagram-pointed] — proved. Five arrows suffice for the pointed representability and external hom tests before finite products are imposed. Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.; Lemma 4.3.5, Tag 001P.

- Proposition 4.141 [prop:diagram-loops] — proved. The two derived mapping formulas agree on loop multiplication; a cofibration alone cannot replace the first weak equivalence. Remark 1.1.2.8 and following display p. 24, Remark 1.3.4.2 p. 108, Propositions 1.3.4.20 and 1.3.4.25 pp. 117 and 119.; Proposition 6.1.2.11 pp. 436–437, Definition 7.2.2.1 p. 571.; Definition 6.1.1 and Lemma 6.1.2 p. 148, Corollary 6.1.6 p. 151.; Definition 1.2.4 pp. 8–9, Corollary 1.2.6 p. 11; Theorem 1.2.10 p. 13; Lemma 3.1.8 p. 77; Theorems 3.6.5 and 3.6.7 pp. 98–99.

- Proposition 4.142 [prop:diagram-hammocks] — known, cited. Kan replacement of the hammock complexes gives coherent composition and presents the relative localization without a comparison to a prescribed path colimit. Calculating §2.1, Proposition 2.2 p. 19, Propositions 3.1 and 3.3 pp. 20–21; Simplicial Localization §3.4 p. 272, Closure Lemma 5.1 p. 274.; Sections 1.1.2–3 pp. 4–5 and Proposition 1.2.1 p. 6, applied after saturation.; Remark 1.1.2.8 and following display p. 24, Remark 1.3.4.2 p. 108, Propositions 1.3.4.20 and 1.3.4.25 pp. 117 and 119.; Corollaries 4.2.19 and 4.2.22 pp. 187–188; Theorem 5.2.12 p. 224; Proposition 2.3.20 pp. 116–117.

- Proposition 4.143 [prop:diagram-preorder] — proved. The components of the total category of fibrewise functors are the indicated colimit on the reachability preorder. Categories Lemma 4.19.2, Tag 002W; Remark 4.22.4, Tag 05PW.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.

- Proposition 4.144 [prop:diagram-leg] — proved. The restricted sequence gives the specified localization at cartesian arrows; preorder cofinality alone cannot compare it to the whole base. Corollaries 4.2.19 and 4.2.22 pp. 187–188; Theorem 5.2.12 p. 224; Proposition 2.3.20 pp. 116–117.; Theorem 26.8 and Corollary 26.9 pp. 59–63.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.

- Proposition 4.145 [prop:diagram-represented-law] — known, cited. The representing isomorphisms give the adjunction and transfer the group and cogroup laws whenever the relevant products exist. Lemma 4.3.5, Tag 001P.; Exposé I, Proposition 2.8 pp. 15–16, formula (8.2.5.1) p. 72, Corollary 8.9.3 pp. 111–112.; Montpellier 157-2, V ms. 35–52 and VII ms. 99–156; 157-3, IX ms. 9–25. Pinpoint links beside each application.

## Paths and changes of type — 2026-12-10T14:28:29.330632+00:00

- Lemma 4.146 [lem:all-type-order] — proved. Whenever a map of types exists, the ordered set of choices contracts by a finite zigzag. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

- Lemma 4.147 [lem:all-type-action] — proved. Substitution is a strict action with arbitrary internal arrows. Marked internal arrows alone can obstruct it. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.

- Theorem 4.148 [thm:all-type-integral] — proved. Every sequence cofinal for reachability computes the actual category of all paths up to weak equivalence, also with free ends. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Theorem 26.8 and Corollary 26.9 pp.59–63.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.; Proposition IV.3.6.1(i), diagonal comparison.

- Corollary 4.149 [cor:all-type-choice] — proved. Strictly commuting maps and projections from concatenations give the same transitive comparison through all types. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Theorem 26.8 and Corollary 26.9 pp.59–63.

- Proposition 4.150 [prop:all-type-descent] — proved. The homotopy coherent descent to reachability can be represented by an explicit bar diagram. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Proposition IV.3.6.1(i), diagonal comparison.; Theorem 26.8 and Corollary 26.9 pp.59–63.

- Theorem 4.151 [thm:all-type-operation] — proved. Padding on either side is a weak equivalence for every mixed block. The actual gluing gives an associative unital operation independent of that block. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Chapter VII, editors’ correction p.42, also pp.78–80.; Theorem 26.8 and Corollary 26.9 pp.59–63.

- Proposition 4.152 [prop:all-type-fibres] — proved. For alternating paths with all arrows allowed, the strict two-end fibres are the homotopy fibres. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.; Theorem 1.8 p.8 and §3.2.1, Proposition 3.3 pp.25–26.; Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.

- Corollary 4.153 [cor:all-type-path-operation] — proved. Evaluation on the compactified fence carries actual gluing to ordinary path composition. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.; Theorem 1.8 p.8 and §3.2.1, Proposition 3.3 pp.25–26.

- Corollary 4.154 [cor:all-type-components] — proved. Signed words compute the ordinary localization on components. The two endpoint actions extend over that localization. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Chapter VII, editors’ correction p.42, also pp.78–80.

- Corollary 4.155 [cor:all-type-loops] — proved. The two pointed categorical loop constructions compare naturally to ordinary loops and admit iteration. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Lemma 3.1.8 p.77 and Theorems 3.6.5, 3.6.7 pp.98–99.; Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.

- Corollary 4.156 [cor:all-type-marked-interval] — proved. The contraction works without numerical monotonicity and with a marking generated by negative edges. 157-2, V ms.1–34 and VII ms.1–98, 115–127, 138–149, 160–170; 157-3, IX ms.11–13 and XII ms.172; precise loci at use.; Theorem 26.8 and Corollary 26.9 pp.59–63.

## External replacement and ordinary local smallness — 2026-12-10T15:01:37.546352+00:00

- Proposition 3.39 [prop:external-replacement] — proved. A replacement built outside the working universe detects small weak monomorphisms by sections under the source. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Theorem 3.40 [thm:small-image-external] — proved. One endomorphism with small image suffices for the lifting inclusion at a given left map. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Lemma 3.41 [lem:transport-external] — proved. A homotopy of boundary values transports relative extension classes bijectively. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Theorem 3.42 [thm:relative-extension-dichotomy] — proved. Failure forces a full universe of extensions of one bounded boundary up to relative homotopy. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Proposition 3.43 [prop:internal-relative-morphism] — proved. Words between two small factorizations recover the extension classes of the external replacement. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp.11,13.

- Theorem 3.44 [thm:absolute-morphism] — proved. Local smallness at one target is equivalent to the existence of a small fibrant replacement for the least class. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp.11,13.

- Corollary 3.45 [cor:absolute-idempotents] — proved. A counterexample forces a proper class of retractions of one coproduct inclusion. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.; Corollary 1.2.6 and Theorem 1.2.10(ii), pp.11,13.

- Theorem 3.46 [thm:ordinal-replacements] — proved. Failure is equivalent to a cofinal ordinal of strictly ordered replacements up to relative homotopy. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Theorem 3.47 [thm:one-arrow-upper-bound] — proved. For one arrow a small weakly terminal family of weak enlargements is equivalent to a small factorization. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Proposition 3.48 [prop:one-square-stage] — proved. One failed square at each chosen stage suffices, with one fixed value in the target on a cofinal subfamily. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Proposition 3.49 [prop:delayed-intervals] — proved. An initial one-step receiver can coexist with any hypothetical failure after changing the base. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Proposition 3.50 [prop:delayed-finite] — proved. For each prescribed finite number of rounds a separate change of base gives a single receiver through that depth. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Proposition 3.51 [prop:single-parameter-reflection] — proved. One bounded parameter witnesses the failure of all small bounds on decompositions into weak projections. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.

- Theorem 3.52 [thm:definable-intermediate-classes] — proved. Intermediate classes definable by $\Sigma_1$ formulas suffice; the $\Sigma_2$ version uses a supercompact cardinal above the parameters and signature. Theorem 1.4.3 pp.53–54, 1.3.32 pp.36–37, 1.4.7 p.55; bounded stages as in Proposition 3.31.; Theorems 5.1 pp.561–562, 5.2(a) p.563 and 7.5 pp.572–573.

## Effect of words and cofinality — 2026-12-10T15:07:12.626722+00:00

- Theorem 4.157 [thm:cofinal-words] — proved. For every small test category the effects of words of diagrams compute the morphisms between constants, with the exact marking condition. 157-2, VII ms.26–32, 48–58, 99–102, 109, 112. See COMPARISON.md for the transcription controls.

- Theorem 4.158 [thm:cofinal-run-classification] — proved. A sequence works for all diagrams precisely when the run counts are unbounded; a bounded tail reduces to one alternating word. 157-2, VII ms.26–32, 48–58, 99–102, 109, 112. See COMPARISON.md for the transcription controls.

- Proposition 4.159 [prop:cofinal-filtered] — proved. The opposite type category fails total asphericity by an integral obstruction, whereas every actual sequence gives a filtered colimit. 157-2, VII ms.26–32, 48–58, 99–102, 109, 112. See COMPARISON.md for the transcription controls.; Theorem 26.8 and Corollary 26.9 pp.59–63.

- Proposition 4.160 [prop:cofinal-uniform] — proved. Contractible comma categories are necessary and sufficient for the comparison uniformly in all fibres. 157-2, VII ms.26–32, 48–58, 99–102, 109, 112. See COMPARISON.md for the transcription controls.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

- Counterexample 4.161 [counter:cofinal-reach] — proved. Reachability alone fails for the one-object base. The path comparison holds although the projection to the reachability preorder is neither smooth nor proper. 157-2, VII ms.26–32, 48–58, 99–102, 109, 112. See COMPARISON.md for the transcription controls.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

## One-sided and one-sign comparisons — 2026-12-10T15:09:48.310106+00:00

- Counterexample 4.162 [counter:half-interval] — proved. For the four-object crown the half-interval inclusion is a weak equivalence without a right inverse modulo natural transformations. 157-2, VII ms.125–127. See COMPARISON.md for the transcription controls.; Theorems 4.5 p.346, 4.41 p.376; Propositions A.1 p.520, A.14–15 pp.530–531.

- Proposition 4.163 [prop:single-sign-uniform] — proved. One-sign padding is invertible even modulo natural transformations. Its gluing is ordinary composition with the corresponding variance. 157-2, VII ms.125–127. See COMPARISON.md for the transcription controls.

- Counterexample 4.164 [counter:single-sign-crown] — proved. One-sign paths on the marked crown lose all nonzero windings. 157-2, VII ms.125–127. See COMPARISON.md for the transcription controls.

- Proposition 4.165 [prop:signed-finite-check] — proved. Finite calculations check vertex and letter substitutions, run contractions, both padding squares and the separated-pair certificate. 157-2, VII ms.125–127. See COMPARISON.md for the transcription controls.

## Tests on colimits and endpoint maps — 2026-12-10T15:35:08.247476+00:00

- Proposition 4.166 [prop:paths-exact-colimits] — proved. The categorical colimit over increasing injections misses a copy of the integers in every degree at least two. The comparison is correct over a disjoint union of filtered categories. 157-2, VII ms.108–109, 149–150, 161–165, 170–171. See sources.tsv, scope per row in mapping.tsv.; Theorem 26.8 and Corollary 26.9 pp.59–63.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.; Examples 1B.1, 1B.3, 1B.7, Proposition 1B.9 pp.87–91, Example 2.42 p.144 and Proposition 3B.1 pp.269–270.

- Proposition 4.167 [prop:paths-triangle] — proved. In the triangle example of Chapter XVI all 456 reverse maps have degree zero. 157-4, XVI ms.93 and 95, scans 369 and 371; edition pp.47–48.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

- Corollary 4.168 [prop:paths-finite-pointed] — proved. The finite pointed category has rectification at every shape and a represented enhanced family, despite failing to have finite products. 157-3, IX ms.22–23, scans 24–25.; v3, Examples 7.1.1.5 and 7.2.1.16, pp.420–421 and 447.

- Proposition 4.169 [prop:paths-lifting] — proved. For the walking arrow neither endpoint functor is a fibration or an opfibration. Only the eventual model passes both homotopy lift tests. 157-2, VII ms.108–109, 149–150, 161–165, 170–171. See sources.tsv, scope per row in mapping.tsv.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

- Proposition 4.170 [prop:paths-map-factor] — proved. The mapping path construction using the eventual fence gives a natural factorization with strict fibres computing the homotopy fibres. 157-2, VII ms.108–109, 149–150, 161–165, 170–171. See sources.tsv, scope per row in mapping.tsv.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.; §2.3 variable finite intervals.

- Counterexample 4.171 [ex:paths-rational] — proved. The two nerve lift tests do not ensure preservation of rational homology equivalences by pullback. Examples 1B.1, 1B.3, 1B.7, Proposition 1B.9 pp.87–91, Example 2.42 p.144 and Proposition 3B.1 pp.269–270.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

- Counterexample 4.172 [ex:paths-exit] — proved. A single stratum loses the noninvertible idempotent retained by both relative path categories. Definition A.6.2 p.1428.

- Corollary 4.173 [cor:paths-fence-cofibration] — proved. For every positive alternating block the grid comparison takes a weak equivalence by pushout to a map from a contractible space to a three-sphere up to homotopy. Corollary 4.4 p.314 applied to opposites.

- Proposition 4.174 [prop:paths-origin-final] — proved. The endpoint map from a fixed origin is final over a simply connected category. An initial origin contracts the category of paths. 157-3, XII ms.102–103, scans 153–154.; §1 (4), Propositions 2–3 and Corollary 1 p.92; Theorem A p.93 and comparison and Theorem B pp.96–97.

- Counterexample 4.175 [ex:paths-origin-fork] — proved. Starting at the initial object of the fork gives a contractible path category which is neither filtered nor totally aspherical. 157-3, XII ms.102–103, scans 153–154.

## Ordinary base change and the eight adjoints — 2026-12-10T15:54:27.415538+00:00

- Proposition 2.26 [prop:kan-pointwise-ordinary] — proved. Ordinary base change for the two lift tests with connected lift categories holds with the indicated pointwise extensions. The finite coefficient poset witnesses failure of a diagramwise existence condition. II ms.39–40, 157-1 scans 183–184, 2001 edition p.26, (3.9) to (3.10), editorial notes 51–52.; §3.2.29 and §§3.2.31–35, pp.171–177. Related homotopical results only.

- Counterexample 2.27 [cex:kan-global-coverings] — proved. All four base-change maps can fail for one square of countable covering groupoids with finite-set coefficients, although every restriction has both adjoints, also with arbitrary external parameters. II ms.39–40, 157-1 scans 183–184, 2001 edition p.26, (3.9) to (3.10), editorial notes 51–52.

## Colimit comparisons and filteredness — 2026-12-10T16:01:28.449008+00:00

- Lemma 4.176 [lem:cc-set-monos] — proved. Set colimits preserve monomorphisms exactly when every span has a commuting completion. Vanishing of first homology of every action implies this condition. 157-3 XII pp.88–89, 102–103; definitions and question, not the detector.

- Theorem 4.177 [thm:cat-colimit-class] — proved. In any fixed degree at least two, injectivity with any fixed nonzero coefficient group for free commutative monoid diagrams detects componentwise filteredness. Failure gives a split copy of the coefficient group in a kernel. Theorem 26.8 and Corollary 26.9 pp.59–63.; Theorem 2.35 pp.139–140, p.153, Proposition 3B.1 pp.269–270.

- Corollary 4.178 [cor:cc-sifted] — proved. Siftedness and total asphericity together characterize filteredness among nonempty connected categories. 157-3 XII pp.88–89, 102–103; definitions and question, not the detector.

- Proposition 4.179 [prop:cc-one-colour] — proved. After the action test one family of representable coordinates suffices, with coefficients modulo two. Theorem 26.8 and Corollary 26.9 pp.59–63.; Theorem 2.35 pp.139–140, p.153, Proposition 3B.1 pp.269–270.

- Proposition 4.180 [prop:cc-unbounded] — proved. On any unbounded set of injection levels the coordinate example has integral homology of rank one in every degree, despite its circle target. Theorem 26.8 and Corollary 26.9 pp.59–63.; Theorem 2.35 pp.139–140, p.153, Proposition 3B.1 pp.269–270.; §1 pp.92–93, contraction and Theorem A.

- Theorem 4.181 [thm:cc-three] — proved. The vanishing implication in degree two alone suffices for diagrams on three fixed objects, with each long arrow having one or two factorizations. Theorem 26.8 and Corollary 26.9 pp.59–63.; Theorem 2.35 pp.139–140, p.153, Proposition 3B.1 pp.269–270.

## Colimit comparisons and filteredness — 2026-12-10T16:02:29.881618+00:00

- Theorem 4.182 [thm:cc-earlier-tests] — proved. The groupoid test and either colimit convention on posets characterize componentwise filteredness. The two poset conventions give different obstructions. Preprint §§2.6–2.7, Theorem 2.6 pp.9–10; finite graphs.; Theorem 1B.11 p.92, Propositions 1B.9, 1.26, 1A.2, A.1 (pp.90–91, 50–51, 84 and 520).; Theorem 26.8 and Corollary 26.9 pp.59–63.

## Finite categories and local groups — 2026-12-10T16:25:46.429121+00:00

- Proposition 6.1 [prop:finite-type-nerve] — proved. Finiteness in each simplicial degree does not suffice for finite categorical realization. A simply connected wedge has Betti numbers growing faster than any exponential. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Proposition 6.2 [prop:countable-monoid] — proved. A connected countable CW type admits a countable monoid model by adjoining witnesses to kill countably many kernels. Theorem 4.7, p.321.; §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Lemma 6.3 [lem:finite-cyclic-obstruction] — known, cited. Miller gives the cyclic obstruction. We include the finite lens test needed for the stronger bounded case. Theorem B p.40 and Theorem 10.1 pp.84–85.; Theorem 2.11 and Corollary 2.12, pp.54–55, Proposition 2.24 p.66, Thom map pp.113–114.; Proposition (6.11) and Theorem (7.2), pp.45–46.; Correction, pp.605–609: not the §10 argument.

- Theorem 6.4 [thm:finite-acyclic-collapse] — proved. Collapsing strongly connected components preserves the fundamental group of a finite category of finite-dimensional type without increasing size. Theorem B p.40 and Theorem 10.1 pp.84–85.; Theorem A, p.93.; Theorem C, p.3, proof p.14 and Conjecture 7.1 p.17, arXiv v1.

- Corollary 6.5 [cor:finite-monoid-CW] — proved. Among finite connected CW types exactly the simply connected types admit finite monoid models. The projective plane disproves sufficiency of a finite fundamental group. Theorem C, p.3, proof p.14 and Conjecture 7.1 p.17, arXiv v1.; Theorem B p.40 and Theorem 10.1 pp.84–85.; Theorem A, p.93.

- Theorem 6.6 [thm:finite-projective-category] — proved. The projective plane needs three objects and nine arrows even when arbitrary finite categories are allowed. Carcacía-Campos v1, Theorem 6.2 p.24 and Figure 5 p.25. Model from Tanaka, Example 3.8, credited there; only the former text is used.; §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Lemma 6.7 [lem:finite-small-bar] — proved. Two coefficient fields exclude the small categories below the sphere bounds. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Theorem 6.8 [thm:finite-sphere-minima] — proved. The first three spheres need respectively four, five and seven arrows in finite categories. The minimal ideal supplies the remaining one-object obstruction. Lemma and construction, pp.33–34.; Example 8.2, pp.13–14.; Theorem 2.7 and Corollary 2.8, p.7.

- Proposition 6.9 [prop:finite-sphere-posets] — proved. The sharp poset counts for the sphere of dimension $n$ are $2n+2$ objects and $2(n+1)^2$ arrows, including identities. Corollary 2.15, p.7 of arXiv v1.

- Lemma 6.10 [lem:finite-torsion-support] — proved. A nonzero integral Bockstein can be supported on a connected complex with at least $3v-3$ edges on $v$ vertices. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Theorem 6.11 [thm:finite-projective-poset] — proved. Any finite poset with torsion in first homology needs 49 arrows. The antipodal cube attains equality. Theorems 5.7, 5.10, Corollary 5.8, pp.17–20 of arXiv v1.; §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Corollary 6.12 [cor:finite-model-table] — proved. The four size comparisons distinguish finite categories, posets and monoids and give the unrestricted counts. Theorem 4.7, p.321.; Carcacía-Campos v1, Theorem 6.2 p.24 and Figure 5 p.25. Model from Tanaka, Example 3.8, credited there; only the former text is used.; Theorems 5.7, 5.10, Corollary 5.8, pp.17–20 of arXiv v1.; Lemma and construction, pp.33–34.; Example 8.2, pp.13–14.

- Lemma 6.13 [lem:bounded-KU-filtration] — proved. Eventual vanishing of ordinary cohomology stabilizes the skeletal filtration of complex $K$-theory at its intersection, also locally at a prime. Theorem 2.11 and Corollary 2.12, pp.54–55, Proposition 2.24 p.66, Thom map pp.113–114.

- Proposition 6.14 [prop:bounded-representation] — proved. For a target with bounded integral cohomology all complex representations kill the image of a finite group. The local form excludes the corresponding prime from the image for finite fundamental groups. Theorem 2.11 and Corollary 2.12, pp.54–55, Proposition 2.24 p.66, Thom map pp.113–114.; Proposition (6.11) and Theorem (7.2), pp.45–46.; Theorem B p.40 and Theorem 10.1 pp.84–85.; Correction, pp.605–609: not the §10 argument.

- Lemma 6.15 [lem:bounded-groupoid-image] — proved. The arrow image in the fundamental groupoid has a classifying space given by a proper action with finitely many cell orbits. Theorem A, p.93.

- Theorem 6.16 [thm:bounded-finite-categories] — proved. When a finite category has bounded integral homology every endomorphism dies in its fundamental groupoid. Modulo a prime, bounded homology excludes that prime from each endomorphism image. Corollary 2.7, p.595, not the subsequent prime-specific assertion.; Proposition (6.11) and Theorem (7.2), pp.45–46.; Theorem 2.11 and Corollary 2.12, pp.54–55, Proposition 2.24 p.66, Thom map pp.113–114.

- Corollary 6.17 [cor:bounded-quotient] — proved. An acyclic quotient preserves the whole fundamental groupoid under the integral bound. There is no restriction to a subclass of finitely presented groups. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Corollary 6.18 [cor:bounded-monoid] — proved. For a finite monoid, bounded integral homology, finite dimension up to homotopy and finite CW type are equivalent. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.; Theorem B p.40 and Theorem 10.1 pp.84–85.; Proposition (6.11) and Theorem (7.2), pp.45–46.

- Proposition 6.19 [prop:bounded-exponent-antithesis] — proved. Bounded torsion exponents allow every finite universal group. Every group also embeds in the fundamental group of an integrally acyclic space. Proposition 4.1 and formulas (4.5)–(4.6), pp.14–16.

- Proposition 6.20 [prop:small-group-corner] — proved. A monoid with at most eight elements and nontrivial universal group has the classifying space of that group. Theorem 2.7 and Corollary 2.8, p.7.

- Theorem 6.21 [thm:seven-table-count] — proved. The seven-element monoids with nontrivial universal group form 1,846 classes up to isomorphism and reversal. We determine the first nonzero positive homology degree at each relevant prime. Theorem 2.7 and Corollary 2.8, p.7.

- Proposition 6.22 [prop:six-cup-tests] — proved. A regular monoid of order six with trivial universal group has a mod-two class of degree two with every power nonzero. Only one of the six test tables has nonzero square. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Corollary 6.23 [cor:projective-category-unique] — proved. There is only one three-object nine-arrow category of real projective plane type, up to isomorphism. Carcacía-Campos v1, Theorem 6.2 p.24 and Figure 5 p.25. Model from Tanaka, Example 3.8, credited there; only the former text is used.

- Theorem 6.24 [thm:local-group-detection] — proved. The ideal killed by restriction to all local groups of a finite category is nilpotent over every field, with an exponent bounded by the size and the number of principal idempotent ideals. Theorem A, p.93.; §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Corollary 6.25 [thm:finite-cup-bound] — proved. Rational cup length is bounded for a finite category. This excludes both complex projective space of infinite dimension and the loop space of the three-sphere. §1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.

- Corollary 6.26 [cor:local-groups-mod-two] — proved. The number of independent homogeneous polynomial generators modulo two is at most the largest two-adic valuation of a local group order. This excludes the space $K(\mathbb Z/2,2)$. Theorem 8.1 p.238, trivial action on F₂.; Theorem 2, p.203; excess strictly below degree.

## Strict higher categories — 2026-12-10T16:41:36.184484+00:00

- Proposition 4.183 [prop:strict-nerve-loc] — proved. The two Gray cylinders give the localization of strict categories modulo transformations by the directed simplex diagonal. pp. 3–4, Sections 1.5 through 2.4. Theorem 3.6 p. 7, Theorem 5.6 p. 12, Theorem 6.9 p. 16. Poset resolution and Street localization, proof steps checked at the cited loci.; Sections 3.1–3.2 pp. 16–18 and 3.10–3.15 pp. 20–22. Tableaux, strong Steiner simplices and tensor comparison.; Sections 2.2–2.4 pp. 7–8, A.11 p. 31. Gray orientations, internal homs and oplax homotopy.; Theorem A.15 and A.16 pp. 159–160. A.18 p. 161 and B.3.2 p. 183. Local proof of monoidality invokes A.13–14 and Theorem 5.3.; Theorem 1.2.10 p. 13, Theorems 3.6.5 and 3.6.7 pp. 98–99, Proposition 4.2.8 pp. 109–110.

- Proposition 4.184 [prop:strict-groupoid-unit] — proved. Reflection into groupoids computes the first truncation for every strict dimension and all three transformation conventions. Theorem 1.20 p. 43, Proposition 1.26 pp. 50–51, Example 1B.7 p. 89, Theorem 2.35 and boundary formula pp. 139–140, Theorem 4.8 pp. 349–350, CW construction pp. 353–355, Theorem 4.32 p. 366 and Corollary 4.33 p. 367. Compactness via A.1 p. 520.; Theorem 1.2.10 p. 13, Theorems 3.6.5 and 3.6.7 pp. 98–99, Proposition 4.2.8 pp. 109–110.

- Counterexample 4.185 [cex:strict-two-cocycle] — proved. There is one strict functor to the indicated strict two-groupoid but two homotopy classes of maps to its nerve. Sections 3.1–3.2 pp. 16–18 and 3.10–3.15 pp. 20–22. Tableaux, strong Steiner simplices and tensor comparison.; Theorems 2.11 and 5.6, pp. 5 and 12–13, including triangle identities and atom-basis proof of counit.; Theorem 1.2.10 p. 13, Theorems 3.6.5 and 3.6.7 pp. 98–99, Proposition 4.2.8 pp. 109–110.

- Lemma 4.186 [lem:strict-quotient] — proved. For bounded targets a quotient invisible to small groups preserves the full category of transformations by its action on squares. Theorem A.15 and A.16 pp. 159–160. A.18 p. 161 and B.3.2 p. 183. Local proof of monoidality invokes A.13–14 and Theorem 5.3.; Sections 2.2–2.4 pp. 7–8, A.11 p. 31. Gray orientations, internal homs and oplax homotopy.

- Lemma 4.187 [lem:strict-acyclic-extension] — proved. Unpointed classes extend uniquely along a connected acyclic map exactly when they kill its fundamental group kernel. Theorem 1.20 p. 43, Proposition 1.26 pp. 50–51, Example 1B.7 p. 89, Theorem 2.35 and boundary formula pp. 139–140, Theorem 4.8 pp. 349–350, CW construction pp. 353–355, Theorem 4.32 p. 366 and Corollary 4.33 p. 367. Compactness via A.1 p. 520.; Theorem 1.3 p. 8 and edge map p. 19. Fibre homology concentrated in degree zero over the simply connected cover.

- Theorem 4.188 [thm:strict-ind] — proved. In every strict dimension the invariant small colimits of representables reduce to groupoids on the given index. The acyclic and bounded-category proofs use different tests. pp. 3–4, Sections 1.5 through 2.4. Theorem 3.6 p. 7, Theorem 5.6 p. 12, Theorem 6.9 p. 16. Poset resolution and Street localization, proof steps checked at the cited loci.; Theorem A.15 and A.16 pp. 159–160. A.18 p. 161 and B.3.2 p. 183. Local proof of monoidality invokes A.13–14 and Theorem 5.3.; Theorem 1.20 p. 43, Proposition 1.26 pp. 50–51, Example 1B.7 p. 89, Theorem 2.35 and boundary formula pp. 139–140, Theorem 4.8 pp. 349–350, CW construction pp. 353–355, Theorem 4.32 p. 366 and Corollary 4.33 p. 367. Compactness via A.1 p. 520.; Theorem 1.3 p. 8 and edge map p. 19. Fibre homology concentrated in degree zero over the simply connected cover.

- Corollary 4.189 [cor:strict-representables] — proved. The representable spaces are precisely the one-types, and the local representing objects are isomorphic in the quotient to groupoids. pp. 3–4, Sections 1.5 through 2.4. Theorem 3.6 p. 7, Theorem 5.6 p. 12, Theorem 6.9 p. 16. Poset resolution and Street localization, proof steps checked at the cited loci.; Theorem 1.20 p. 43, Proposition 1.26 pp. 50–51, Example 1B.7 p. 89, Theorem 2.35 and boundary formula pp. 139–140, Theorem 4.8 pp. 349–350, CW construction pp. 353–355, Theorem 4.32 p. 366 and Corollary 4.33 p. 367. Compactness via A.1 p. 520.; Theorem 1.2.10 p. 13, Theorems 3.6.5 and 3.6.7 pp. 98–99, Proposition 4.2.8 pp. 109–110.

- Lemma 4.190 [lem:strict-hz-realize] — proved. The integral group criterion is realized by a relative presentation in dimensions one through three with the given source. Theorems 5.2 and 5.5, pp. 137–138. Lemma 6.1 pp. 138–139. Group pushouts and folds 7.1–7.2 p. 140, existence 7.3–7.4 p. 141. Relevant parts of 9.1 and 9.3 on pp. 144–145. The connected-space theorem is not required.; Theorem 1.20 p. 43, Proposition 1.26 pp. 50–51, Example 1B.7 p. 89, Theorem 2.35 and boundary formula pp. 139–140, Theorem 4.8 pp. 349–350, CW construction pp. 353–355, Theorem 4.32 p. 366 and Corollary 4.33 p. 367. Compactness via A.1 p. 520.

- Proposition 4.191 [prop:strict-hz-reflect] — proved. Countable restrictions and their folds construct the integral group reflection in the same universe. Theorems 5.2 and 5.5, pp. 137–138. Lemma 6.1 pp. 138–139. Group pushouts and folds 7.1–7.2 p. 140, existence 7.3–7.4 p. 141. Relevant parts of 9.1 and 9.3 on pp. 144–145. The connected-space theorem is not required.

- Theorem 4.192 [thm:strict-hz] — proved. Integral homology invariance reflects the isotropy groups in this description without changing the index, including for disconnected sources. Theorems 5.2 and 5.5, pp. 137–138. Lemma 6.1 pp. 138–139. Group pushouts and folds 7.1–7.2 p. 140, existence 7.3–7.4 p. 141. Relevant parts of 9.1 and 9.3 on pp. 144–145. The connected-space theorem is not required.; pp. 3–4, Sections 1.5 through 2.4. Theorem 3.6 p. 7, Theorem 5.6 p. 12, Theorem 6.9 p. 16. Poset resolution and Street localization, proof steps checked at the cited loci.; Theorem 1.20 p. 43, Proposition 1.26 pp. 50–51, Example 1B.7 p. 89, Theorem 2.35 and boundary formula pp. 139–140, Theorem 4.8 pp. 349–350, CW construction pp. 353–355, Theorem 4.32 p. 366 and Corollary 4.33 p. 367. Compactness via A.1 p. 520.

## Weights, excision and coefficients — 2026-12-10T17:14:23.583407+00:00

- Proposition 1.38 [prop:final-truncations] — proved. Ordinary finality preserves components and surjects on fundamental groups. Totality up to degree one is detected on the original category of elements. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; §1, Theorem A. Extract lines 1609–1617 and 1817–1832.; §1.1, pp. 26–33; §1.3, pp. 56–70; §2.1, pp. 102–126; Theorem 4.32, pp. 366–367, as used for paths, covers, homology and first nonzero homotopy. Montpellier, cote~157-3, scans~142--145.

- Theorem 1.39 [thm:higher-truncations] — proved. From degree two on, truncated totality requires connectivity in the chosen degree and one lower degree of connectivity on every action component. §1.1, pp. 26–33; §1.3, pp. 56–70; §2.1, pp. 102–126; Theorem 4.32, pp. 366–367, as used for paths, covers, homology and first nonzero homotopy.; §1, Theorem A. Extract lines 1609–1617 and 1817–1832.

- Proposition 1.40 [prop:total-subgroups] — proved. For groups the action criterion for homological totality is acyclicity of all subgroups. For finite groups it is invertibility of the order. §1.1, pp. 26–33; §1.3, pp. 56–70; §2.1, pp. 102–126; Theorem 4.32, pp. 366–367, as used for paths, covers, homology and first nonzero homotopy.

- Counterexample 1.41 [cex:total-right-zeros] — proved. The three-element monoid with two right zeros is cofiltered but fails the homological test for every nonzero ring. A fork also shows why degree one cannot imply filteredness. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; Montpellier 157-4, individual manuscript coordinates; scans 53–54, 71; see records/independent_exact_match20/human.tsv; §1.1, pp. 26–33; §1.3, pp. 56–70; §2.1, pp. 102–126; Theorem 4.32, pp. 366–367, as used for paths, covers, homology and first nonzero homotopy. Montpellier, cote~157-4, scans~406--407; cote~158, scans~53, 71.

- Lemma 1.42 [lem:integer-mass-equalizer] — proved. A signed mass-one equalizer for every pair of the form \(x,xa\) forces a monoid to be filtered. §73, pp. 363–365, Theorems 73.3 and 73.5 and Counterexample 73.4.

- Theorem 1.43 [thm:weak-terminal-filtered] — proved. A weak terminal object reduces the integral first-homology test on actions to a monoid test. It also identifies filteredness with totality at every truncation from degree two on. §1.1, pp. 26–33; §1.3, pp. 56–70; §2.1, pp. 102–126; Theorem 4.32, pp. 366–367, as used for paths, covers, homology and first nonzero homotopy.; scans 53–54, 71; see records/independent_exact_match20/human.tsv; §73, pp. 363–365, Theorems 73.3 and 73.5 and Counterexample 73.4.; §1, Theorem A. Extract lines 1609–1617 and 1817–1832. Montpellier, cote~158, scans~36--38, 40, 42, 53--54.

- Proposition 1.44 [prop:total-preserved-completion] — proved. Total asphericity passes to quotients and ordinary localizations and is invariant under splitting idempotents. §1, Theorem A. Extract lines 1609–1617 and 1817–1832.; Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv

- Proposition 1.45 [prop:total-iterated-collages] — proved. Each step of a transfinite sequence of final collages leaves the full set of connected action tests available at the next stage and at limits. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv

- Proposition 1.46 [prop:sieve-weights-actions] — proved. Crossing presheaves describe the functor categories of a sieve decomposition and separate the two generalized tests from classical representability. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; Definition 4.1, Proposition 4.3, Corollary 4.4. Selected extract lines 479–495, 515–555, 592–626, 658–677 and 798–847. Theorem 4.9 and Lemmas 5.2, 5.3(1). Montpellier, cote~157-3, scans~110--111, 116--117, 164--165, 216.

- Proposition 1.47 [prop:subterminal-total] — proved. For a subterminal presheaf every test on its category of elements can be realized by changing the base of the presheaf. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv Montpellier, cote~157-3, scans~144--145.

- Counterexample 1.48 [cex:total-idempotent-branches] — proved. Three labels over the walking idempotent suffice to separate totality of a presheaf from totality of its elements. With fewer labels this cannot happen on that base. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; Corollary 4.2.19, p. 187, extract lines 19077–19085. Also checked the 2.2.11 entry at line 11627. Montpellier, cote~157-3, scans~144--145.

- Proposition 1.49 [prop:actions-flat-extension] — known, cited. Filtered presentations supply a sufficient condition; the counterexample is the preceding one. 8.1.6, 8.3.3(i),(ii),(iv). Extract lines 3291–3345, 3757–3785; Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv Montpellier, cote~157-1, scans~174--177.

- Proposition 1.50 [prop:actions-restrict-strict] — proved. The restriction formula for crossing arrows proves composition for strict and total functors without a condition on the localizer. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; §1, Theorem A. Extract lines 1609–1617 and 1817–1832.

- Proposition 1.51 [prop:actions-integrals-stable] — proved. Integration preserves totality. In the weak and homological cases it also passes to nonempty cosieves and components of discrete opfibrations. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; §73, pp. 363–365, Theorems 73.3 and 73.5 and Counterexample 73.4.

- Proposition 1.52 [prop:actions-sieve-compose] — proved. The total condition on sieves composes for weak and homological equivalences. Neither generalized sieve condition composes in degrees zero and one. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; Definition 4.1, Proposition 4.3, Corollary 4.4. Selected extract lines 479–495, 515–555, 592–626, 658–677 and 798–847. Theorem 4.9 and Lemmas 5.2, 5.3(1). Montpellier, cote~157-3, scans~164--165.

- Proposition 1.53 [prop:weight-cobase-excision] — proved. Two comparisons with generated cosieves suffice for the pushout comparison. There are simultaneous failures of the two reverse implications, and of the two forward ones without the hypotheses. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; Definition 4.1, Proposition 4.3, Corollary 4.4. Selected extract lines 479–495, 515–555, 592–626, 658–677 and 798–847. Theorem 4.9 and Lemmas 5.2, 5.3(1).; §1, Theorem A. Extract lines 1609–1617 and 1817–1832. Montpellier, cote~157-3, scans~155--164.

- Proposition 1.54 [prop:weight-intrinsic-couniversal] — known, cited. The cylinder proof uses a Dwyer endpoint. Model factorization needs only a retract of a Dwyer map. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; Definition 4.1, Proposition 4.3, Corollary 4.4. Selected extract lines 479–495, 515–555, 592–626, 658–677 and 798–847. Theorem 4.9 and Lemmas 5.2, 5.3(1).; pp. 230–231, Lemma 4 and Proposition 2.; h-cofibration definition and couniv lemma. Source lines 569–571, 651–655. Montpellier, cote~157-3, scans~161--162; cote~157-4, scans~17, 19--22, 165--167.

- Lemma 1.55 [lem:weight-cylinder-input] — proved. In the mapping cylinder the free endpoint uses the second coproduct injection; cofibrancy of the target suffices for this input. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv Montpellier, cote~157-4, scans~42--46, 237--240.

- Proposition 1.56 [prop:weight-pasted-span] — known, cited. The two comparison transformations, the inclusion of the punctured integral and forward invariance give the pasting implication. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv; §1, Theorem A. Extract lines 1609–1617 and 1817–1832. Montpellier, cote~157-3, scans~172--176.

- Proposition 1.57 [prop:weight-cofibre-cube] — proved. The cube proof isolates the detection axiom. It uses only the retract property of aspherical objects for the wedge argument. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv

- Lemma 2.28 [lem:cartesian-two-section] — known, cited. Total and fibre inclusions have adjoints in opposite directions. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv Montpellier, cote~157-4, scans~273, 275--278.

- Proposition 2.29 [prop:reflect-component-diagrams] — known, cited. The localization over a category tests components on every comma, not only in the total category. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv Montpellier, cote~157-1, scan~181; cote~157-2, scan~120.

- Proposition 2.30 [prop:reflect-local-adjunctions] — proved. The reflected adjunction treats the locally constant inclusion with arbitrary coherent parameters. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv Montpellier, cote~157-2, scans~106--107, 202--206.

- Proposition 2.31 [prop:components-thin-detection] — proved. Local systems detect components for every nontrivial derivator. Constants do so precisely in the presence of unequal parallel morphisms at the point. Montpellier 157, individual pages cited; concordance in records/independent_exact_match20/manuscripts.tsv

## Acyclic weights and sieve composition — 2026-12-10T17:23:27.059958+00:00

- Proposition 1.58 [prop:weight21-actions] — proved. For a presheaf, the relevant actions on its elements must come from the base. Integral acyclicity on those actions and weak contractibility of the elements suffice for weak totality. §1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.; Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Lemma 1.59 [lem:weight21-support] — proved. On the simplex category and its truncations every covariant element outside the constant part has a unique smallest face support. Montpellier 157-3, manuscript pp. 88–89 and 109; definitions of the weight tests only. The support argument is not attributed to the manuscript.

- Lemma 1.60 [lem:weight21-attachment] — proved. The union of noninjective maps remains embedded after tensoring with any simplicial presheaf, including truncated ones. Montpellier 157-3, manuscript pp. 88–89 and 109; definitions of the weight tests only. The support argument is not attributed to the manuscript.

- Theorem 1.61 [thm:weight21-ordinals] — proved. For every simplex truncation, acyclicity of the elements alone detects homological totality. The weak analogue holds too. §1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.; Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Counterexample 1.62 [ex:weight21-finite] — proved. An acyclic presentation complex gives a counterexample to the implication from integral to weak totality already on three objects. Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Theorem 1.63 [thm:tiny-sieve] — proved. A presheaf with twenty-two labels on the ten endomorphisms of the ordered triangle is integrally total but has nonsimply connected elements. Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.; §1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.

- Proposition 1.64 [prop:triangle-regular-rank] — proved. For a finite acyclic two-dimensional complex the minimum number of regular modules in a splitting is determined by its vertices and triangles. It is seven and fifteen in the two examples. Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Lemma 1.65 [lem:weight21-cosieve] — proved. Nonempty cosieve restrictions preserve homological totality by extending actions by the empty set and doubling. Montpellier 157-3, manuscript pp. 88–89 and 109; definitions of the weight tests only. The support argument is not attributed to the manuscript.; Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Lemma 1.66 [lem:weight21-cone] — proved. Adjoining an initial object with a singleton label turns an integrally total weight into a weakly total one. Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Proposition 1.67 [prop:weight21-couniversal] — proved. One-target extension by a presheaf is a couniversal weak equivalence exactly for integrally total weights. Cyclic covers detect the image of the attaching homomorphism. Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Lemma 1.68 [lem:weight21-composition] — proved. The cosieve test proves composition of strict sieves in the homological case. Montpellier 157-3, manuscript pp. 88–89 and 109; definitions of the weight tests only. The support argument is not attributed to the manuscript.

- Proposition 1.69 [prop:weight21-flatness] — proved. For a sieve the exact discrete flatness test is weak contractibility of every component of every restricted action on each crossing weight. Definition 3.4, p. 8; general form of Theorem 1.5, p. 10.; IV.3.6.1(i), chapter PDF p. 29.

- Corollary 1.70 [cor:weight21-cofibration] — proved. All discretely flat sieves are intrinsic for every fundamental localizer; even for weak equivalences the converse fails for a single new point. Definition 3.4, p. 8; general form of Theorem 1.5, p. 10.; §1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.

- Theorem 1.71 [thm:weight21-five] — proved. The five general presheaf and sieve assertions are equivalent and false. A single pair of finite inclusions refutes strict composition in every positive truncation. Montpellier 157-3, manuscript pp. 88–89 and 109; definitions of the weight tests only. The support argument is not attributed to the manuscript.; Definition 3.4, p. 8; general form of Theorem 1.5, p. 10.

- Lemma 1.72 [lem:weight21-spheres] — proved. Two last-vertex replacements represent each sphere in the classifying space of a category by a functor on a finite face poset. §1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.; Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

- Proposition 1.73 [prop:weight21-finite-test] — proved. To test actions it suffices to kill the universal lifts from triangulated spheres, with the same variance for the restricted version. §1, Theorem A, p. 93. The homological comparison in §1 follows the bisimplicial argument.; Proposition 1.26 p. 50; Theorem 1.38 p. 67; Theorem 2.35 p. 139; Example 2.38 p. 142; Theorem 2A.1 p. 166; Theorem 2C.1 p. 177; Theorem 4.32 and Corollary 4.33 pp. 366–367 as applicable.

## The minimum for the ordered triangle — 2026-12-10T17:30:53.246761+00:00

- Theorem 1.74 [thm:least-ordered-triangle] — proved. Sixteen is the least size of a right set on the ten monotone self-maps of the ordered triangle separating integral from weak totality. Its five-triangle example needs exactly five regular summands. Sources and checks: records/small_sieve21/MINIMUM.md

## Strong embeddings and the failure of exactness — 2026-12-10T17:50:27.227244+00:00

- Theorem 1.75 [thm:tc20-example] — proved. A countable total category without a weak terminal object has nonexact colimits over every nonzero unital ring. Its three vertex maps have no simultaneous affine equalizer. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Theorem A, Section 1, pp. 93 and 95–96, under-comma.

- Lemma 1.76 [lem:tc22-closure] — proved. Submodularity gives restriction of strong embeddings. The free union formula gives strong amalgamation, functorially in a variable factor. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Theorem 2.6, preprint p. 8: existence and homogeneity for strong classes.

- Theorem 1.77 [thm:tc22-actions] — proved. A determining set for a label reduces its orbit to a nonempty cosieve of embeddings under a fixed base. This gives totality in every arity. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Theorem A, Section 1, pp. 93 and 95–96, under-comma.

- Lemma 1.78 [lem:tc22-bridge] — proved. Agreement on the intersection of two strong subobjects extends to a finite chain alternating agreement on the two subobjects. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.

- Proposition 1.79 [prop:tc22-stabilizers] — proved. Alternating agreement gives algebraic generation of the intersection stabilizer. The order forces each open subgroup to be a pointwise stabilizer. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Theorem 2.6, preprint p. 8: existence and homogeneity for strong classes.

- Proposition 1.80 [prop:tc22-orbit] — proved. Passing to fixed subsets of a discrete group action recovers all components up to weak equivalence, including those of noninjective actions. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Theorem A, Section 1, pp. 93 and 95–96, under-comma.

- Proposition 1.81 [prop:tc22-pair] — proved. A walk with zero signed length yields affine equalization of any two ordinary arrows with common source and target. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.

- Proposition 1.82 [prop:tc22-column] — proved. At a vertex incident to just one support edge the column has a unit pivot. Its cokernel is objectwise free but has first derived colimit equal to the coefficient ring. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Categories, Lemma 4.3.5, Tag 001P; representability by evaluation.

- Proposition 1.83 [prop:tc22-sharp] — proved. For every pair of vertex inclusions the minimum integral affine support is five arrows and the minimum target has ten vertices. Both bounds are attained together. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.

- Proposition 1.84 [prop:tc22-row] — proved. The row made from the same two differences has cokernel with zero first derived colimit. A cycle on four vertices supplies both generators of the relations after colimit. Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.; Categories, Lemma 4.3.5, Tag 001P; representability by evaluation.

- Lemma 1.85 [lem:tc22-quotient] — proved. Using the true length of each path gives the set quotient and the complete list of coincidence subsets of distinct copies. B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.

- Proposition 1.86 [prop:tc22-order] — proved. Comparison of finitely many forward orbits orders the two chains compatibly for every sufficiently large length. B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.

- Lemma 1.87 [lem:tc22-growth] — proved. The interval of occurrences of a nonfixed vertex bounds the predimension loss on closing a chain. The two chains give a second affine equalizer construction. B.5 equations (5)–(7), pp. 377–378; B.6 equations (9)–(11), pp. 379–380.; Hexagon 2611.01026v1, Proposition 3.2 p. 7 and Theorem 4.10 p. 13, §§3–4, credit §7.

## Labelled simplices and total sieves — 2026-12-10T18:00:53.062984+00:00

- Lemma 1.88 [lem:tn21-nerve] — proved. The barycentre comparison identifies the nerve of all labelled injections, including degenerate simplices, with the given homotopy type. Theorem A, Section 1, pp. 93 and 95–96, under-comma.

- Lemma 1.89 [lem:tn21-slice] — proved. Compatible extensions on faces through a nonempty base give a natural amalgam and contract each nonempty cosieve under a labelled simplex. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Lemma 1.90 [lem:tn21-separate] — proved. Two under-comma comparisons allow us to identify labels that become equal after extension without changing the weak homotopy type. Theorem A, Section 1, pp. 93 and 95–96, under-comma.; Hexagon 2611.01026v1, Proposition 3.2, pp. 7–8 and §5, pp. 14–17, in particular Lemmas 5.5–5.6, Proposition 5.7 and Lemmas 5.8–5.9; authorship and checks §7.

- Lemma 1.91 [lem:tn21-position] — proved. Equality of transported labels forces equality of their ordered supports. Simple connectivity covers the case of a one-vertex input. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Lemma 1.92 [lem:tn21-interpolate] — proved. Two intermediate copies suffice to vary all positions outside a support, including the case of empty support. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Proposition 1.93 [prop:tn21-support] — proved. For an injective action on labelled simplices of a simply connected Kan complex, a component is a cosieve under its support or a cosieve of the base. Theorem A, Section 1, pp. 93 and 95–96, under-comma.; Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Theorem 1.94 [thm:tn21-realization] — proved. Every connected homotopy type has a category of labelled simplices whose action components are weakly contractible or connected covers, and every connected cover occurs. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.; Theorem A, Section 1, pp. 93 and 95–96, under-comma.; Theorem 3.6 and Corollary 3.7, pp. 6–7; cyclic orders Corollaries 1.13, 1.14, 2.8, pp. 4–5. Comparison, not a source of all-action control.; Categories, Lemma 4.3.5, Tag 001P; representability by evaluation.

- Lemma 1.95 [lem:tn21-cocycles] — proved. An extension of a primitive extends the given cocycle. The resulting simplicial model has just the prescribed positive homotopy group. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.; Corollary III.2.7, p. 153; homotopy via the normalized complex.

- Proposition 1.96 [par:tn21-cycle] — proved. Signed flags give an integral generator of order two. A last-vertex cocycle detects it and a specified chain bounds its double. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.; Corollary III.2.7, p. 153; homotopy via the normalized complex.; Hexagon 2611.01026v1, Proposition 3.2, pp. 7–8 and §5, pp. 14–17, in particular Lemmas 5.5–5.6, Proposition 5.7 and Lemmas 5.8–5.9; authorship and checks §7.

- Proposition 1.97 [prop:tn21-suspension] — proved. A suspension test on action components characterizes totality for any fundamental localizer, without an accessibility assumption. Theorem 26.8 and Corollary 26.9, pp. 59–63. Homotopy colimit and Grothendieck construction.

- Corollary 1.98 [cor:tn21-actions] — proved. For ordered cocycles in degree at least two, a component of any action is weakly contractible or projects by a weak equivalence to the base. Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.; Theorem A, Section 1, pp. 93 and 95–96, under-comma.; Hexagon 2611.01026v1, Proposition 3.2, pp. 7–8 and §5, pp. 14–17, in particular Lemmas 5.5–5.6, Proposition 5.7 and Lemmas 5.8–5.9; authorship and checks §7.

- Lemma 1.99 [lem:tn21-inherit] — proved. Inheritance under passage to action components and an initial cone relate totality through degree n to the action test one degree lower. Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.

- Proposition 1.100 [prop:tn21-cosieves] — proved. For a fixed fundamental localizer, composition of total sieves is equivalent to stability of totality under nonempty full cosieves. Theorem 26.8 and Corollary 26.9, pp. 59–63. Homotopy colimit and Grothendieck construction.

- Proposition 1.101 [prop:tn21-criterion] — proved. At a fixed finite degree at least two, the composition question is equivalent to equality of adjacent action tests. Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.

- Theorem 1.102 [thm:tn21-main] — proved. Two total sieves can fail to compose at every prescribed finite level above one, on countable categories with finite hom-sets. Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.; Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Corollary 1.103 [cor:tn21-tower] — proved. The alternating inclusions between totality and connectivity of action components are all strict, and their intersection is weak totality. Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.; Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Proposition 1.104 [par:tn21-quasi] — proved. Simple connectivity of all action components is equivalent to the quasi-filtered condition. The signed length of a circulation controls each loop. Theorem A, Section 1, pp. 93 and 95–96, under-comma.; Hexagon 2611.01026v1, Proposition 3.2, pp. 7–8 and §5, pp. 14–17, in particular Lemmas 5.5–5.6, Proposition 5.7 and Lemmas 5.8–5.9; authorship and checks §7.

- Proposition 1.105 [prop:tn21-localizers] — proved. Connected covers and suspension determine the exact intermediate tests, without a cardinality restriction on the witnessing abelian groups. Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.; Hovey, Theorem 3.3.1 p. 81, Definition 3.4.4 and Lemma 3.4.5 p. 85, Proposition 3.6.3 p. 97, Theorems 3.6.5 and 3.6.7 p. 98. Hatcher, Proposition 1.33 p. 61 and Theorem 1.38 p. 67, Proposition A.1 p. 520.

- Corollary 1.106 [cor:tn22-rational] — proved. Intersecting a truncated homotopy test with truncated rational homology gives a strict intermediate suspension test at each adjacent pair. Van Kampen, Theorem 1.20 p. 43; Hurewicz, Theorem 4.32 pp. 366–367; coverings, Theorem 1.38 p. 67.; Theorem 26.8 and Corollary 26.9, pp. 59–63. Homotopy colimit and Grothendieck construction.

- Proposition 1.107 [prop:tn21-stabilizers] — proved. In the countable ordered cocycle limit, finite pointwise stabilizers generate the stabilizer of the intersection and exhaust all open subgroups. Theorem 2.6, preprint p. 8: existence and homogeneity for strong classes.; Hexagon 2611.01026v1, Proposition 3.2, pp. 7–8 and §5, pp. 14–17, in particular Lemmas 5.5–5.6, Proposition 5.7 and Lemmas 5.8–5.9; authorship and checks §7.; Corollary 7.2, p. 11. Comparison with the Ramsey obstruction only.

## Two circles in the construction of Adámek, Koubek and Reiterman — 2026-12-10T18:08:55.454630+00:00

- Lemma 1.108 [lem:ks22-route] — proved. Two points that do not lie together in any generating copy force a factorization if their images lie in the image of another arrow. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.109 [prop:ks22-span] — proved. Image intersections and nonempty equalizers in the repaired construction are actual arrow images. Two common components give a common span under the stated component hypotheses. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Theorem 1.110 [thm:ks22-components] — proved. For every admissible continuation arrows are injective on components and a component path has at most one more vertex than the longest point path. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.111 [prop:ks22-attach] — proved. For an attachment of a maximal object, the old colimit loses just the classes of relations among the incoming images at the new object. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.112 [prop:ks22-path] — proved. The attachment kernel on binary second homology is generated by the differences on paths between fixed vertices. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Corollary 1.113 [cor:ks22-safe] — proved. Injectivity on components of all arrows into a source, tested when it first appears, suffices for all later attachments at that source. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Theorem 1.114 [thm:ks22-survival] — proved. The difference of the two first circle classes has augmentation zero and survives in second homology for every admissible continuation. Thus the repaired category is never totally aspherical for weak equivalences. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.115 [prop:ks22-overlap] — proved. A protected circle meeting an arrow image in two nonadjacent vertices factors through that arrow. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Theorem 1.116 [thm:ks22-protected] — proved. Weighted counting gives a private boundary edge, even relative to an old image. Protected circles form a free subfunctor of the cycle functor with objectwise free quotient and split injective structure maps on the quotient. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.117 [prop:ks22-two] — proved. A combination of protected cycles supported on two arrow images is a sum of combinations from the two images, over any abelian coefficient group. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.118 [prop:ks22-local] — proved. The relative point count bounds from below the length of every excursion from an arrow image. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Lemma 1.119 [lem:ks22-interval] — proved. In the absence of transition cycles, fixed points contain the whole shortest-path interval under the stated convexity or distance bound. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Corollary 1.120 [cor:ks22-short] — proved. Small component diameter, restricted overlaps and a first-stage source give three direct criteria for a vanishing kernel. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Lemma 1.121 [lem:ks22-cut] — proved. A bound in terms of component diameter and path length ensures convexity by cutting the necklace away from a shortest path. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Theorem 1.122 [thm:ks22-selected] — proved. One can arrange both orders and convexity simultaneously. A least admissible search with specified tie rules gives one such category. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Corollary 1.123 [cor:ks22-cone] — proved. For the deterministic category the initial cone on the binary action category is total through degree two, while its full cosieve is not. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.; Section 1, Proposition 1, p. 90; Theorem A, p. 93.; Theorem 1.20, p. 43; Mayer–Vietoris, pp. 149–150; Theorems 4.5, p. 346 and 4.32, p. 366.

- Counterexample 1.124 [ex:ks22-distance] — proved. With two convex half paths the distance between endpoints can fall from 46 to 45. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Counterexample 1.125 [ex:ks22-merge] — proved. Two components can merge for general joining maps even when each preserves components injectively and has convex component images. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Counterexample 1.126 [ex:ks22-order] — proved. Two-vertex transition paths alone allow a strict cycle of order comparisons at the numerical path bound. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Proposition 1.127 [prop:ks22-triples] — proved. Injectivity over every abelian coefficient group obstructs a common affine equalizer of three arrows. A split injective diagram of free abelian groups can have first derived colimit infinite cyclic. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Counterexample 1.128 [ex:ks22-free] — proved. The ordinary colimit of the nerves of free groups along free-factor inclusions can have infinite cyclic second homology even when the group colimit is free. Theorem 1.20, p. 43; Mayer–Vietoris, pp. 149–150; Theorems 4.5, p. 346 and 4.32, p. 366.

- Proposition 1.129 [prop:ks22-link] — proved. Componentwise contractibility of comma categories compares the old links at a maximal object with an element category and gives homology injectivity above the nerve dimension. Section 1, Proposition 1, p. 90; Theorem A, p. 93.; Theorem 1.20, p. 43; Mayer–Vietoris, pp. 149–150; Theorems 4.5, p. 346 and 4.32, p. 366.

- Proposition 1.130 [prop:ks22-circle] — proved. An equalizing precomposition gives a polygon in a comma graph. Monomorphisms make it a whole component, whereas two lifts can give first Betti number six. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

- Corollary 1.131 [cor:ks22-threshold] — proved. For finite ordered inputs, rational interpolation computes a threshold beyond which every length admits a compatible order. B.9 and C.1, pp. 383–384; C.2, pp. 385–389, (c_m) and (d_m), with the index correction on p. 387.

## The endpoint product of sieves — 2026-12-10T18:12:40.027176+00:00

- Proposition 1.132 [prop:natural-number-sieve] — proved. Adjoining a greatest element to the ordered natural numbers gives a couniversal and totally generalized Dwyer sieve for every fundamental localizer. It is not a classical Dwyer sieve. Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.

- Counterexample 1.133 [ex:parallel-boundary-couniversal] — proved. A point in a three-object category gives a discretely flat couniversal weak equivalence with a disconnected exterior slice. Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.

- Counterexample 1.134 [ex:parallel-boundary-changes] — proved. A point in the parallel pair remains a cofibration under all changes of the complement for every fundamental localizer, despite the disconnected boundary. Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.

- Counterexample 1.135 [ex:four-object-flatness] — proved. A four-object couniversal weak equivalence of full sieves can fail discrete flatness: the doubled cone detects the failure. Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.

- Lemma 1.137 [lem:span-pushout-groupoids] — proved. A comparison from the Grothendieck span to its ordinary pushout is an equivalence on fundamental groupoids if a leg is injective on objects. Section 1, Proposition 1 p. 90, groupoid completion.

- Theorem 1.138 [thm:sphere-sieve-cofibrations] — proved. If the two-sphere is aspherical for a fundamental localizer, every functor injective on objects is a cofibration for it. Corollary 9.2.15 p. 369 and Proposition 9.2.17(a)–(b) pp. 369–370.; Proof of Theorem 1.6 p. 9, the second degree-one argument.

- Theorem 1.139 [thm:endpoint-sieve-obstruction] — proved. The endpoint product of the initial vertex of the walking arrow fails the classical Dwyer test even for the shortest interval. A surviving two-sphere rules out the cofibration condition. Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.; Appendix 2.6, Montpellier 157-3 scans 345–347, the four-object sphere.

- Theorem 1.140 [thm:endpoint-sieve-dichotomy] — proved. For any fixed interval length, all full sieves or only isomorphisms give the largest class of cofibrations stable under the endpoint product, according as the two-sphere is aspherical or not. Montpellier 157-3, scans 158–162 (Theorem 3 and Corollary 2), 164–165, especially 165:6–11.; Corollary 9.2.15 p. 369 and Proposition 9.2.17(a)–(b) pp. 369–370.

## The cost of a hyperedge — 2026-12-10T18:25:42.778447+00:00

- Theorem 1.141 [thm:fx22-ramsey] — proved. A finite Ramsey target with the indicated palette yields an integral affine equalizer in that same target. For two arrows three colors suffice and two need not. §1, pp. 569–571, unnumbered theorem and finite-relation calculation; Oberwolfach Report 18, abstract pp. 9–10, announcement of the affine criterion; Lemma 3.7(i) and proof, p. 17; Proposition 2.4 and Lemma 3.2; Lemma 4.1

- Theorem 1.142 [thm:fx22-high] — proved. When the cost of an edge is at least the cost of all but one of its vertices, strong images consist of whole components. The ordered category is Ramsey and has exact colimits, and its limit group is extremely amenable. Preprint p. 2, Theorem 1.3 p. 4, partite argument in §2; Preprint Theorem 4.29, pp. 65–66; Preprint Theorem 2.13 p. 13, after Remarks 2.19 pp. 14–15, Remark 3.2 and Theorem 3.4 pp. 18–19, Lemma 3.6 p. 19, Theorem 3.8 pp. 20–21, Corollary 3.11 p. 21, Theorem 3.16(1) p. 23 and paragraph after Remarks 4.19 p. 29

- Lemma 1.143 [lem:fx22-atom] — proved. Below this threshold an explicit finite hypergraph has only singletons as proper nonempty strong subsets and predimension at most half its vertex cost. Preprint Theorem 2.13 p. 13, after Remarks 2.19 pp. 14–15, Remark 3.2 and Theorem 3.4 pp. 18–19, Lemma 3.6 p. 19, Theorem 3.8 pp. 20–21, Corollary 3.11 p. 21, Theorem 3.16(1) p. 23 and paragraph after Remarks 4.19 p. 29

- Theorem 1.144 [thm:fx22-nonexact] — proved. The corresponding column is split injective at every object and zero after passing to colimits. The failure of exactness holds over every nonzero unital ring. Theorem 4.11, nonzero coefficient rings

- Theorem 1.145 [thm:fx22-amenability] — proved. The same threshold characterizes amenability of the ordered limit group. Below it the unordered limit group is also nonamenable. Preprint Theorem 2.13 p. 13, after Remarks 2.19 pp. 14–15, Remark 3.2 and Theorem 3.4 pp. 18–19, Lemma 3.6 p. 19, Theorem 3.8 pp. 20–21, Corollary 3.11 p. 21, Theorem 3.16(1) p. 23 and paragraph after Remarks 4.19 p. 29

- Proposition 1.146 [prop:fx22-shadow] — proved. The shadow of a positive hypergraph has a uniform linear edge bound precisely above the cost of all but two vertices. A sparse ternary relation can have a complete shadow on an arbitrarily large subset. Preprint Theorem 2.13 p. 13, after Remarks 2.19 pp. 14–15, Remark 3.2 and Theorem 3.4 pp. 18–19, Lemma 3.6 p. 19, Theorem 3.8 pp. 20–21, Corollary 3.11 p. 21, Theorem 3.16(1) p. 23 and paragraph after Remarks 4.19 p. 29

- Theorem 1.147 [thm:fx22-no-precompact] — proved. Below the exactness threshold neither ordered nor unordered limits admit a co-precompact amenable subgroup. Preprint Theorem 2.13 p. 13, after Remarks 2.19 pp. 14–15, Remark 3.2 and Theorem 3.4 pp. 18–19, Lemma 3.6 p. 19, Theorem 3.8 pp. 20–21, Corollary 3.11 p. 21, Theorem 3.16(1) p. 23 and paragraph after Remarks 4.19 p. 29

- Corollary 1.148 [cor:fx22-table] — proved. The family is always totally aspherical and never filtered. No filtered category can map to it by a final functor. Preprint Theorem 2.13 p. 13, after Remarks 2.19 pp. 14–15, Remark 3.2 and Theorem 3.4 pp. 18–19, Lemma 3.6 p. 19, Theorem 3.8 pp. 20–21, Corollary 3.11 p. 21, Theorem 3.16(1) p. 23 and paragraph after Remarks 4.19 p. 29; Montpellier 157-1, scans 140–141, 174–177 and 190–192, especially Proposition 2.15 and Corollaries 2.16–2.18.

- Proposition 1.149 [prop:fx22-five] — proved. Five triples can simultaneously equalize three point maps over the integers for the indicated costs even when exactness fails. Theorem 4.11, nonzero coefficient rings

- Theorem 1.150 [thm:fx22-unordered] — proved. For unordered ternary structures averaging solves the one-edge problem over the rationals. A rigid twelve-vertex witness obstructs exactness over every nonzero unital ring. Figure 1 p. 366 and Theorem 2.3 p. 368, preceding type calculation on pp. 367–368; Theorem 4.11, nonzero coefficient rings

- Proposition 1.151 [prop:fx22-expansion] — proved. A Ramsey source with finite hom-sets and common successors cannot be final in the ordered ternary example. The first derived colimit of every ordinary left Kan extension from that source vanishes. Tags 0130 and 0132, Lemmas 12.25.1 and 12.25.3 in supplied TAGS.tsv

## Tests for total asphericity — 2026-12-10T18:30:57.982747+00:00

- Lemma 1.152 [lem:boundary-cylinder-cover] — proved. A mapping cylinder covered by two full sieves computes a one-point extension as a homotopy pushout. In the comma over the added point only the diagonal triples map to the last object. Section 1, Theorem A p. 93 and its comma dual.

- Proposition 1.153 [prop:reached-point-asphericity] — proved. Under the full square axiom, asphericity in the generated cosieve is equivalent to membership in the localizer after every change of complement. Testing the reached points suffices. Chapter XII, manuscript pp. 84–85, Montpellier 157-3, scans 135–136, Proposition 7 and its corollary.

- Lemma 1.154 [par:truncation-relative] — proved. The relative localizer axiom for truncations follows by comparing the two realizations of a bisimplicial category of strings. Higher Topos Theory, Proposition 5.5.6.18, p. 497 of the 9 April 2017 PDF.; Corollary 9.2.15, p. 369; Proposition 9.2.17(a)–(b), pp. 369–370.

- Proposition 1.155 [prop:aspherical-final-transfer] — proved. When the two-sphere is aspherical, final functors preserve asphericity, so totality and asphericity agree on all small categories. Corollary 9.2.15, p. 369; Proposition 9.2.17(a)–(b), pp. 369–370.; Section 1, Theorem A p. 93 and its comma dual.

- Corollary 1.156 [cor:aspherical-presheaf-range] — proved. For all presheaves the converse from totality to totality of the elements holds exactly when the two-sphere is aspherical. Corollary 9.2.15, p. 369; Proposition 9.2.17(a)–(b), pp. 369–370.; Chapter XII, manuscript pp. 84–85, Montpellier 157-3, scans 135–136, Proposition 7 and its corollary.

- Theorem 1.157 [thm:aspherical-sieve-composition] — proved. In this range either class of generalized Dwyer sieves composes precisely when every nonempty category is aspherical. Corollary 9.2.15, p. 369; Proposition 9.2.17(a)–(b), pp. 369–370.; Chapter XII, manuscript pp. 84–85, Montpellier 157-3, scans 135–136, Proposition 7 and its corollary.

- Proposition 1.158 [prop:boundary-ind-adjoint] — proved. The restricted Yoneda functor on the generated cosieve takes values in the ind-category exactly for filtered reached slices. Even the total weak sieve condition does not imply this test. Chapter XII, manuscript pp. 84–85, Montpellier 157-3, scans 135–136, Proposition 7 and its corollary.; Categories, Lemma 4.3.5, Tag 001P; filtered criterion via prop:actions-flat-extension.

- Counterexample 1.159 [cex:split-weight-flat-sieve] — proved. The three-label idempotent example gives a discretely flat strict sieve that is neither total nor equipped with an ind-right adjoint. Theorem 1.6 p. 9, for the previous comparison to discrete flatness.

- Proposition 1.160 [prop:total-rectangular-bands] — proved. A unitized nonempty rectangular band is filtered or totally aspherical for weak equivalences or nonzero homology coefficients exactly when it has one column. A.2 and A.4, pp. 368–370; correction and comparison in C.1 and C.2, pp. 384–389.

- Proposition 1.161 [prop:total-action-fixed-point] — proved. A natural endomorphism of a connected nonempty action of a weakly total category fixes a label somewhere. Invariant signed mass needs an additional transport argument. A.2 and A.4, pp. 368–370; correction and comparison in C.1 and C.2, pp. 384–389.

## Probability weights and compact convex limits — 2026-12-10T18:34:30.546084+00:00

- Proposition 1.163 [prop:convex-marginals] — proved. The sum of the two marginal distances is at least one plus three times the largest probability weight, for the ordered triples and the repaired categories of stages. Theorem 1.5, p. 6, Hall matching covering the left side.

- Counterexample 1.164 [cex:convex-limits] — proved. Nonempty compact convex polytopes with affine transition maps can have empty inverse limit, even on a countable totally aspherical index. Theorem 1.5, p. 6, Hall matching covering the left side.; Section 2.5.1, pp. 46–48, positive distance for two disjoint compact convex sets.

## Columns, cycles and changes of coefficients — 2026-12-10T18:37:37.524124+00:00

- Lemma 1.165 [lem:cf23-row] — proved. For a row of differences the kernel augmentations measure the first two derived colimits of its action quotient. IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.

- Proposition 1.166 [prop:cf23-column] — proved. For the transposed column, the quotient by all augmentations of simultaneous annihilators measures the obstruction in degree one. Section 1, pp. 569–571, integral finite relations.

- Proposition 1.167 [prop:cf23-linear] — proved. With common successors in each component, testing a single relation of augmentation zero detects exactness over a nonzero commutative ring. Section 1, pp. 569–571, integral finite relations.

- Lemma 1.168 [lem:cf23-normal] — proved. A zero class in an abelian colimit with common successors admits a finite presentation by differences at a single target. Tag 002P, Lemma 4.14.12, coequalizer formula.

- Proposition 1.169 [prop:cf23-equality] — proved. On a quasi-filtered index, equality in the set colimit admits an affine equalizer. For equality in the abelian colimit the analogous test is equivalent to exactness. Section 1, pp. 569–571, integral finite relations.

- Counterexample 1.170 [ex:cf23-set] — proved. Even on an exact total category the surjection from a set colimit of underlying sets to the underlying abelian colimit can fail to be injective. II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23; via 1.37.

- Counterexample 1.171 [ex:cf23-pin] — proved. Marking a generator of a Boolean algebra can destroy an equality upon passage to the additive colimit over the marked component. II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23; via 1.37.

- Proposition 1.172 [prop:cf23-sum] — proved. The quotient by the sum of the two separate kernels has the same first obstruction as the simultaneous column on a total category. IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.

- Proposition 1.173 [prop:cf23-mixed] — proved. For three arrows the obstruction measures the kernel on passing from cycles involving two colours to all cycles in the colimit. IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.

- Corollary 1.174 [cor:cf23-necessary] — proved. An obstructing triple requires mixed cycles and at least two differences in every presentation of the indicated zero class. Tag 002P, Lemma 4.14.12, coequalizer formula.

- Corollary 1.175 [cor:cf23-three] — proved. Among total categories, three arrows are necessary and sufficient to obstruct simultaneous affine equalization over each nonzero unital ring. Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.; Section 1, pp. 569–571, integral finite relations.

- Proposition 1.176 [prop:cf23-fields] — proved. The rationals and all prime fields together detect exactness of abelian colimits on every small category. Tag 00DB, Lemma 10.8.8, directed colimits of modules.

- Lemma 1.177 [lem:cf23-restrict] — proved. Acyclicity of the overlying comma categories through degree one suffices for the derived comparison through degree one. IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.

- Theorem 1.178 [thm:cf23-bounded] — proved. Uniformly bounded finite values force vanishing in degree one on a quasi-filtered category and in every positive degree on a total category. Tag 00DB, Lemma 10.8.8, directed colimits of modules.; Section 1, Proposition 1 p. 90 and Proposition 2 p. 92, transport and homotopies.

- Proposition 1.179 [prop:cf23-replacement] — proved. Even agreement in degree one with an obstructing column can be impossible for diagrams built by the specified operations on permutation modules. Tag 00DB, Lemma 10.8.8, directed colimits of modules.

- Counterexample 1.180 [ex:cf23-torsion] — proved. A finite filtered example has torsion of order three in a column, ruling out membership in the permutation class over the integers. Tag 00DB, Lemma 10.8.8, directed colimits of modules.

- Counterexample 1.181 [ex:cf23-eigen] — proved. An automorphism obstructs membership even for a torsion-free integral column and its rationalization on a filtered category. Tag 00DB, Lemma 10.8.8, directed colimits of modules.

- Lemma 1.182 [lem:cf23-path] — proved. A loose path of length three can be attached strongly without assuming its pair of endpoints strong. Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.

- Lemma 1.183 [lem:cf23-cycle] — proved. In every loose cycle of length at least four, each point and each edge is strong. Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.

- Proposition 1.184 [prop:cf23-functor] — proved. Attaching loose paths to a common centre defines an endofunctor with natural maps from the identity and a constant. Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.; Section 1, Proposition 1 p. 90 and Proposition 2 p. 92, transport and homotopies.

- Theorem 1.185 [thm:cf23-contract] — proved. The category of elements contracts for every quotient of the binary action in the full predimension examples. Section 1, Proposition 1 p. 90 and Proposition 2 p. 92, transport and homotopies.

- Proposition 1.186 [prop:cf23-binary] — proved. The binary kernel has only the augmentation in its colimit, in contrast to the protected cycles of the stage construction. Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.; IV.3.5–3.7, chapter pp. 28–30; simplicial replacement via 1.27.

- Proposition 1.187 [prop:cf23-ramsey] — proved. A finite number of colours depending on the pattern suffices for integral affine equalization even with infinite hom-sets. Section 1, pp. 569–571, integral finite relations.; Tag 01D7, Lemma 15.55.1, injectivity and divisibility.

- Proposition 1.188 [prop:cf23-cyclic] — proved. Independent linear and cyclic orders give a simply connected category with infinite cyclic second homology. Five arrows obstruct simultaneous equalization over all nonzero unital rings. Theorem 1, p. 3, simplicial realization as comparison only.

## Open subgroups and the homotopy types of actions — 2026-12-10T18:46:11.299340+00:00

- Theorem 1.189 [thm:fb23-saturation] — proved. Saturation replaces an action by smooth orbits without changing the weak homotopy type of its elements under the stated assumptions. §1 Theorem A, p. 93 published pagination, p. 85 in linked scan. Proof on subsequent pages.; Proposition 3.2 p. 7, Theorem 4.10 p. 13 and §5

- Proposition 1.190 [prop:fb23-model] — proved. Parametrized embeddings give a contractible space with quotient the classifying space of the open subgroup category. Thm 3 p. 646, statement of setting p. 639, reprinted in Warwick thesis, PDF pp. 5–12; Thm 1.9(ii) p. 7, §5.2 pp. 31–32

- Proposition 1.191 [prop:fb23-fundamental] — proved. The fundamental group of that quotient is the open subgroup modulo the subgroup generated by its admissible pointwise stabilizers. Thm 3 p. 646, statement of setting p. 639, reprinted in Warwick thesis, PDF pp. 5–12; Prop. 1.26 p. 50, Prop. 1.33 p. 61, Thm 1.38 p. 67, Thm 4.5 p. 346, Prop. A.1 p. 520

- Proposition 1.192 [prop:fb23-no-quotients] — proved. Quasi-filteredness excludes nontrivial discrete quotients of every open subgroup. Proposition 3.2 p. 7, Theorem 4.10 p. 13 and §5

- Theorem 1.193 [thm:fb23-dictionary] — proved. The constant left orbit module detects exactness. Recognizing a classifying space also requires the fixed spaces. §2 pp. 34–36; §2 pp. 3–4; Thm 1.9(ii) p. 7, §5.2 pp. 31–32

- Counterexample 1.194 [ex:fb23-topology] — proved. An action continuous in every simplicial degree need not be continuous for the ordinary product with the CW realization. Prop. 1.26 p. 50, Prop. 1.33 p. 61, Thm 1.38 p. 67, Thm 4.5 p. 346, Prop. A.1 p. 520

- Theorem 1.195 [thm:fb23-op-total] — proved. For pointwise supports and functorial amalgams over nonempty bases, each action component contracts or projects by a weak equivalence to the base. §1 Theorem A, p. 93 published pagination, p. 85 in linked scan. Proof on subsequent pages.

- Proposition 1.196 [prop:fb23-extensions] — proved. Under strong amalgamation over nonempty bases a finite extension of a nonempty pointwise support gives the classifying space of its finite quotient. Empty support behaves differently. Prop. 1.26 p. 50, Prop. 1.33 p. 61, Thm 1.38 p. 67, Thm 4.5 p. 346, Prop. A.1 p. 520

- Corollary 1.197 [cor:fb23-wei] — proved. With functorial empty-base amalgamation as well, weak elimination of imaginaries identifies the pointwise condition with both quasi-filteredness and totality. Proposition 3.2 p. 7, Theorem 4.10 p. 13 and §5

- Proposition 1.198 [prop:fb23-intersection] — proved. Rigidity and generation of intersection stabilizers give pointwise supports when intersections remain admissible. Omitting singleton orders destroys the conclusion. Fact 9.2, Thm 9.3, Cor. 9.5, Prop. 9.12 pp. 28–31, Thm 10.3 pp. 34–35

- Proposition 1.199 [prop:fb23-incidence] — proved. A connected bipartite graph of translates gives the precise finite chain condition for generating the intersection stabilizer. Fact 9.2, Thm 9.3, Cor. 9.5, Prop. 9.12 pp. 28–31, Thm 10.3 pp. 34–35

- Proposition 1.200 [prop:fb23-bridge] — proved. Two orders can be controlled simultaneously in the alternating extension of induced poset embeddings by adding finitely many points. arXiv:2612.13409v1, Lemmas 2.2 and 3.1 p. 3, Theorem 3.2 p. 4

- Corollary 1.201 [cor:fb23-poset-op] — proved. Independent linear orders on finite posets give pointwise supports and totality. Fact 9.2, Thm 9.3, Cor. 9.5, Prop. 9.12 pp. 28–31, Thm 10.3 pp. 34–35; arXiv:2612.13409v1, Lemmas 2.2 and 3.1 p. 3, Theorem 3.2 p. 4

- Proposition 1.202 [prop:fb23-relational] — proved. Finite relational free amalgams with an independent order admit alternating chains of induced embeddings. observation before Theorem 1.2, p. 3

- Lemma 1.203 [lem:fb23-weights] — proved. Alternating signs on blocks of a linear extension give consistent integer weights of mass one for induced subposets. arXiv:2204.04526v2, Example 3.5 p. 21, Proposition 4.8 p. 31, Theorem 16.7 p. 119, Remark 16.8 p. 120; Theorem 1.4 and §4, including the Euler measure discussion

- Theorem 1.204 [thm:fb23-poset-exact] — proved. For independently ordered posets exactness over every unital ring coexists with failure of amenability. Compact abelian torsors and convex sets give distinct limit tests. Prop. 2.1 pp. 76–77 and Remark 3.2 pp. 78–79; Theorem 1.3 and Corollary 1.4(3) pp. 3–4; Thm 4.8 p. 25, §6 Thms 6.4 and 6.6, Lemma 6.7, Cor. 6.8 pp. 30–32; Theorem 1.4 and §4, including the Euler measure discussion

- Lemma 1.205 [lem:fb23-markers] — proved. Adding markers for the equivalence classes yields least closed supports in both orders and describes their finite symmetries. Fact 9.2, Thm 9.3, Cor. 9.5, Prop. 9.12 pp. 28–31, Thm 10.3 pp. 34–35

- Theorem 1.206 [thm:fb23-equivalence] — proved. Convexly ordered equivalence structures have contractible components. An independent order realizes classifying spaces of arbitrary subgroups of the finite permutation groups. Thm 4.8 p. 25, §6 Thms 6.4 and 6.6, Lemma 6.7, Cor. 6.8 pp. 30–32

- Proposition 1.207 [prop:fb23-cyclic] — proved. For independent linear and cyclic orders the empty support carries nonzero second homology and the other point supports give contractible spaces. Fact 9.2, Thm 9.3, Cor. 9.5, Prop. 9.12 pp. 28–31, Thm 10.3 pp. 34–35

- Proposition 1.208 [prop:fb23-projection] — proved. Projecting labels from the universal simplicial cover distinguishes finite point stabilizers from preimages of deck subgroups. Proposition I.5.2, Corollary I.5.3(2) pp. 21–22, Theorem III.2.4 p. 150, Corollary III.2.7 p. 153

- Corollary 1.209 [cor:fb23-gaps] — proved. Every positive connectivity gap in the stated range occurs at a proper open subgroup of prescribed finite index greater than one or countably infinite index. Proposition I.5.2, Corollary I.5.3(2) pp. 21–22, Theorem III.2.4 p. 150, Corollary III.2.7 p. 153

- Corollary 1.210 [cor:cf23-quasi] — proved. For the two orders, signed loops equalize every pair though no simultaneous affine equalizer exists for the specified five arrows. §1 Theorem A, p. 93 published pagination, p. 85 in linked scan. Proof on subsequent pages.; Fact 9.2, Thm 9.3, Cor. 9.5, Prop. 9.12 pp. 28–31, Thm 10.3 pp. 34–35

## Compact limits and positive truncations — 2026-12-10T18:59:15.019995+00:00

- Theorem 1.211 [thm:compact-patterns] — proved. On an index with common successors the compact inverse limit property is equivalent to a Ramsey test on finite patterns, even for infinite hom-sets. Tag 08ZU, Theorem 5.14.4, Tychonoff theorem.

- Corollary 1.212 [cor:compact-exactness] — proved. The compact property alone gives exactness over every unital ring, with no directedness assumption. Tag 08ZU, Theorem 5.14.4, Tychonoff theorem.; Tag 01D7, Lemma 15.55.1, injectivity and divisibility.

- Proposition 1.213 [prop:compact-bounded-fibres] — proved. Uniformly bounded nonempty finite presheaves on a quasi-filtered category have a compatible point. Tag 086J, Lemma 4.21.7, the filtered finite-set test in its stated variance, and 1.213.

- Counterexample 1.214 [cex:compact-colours] — proved. Two colours on the vertices of each ordered hypergraph give a finite-valued diagram with empty limit over a countable total category. The fibre sizes are unbounded. Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.

- Proposition 1.215 [prop:compact-minimal-family] — proved. A smallest obstructing family on a total category stays pairwise distinct under every postcomposition and has no return arrow. Tag 086J, Lemma 4.21.7, the filtered finite-set test in its stated variance, and 1.213.

- Corollary 1.216 [cor:compact-ordered-graphs] — proved. Finite ordered graphs and ordered directed relations have exact colimits over every unital ring. Corollary 4.3, p. 51, conventions pp. 3, 6. Structural Ramsey, not the new signed certificates or optimality.

- Proposition 1.217 [prop:compact-path-vertices] — proved. The three point maps into an ordered path admit a signed equalizer on six vertices. Corollary 4.3, p. 51, conventions pp. 3, 6. Structural Ramsey, not the new signed certificates or optimality.

- Proposition 1.218 [prop:compact-path-edges] — proved. Two paths of distinct lengths between the same edges give an integral equalizer of the edge maps on seven vertices. Corollary 4.3, p. 51, conventions pp. 3, 6. Structural Ramsey, not the new signed certificates or optimality.

- Proposition 1.219 [par:compact-graph-minimum] — proved. Six vertices for the point maps and seven for the edge maps are necessary for integral affine equalization of the ordered path. Corollary 4.3, p. 51, conventions pp. 3, 6. Structural Ramsey, not the new signed certificates or optimality.

- Lemma 1.220 [par:limits-typing] — proved. The two comma tests use the source of the functor and the source of the presheaf, respectively. II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23; via 1.37.; Chapter XII, pp. 88–89, 157-3 PDF 139–140, edition 62–63.; 134-5 pp. 214 and 227, Propositions 1(iii) and 3. Contrast only.

- Proposition 1.221 [prop:limits-inclusions] — proved. Among connected nonempty categories the implications from filteredness to exactness, totality and quasi-filteredness are all strict. Section 1, pp. 569–571, integral finite relations.; Hexagon 2611.01026v1, Proposition 3.2, p. 7; Theorem 4.10 p. 13. For the strong embedding argument see also 1.75 and 1.76.

- Proposition 1.222 [prop:limits-truncation-test] — proved. On a connected nonempty total category either siftedness or preservation of a single positive level on abelian Eilenberg–Mac Lane diagrams detects filteredness. II, Corollary 2.17 and subsequent discussion, ms. 34–36ter, edition 21–23; via 1.37.; Section 1, pp. 569–571, integral finite relations.

- Theorem 1.223 [thm:limits-positive-truncations] — proved. Preservation of one fixed positive truncation level is equivalent to filteredness of every universal covering category. Section 1, Proposition 1 p. 90 and Proposition 2 p. 92, transport and homotopies.; Theorems 4.32 pp. 366–367, 3B.6 p. 275, 4.57 pp. 393–394; Example 2.40 pp. 143–144.

## Independently ordered vector spaces — 2026-12-10T19:12:29.194210+00:00

- Proposition 1.224 [prop:ov23-structure] — proved. In independently ordered vector spaces over a finite field every open subgroup fixes a least finite subspace pointwise and is its stabilizer. The index category is total. Theorem 2.6 p. 8, Theorem 2.13 p. 13.; 157-1, scans 140–141, 174–177, 190–192; Proposition 2.15 and Corollaries 2.16–18, filtered presentation comparison, not the ordered vector theorem.

- Theorem 1.225 [thm:ov23-amenability] — proved. Over every finite field the homogeneous group is amenable, and compact convex inverse systems on these spaces have compatible points. Theorem 1.3 p. 4, ordered free amalgamation in languages with set-valued functions.; AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.; Tag 08ZU, Theorem 5.14.4, compactness of products as in 1.211.

- Proposition 1.226 [prop:ov23-parity] — proved. Five particular binary planes force the mass of any simultaneous equalizer into the ideal generated by two. AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.; AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Corollary 1.227 [cor:ov23-counter] — proved. The binary example satisfies the compact convex property and fails the compact torsor property, even for finite vector groups. AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.; Theorem 2.6 p. 8, Theorem 2.13 p. 13.

- Proposition 1.228 [prop:ov23-torsion] — proved. A diagram of free abelian groups of finite rank at each object has a class of order two in its ordinary colimit. AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.; AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Proposition 1.229 [prop:ov23-fiber] — proved. Two factorizations of a line inclusion prevent the pullback on natural orders from lifting in the specified bases to maps of free monoids. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Lemma 1.230 [lem:ov23-basis] — proved. Adding an independently ordered basis gives Ramsey classes and exact colimits over every unital ring. Theorem 4.46, pp. 75–76. Tuples with repetitions and their own order.; Theorem 1.3 p. 4, ordered free amalgamation in languages with set-valued functions.; AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.

- Lemma 1.231 [lem:ov23-cover] — proved. A common mass in the kernel after taking an exact colimit lifts to an actual equalizing combination with that mass. AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.

- Lemma 1.232 [lem:ov23-words] — proved. Identical margins of complete words yield actual ordered embeddings with the same equalizing mass. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Theorem 1.233 [thm:ov23-rational] — proved. For target dimension \(d\) over a field of size \(q\), a mass of \((q^d-1)!\) suffices, giving rational exactness. AI work, Hexagon 2611.01041v1, Theorem 1.5 pp. 3 and 10–13, Lemmas 3.4 pp. 6–7 and 5.1 p. 12.; AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Theorem 1.234 [thm:ov23-full] — proved. After inverting the field size, signed distributions on complete words can be chosen compatibly through each fixed dimension. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Remark 1.235 [rem:ov23-bounds] — proved. The binary construction bounds the word lengths and powers of two needed to clear denominators explicitly. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Proposition 1.236 [prop:ov23-padding] — proved. A common finite length can be imposed even before deleting zero coordinates, with equality of all restricted distributions. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Theorem 1.237 [thm:ov23-criterion] — proved. In characteristic two, exactness on independently ordered spaces is equivalent to invertibility of two in the coefficient ring. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Proposition 1.238 [prop:ov23-fano] — proved. For the plane margins on natural orders, eight ordered binary three-spaces up to isomorphism have least positive integral mass one and twenty-two have mass two. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Proposition 1.239 [prop:ov23-three] — proved. A code with each nonzero functional appearing once can force divisibility of the mass by three. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

- Theorem 1.240 [thm:ov23-small] — proved. Mass sixteen suffices for actual embeddings in binary dimension at most three, mass four suffices for the natural three-space, and order 1247635 has minimum two for its seven plane maps. AI work, Hexagon 2611.01430v1, Theorems 1.1–4 pp. 2–3; Lemma 4.2 p. 7; Theorem 5.1 and Lemmas 5.2–3 pp. 8–10; Remark 5.4 p. 10; Proposition 10.1 p. 22 and Lemma 11.1 p. 23. Use restricted to the matched part of this statement, as recorded in the comparison.

## Natural orders and actual equalizers — 2026-12-10T19:27:34.903791+00:00

- Theorem 1.241 [thm:ov23-mass-two] — proved. Integer weights on permutations of the seven functionals, combined with mass sixteen, give actual mass two through dimension three and mass one in two specified cases. Hexagon 2611.01430v1, Theorems 1.3–1.4, p. 3 and §11 pp. 22–24 (precursor bounds and marginal count only).

- Theorem 1.242 [thm:ov24-natural-lift] — proved. For every binary family the possible integral masses of equalizing sums of embeddings are exactly those of compatible measures on natural orders. For the seven planes the minimum is one on eight types and two on twenty-two. Hexagon 2611.01430v1, Theorems 1.3–1.4, p. 3 and §11 pp. 22–24 (precursor bounds and marginal count only). Corollary 2 p. 428, definitions pp. 418–419, correction to p. 429 in Errata p. 327; preprint pp. 33–34 before Theorem 6.12.


### One bound per zigzag

Theorem 1.243, thm:uniform24, proved. A small category of monomorphisms embeds fully into a quasi-filtered category of monomorphisms exactly when each closed zigzag has a walk bound uniform over the sources. Correction from earlier project, draft COL-AKR-uniform, Theorem 26.1. Jiří Adámek, Václav Koubek and Jan Reiterman, 1981, corrected quantifier at 372–375. records/uniform24/COMPARISON.md

## Smooth coinvariants and ordered cocycles — 2026-12-10T20:10:36.792603+00:00

- Theorem 1.244 [thm:avg23-coinvariants] — proved. The colimit over embeddings is the quotient of the directed colimit over inclusions by the smooth action, over any unital coefficient ring. ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4; Stacks00DB, Tag 00DB Hexagon 2611.01041v1, Theorem 1.2, pp. 2, 4, uses the broader invariant family and commutative scalars. Retain both that family and the noncommutative extension. The optional empty stage and topos conclusion are explicit. No strong disjoint amalgamation is needed.

- Proposition 1.245 [prop:avg23-averaging] — proved. Dense subgroups give the same coinvariants. Dense directed unions of compact subgroups give exact coinvariants when the orders of their finite continuous quotients are units. Stacks00DB, Tag 00DB The full directed and central-unit scope is the correction recorded on integration line 154. The archived increasing-sequence rational case is included.

- Proposition 1.246 [prop:avg23-finite-index] — proved. Exactness over every prime field precludes a proper finite-index inclusion between open subgroups. Integral exactness or quasi-filteredness forces rigidity of all finite strong stages. thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable Use disjoint supports before the quotient and free cycles of precomposition afterwards. The integer is central, so even a one-sided inverse is an inverse.

- Proposition 1.247 [prop:avg23-discrete] — proved. For a discrete group and a nonzero unital ring the criterion is local finiteness with invertible finite subgroup orders, also for noncommutative coefficients. VillamayorAvg23, Theorems 7–8 pp. 947–948 For commutative scalars this is Villamayor after identifying the flat dimension of the augmentation. As on integration line 157, allow noncommutative scalars. The difference kernel gives a direct proof and the flat-module argument is retained.

- Theorem 1.248 [thm:avg23-convex] — proved. For strong embeddings, amenability is equivalent both to simultaneous approximation of finitely many marginals by probabilities and to existence of compatible points in compact convex diagrams. MooreAvg23, Theorem 7.1(5)–(6), Remark 7.2, p. 16; BoydVandenbergheCC, §2.5.1 pp. 46–48; thm:compact-patterns; ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4 Moore gives ordinary ages and credits Tsankov. Keep the archive's strong extension, the arbitrary finite-hom directed comparison and both group proofs. The separation uses exactly one test per marginal, independent of target size.

- Theorem 1.250 [thm:avg23-signed-averaging] — proved. A normalized invariant weight on clopen sets gives a natural section on smooth coinvariants for a co-precompact subgroup. Over a field exactness for the ambient group supplies the weight. ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4; Stacks01D7, Tag 01D7; EvansPermutationFx22, Lemma 3.7(i), p. 17 Hexagon 2611.01041v1, Theorem 1.3, pp. 2, 7–8, includes nonclosed subgroups and scalar extension. Use the inverse limit of finite orbit partitions before separating points. Extreme amenability implies exactness via compact character extension without requiring a countable subgroup presentation. For a nonzero commutative rational algebra the descent to rational coefficients is by retracting the finite equations as well as the invariant weights.

- Corollary 1.251 [cor:avg23-metrizable-umf-exact] — proved. For an amenable group in the presentation, metrizability of the universal minimal flow suffices for rational exactness. ZuckerAvg23, Theorem 8.14, p. 28; BMTAvg23, Theorem 1.1, p. 1; ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4 Zucker supplies the canonical age expansion. Ben Yaacov, Melleray and Tsankov give the required subgroup directly. Signed averaging gives the rational conclusion in the original presentation.

- Proposition 1.252 [prop:avg23-distortion-gate] — proved. If amenability holds and rational exactness fails, the image of one difference map has a sequence of quotient norm one tending to zero in the ambient norm. thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable The functional is well defined because finite supports fit in one strong stage. Retain the norm distinction. This does not by itself decide the case of any other presentation.

- Theorem 1.254 [thm:avg23-profinite] — proved. Vanishing of the first derived limit on profinite abelian diagrams is equivalent to exactness over every prime field and to vanishing in all positive degrees on the same inverse diagrams. DjamentAvg23, §2.1.2 p. 7 after (2.1); Stacks01D7, Tag 01D7; Stacks00DB, Tag 00DB Use the primary decomposition already in prop:cf23-fields and evaluation on finite quotients. Integration line 150 has no EID. Its file and label C:profinite at line 96 match.

- Proposition 1.255 [prop:avg23-arithmetic-pairs] — proved. With common successors a modular mass-one equalizer of two arrows lifts rationally at that target. Solutions at all primes together imply an integral solution. thm:weak-terminal-filtered, par:tn21-quasi and the direct incidence calculation. The direct coefficient lift and the period-reduction proof include the weak terminal conclusion. The 1976 attribution is not used as a substitute for the proof.

- Lemma 1.256 [lem:avg23-perfect-marginals] — proved. Given finitely many quotients of an abelian group, if multiplication by \(p\) is bijective on the group and each quotient, pairwise compatible residues in their \(\mathbb F_p\)-algebras lift simultaneously. Brion–Kumar, BKAvg23 Proposition 1.2.1, pp. 12–13, and MaszczykCRT Corollary 5, pp. 8–9 The lifting theorem itself is Maszczyk's generalized Chinese remainder comparison. The perfect-group application uses intersection equals product by taking pth roots and also the radical argument. Brion and Kumar provide a related splitting comparison.

- Lemma 1.257 [lem:avg23-primitive-weights] — proved. Unique divisibility by \(p\) in the group of labels gives compatible primitive weights over \(\mathbb F_p\). lem:avg23-perfect-marginals; Stacks019G, Stacks019C and Stacks08P1, Hatcher2002 Corollary 3B.7 p. 276, Hovey1999 Lemma 3.1.8 p. 77 Extend the rational statement by the proof of C4:field-profile. In degree zero the restricted closed cochain extends by a constant. The empty marginal forces mass one.

- Proposition 1.258 [prop:avg23-triangle] — proved. On a rational triangle of value one, \(2p-1\) primitives suffice for integral weights whose three marginals reduce to the unit mass at zero modulo \(p\). Explicit calculation, C4_addendum.tex lines 392–412 and checks.py. The CSV statement includes the proof in outline. Original integral weights and all marginals are compared through the exact-arithmetic output. The reduction is on weights, not on rational labels. The claim is a proved computation.

- Proposition 1.259 [prop:s25-triangle-bounds] — proved. The least support of a signed integral witness on a triangle grows logarithmically with the prime \(p\). It lies between \(1+\lceil3\log_3 p\rceil\) and \(5\lfloor\log_2 p\rfloor\). Direct argument from the incidence matrix, using prop:avg23-triangle for context. The original construction has linear support. See records/averaging24/ROOT_TRIANGLE_BEFORE.md and COMPARISON.md for the sources compared.

- Proposition 1.260 [prop:avg23-rational-primitive-criterion] — proved. For labels in \(\mathbb Q\), a mass-one equalizer for a fixed family exists over the integers precisely when it exists over the rationals, or equivalently when one target primitive restricts equally. EHNFreeFx22, Theorem 1.3 p. 4 and Lemma lem:tn21-cocycles The averaging stays in the actual coefficient group for rational labels. Lifting to a single Ramsey pair gives the integral witness. No such equivalence for arbitrary finite labels is asserted.

- Theorem 1.261 [thm:avg23-finite-cocycles] — proved. For a finite nonzero group of cocycle labels, exactness is equivalent to invertibility of its order, although the limit group has no proper finite indices between open subgroups. EHNFreeFx22, Theorem 1.3 p. 4 and Lemma lem:tn21-cocycles; EvansHubickaNesetrilSparseGraphs2019, Theorems 2.6 and 2.13, preprint pp. 8, 13; ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4 The label Refuted concerns two proposed converses, while the arithmetic classification is proved. The uniform expansion argument and the finite two-block obstruction also work over a noncommutative ring. The open-subgroup calculation is already printed for all countable coefficients.

- Corollary 1.262 [cor:avg23-field-profile] — proved. For ordered cocycles with countable abelian labels, exactness over \(\mathbb F_p\) is equivalent to unique divisibility by \(p\). Over \(\mathbb Q\) the criterion is torsion and over \(\mathbb Z\) it is triviality of the label group. EHNFreeFx22, Theorem 1.3 p. 4 and Lemma lem:tn21-cocycles; Stacks01D7, Tag 01D7; Stacks019G, Stacks019C and Stacks08P1, Hatcher2002 Corollary 3B.7 p. 276, Hovey1999 Lemma 3.1.8 p. 77 The long exact coefficient sequence separates surjectivity and injectivity of multiplication by p. Sufficiency uses equalizers of arbitrary families, independent of constant homology. A second proof uses the draft’s Dold–Kan argument with the relative boundary filling supplied here.

- Proposition 1.263 [prop:avg23-prime-profile] — proved. Exactness over a commutative ring is detected at the prime fields in the image of its spectrum. Every subset of \(\operatorname{Spec}\mathbb Z\) occurs as the exactness locus of a countable connected category with finite hom-sets. Stacks00BN, Stacks00E3, Stacks00DB, prop:cf23-fields, cor:avg23-field-profile. GrothendieckPredimension23, cote 157-1 scans 140–141, 174–177, 190–192. IDEAS names Theorem 1.4, second part. RESULTS_CITED identifies Theorem 14.4. Both describe the same ring criterion here. No restriction to finite rings, connected categories or rational exactness is imposed. Realizing the spectrum is separate from totality.

- Theorem 1.264 [thm:avg23-counterexample] — proved. Nonzero countable rational vector labels give quasi-filtered categories satisfying every profinite test of Theorem~\ref{thm:avg23-profinite} while failing rational exactness and totality. EHNFreeFx22, Theorem 1.3 p. 4 and Lemma lem:tn21-cocycles The proposed all-prime implication is refuted. The printed counterexample is proved, extending rational labels using the field criterion. Its base is not contractible, so it does not decide the restricted total case.

- Theorem 1.265 [thm:avg23-cocycle-amenability] — proved. All countable abelian groups of cocycle labels give amenable limit groups. For nonzero rational vector labels these groups have no extremely amenable co-precompact subgroup. EHNFreeFx22, Theorem 1.3 p. 4 and Lemma lem:tn21-cocycles; thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable The expanded finite configurations use finitely many colours even with infinitely many labels. Product averages are taken one cochain degree lower and then pushed forward. An explicit factor two handles oscillations among all pairs.

- Counterexample 1.266 [ex:avg23-translation] — proved. The integer translation example is amenable and fails exactness over every nonzero ring as well as quasi-filteredness and both stabilizer conditions. thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable The indexed CSV has no proof locator. The actual proof in sections/A.tex identifies the obstruction by a finitely supported shift. The example is a proved counterexample to an implication.

- Counterexample 1.267 [ex:avg23-fibred-translation] — proved. Replacing each integer by an ordered dense fibre restores functorial disjoint amalgamation over nonempty bases while preserving the translation obstruction. EvansHubickaNesetrilSparseGraphs2019, Theorems 2.6 and 2.13, preprint pp. 8, 13; thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable The second CSV row likewise omits the proof locator. The verified semidirect product gives the kernel and the obstruction pushes down to the integer coordinates.

- Proposition 1.268 [prop:avg23-equivalence-primes] — proved. A rotation of \(m\) distinct classes in an ordered equivalence relation obstructs exactness whenever \(m\) is a nonunit. thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable Keep the original four-point parity pair and the disjoint cyclic block construction. The assertion that odd characteristics work is false. The negative theorem recorded in this EID is true.

- Proposition 1.269 [prop:avg23-equivalence-rational] — proved. Equivalence relations with an independent linear order give rational exactness and amenability and fail quasi-filteredness and totality. EvansHubickaNesetrilSparseGraphs2019, Theorems 2.6 and 2.13, preprint pp. 8, 13; ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4 The kernel and symmetric quotient give the group proof. A second proof orders the classes independently of rows and averages over class orders. The open stabilizer calculations agree with thm:fb23-equivalence.

- Proposition 1.270 [prop:avg23-graphs] — proved. Finite graphs with induced embeddings give rational exactness and intersection generation. Exactness fails integrally and in every positive prime characteristic. AKLAvg23, Theorem 1.4 pp. 6–7; EHNFreeFx22, Theorem 1.3 p. 4 and Lemma lem:tn21-cocycles; MTAvg23, Lemma 2.7(i), preprint p. 7; thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable Credit the stronger dynamical conclusion to Angel, Kechris and Lyons and the generation identity to Macpherson and Tent. The exactness argument uses the uniform finite expansions and disjoint order fibres.

- Corollary 1.271 [cor:avg23-example-table] — proved. Ten strong presentations distinguish the tests by stabilizers, averaging, exactness and totality. None is filtered. EvansHubickaNesetrilSparseGraphs2019, Theorems 2.6 and 2.13, preprint pp. 8, 13; thm:avg23-coinvariants and thm:avg23-signed-averaging, as applicable Combine the previously printed parameter, poset and cyclic calculations with the examples just proved. The prime column is independent of p in all ten rows.

- Proposition 1.272 [prop:avg23-moduleinjectivization] — proved. On a total category, quotienting a module diagram by the elements eventually killed makes all transitions injective and preserves all derived colimits. Stacks00DB, Tag 00DB The locally zero representable quotient resolution independently gives a second proof. The archived free resolution is retained with the kernel grouping argument, avoiding a zigzag lifting assumption.

- Theorem 1.273 [thm:avg23-cofinal-totality] — proved. In a nonempty connected category with span completion, totality passes in both directions between the category and any full subcategory receiving a map from each object. Quillen1973, §1 Proposition 1, p. 90, Theorem A, p. 93; Hatcher2002, Theorem 4.32 p. 366, Proposition A.1 p. 520 Both the original elementwise undercategory double complex and the direct cosieve and groupoid proof are included. Homotopy finality follows without being assumed.

- Theorem 1.274 [thm:avg23-totality-finite-closure] — proved. A continuous dense homomorphism transfers totality when the target presentation has least finite strong closures. Quillen1973, §1 Proposition 1, p. 90, Theorem A, p. 93; Hatcher2002, Theorem 4.32 p. 366, Proposition A.1 p. 520 Combine the isomorphism in the given theorem and the dense-image proof to state their common scope. An open kernel of finite index forces the finite closure to be fixed pointwise.

- Corollary 1.275 [cor:avg23-totality-group-invariant] — proved. Totality is an invariant of the topological group, even without closure of the finite strong stages under intersections. Quillen1973, §1 Proposition 1, p. 90, Theorem A, p. 93 The canonical age proof uses the cofinal full inclusion. Naming all tuple orbits also checks the group on the nose. The broader countable restriction formulation from the draft works for nonclosed permutation subgroups by using their finite restrictions.

- Corollary 1.276 [cor:avg23-totality-dense-image] — proved. Totality passes to continuous dense images admitting a presentation and excludes nonzero cocycle labels. Quillen1973, §1 Proposition 1, p. 90, Theorem A, p. 93; Hatcher2002, Theorem 4.32 p. 366, Proposition A.1 p. 520; WeibelKBook, IV.3.6.1(i) chapter PDF p. 29 The finite-closure theorem first applies to the canonical target. The independent directed-components argument gives a second proof without a canonical replacement. The orbit nerve is identified only after rigidity and passage to a skeleton. Rigidity follows from the finite-index obstruction on the source.

- Proposition 1.277 [prop:avg23-open-subgroups] — proved. Totality and exactness over any fixed ring pass to open subgroups and their continuous dense images with a presentation. ExactAmenFx22, Theorems 1.2–1.3 and proofs pp. 2, 4, 7–8, related text pp. 3–4; Quillen1973, §1 Proposition 1, p. 90, Theorem A, p. 93; Hatcher2002, Theorem 4.32 p. 366, Proposition A.1 p. 520; WeibelKBook, IV.3.6.1(i) chapter PDF p. 29 The open subgroup acts on the canonical age and its orbit action has a connected total category of elements. The independent induced-poset proof and the module induction proof give the two transfers. Closed integer translations show why openness matters. The orbit nerve is identified only after rigidity and passage to a skeleton. Rigidity follows from the finite-index obstruction on the source.

## Sequences and the category of path types — 2026-12-10T20:10:37.207862+00:00

- Proposition 4.193 [prop:reach23-yoneda] — proved. Every natural operation on paths of a fixed shape is induced by a unique functor between the shapes. The two endpoints are preserved exactly when that functor preserves them. The Stacks Project Authors, Lemma 4.3.5, Tag 001P. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table.

- Lemma 4.194 [lem:reach23-stratum] — proved. For an alternating subword the category of its stratum over any word containing it is contractible. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.

- Theorem 4.195 [thm:reach23-interval] — proved. Every nonempty bounded interval of path types is weakly contractible. One may also remove the upper bound. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. Knutson and Miller, Definition 2.1 p. 3 and Theorem 3.7 pp. 5–7. The dihedral subword complex gives the ball case.

- Lemma 4.196 [lem:reach23-ball] — proved. The two alternating simplices cut the sphere of sign functions into closed balls with common boundary, as seen by projecting the moments of these functions. Tabachnikov, Theorem 4 p. 126. The sphere assertion is his. The passage from degree to homeomorphism needs justification. A seam with four sheets disproves the inference in general. The signed moment proof also identifies both specific closed cells.

- Lemma 4.197 [lem:reach23-complement] — proved. The simplex category outside a simplicial subset models the complement of its realization. Hirschhorn, Example 15.1.19 p. 280, Proposition 15.10.4(1) p. 309, Theorems 15.10.8(2) p. 310, 19.4.2(1) p. 414 and 19.9.1(1) p. 427. The relative latching pair and local triangulation are checked in this chapter.

- Proposition 4.198 [prop:reach23-audits] — proved. No cofinal sequence of types works for all diagrams. The opposite category of types fails exactness over every nonzero unital ring. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. W. Chachólski and J. Scherer, Theorem 26.8 and Corollary 26.9 p. 63.

- Theorem 4.199 [thm:reach23-coherence] — proved. Coherent descent to the reachability order is equivalent both to a local weak equivalence on each principal ideal and to a strict action up to objectwise weak equivalences. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. W. Chachólski and J. Scherer, Theorem 26.8 and Corollary 26.9 p. 63.

- Theorem 4.200 [thm:reach23-strata] — proved. For path types the local test holds precisely when parallel arrows induce homotopic maps of classifying spaces, or equivalently when arrows preserving the run count induce weak equivalences. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. Ara and Maltsiniotis, §5.11 p. 31, Lemma 6.7 and Theorem 6.8 p. 36 and Theorem 6.27 p. 45. The diagonal and Street conventions detect the same weak equivalences here. Allen Hatcher, Theorem 4.5 p. 346. W. Chachólski and J. Scherer, Theorem 26.8 and Corollary 26.9 p. 63.

- Proposition 4.201 [prop:reach23-infinity] — proved. For a cofinal sequence the comparison with all types is the sequential homotopy colimit of the comparisons on principal ideals. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. Hirschhorn, Example 15.1.19 p. 280, Proposition 15.10.4(1) p. 309, Theorems 15.10.8(2) p. 310, 19.4.2(1) p. 414 and 19.9.1(1) p. 427. The relative latching pair and local triangulation are checked in this chapter. W. Chachólski and J. Scherer, Theorem 26.8 and Corollary 26.9 p. 63.

- Theorem 4.202 [thm:reach23-classification] — proved. A diagram works on every cofinal sequence of types exactly when its extension to countable signed orders sends both inclusions of each specified sum to weak equivalences. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.

- Counterexample 4.203 [counter:reach23-local] — proved. A set diagram can work on every cofinal sequence without satisfying the local criterion. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.

- Counterexample 4.204 [counter:reach23-sequence] — proved. A finitely presented set diagram with contractible total can work on one cofinal sequence and fail on another. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.

- Corollary 4.205 [cor:reach23-table] — proved. The three tests by local descent, every cofinal sequence and one cofinal sequence form a strict chain of implications even for sets. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. Cegarra and Heredia, §4 pp. 7–9, Theorem 5.1 p. 9, §6 p. 16 and Corollary 6.4 p. 19. The type of the contravariant comparison is determined by the diagram, as explained immediately before thm:reach23-two.

- Theorem 4.206 [thm:reach23-two] — proved. For the path action the strict comparison through the fibred sequence, the all-type category and the total \(2\)-category consists of Thomason weak equivalences. Ara and Maltsiniotis, §5.11 p. 31, Lemma 6.7 and Theorem 6.8 p. 36 and Theorem 6.27 p. 45. The diagonal and Street conventions detect the same weak equivalences here. Cegarra and Heredia, §4 pp. 7–9, Theorem 5.1 p. 9, §6 p. 16 and Corollary 6.4 p. 19. The type of the contravariant comparison is determined by the diagram, as explained immediately before thm:reach23-two.

- Proposition 4.207 [prop:reach23-ind] — proved. Categorically homotopic parallel restrictions determine an ind-object over the filtered opposite reachability order, with a sequential presentation when a countable left-cofinal family exists. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Stacks Project Lemma 4.36.4, Tag 004A. A strict replacement exists. Composing adjacent restrictions already suffices for a sequence.

- Counterexample 4.208 [counter:reach23-slice] — proved. Forming the reachability order need not commute with slicing, even up to equivalence. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table.

- Proposition 4.209 [prop:reach23-base] — proved. Under the parallel homotopy and filtering hypotheses, smoothness with coasphericity or properness with asphericity suffices for the comparison in the homotopy category of spaces. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.

- Corollary 4.210 [cor:reach23-manuscript] — proved. For types the parallel homotopy assumption suffices in the homotopy category of spaces. In particular all the path diagrams satisfy the comparison. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text.

- Counterexample 4.211 [counter:reach23-fence] — proved. Independence of the sequence in categorical homotopy can fail even when all parallel restrictions are categorically homotopic. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table.

- Proposition 4.212 [prop:reach23-padding] — proved. The endpoint maps for all types and for the symmetric fibred sequence are smooth, and neither need be proper. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Georges Maltsiniotis, §3.2.41 pp. 180–181, Proposition 3.2.42 p. 181, Theorem 3.2.45 pp. 182–183.

- Proposition 4.213 [prop:reach23-transport] — proved. On the eventual path fibres the map induced by postcomposing comma objects adjoins a backward edge at the left and a forward edge at the right. It is invertible in the homotopy category of spaces. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Georges Maltsiniotis, §3.2.41 pp. 180–181, Proposition 3.2.42 p. 181, Theorem 3.2.45 pp. 182–183.

- Proposition 4.214 [prop:reach23-groupoid] — proved. A smooth proper map gives a transport functor on the fundamental groupoid. For the mapping-path projection the two transports are inverse already on the associated ind-objects of categorical homotopy. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Georges Maltsiniotis, §3.2.41 pp. 180–181, Proposition 3.2.42 p. 181, Theorem 3.2.45 pp. 182–183.

- Proposition 4.215 [prop:reach23-factor] — proved. Fibrewise weak equivalences compare smooth categories over a fixed base. In the induced path factorization the second map is a weak equivalence precisely when the original map is. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Georges Maltsiniotis, §3.2.41 pp. 180–181, Proposition 3.2.42 p. 181, Theorem 3.2.45 pp. 182–183. Daniel Quillen, Theorems A and B pp. 93, 96–97, at the comparisons indicated in the text. Allen Hatcher, Theorem 4.5 p. 346.

- Counterexample 4.216 [counter:reach23-thomason] — proved. The eventual path factorization may fail both the Thomason cofibration test for its first arrow and the Thomason fibration test for its second. Alexander Grothendieck, Montpellier 157-2 VII, ms. 1–127 and 138–171, exact manuscript loci in the text and individual comparison table. Georges Maltsiniotis, §3.2.41 pp. 180–181, Proposition 3.2.42 p. 181, Theorem 3.2.45 pp. 182–183.

## Approximation and inverse limits — 2026-12-10T20:31:22.127416+00:00

- Theorem 1.278 [thm:tw25-lift] — proved. The obstruction is the kernel between the first derived limits. On a countably cofinal directed set, surjective transitions or dense transitions of completely metrizable source groups identify the closure with the limit of the closed images and kill the first derived limit of the source. For the earlier nonextension formulation, the zero map is natural. The stronger failure of any extension in one diagram follows from the integrated C4 construction. A parallel pair and a countable tower give other countertests. Translation also gives vanishing of the source derived limit in the dense case. Theorem 2.1, Corollary 2.2 and Proposition 2.3, pp. 12–14, dense maps of complete metric spaces.

- Counterexample 1.279 [ex:tw25-closure] — proved. An irrational rotation gives a nonzero closure quotient with zero obstruction group even for a constant tower. In the constant irrational example the gap is the quotient by a dense cyclic subgroup. The first derived limit of the kernel is zero. FREX/sections/E.tex, 56–64; derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/FREX_results.csv:98-98

- Counterexample 1.280 [ex:tw25-tails] — proved. Dense transitions of incomplete groups can leave a right side soluble at every stage outside the closure of the global image. Tail spans are dense and the intersection is zero by finite support and transcendence. This is a counterexample to removing completeness. FREX/sections/E.tex, 65–73; derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/FREX_results.csv:99-99

- Theorem 1.281 [thm:tw25-compact] — proved. For compact abelian diagrams, lifting every right side soluble at each stage is equivalent to exactness of abelian colimits over the opposite index. Closed images reduce lifting to surjectivity for the image diagram. All degrees also admit a direct finite-equation proof over filtered categories. Theorem 2.5.2, p. 60, contravariant duality of compact and discrete abelian groups.; Lemma 15.55.1, Tag 01D7. Extension of characters.; Lemma 10.8.8, Tag 00DB. Exactness of filtered colimits.

- Theorem 1.282 [thm:tw25-uncountable] — proved. Over \(\omega_1\), surjective systems of discrete countable groups with zero limit can map onto the constant binary group at every object. Bergman gives both the countable free version and the support lemma. The explicit injections and augmentation specify a compatible right side which fails to lift. Some empty inverse limits, condition (10) and Corollary 8, pp. 5–6, countable free algebras.; Lemma 3, pp. 1178–1179, free modules on the branchless system.

- Proposition 1.283 [prop:tw25-models] — proved. Reduction modulo powers of two, the sparse triple equations and the uncountable augmentation distinguish a dense image, failure of exactness of the index and failure of lifting on a directed index. Schochet gives the 2-adic case. The earlier sparse triple diagram computes all of the first-derived kernel group by representability, while the ordinal example computes its distinguished subgroup only. Proposition 3.5 crediting Gray and Example 3.6 p. 10. The exact cardinal strengthening is derived here.; Some empty inverse limits, condition (10) and Corollary 8, pp. 5–6, countable free algebras.; Lemma 3, pp. 1178–1179, free modules on the branchless system.

- Theorem 1.284 [thm:tw25-gray] — proved. For a countably cofinal directed set and countable abelian groups the first derived limit vanishes or has cardinality \(2^{\aleph_0}\). Gray is credited via Schochet. The integration has the sharper cardinality, which follows by a quotient by a countable diagonal image. The example after the proof shows the role of countability. Proposition 3.5 crediting Gray and Example 3.6 p. 10. The exact cardinal strengthening is derived here.

## Compact torsors and Kan labels — 2026-12-10T20:43:17.583764+00:00

- Theorem 1.285 [thm:ka24-torsors] — proved. Exactness of abelian colimits is equivalent to existence of compatible origins in every compact abelian torsor diagram. Character duality gives the corresponding field tests. SharifiKa24, Theorem 2.5.2 p. 60, compact and discrete duality. Stacks01D7, Lemma 15.55.1, divisible groups. The three dualities have different targets. In the rational case the dual compact group carries characters, with no discrete topological vector space assumption. The surjectivity argument via torsors of lifts and the empty diagram are explicit.

- Proposition 1.286 [prop:ka24-finite-tests] — proved. Finite vector torsors detect exactness over the prime field when all hom-sets are finite. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. Both this argument and the finite cosieve or column witness are included. FREX records Refuted for the unrestricted converse only. Its counterexample is ex:ka24-bounded-tests. The forward implication and finite-hom equivalence hold.

- Counterexample 1.287 [ex:ka24-bounded-tests] — proved. With infinite hom-sets even all the nonempty finite-set tests and completion of spans can miss a failure of the integral pair condition. ExactAmenFx22, Proposition 2.4 and Lemma 3.2 for affine families and integer transfer, and the finite-family criterion in this volume. The finite vector test and the stronger uniformly bounded finite-set proposal both fail as converses. Invertible arrows supply every square. The same example refutes the finite-set test with no bound.

- Proposition 1.288 [prop:ka24-rational-gate] — proved. Under exactness at every prime, the augmentation ideal of attainable masses is zero or the whole of \(\mathbb Z\). Failure of rational exactness produces a torsion colimit \(\mathbb Q/\mathbb Z\). DyadicFx22, Propositions 6.3–6.4, lines 857–987 including the pointwise variant. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. The paper and source establish the all-primes alternative. A preliminary quotient in BLIND.md missed the rational kernel. Its term is kept up to the colimit in print. Both denominator lifting and the independent rationalization sequence give the final obstruction.

- Proposition 1.289 [prop:ka24-noetherian] — proved. A bound on the exponent of the saturation quotient permits rational lifting at primes not dividing that bound. DyadicFx22, Propositions 6.3–6.4, lines 857–987 including the pointwise variant. ExactAmenFx22, Proposition 2.4 and Lemma 3.2 for affine families and integer transfer, and the finite-family criterion in this volume. The paper contains the bounded-exponent test. The functor version lifts at the same target. In the smooth-module version a new target may be needed. No general Noetherian claim is used.

- Proposition 1.290 [prop:ka24-exception] — proved. Three objects suffice for a triple with a mod-two affine equalizer and no rational one. ExactAmenFx22, Proposition 2.4 and Lemma 3.2 for affine families and integer transfer, and the finite-family criterion in this volume. The blind ten-label example works separately. The printed six-label category is the archived example. It has a modular solution for this triple, yet is itself inexact even over the binary field. The proof rests on direct finite identities.

- Corollary 1.291 [cor:ka24-compact-obstruction] — proved. A diagram of finitely generated groups can give a full circle of obstructions to compact lifting when every profinite test passes. SharifiKa24, Theorem 2.5.2 p. 60, compact and discrete duality. Stacks01D7, Lemma 15.55.1, divisible groups. The four-vertex blind variant and the archived disjoint-block variant use the same face test. The printed disjoint-block proof covers every degree and specializes to six faces. It requires no pointwise injectivity.

- Proposition 1.292 [prop:ka24-explicit-torsor] — proved. On the sparse hypergraphs two potentials give a torsor of any prescribed class in any abelian coefficient group. ExactTotal2026, Theorem 4.11, sparse incidence proof. Includes the stronger integrated form for arbitrary abelian groups by contracting the coinduced diagrams. Field and circle specializations also follow from the projective column argument. The earlier sparse theorem supplies the incidence estimate.

- Theorem 1.293 [thm:ka24-dimensions] — proved. Two diagrams with identical objectwise dimensions can have first derived limits of different dimensions. ExactTotal2026, Theorem 4.11, sparse incidence proof. FREX records Refuted for determination by dimensions. The distinct limits are proved. Right multiplication is retained for left modules. A separate skyscraper proof uses connectedness of the category of proper arrows by amalgamation.

- Proposition 1.294 [prop:ka24-sparse-local-global] — proved. In a single strong target on 24 vertices a triple admits a mod-two witness and no rational one. A larger strong target has an integral witness. ExactTotal2026, Theorem 4.11, sparse incidence proof. The 24-vertex separation, the two-star argument and the 38-vertex explicit target have been checked. Adjoining it disjointly retains the original target. Local failure makes no assertion of failure at all targets.

- Proposition 1.295 [prop:ka24-voltage-cover] — proved. Finite compositions of permutation covers preserve a fixed obstruction, giving total filtered colimits without exactness over any nonzero ring. ExactTotal2026, Theorem 4.11, sparse incidence proof. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. The filtered assertion uses finite descent of an entire equality pattern and totality of the sparse stages. This covers the prescribed permutations and their composites. General cover operations are outside the conclusion.

- Theorem 1.296 [thm:ka24-exit] — proved. The ordinary exit category of a sphere with three specified point strata has three peripheral coset actions and classifying space of the homotopy type of the sphere. TreumannKa24, Example 1.4 p. 2 for the related one-point ordinary category, with an explicit three-point computation here. The cited preprint has the ordinary one-point example at 1.4. Its Example 1.6 is about two-categories. The manuscript calculation uses three points, rightmost-first composition and left cosets. Both the pair of pants and cellular descriptions are given.

- Proposition 1.297 [prop:ka24-exit-cocycle] — proved. The integer displacement of a peripheral section gives the second derived limit of a constant diagram by an explicit cocycle. TreumannKa24, Example 1.4 p. 2 for the related one-point ordinary category, with an explicit three-point computation here. The integrated statement extends from the circle to arbitrary abelian groups. Cellular and bar signs agree. There is no group generator of the circle. The normalized class is independent of the section.

- Proposition 1.298 [prop:ka24-exit-nonconstant] — proved. A coinduced coefficient at the open stratum, extended by zero, gives a circle in the first derived limit. TreumannKa24, Example 1.4 p. 2 for the related one-point ordinary category, with an explicit three-point computation here. The first-degree failure requires varying coefficients. The constant circle has its first positive cohomology in degree two. All three compact tests are treated explicitly.

- Theorem 1.299 [thm:ka24-kan-ramsey] — proved. A weakly contractible nonempty Kan complex gives the morphism Ramsey property and exactness over every unital ring. EHNFreeFx22, Theorem 1.3 preprint p. 4 and Hales–Jewett statement before proof of Lemma 2.2 p. 9. GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. The general structural theorem supplies the Ramsey object. The boundary step uses contractibility as well as Kan fibrancy. A separate direct partite proof applies the two-color Hales–Jewett theorem. The Dold–Kan application does not require a splitting.

- Lemma 1.300 [lem:ka24-transfer] — proved. Nullhomotopy of a finite family of labels gives an integral affine equalizer, with a transfer criterion for arbitrary functors. GoerssJardine22, Theorem I.11.4 p. 63. See the source lines of the filtered Kan proof and the transfer argument in independent_kan_blind25. An auxiliary step in the source proof has been isolated and given a separate argument via duplicated degeneracy sections.

- Theorem 1.301 [thm:ka24-filtered-kan] — proved. For filtered colimits of the categories attached to connected Kan complexes, weak contractibility, totality and integral exactness are equivalent. GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. EHNFreeFx22, Theorem 1.3 preprint p. 4 and Hales–Jewett statement before proof of Lemma 2.2 p. 9. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. Ordinary filtered colimits are used. The proof checks the fixed-vertex case separately and reduces to a countable simply connected subcomplex. The direction needed is sufficiency of nullity. No converse for an arbitrary individual Kan label is assumed.

- Theorem 1.302 [thm:ka24-exact-base] — proved. Over an exact base the construction with Kan labels is exact precisely when all positive fibre homology classes and all based loops die after transport. GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. Hatcher2002, Proposition 0.16 p. 15, Theorem 4.8 p. 349, Theorem 4.32 p. 366 and Proposition A.1 p. 520 for cellular and Hurewicz arguments. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. A second proof uses a representable action, orbital exponents and finite skeleta. Mixed affine witnesses require a common vertical sum. The exact-base assertion uses integral exactness and connected nonempty fibres without assuming the base filtered.

- Theorem 1.303 [thm:ka24-grothendieck] — proved. For cocycles of degree at least two, local vanishing of the coefficient diagram detects totality. Unique divisibility by \(p\) gives exactness over \(\mathbb F_p\). GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. Hatcher2002, Proposition 0.16 p. 15, Theorem 4.8 p. 349, Theorem 4.32 p. 366 and Proposition A.1 p. 520 for cellular and Hurewicz arguments. The persistent-order argument and comma calculation appear once in thm:ka24-exact-base. Here the functors are actual coefficient pushforwards. The prime-field argument restricts finite labels to countable subgroups stable under taking roots. Hatcher2002 Corollary 3B.7 printed p. 276. See records/assembly25/KUNNETH.json.

- Theorem 1.304 [thm:ka24-degree] — proved. For rational labels a degree change gives a finite vanishing range. In equal degrees the induced linear map transports the obstruction. GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. Hatcher2002, Proposition 0.16 p. 15, Theorem 4.8 p. 349, Theorem 4.32 p. 366 and Proposition A.1 p. 520 for cellular and Hurewicz arguments. Includes the ordered exterior prism, the rank cutoff, the lower degree case, and the equal-degree comparison from the acyclic-colimit source. Countable vector coefficients of unrestricted dimension and arbitrary functors are allowed.

- Theorem 1.305 [thm:ka24-acyclic] — proved. For filtered systems of rational vector labels in degrees at least two, rational acyclicity suffices for integral exactness. GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. Hatcher2002, Proposition 0.16 p. 15, Theorem 4.8 p. 349, Theorem 4.32 p. 366 and Proposition A.1 p. 520 for cellular and Hurewicz arguments. Stacks00DB, Lemma 10.8.8 for directed unions, and finite descent in thm:ka24-filtered-kan for filtered homotopy tests. The invariant-cochain comparison is in thm:ka24-degree. An alternative proof uses Hurewicz and descent of finite spheres. Dimensions of the stage coefficients need no common bound. Hatcher2002 Corollary 3B.7 printed p. 276. See records/assembly25/KUNNETH.json.

- Theorem 1.306 [thm:ka24-three] — proved. In every degree at least two, three arrows can carry a nonzero rational obstruction. GoerssJardine22, I.5.2–3 p. 21, I.7.5 pp. 30–31, I.7.10 pp. 32–35, I.11.4 p. 63, III.2.19 p. 163, III.4.8 p. 188 for the indicated Kan tools and cocycle model. Includes the archived shift construction and a separate finite-rank unipotent construction. The pure-shift support consequence is proved with thm:ka24-ultraproduct. No bound on vertex counts is claimed.

- Theorem 1.307 [thm:ka24-ultraproduct] — proved. The minimum support for two successive windows of length \(n\) is \(2n+1\) over every nonzero unital ring. The resulting ultraproducts fail exactness and totality. ShiftKa24, Definition 7.3, Theorem 7.4 and proof pp. 8–9 on odd girth. The archived lower estimate follows by coordinate tracking. Foniok and Tardif prove the related odd-girth estimate. The signed excess argument also handles even cycles of nonzero excess and proves the sharp support result over all nonzero rings. Only ordinary finite sums in ordinary ultraproducts are used.


## Words and cut stabilizers — 2026-12-10T20:43:17.583764+00:00

- Proposition 1.308 [prop:cuts24-homology] — proved. For free monoids or groups over a total index, higher homology of the Grothendieck construction is the shifted derived colimit of abelianizations. LenzCut24 Proposition 4.4.1 p. 33 and Corollary 4.4.6 p. 35, ChacholskiScherer2001 Corollary 26.9 p. 63, StacksCut24 Tags 0130 and 0132 Retain all ranks and erasing substitutions. Lenz supplies the individual free-monoid equivalence. The canonical group and shifted derived-colimit formula require only the stated totality in this proof.

- Proposition 1.309 [prop:cuts24-group] — proved. Over an integrally exact index the universal group detects the homotopy type of the construction. prop:cuts24-homology, prop:total-integral-exact-sufficient, Hatcher2002 Corollary 4.33 p. 367 This is the separate universal-cover argument for the asphericity of the source. The proof does not require that a stage injects into the colimit group. The later comma argument settles the displayed equivalence criterion.

- Theorem 1.310 [thm:cuts24-comma] — proved. The translation comma for arbitrary substitutions in free monoids is weakly contractible over a connected nonempty exact index. Quillen1973 §1 Theorem A p. 93, Hatcher2002 Corollary 4.33 p. 367, prop:cuts24-group Keep the target-under-comma and left action of the source. Its fundamental groupoid is equivalent to the terminal groupoid. The length-one free-category resolution works for infinite graphs. The additional edge quotient verifies the precise chain boundary.

- Counterexample 1.311 [ex:cuts24-words] — proved. The categories of ordered words give nonfiltered examples passing all free-monoid and free-group comparisons. thm:total-ordered-injections, lem:total-ordinal-affine-cones, thm:total-affine-exactness, thm:cuts24-comma The historical status Refuted attaches to the proposed implication that the universal word test detects filteredness. The counterexample and both asphericity conclusions are proved. The full coloured cone calculation is included.

- Proposition 1.312 [prop:cuts24-stabilizers] — proved. Bounded cut stabilizers inject into the abelianization and are locally cyclic. Their smooth permutation diagrams have zero positive derived colimits. Hatcher2002 Theorem 1A.4 p. 85, MyasnikovCut24 Hopficity theorem p. 103, prop:fb23-no-quotients The source coefficient calculation for the ordered ternary group is retained. The fixed-orbit bar proof extends it to every total strong presentation. The finite square test and example with a nonprincipal cyclic meet give a second argument and sharpness.

- Proposition 1.313 [prop:cuts24-tree] — proved. The finite meet and join construction gives a median pretree with weakly contractible nonempty fixed-point posets. ChenCut24 Theorem 3.3.7 pp. 55–56, Hatcher2002 Proposition A.1 p. 520 The source also proves uniqueness by simply connectedness and reduction of alternating overlaps. Both methods are printed. Chen concerns the relation between cycle freedom and simple connectivity. The present argument constructs actual turns in the specified cut set. Recomputed 2142 trees, 197812 triple identities and 26764 extension checks.

- Proposition 1.314 [prop:cuts24-roots] — proved. A nontrivial translation stabilizer is root-closed and equals both its normalizer and the centralizer of each of its nonidentity elements. MyasnikovCut24 Corollary 19 p. 69, prop:cuts24-tree, lem:cuts24-powers For a stabilizer of an arbitrary cut, nonemptiness of the fixed set in the finite tree additionally uses G.40. This dependence is explicit in the text. The argument does not assume convexity of the fixed set.

- Lemma 1.315 [lem:cuts24-powers] — proved. Bounded powers have a nonprincipal supremum given by one binary meet. Single meets or joins detect all nontrivial stabilizers up to translation. prop:cuts24-stabilizers and prop:cuts24-roots We included both the periodic comparison and the fixed-chart conjugacy proof. Comparing the two prefixes of the displayed product replaces the free-hull inference by cancellation in the original monoid. The cut itself need not have finite support.

- Lemma 1.316 [lem:cuts24-quotient] — proved. Smooth simplicial orbits under a group with a total strong presentation preserve connected acyclicity and weak contractibility. prop:avg23-moduleinjectivization, prop:fb23-no-quotients, Hatcher2002 Corollary 4.33 p. 367 Orbits are taken degreewise. The degree-zero cokernel for empty fixed stages is included. No assertion about arbitrary topological orbit spaces is used.

- Proposition 1.317 [prop:cuts24-central] — proved. Central extensions of open subgroups by discrete kernels split uniquely and continuously. This identifies the full cut stabilizer. prop:avg23-open-subgroups, prop:fb23-no-quotients, lem:cuts24-quotient The assignment to the stabilizer of an orbit uses the setwise stabilizer, which can exceed the point stabilizer. A separate proof uses transport on the fibre torsors and acyclicity of a smooth quotient. The applications use only totality and remain valid for every smooth bounded cut.

- Proposition 1.318 [prop:cuts24-double] — proved. A double complex for positive increments and cuts gives a two-row spectral sequence. WeibelKBook IV.3.6 and Theorem 3.6.1(i) chapter p. 29, StacksCut24 Tags 0130 and 0132, prop:cuts24-central We specify travel order in the increment nerve and the natural reversal on realization to respect categorical multiplication. Both orders of realization and all inclusion and conjugation maps are retained. The proof works in every total strong presentation.

- Corollary 1.319 [cor:cuts24-row] — proved. The kernel of the transgression to the sum of cut stabilizers computes the first derived colimit of abelianizations. prop:cuts24-roots, lem:cuts24-quotient, prop:cuts24-double, StacksCut24 Tags 0130 and 0132 The draft contributes the explicit lift of a cut two-cycle. Our total differential is horizontal plus the vertical differential with sign given by the horizontal degree. The exact sequence concerns all total strong presentations. The general kernel question is not settled.

- Proposition 1.320 [prop:cuts24-smooth] — proved. Passing to all smooth bounded cuts preserves the orbit homotopy type and the transgression. Hatcher2002 Corollary 4.33 p. 367, WeibelKBook IV.3.6.1(i) chapter p. 29, cor:cuts24-row Retain the universal-cover argument and a separate proof by contracting bounded-depth quotients equivariantly and using the product of both trees. A bare homology comparison downstairs would be insufficient. The assertion extends to every total strong presentation.

- Counterexample 1.321 [ex:cuts24-invariants] — proved. Group completion and taking fixed points can fail to commute in both directions even with acyclic abelianizations. WehrungCut24 Lemmas 3.3–3.4 pp. 5–6, prop:avg23-moduleinjectivization The two different examples and both empty-stage defects are retained. The index CSV statement is matched to its full example and proof. All 2014 historical finite subdivisions were reproduced by endpoint paths.

- Counterexample 1.322 [ex:cuts24-affine] — proved. A continuous affine action can fix a binary join without fixing any group vertex. WehrungCut24 Lemmas 3.3–3.4 pp. 5–6, prop:cuts24-central The statement-only derivation used two incoming chains. The source uses a moving antichain and the augmentation argument. The latter construction is used here with the full-prefix upper set. All 805 finite join and path identities agree.

- Counterexample 1.323 [ex:cuts24-periodic] — proved. A periodic example with injective transitions gives a nonzero injective transgression. WehrungCut24 Lemmas 3.3–3.4 pp. 5–6, prop:avg23-moduleinjectivization, cor:cuts24-row The source's two-letter construction on all bounded reduced lists sharpens the single-tail candidate in the frozen derivation. Retain the cut-group failure without asserting failure of injectivity of the differential. Reproduced 10650 substitution, 1290 basis and 640 inverse identities.

## Intervals and the strict inclusions — 2026-12-10T21:08:49.881288+00:00

- Proposition 1.324 [prop:cf26-interval] — proved. The interval monoid on increasing injections has three generators, a free universal group of rank two and an aspherical nerve. Its low-dimensional homology can also be read off from four overlapping reductions. DER_FOLLOWUP D.3 lines 129–196. Polygraphs Theorem 7.3.5, p. 178 and Proposition 9.3.2, p. 217. Theorems 1.310 and thm:total-ordered-injections.

- Corollary 1.326 [cor:cf26-table] — proved. The morphism Ramsey property and the pair test distinguish the examples in the exactness and amenability tables. FREX F.tex lines 65–116 and integrated row 224. Comparison with cor:avg23-example-table, cor:fx22-table, cor:cf23-quasi, thm:avg23-compact-ramsey and 1.285.


## Countable witnesses and coefficients — 2026-12-10T21:08:49.881288+00:00

- Lemma 1.327 [lem:hu26-quiver] — proved. A finite quiver without a mass-one linear cocone witnesses failure of exactness over a specified unital ring. DyadicFx22 §7.1 pp. 15–16. The converse uses additive maps on the left modules.

- Proposition 1.328 [prop:hu26-centre] — proved. For any associative unital coefficient ring, exactness on either side is equivalent to exactness over its centre. A cocone can even retain its targets and allowed supports. DyadicFx22 commutative coefficient criterion and Proposition 1.263. The scalar extension test uses the nonzero algebra R ⊗ k. The integral diagonalization proof keeps allowed supports.

- Counterexample 1.329 [ex:hu26-half] — proved. In a ring of order 32 a central element can have a half in the ring without having one in the centre. records/hulls26/SHARPNESS.md and records/independent_recheck26/SHARP_BEFORE.md. Two rings of order 32, calculated here from the definitions.

- Lemma 1.330 [lem:hu26-certificates] — proved. A finite filling over a presented action needs only finitely many additional arrows and identifications. DyadicFx22 §7 pp. 15–18, including equality chains for labels and triangle moves.

- Theorem 1.331 [thm:hu26-hull] — proved. Every countable subcategory has a countable enlargement retaining the complete coefficient profile and the test of totality on selected components. DyadicFx22 Theorem 1.5 pp. 3–4, §7 and Corollary 8.2 p. 20. Hatcher A.1 p. 520. The negative component test and arbitrary associative coefficients are made explicit.

- Theorem 1.332 [thm:hu26-slices] — proved. A faithful replacement with finite incoming slices preserves and reflects all coefficient tests and gives weak equivalences on element categories by left extension. DyadicFx22 Proposition 8.1 pp. 18–20. Quillen §1 Theorem A p. 93, Stacks 00DB. The cost construction is a second model.

- Corollary 1.333 [cor:hu26-shape] — proved. Any total example separating the prime characteristics from the rationals can be taken countable, with finite incoming slices and degrees raised by nonidentity arrows. DyadicFx22 Theorem 1.6 p. 4 and its proof on p. 20. The arithmetic assertion uses 1.288.


## Subdivision and invariant orders — 2026-12-10T21:08:49.881288+00:00

- Lemma 1.334 [lem:ord25-horns] — proved. For an arbitrary change of object set the map from the simplicial pushout to the new nerve is built by explicitly counted inner horns. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. Carcacía-Campos, Definition 2.1 p. 8 and Lemma 4.10 pp. 22–23, universal monoid case. 

- Theorem 1.335 [thm:ord25-chain] — proved. Over a total category a natural change of the object sets preserves and reflects the homotopy colimit comparison for category diagrams. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. Carcacía-Campos, Definition 2.1 p. 8 and Lemma 4.10 pp. 22–23, universal monoid case. 

- Corollary 1.336 [cor:ord25-erasing] — proved. Coherent initial or terminal objects yield the universal monoid comparison, including subdivisions which erase gaps. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. Carcacía-Campos, Definition 2.1 p. 8 and Lemma 4.10 pp. 22–23, universal monoid case. 

- Theorem 1.337 [thm:ord25-raw] — proved. For intervals between raw vertices, one more than the number of point orbits gives the rank of the free fundamental group. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md.  LenzCut24, Proposition 4.4.1 and Corollary 4.4.6, pp. 33–35. KPTFb23, Theorems 4.8 and 6.5, pp. 25 and 30. CarcaciaOrd25, Lemma 4.10, pp. 22–23. Hatcher2002, Corollary 4.33, p. 367. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:278-294

- Theorem 1.338 [thm:ord25-embeddings] — proved. Lexicographically ordered embeddings give a gap comparison with free fundamental group of rank two. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md.  KPTFb23, Theorem 4.8 p. 25, Theorem 6.5 p. 30, Lemma 6.7 pp. 31–32, Corollary 6.8 p. 32. Also thm:cuts24-comma and cor:ord25-erasing. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:1118-1148

- Lemma 1.339 [lem:ord25-singleton] — proved. There are just three invariant partial orders on strong singletons. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record. Lemma lem:tc22-closure on strong amalgamation. No external source needed for the endpoint count. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:2107-2112 Lemma lem:tc22-closure. A special case of G.23, with the original method retained. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:692-698

- Theorem 1.340 [thm:ord25-flags] — proved. On each component of an invariant tree order, a flag of strong closures and a list of signs give the order. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record. ReiherOrd25, Definition 1.1 pp. 2–3 and Lemma 3.8 p. 21, for the pure linear-order theorem. Lemma lem:tc22-closure for free amalgamation. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:1521-1544

- Lemma 1.341 [lem:ord25-smooth] — proved. Invariant cuts with finite support are unions of cells of a finite convex partition. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record. Proposition prop:tc22-stabilizers and Theorem thm:ord25-flags. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:3494-3521

- Lemma 1.342 [lem:ord25-monotone] — proved. Monotone families of cuts respect the signed coordinate flags. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record. Lemma lem:ord25-smooth and Theorem thm:ord25-flags. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:4454-4498

- Proposition 1.343 [prop:ord25-comparison] — proved. Comparisons between the orbits of a tree order use only the order and equalities of coordinates. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record. Proposition prop:tc22-stabilizers and Lemma lem:ord25-smooth. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:3553-3580

- Proposition 1.344 [prop:ord25-hulls] — proved. On each order pattern a rooted meet comes from one input, giving finite unions of orbits closed under meets. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record. Hatcher2002, Proposition A.1 p. 520. Also prop:cuts24-tree, prop:cuts24-smooth, prop:ord25-comparison. derivateurs_companion_20261109/pro_prompts_max_20261112_work/FRAISSE_EXACT/FREX_final_20261118T1235Z_unzipped/FREX/sections/G.tex:4272-4318

- Corollary 1.345 [cor:ord25-finite] — proved. The simultaneous hulls exist over finite categories, including categories with cycles. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record.

- Theorem 1.346 [thm:ord25-extension] — proved. A smooth rooted tree with finitely many orbits extends to ordered sets by coordinate comparisons and restrictions, even on patterns absent among the original embeddings. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record.

- Proposition 1.347 [prop:ord25-functor] — proved. For a fixed open subgroup these extensions transport equivariant median embeddings, including those moving the root. records/independent_order25/literature.tsv, comparisons.tsv and COMPARISON.md. The order comparisons use the signed flag theorem and the strong-closure hypotheses of the section. See the exact distinctions from published edge canonisation in the comparison record.

## Free monoids on a total index — 2026-12-10T21:28:21.806635+00:00

- Proposition 1.348 [prop:wd25-actions] — proved. The free-monoid comparison passes to components of action categories and to targets of final functors. Its homological versions pass to the components without a totality assumption. ChacholskiScherer2001 Definition 30.1 and Theorem 30.5 p. 70, par:cuts24-scope The lifted coefficient bars give a degreewise result even for the zero ring and without totality. The topological statement uses totality obtained from the free-word test, including in the proof of final descent.

- Proposition 1.349 [prop:wd25-coefficients] — proved. On a componentwise total index, uniformly bounded vector-space diagrams have no positive derived colimits. Bounded free abelian diagrams also have torsion-free colimit. Hatcher2002 Theorem 3A.3 p. 264, prop:avg23-moduleinjectivization The vector-space kernel statement holds on every component. Rationalization and reduction at every prime give the integral acyclicity and torsion-free colimit even on a disconnected index.

- Proposition 1.350 [prop:wd25-target] — proved. For free monoids of bounded rank the colimit has a pointed cone of counts, and the rank bound applies on each component. prop:wd25-coefficients The bound d for every total index fails under the componentwise convention. Two isolated rank-one stages give rank two. The corrected bound d times the number of components is attained. The unit and absorption conclusions remain valid.

- Proposition 1.351 [prop:wd25-comparison] — proved. Over a connected nonempty total index, injectivity into the colimit suffices for comparison, as does free rank at most one even with erasures. ChacholskiScherer2001 Theorem 30.5 p. 70, cor:total-simplicial-colimits, prop:wd25-coefficients The claim over every total index fails under the componentwise convention. Two isolated objects with trivial monoids collapse to one point. Use the connected refinement or separate the targets. Both image-poset and finite-power proofs and all three rank-one arguments are included.

- Lemma 1.352 [lem:wd25-hull] — proved. Every finite subset of a locally free monoid has a least free hull of rank at most the size of the subset, functorial even under erasing maps. CarpiWd25 Theorem 1 p. 84, DefectWd25 Theorems 1 and 2 p. 4, StacksFiltered002W Tag 002W, KerodonWd25 Proposition 3.2.8.3 Tag 00XE The argument also gives finite-rank exhaustions by propagating finite tagged seeds and the equivalent locally free test. The independent closure proof and D.9 chart intersection agree by minimality.

- Proposition 1.353 [prop:wd25-saturation] — proved. Passing to the fixed monoids of the smooth limit preserves the comparison. A free limit suffices, including for neutral words. Quillen1973 §1 Theorem A p. 93, DefectWd25 Theorems 1 and 2 p. 4, CarpiWd25 Theorem 1 p. 84 The tuple proof applies to arbitrary monoid values on total strong presentations. The minimum-rank chart, the pointwise hull and the injective replacement are proved separately at lem:wd25-hull and cor:wd25-replace.

- Corollary 1.354 [cor:wd25-replace] — proved. One can reduce the universal comparison to injective substitutions of finite rank by taking free hulls of the images of the bases. CarpiWd25 Theorem 1 p. 84, DefectWd25 Theorems 1 and 2 p. 4, HolubWd25 Lemma 3 p. 9, lem:wd25-hull The proof of the intrinsic chart and functorial hull is combined with G.17. We retain the finite propagation of tagged letters, the replacement preserving both spaces and the distinction between monoid and group injectivity.

- Theorem 1.355 [thm:wd25-group] — proved. For a total strong presentation it suffices to compare the orbit nerve with the nerve of the monoid of coinvariants for every smooth locally free monoid. prop:wd25-actions, lem:wd25-hull, prop:wd25-saturation, cor:avg23-totality-group-invariant The group test retains the separate assertions in every degree. Membership forces totality before the change of presentation. The open subgroup and dense image applications use action inheritance and final descent.

- Proposition 1.356 [prop:wd25-prefix] — proved. If no word in the smooth limit properly prefixes a translate of itself, comparison holds and the positive derived colimits of counts vanish. Hatcher2002 Corollary 4.33 p. 367, SchwedeWd25 proof of Lemma 4.3 p. 356, thm:cuts24-comma This strengthens D.10. We also give the attachment proof using common refinements of cuts and the classifying space of each free product. Both arguments track the comparison map.

- Corollary 1.357 [cor:wd26-local] — proved. Under the same prefix condition the monoid of coinvariants is locally free. prop:wd25-prefix, prop:wd25-idempotent, lem:wd25-hull The earlier implication proves comparison and acyclicity, and the three-copy calculation supplies the converse for idempotents.

- Proposition 1.358 [prop:wd25-idempotent] — proved. A proper prefix in one orbit forces a nonidentity idempotent absorbing the residual word on the left. prop:tc22-stabilizers, prop:wd25-prefix The nonidentity detector is multiplicative in every chart. Both absorption identities use the order of multiplication in the displayed prefix equality.

- Proposition 1.359 [prop:wd25-rank] — proved. Finite rational dimension of each orbit span suffices for comparison and acyclicity of counts. prop:cuts24-stabilizers, prop:fb23-no-quotients, prop:tc22-stabilizers Keep both the trivial-action criterion on integral classes and the arbitrarily large independent sets in one rational orbit. No assumed injectivity of abelianizations at transitions enters the proof.

- Proposition 1.360 [prop:wd25-incidence] — proved. On the ordered sparse category a diagram of free groups with free-factor inclusions fails the comparison in degree two. prop:tc22-column, prop:cuts24-homology The homology computation uses the two-term incidence resolution, the group colimit identifies two generator families and the specified comparison fails in degree two. Recomputed all tests through five vertices, separating the auxiliary empty object.

- Corollary 1.361 [cor:wd25-scope] — proved. Totality alone does not suffice for the free-group comparison, even with injective structure maps. prop:ks22-triples, ex:ks22-free, prop:wd25-incidence The reduced chains split off by the unit even without an acyclic index. The ordinary coequalizer and the derived comparison have different hypotheses. The earlier parallel-pair calculation is retained with its degree-two class.

- Proposition 1.362 [prop:wd25-positive] — proved. Two positive versions of the incidence equation force equality of the indicated factors, and a nonzero count difference has both signs. prop:wd25-incidence, eq:wd25-T The same test excludes a nonzero one-sided count vector. Recomputed strict strength on all 2047 nonempty subsets, and tested an altered edge that breaks the cancellation.

- Proposition 1.363 [prop:wd25-separate] — proved. A nonconstant solution of the group incidence equation would force incomparability of the point words at distinct points at both ends. lem:ord25-singleton, prop:tc22-stabilizers, eq:wd25-T The formulation uses smooth point families, including all diagrams with injective transitions. The smaller abelian example was rechecked and precedes the full group construction at prop:wd25-rectangle.

- Proposition 1.364 [prop:wd25-rectangle] — proved. At a single edge one can realize the incidence group diagram by injective substitutions with bifix point words. MyasnikovCut24 theorem p. 103, prop:wd25-incidence We retain both the local abelian construction and the group calculation. A second group basis with different extra point words came from the frozen derivation. All three determinant and bifix tests were reproduced.

- Theorem 1.365 [thm:wd25-global] — proved. Over the whole ordered sparse category the group incidence equation forces both positive point families to be constant. thm:ord25-flags, lem:ord25-singleton, prop:cuts24-tree, eq:wd25-T The independent meet proof requires only the singleton theorem and works even for cuts outside the original monoid. The four-family extension treats the particular buffered pattern only. The six-edge finite realizations are retained.

- Proposition 1.366 [prop:wd25-synchronize] — proved. For the twisted factorization the two signed flags of cuts must coincide, leaving only \(24\) out of \(576\) pairs. lem:ord25-singleton, thm:ord25-flags, prop:tc22-stabilizers, eq:wd25-T The source tests and the independent enumeration distinguish all 552 off-diagonal ordered pairs. This is a necessary condition on the equivariant twisted factorization only.

- Proposition 1.367 [prop:wd25-finite] — proved. Six simultaneous rectangles give a finite diagram of injective word substitutions with precisely the six integral incidence relations on counts. DefectWd25 Theorems 1 and 2 p. 4, AcyclicWd25 Propositions 2.5 and 2.7 pp. 8–9 Matched the CSV to the full proof. Rebuilt the 2898 slots by simultaneous minimum propagation, including unit minors and positive-return tests. Added a uniform 122-length trial with the same alphabet size. No global lift follows.

- Proposition 1.368 [prop:wd25-positive-matrix] — proved. For a graded category with finite incoming sets, one constant rational summand permits a strictly positive integral realization. prop:wd25-incidence, prop:wd25-prefix, prop:wd25-integral Only finitely many incoming maps at each target are used. We separate the irrational integral two-summand construction of DER_FOLLOWUP from this result. Both yield nonzero derived colimits for positive matrices without a word lift in those bases.

- Proposition 1.369 [prop:wd25-integral] — proved. Two constant integral summands suffice for strictly positive matrices by unimodular basis changes, preserving primitive injections. prop:wd25-prefix, prop:wd25-incidence Sections 1–4 and 6 of the earlier note include the proof and the based obstruction. The rational one-summand G.38 has a different scope.

- Counterexample 1.370 [ex:wd25-bifix] — proved. Identical counts and group isomorphisms do not ensure an injective amalgam of bifix codes in a locally free monoid. BertheWd25 Example 5.18 p. 20, ex:wd25-bifix The historical refutation concerns existence of a compatible injective amalgam. This duplicate receives the same checked proof and no second results number.

- Proposition 1.371 [prop:wd25-compress] — proved. A primitive lattice of rank \(r\geq2\) admits a saturated bifix substitution onto \(r\) count coordinates. Rational injectivity alone can be obtained with lengths at most \(2\lceil\log_r n\rceil+1\) for \(n\) input letters. prop:wd25-finite The proof gives direct positivity and determinant arguments. The G.22 application preserves all seventeen saturations with optimal target rank sixteen.

- Proposition 1.372 [prop:wd26-short] — proved. The six rectangles admit target rank sixteen and common point length seven. Both bounds are sharp. prop:wd25-finite The earlier slot model attains the conditions at rank 1213. The forest method attains both sharp bounds.

- Proposition 1.373 [prop:wd25-sharp] — proved. The same bounds permit saturated substitutions inducing group free factors. Letting one point length vary realizes every positive lattice index. prop:wd26-short, prop:wd25-compress This sharpens the finite example while preserving all input saturations. The case l=1 gives the entire count lattice and l=7 gives equal lengths.

- Counterexample 1.374 [ex:wd25-saturated] — proved. Even saturated bifix charts inducing group free factors with identical counts can force two distinct letters to commute in every locally free amalgam. AcyclicWd25 Propositions 2.5 and 2.7 pp. 8–9 This answers the ordinary saturated-input cone-compatible amalgamation problem at the end of the note. It leaves the constrained extension question for the specific twisted diagram undecided.

## Two labels and representability — 2026-12-10T21:33:33.378973+00:00

- Proposition 1.375 [prop:weight26-degrees] — proved. For total \(W_n\)-asphericity, the restricted actions test homology in positive degrees strictly below \(n\), in addition to the connectivity of the elements. GrothendieckPredimension23 scans 140–141, 174–177, 190–192. Hatcher2002 Example 2.38 p. 142, Theorem 4.32 p. 366, Corollary 3A.4 p. 264, Proposition A.19 pp. 537–538, Theorem 2.35 p. 139. Stacks019G, Stacks019C. WeibelKBook IV.3.6.1, chapter p. 29. records/independent_weights26/PLACEMENT.tsv, prop:weight26-degrees and prop:weight21-actions supply all restricted tests. thm:weight26-poset and thm:weight26-height strengthen the December draft. prop:weight26-projective gives the projective variant of thm:weight21-ordinals. par:weight26-regular with thm:tiny-sieve and prop:triangle-regular-rank gives 52 elements, 520 arrows, an 18-copy splitting and the minimum 15. No human review. Direct comparison with POST and the antecedents is documented in COMPARISON.md. The five printed research-volume numbers are inherited.

- Lemma 1.376 [lem:weight26-cosieve] — proved. Connectedness of the elements and the first homology test on actions with at most two labels force a nonempty inverse image of a cosieve to be connected with vanishing first homology. GrothendieckPredimension23 scans 140–141, 174–177, 190–192. Hatcher2002 Example 2.38 p. 142, Theorem 4.32 p. 366, Corollary 3A.4 p. 264, Proposition A.19 pp. 537–538, Theorem 2.35 p. 139. Stacks019G, Stacks019C. WeibelKBook IV.3.6.1, chapter p. 29. records/independent_weights26/PLACEMENT.tsv, prop:weight26-degrees and prop:weight21-actions supply all restricted tests. thm:weight26-poset and thm:weight26-height strengthen the December draft. prop:weight26-projective gives the projective variant of thm:weight21-ordinals. par:weight26-regular with thm:tiny-sieve and prop:triangle-regular-rank gives 52 elements, 520 arrows, an 18-copy splitting and the minimum 15. No human review. Direct comparison with POST and the antecedents is documented in COMPARISON.md. The five printed research-volume numbers are inherited.

- Theorem 1.377 [thm:weight26-poset] — proved. On a poset the two-label test characterizes subterminal weights with nonempty directed lower support. GrothendieckPredimension23 scans 140–141, 174–177, 190–192. Hatcher2002 Example 2.38 p. 142, Theorem 4.32 p. 366, Corollary 3A.4 p. 264, Proposition A.19 pp. 537–538, Theorem 2.35 p. 139. Stacks019G, Stacks019C. WeibelKBook IV.3.6.1, chapter p. 29. records/independent_weights26/PLACEMENT.tsv, prop:weight26-degrees and prop:weight21-actions supply all restricted tests. thm:weight26-poset and thm:weight26-height strengthen the December draft. prop:weight26-projective gives the projective variant of thm:weight21-ordinals. par:weight26-regular with thm:tiny-sieve and prop:triangle-regular-rank gives 52 elements, 520 arrows, an 18-copy splitting and the minimum 15. No human review. Direct comparison with POST and the antecedents is documented in COMPARISON.md. The five printed research-volume numbers are inherited.

- Theorem 1.378 [thm:weight26-height] — proved. If the support has no infinite chain of composable nonidentity arrows, the two-label test characterizes representable weights. GrothendieckPredimension23 scans 140–141, 174–177, 190–192. Hatcher2002 Example 2.38 p. 142, Theorem 4.32 p. 366, Corollary 3A.4 p. 264, Proposition A.19 pp. 537–538, Theorem 2.35 p. 139. Stacks019G, Stacks019C. WeibelKBook IV.3.6.1, chapter p. 29. records/independent_weights26/PLACEMENT.tsv, prop:weight26-degrees and prop:weight21-actions supply all restricted tests. thm:weight26-poset and thm:weight26-height strengthen the December draft. prop:weight26-projective gives the projective variant of thm:weight21-ordinals. par:weight26-regular with thm:tiny-sieve and prop:triangle-regular-rank gives 52 elements, 520 arrows, an 18-copy splitting and the minimum 15. No human review. Direct comparison with POST and the antecedents is documented in COMPARISON.md. The five printed research-volume numbers are inherited.

- Proposition 1.379 [prop:weight26-projective] — proved. Over the simplex category, homological totality is equivalent to connectedness of the simplicial set and projectivity of its free simplicial module. GrothendieckPredimension23 scans 140–141, 174–177, 190–192. Hatcher2002 Example 2.38 p. 142, Theorem 4.32 p. 366, Corollary 3A.4 p. 264, Proposition A.19 pp. 537–538, Theorem 2.35 p. 139. Stacks019G, Stacks019C. WeibelKBook IV.3.6.1, chapter p. 29. records/independent_weights26/PLACEMENT.tsv, prop:weight26-degrees and prop:weight21-actions supply all restricted tests. thm:weight26-poset and thm:weight26-height strengthen the December draft. prop:weight26-projective gives the projective variant of thm:weight21-ordinals. par:weight26-regular with thm:tiny-sieve and prop:triangle-regular-rank gives 52 elements, 520 arrows, an 18-copy splitting and the minimum 15. No human review. Direct comparison with POST and the antecedents is documented in COMPARISON.md. The five printed research-volume numbers are inherited.

## Full endpoint functors — 2026-12-10T21:52:26.947359+00:00

- Proposition 4.217 [prop:ep27-out] — proved. An outgoing arrow gives a quotient action whose first integral homology vanishes precisely for an isomorphism. Ours, DER_FOLLOWUP C.1. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_FOLLOWUP, report line 38. Claude Fable 5.2 (Anthropic), effort unspecified there. Lead 2 in DER_FOLLOWUP, report line 265. GrothendieckDerivateursXII 157-3, XII, manuscript pp. 101–103, Definition 2 p. 109. Comparison, sources and scope of the search in records/endpoint27/COMPARISON.md and records/endpoint27/fingerprints.json.

- Proposition 4.218 [prop:ep27-in] — proved. For an incoming arrow the corresponding homology group vanishes precisely when the arrow has a left inverse. Ours, DER_FOLLOWUP C.2. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_FOLLOWUP, report line 38. Claude Fable 5.2 (Anthropic), effort unspecified there. Lead 2 in DER_FOLLOWUP, report line 265. GrothendieckDerivateursXII 157-3, XII, manuscript pp. 101–103, Definition 2 p. 109. Comparison, sources and scope of the search in records/endpoint27/COMPARISON.md and records/endpoint27/fingerprints.json.

- Proposition 4.219 [prop:ep27-spheres] — proved. Each component of the quotient action has the type of a circle or of a wedge of two-spheres, determined by the number of factorizations of an endomorphism. The component formula is the contribution of endpointblind27 in this run, based on both original actions. GrothendieckDerivateursXII 157-3, XII, manuscript pp. 101–103, Definition 2 p. 109 / Hatcher2002 Proposition 0.16 p. 15, §4.G pp. 456–458, Theorem 4.32 p. 366. Comparison, sources and scope of the search in records/endpoint27/COMPARISON.md and records/endpoint27/fingerprints.json.

- Counterexample 4.220 [ex:ep27-retract] — proved. The walking retraction has contractible ordinary endpoint slices, yet each of the two quotient actions retains a circle. Ours, DER_FOLLOWUP C.3. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_FOLLOWUP, report line 38. Claude Fable 5.2 (Anthropic), effort unspecified there. Lead 2 in DER_FOLLOWUP, report line 265. GrothendieckDerivateursXII 157-3, XII, manuscript pp. 101–103, Definition 2 p. 109 / Hatcher2002 Proposition 0.16 p. 15, §4.G pp. 456–458, Theorem 4.32 p. 366. Comparison, sources and scope of the search in records/endpoint27/COMPARISON.md and records/endpoint27/fingerprints.json.

- Theorem 4.221 [thm:ep27-strict] — proved. In degrees at least two, for integral homology and for weak homotopy, strict and total asphericity of the full endpoint are each equivalent to the target being a connected thin groupoid. Ours, DER_FOLLOWUP C.4. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_FOLLOWUP, report line 38. Claude Fable 5.2 (Anthropic), effort unspecified there. Lead 2 in DER_FOLLOWUP, report line 265. GrothendieckDerivateursXII 157-3, XII, manuscript pp. 101–103, Definition 2 p. 109. Comparison, sources and scope of the search in records/endpoint27/COMPARISON.md and records/endpoint27/fingerprints.json.

- Theorem 4.223 [thm:ep27-table] — proved. The ordinary endpoint test for degree \(n\) requires \((n+1)\)-connectivity of the base. Strictness agrees with it in degrees zero and one. Ours, DER_FOLLOWUP C.7. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_FOLLOWUP, report line 38.  GrothendieckDerivateursXII 157-3, XII, manuscript pp. 101–103, Definition 2 p. 109 / Hatcher2002 Proposition 0.16 p. 15, §4.G pp. 456–458, Theorem 4.32 p. 366 / HatcherSerreSS Theorem 1.7 p. 14, proof pp. 16–17. Comparison, sources and scope of the search in records/endpoint27/COMPARISON.md and records/endpoint27/fingerprints.json.

## Actions of monotone maps — 2026-12-10T21:59:02.208620+00:00

- Proposition 1.380 [prop:act27-acts] — proved. A simplicial set of dimension at most \(n\) is recovered from the action of all monotone endomorphisms on its set of \(n\)-simplices. Refinement and verification. E.1 Stein Remark 5.8, p. 19 identifies the module version up to Morita equivalence. The set form uses the idempotent images and Stacks Tags 017R, 018L, 018O, 018P. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Proposition 1.381 [prop:act27-comparison] — proved. The elements of this action recover the realization by a natural comparison allowing degenerate faces and arbitrary cardinalities. Refinement and verification. E.2 Quillen Theorem A p. 93 and diagonal lemma pp. 94–95 apply to all labelled simplices. Compare thm:weight21-ordinals for the action test and thm:tiny-sieve for n=2. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Counterexample 1.382 [cex:act27-faces] — proved. Discarding degenerate faces can turn a two-sphere into a graph with first homology of rank two. The reduction works when nondegenerate faces stay nondegenerate. Ours. E.3 The unrestricted extension in Lead 4(a) fails. PRETOT A.4 used its free completion hypothesis and is unaffected. E.2 replaces the invalid second comparison. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Theorem 1.383 [thm:act27-total] — proved. Over a nonzero commutative ring, homological totality of the weight amounts to acyclicity of the realization, or to connectedness with nonemptiness and projectivity of the linearized action. Ours. E.4 Stein p. 19 concerns modules. The full simplex theorem prop:weight26-projective, restricted actions prop:weight21-actions and simplex theorem thm:weight21-ordinals give the background. The truncated normalization, bar and idempotent-completion proofs are printed. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Theorem 1.384 [thm:act27-groups] — proved. The fundamental groups under integral totality are trivial in degree one, have the exponent-map criterion in degree two and are exactly the superperfect groups from degree three on, with separate finiteness criteria. Ours. E.5 Davis F.1.4, p. 467 is the Hopf exact sequence. Hatcher 2C.5, p. 182 supplies general realization. Kervaire Theorem 1, p. 67 treats smooth homology spheres in dimensions at least five. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Proposition 1.386 [prop:act27-quotient] — proved. For a two-point torsor the change of target imposes the normal closure of the square of the switch image. Even a final functor can destroy the required discrete lifting property. Refinement and verification. XIIb.3 Montpellier 157-3 scan 147 and edition p. 67. The answer only accepted the editorial change. XIIb-a-B039 and B040 agree with the universal property. The description as an action by a² requires the stated qualification. / 200226 Montpellier 157-3 scans 146–147, edition pp. 66–67. XIIb-a-B036 through B040 give the same corrected composition and square. The additional three-object indiscrete groupoid has a final input map. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Counterexample 1.387 [cex:act27-path] — proved. A weight with five labels on a three-element monoid is totally aspherical although its category of elements fails the totality test in all degrees at least two. Ours. F.2 Montpellier 157-3 scans 144–148, XII Proposition 8 and question. Earlier XIIb-a-B035 recorded no answer. The doubled cosieve technique is in lem:total-directed-affine. The positive W0 and W1 endpoints are prop:final-truncations. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

- Proposition 1.388 [prop:act27-variance] — proved. For a nonempty index, totality and homotopy siftedness together characterize filteredness with common successors. Using common predecessors changes the conclusion. Refinement and verification. XIIb.2 Definition 1, 157-3 scans 139–140, edition p. 63. The paired cospan result occurs in ExactTotal2026 §2 prop:sifted and prop:limits-truncation-test. The opposite convention needs the additional argument. See records/independent_acts27/literature.tsv and records/acts27/COMPARISON.md.

## Absolute Theorem A and filtered colimits — 2026-12-10T22:39:25.872207+00:00

- Proposition 7.1 [prop:wk27-minimum] — proved. The absolute and relative axioms give the same minimum, although the corresponding classes of localizers differ. The minimum is Cisinski's. Refinement and verification. XVI 1.1, manuscript pp. 1–3. Cisinski 6.1.12 and 6.1.18, pp. 240–242. The separation uses the circle example of Hexagon 2611.01424v1 §4.2. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.3 [ce:wk27-pi] — proved. Requiring ordinary equivalences only on connected sources prevents both retract closure and accessibility. Ours. Hexagon 2611.01424v1 §4.1, including the internal colimit obstruction. Compare the general point test by Quillen A p. 93. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Lemma 7.4 [lem:wk27-ideal] — proved. Killing maps factoring through one object retains the ordinary isomorphism test away from the retracts of that object. Refinement and verification. Hexagon 2611.01424v1 §4.2, quotient lemma. The extra zero in empty hom-sets preserves the ideal construction. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.5 [ce:wk27-circle] — proved. Admitting all nonzero degrees between circles preserves strong saturation but loses relative Theorem A and binary products. Ours. Hexagon 2611.01424v1 §4.2. The discrete-base witness is the same as the integration of POLES A.16. The suspension compares finite models over a span. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Theorem 7.6 [thm:wk27-tor] — proved. The rational and torsion tests on second homology miss an index which becomes visible in the pushout and after crossing with a circle. Ours. Hexagon 2611.01424v1 §4.3. REVLOC F.1 and DER_FOLLOWUP G.1–3 agree on the four invariants. The groupoid, rational and torsion tests concern separate functors. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Theorem 7.7 [thm:wk27-adjoint] — proved. A span with two terminal ends has no representing homotopy colimit for the four-invariant class. Ours. XV 10.1, first part, manuscript pp. 134–137. The constant-diagram problem is stronger than failure of a particular Kan formula. Compare Maltsiniotis 3.1.7 p. 155 for relative localizers. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Proposition 7.8 [prop:wk27-sums] — proved. Preservation and reflection of sums are independent. Finite preservation passes to arbitrary sums under filtered closure. Refinement and verification. XVI 2.1–2.2, manuscript pp. 8–9 and XV 9.1–9.6. Compare Maltsiniotis 1.1.30 p. 28 for the nonemptiness class. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.9 [ce:wk27-adjoin] — proved. The two directions of the sieve-cover test with moderation alone do not control adjoining a point. Ours. XV 9.2, manuscript p. 120, and 9.4, pp. 122–124. The proposed square is more general than the stated hypothesis. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Proposition 7.11 [prop:wk27-discrete] — proved. Component preservation gives both adjunctions with discrete sets, also for families requiring paths of unbounded length. Refinement and verification. XVI, second 2.8 and 2.9 through 2.14, including the supplementary leaves. Cisinski 4.1.29 p. 182 also gives the passage through spaces. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Theorem 7.12 [thm:wk27-perfect] — proved. The aspherical fibre test for ordinary smooth proper projections forces either ordinary weak equivalences or all maps. Refinement and verification. XV 9.3 and note 47 p. 66, XVI 6.1–6.3 manuscript pp. 83–85. The proof uses the path factorization prop:paths-map-factor and deduces connectedness in the nontotal case. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Proposition 7.13 [prop:wk27-chain] — proved. Separation of some ordinary parallel arrows detects whether the localization of nonempty objects has collapsed. Refinement and verification. XV 9.11–9.13, manuscript pp. 133 to 133 quater, compare edition pp. 71–73. The affirmative and contraposed implications differ. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.14 [ce:wk27-merge] — proved. Two disjoint circles can map weakly to their wedge in a class testing sums in both directions. Ours. XV 9.7 and 9.11–9.13. The example addresses both directions of decomposition, unlike a class merely closed under finite sums. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.15 [ce:wk27-near] — proved. A finite error on infinite component sets permits missed and merged components while retaining finite sums. Ours. XV 9.9–9.13 and XVI 2.7, manuscript p. 12. Compare XV edition p. 71 to the live revision and retained argument. The separate connected-source example covers the note. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Theorem 7.16 [thm:wk27-retract] — proved. Arrow retracts extract the fold of two points from a component failure and force collapse on all nonempty categories. Ours. XV 9.11–9.13 and the precursor on manuscript p. 115, with the older numbering at 157-3 scans 126–127. The argument uses retracts rather than a product hypothesis. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Corollary 7.17 [cor:wk27-connected] — proved. Under retract closure, connectedness of all aspherical objects forces preservation of components. Refinement and verification. XVI, first 2.8 and 2.9 on manuscript p. 13. Apply the nonempty branch of the retract dichotomy to the two-point object. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Lemma 7.18 [lem:wk27-span] — proved. The comparison changing the shared object of a span is a homotopy cobase change of a fold. Ours. XVI 3.5–3.6. Compare Hexagon 2611.01424v1 §5, pushout lemma. The extra fold square changes the middle of a comparison of spans. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Proposition 7.19 [prop:wk27-brown] — proved. Forward gluing implies strong saturation, and the reverse cube conditions are related by the interchange of homotopy cofibres. Refinement and verification. XVI 3.1–3.7. Compare Rădulescu-Banu 1.1.1, 1.4.1–3 and 7.2.7, pp. 2, 7–11, 84 and Thomason 4.3 p. 314. The formal cubes are prop:corrected-axiom-dependencies. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Corollary 7.20 [cor:wk27-old] — proved. The forward half of the older square condition suffices for finite sum preservation under the weak axioms. Refinement and verification. XV 9.1–9.2, manuscript pp. 119–120. Dwyer cobase changes are covered by Thomason 4.3 p. 314. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Theorem 7.21 [thm:wk27-relative] — proved. Among weak localizers with forward gluing, preservation of arbitrary coproducts is equivalent to relative Theorem A. Ours. Hexagon 2611.01424v1 Theorem B and Corollary C, §§5–6. Cisinski 3.4.25 and 4.2.15–16, 4.2.22. The coproduct case answers §7 question 1. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Proposition 7.22 [prop:wk27-support] — proved. Finite and countable bounds on exceptional components separate sequential closure from accessibility and forward gluing. Ours. Hexagon 2611.01424v1 §§4.4–4.5. The two exceptional-support bounds have different accessibility witnesses. See also lem:wk27-access. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.23 [ce:wk27-518] — proved. A section into a category with 518 arrows is detected by the second homology of its double cover. Ours. Hexagon 2611.01424v1 §4.4 and DER_LOCALIZERS A5.3. The two-fold cover already detects the difference computed in the infinite cyclic cover. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Lemma 7.24 [lem:wk27-access] — proved. Countable subarrows give directed presentations for the circle, four-invariant and finite-exception classes. Countable exceptions use the next regular bound. Ours. Hexagon 2611.01424v1 §§4 and 7. The finite witness argument also gives the two previously unassigned accessibility bounds. Compare Cisinski 2.1.39 and 2.3.19. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.27 [ce:wk27-diamond] — proved. Removing identity markings invalidates padding by identity arrows in the comparison for finite products. Refinement and verification. Zhang Example 3.3 p. 6, with products in place of sums and the missing empty-family marking included. XVI 2.5 allows arbitrary markings. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.28 [ce:wk27-fence] — proved. Families of paths of unbounded length obstruct the comparison for infinite products. The obstruction persists for the specified meet test. Refinement and verification. Lucatelli Nunes and Vákár Remark 6.16 p. 26, for the disconnected product. See Zhang Theorems 5.1 and 5.3 pp. 9–11 for the general word and relation tests. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.29 [ce:wk28-four-groups] — proved. Four finite alternating groups give an accessible weak localizer closed under all filtered colimits that fails strong saturation. The two overlapping composites of three inclusions pass while their common factor fails. Ours. XVI, manuscript p. 38, and Hexagon 2611.01424v1 §7 question 2. The example answers the question, without attributing the affirmative implication to Grothendieck. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.30 [ce:wk28-diagonal] — proved. The same failure occurs between simply connected spaces. The parity of a divisibility test on the reduced diagonal separates successive attaching maps. Ours. Montpellier 157-4, p. 38. Independent construction for the same question. Hatcher, Theorems 2.35 p. 139 and 3B.6 p. 275. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Counterexample 7.31 [ce:wk28-cyclic-moore] — proved. Testing the order-two subgroup gives the failure on cyclic groups of orders two, four, eight and sixteen, and on simply connected Moore spaces. Ours. Separate solutions to the question in Hexagon §7, question 2. The Moore space computation uses the cellular boundary and the homology criterion for simply connected spaces. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Proposition 7.32 [prop:wk28-two-legs] — proved. Intrinsic factorization forces all weak maps to have aspherical homotopy cofibre. It reduces forward gluing to spans with two weak legs. Ours. XVI 3.6, scan 343 and the comparison of intrinsic pushouts. Homotopy cobase along Dwyer maps uses Thomason 4.3 p. 314. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.

- Corollary 7.33 [cor:wk28-sequence] — proved. Under intrinsic factorization simultaneous cone attachments preserve weak comparisons. Sequential closure then gives forward gluing. Ours. Application to XVI (6A) and (8 bis), scans 343, 347–348 and 350–351. Uses the cone test, without assuming relative Theorem A. See records/independent_weak27/sources.txt and records/weak27/COMPARISON.md.


### Accessibility and credit

The two additional accessibility bounds are previous work of GPT-6 Astra Pro in the draft of 4 December 2026, NEW_FINDINGS.md, section Two accessibility entries in the table of weak localizers, lines 70 ff. and editorial/result-sources/LOCALIZER_ACCESSIBILITY_INDEPENDENT.md. Compare Hexagon 2611.01424v1 §7 question 3. The current proofs include the previous cofinal colour proof and the direct obstruction on a tail.


### The remaining fold comparison

The three unnumbered arguments following Corollary 7.33 are additional work in the current run. A split intrinsic weak cofibration suffices for the remaining test via its relative fold. The CP-infinity calculation excludes the proposed bounded cone argument and the four point lattice excludes a purely formal pushout comparison. Neither is asserted to refute the absolute implication. The relative-fold reduction and the ideal obstruction are due to coeffverify28. The four-object limitation was supplied by wrestricted28. The earlier tentative vector-space construction fails the opposite-composites test and is not used. I checked the fibrewise path pullback, strictification by simplex categories and the successive extension by zero. These tests also work when the starting space has multiple components. In the finite construction, products with positive-degree classes vanish on each attaching base because each class extends to its own cone. The diagonal obstruction is already visible on a finite projective space of dimension at least the proposed bound. For the Boolean lattice each of the two marked maps fails to be intrinsic when applied to the other.


### Finite categorical covers and domination

In addition to the finite-dimensional case, a common source dominated by finitely many stages of simultaneous cone attachment suffices. A finite numerable cover by open subsets contractible in the whole space supplies this domination. The geometric retraction uses one homotopy on the two ends of each joining interval. A test case is the suspension of an unbounded-dimensional space, obtained by two cone tips. In contrast, the cup-power calculation on infinite complex projective space forbids this finite construction. This narrows the remaining question about relative folds. See the argument following Corollary 7.33 and the construction in records/independent_implicit28/domination.tex. The finite cover construction uses the usual cone-length argument with an explicit section from a partition of unity. The application to the intrinsic factorization question here was proposed by coeffverify28. No extra row credit.


### Chapter 7. Source-by-source supplement

### Findings on absolute Theorem A

TOME_VI_B, GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker weakedit28, 10 December 2026. Status labels refer to chapter statements. Sources and credits are expanded in COMPARISON.md and literature.tsv. These descriptions distinguish earlier project results, the 4 December draft, and arguments added in this run.

#### Answers to the three questions of Hexagon 2611.01424v1 §7

- Proved at thm:wk27-relative. Together with forward gluing, preservation of small coproducts implies relative Theorem A. Gluing compares the successive finite stages of an unconstrained string resolution, and coproducts compare their telescopes. The filtered version is the earlier Theorem B(ii). Lemma lem:wk27-span supplies the common centre-change argument.
- Refuted at ce:wk28-four-groups and ce:wk28-diagonal. Closure under all filtered colimits and accessibility leave room for two successive composites to pass while the intervening arrow fails. The first proof uses inclusions of finite one-object categories and the second works on simply connected classifying spaces. Both tests recognize the usual aspherical categories and separate over arbitrary disjoint unions. The first construction is by weakverify28. The second was reconstructed by weakedit28 knowing the negative outcome, before reading the construction. Both workers are instances of GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- Proved at lem:wk27-access. The circle exception class is accessible at ℵ₁ and countable exceptional support at ℵ₂, with colimits preserved by their inclusions at these ranks. The counterexample ce:wk27-518 excludes creation of the corresponding ℵ₁-filtered colimits for the second class. These are the two earlier calculations in the Tome B draft, NEW_FINDINGS.md from line 70, attributed there to GPT-6 Astra Pro on 4 December 2026. The draft has a separate recheck in editorial/result-sources/LOCALIZER_ACCESSIBILITY_INDEPENDENT.md. The question number there follows an earlier section convention.

#### Other conclusions with proofs here

- Proved at thm:wk27-perfect. Testing just the fibres of weak maps smooth and proper for ordinary equivalences already forces the weak localizer to be ordinary or total. Successive path fibres settle both sum conditions, including the issue in XV 9.3 note 47. Compare prop:paths-map-factor and the weaker consequences in XVI 6.1–6.3.
- Proved at prop:wk27-brown and lem:wk27-span. The forward single-square test suffices for forward comparison of cubes. In the presence of both directions, comparison of cofibres gives the third cube condition. The assertion on intrinsic factorizations requires the cover comparison. Its stronger marginal variant remains separate at rem:wk27-scope.
- Refuted at thm:wk27-adjoint. A weak localizer preserving filtered colimits and admitting a countable presentation can fail even to give a left adjoint for a three-object span. The original DER_FOLLOWUP G.8 obstruction compares integral and rational third homology. In the alternative proof the denominators become unbounded.
- Refuted at ce:wk27-merge and ce:wk27-near. The wedge of two circles and the shift of the natural numbers distinguish different failures of the component classification, even with decomposition in the former example. The repairs at thm:wk27-retract and par:wk27-product-repair impose different hypotheses. See DER_FOLLOWUP G.4–7 and RESIDUE B.16–17.
- Refuted at ce:wk27-adjoin, ce:wk27-diamond and ce:wk27-fence. A single sieve square in both directions need not preserve adjoining an identity under moderation alone. Missing identities already obstruct finite products. The countable failure with strongly saturated markings uses unbounded paths in a category of tuples. Compare the distinct product results of Zhang, Lucatelli Nunes and Vákár at the locators in literature.tsv.
- Earlier project results include the four classes of Hexagon Theorem A and its countable variant. At ce:wk27-pi, ce:wk27-circle and thm:wk27-tor the relative test fails respectively for finite groupoids, finite posets on ten and six objects and finite posets on 77 and 53 objects. At prop:wk27-support and ce:wk27-518 a single section between categories of two and 58 objects detects the difference between gluing and full relative Theorem A. See also the strong saturation criterion at prop:wk27-brown and the filtered criterion at thm:wk27-relative, from Theorem B and Corollary C.


## What locally constant coefficients detect — 2026-12-10T23:14:27.662164+00:00

- Proposition 8.1 [prop:coeff28-products] — proved with the hypotheses in the statement. Products of derivators realize intersections of locally constant localizers, including the empty intersection. Ours. Objectwise derivator axioms and terminal padding of each other coordinate. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.2 [thm:coeff28-ordinary] — proved with the hypotheses in the statement. An ordinary complete and cocomplete category detects precisely one of three conditions on spaces. Two parallel arrows with the same endpoints and different values suffice to detect the entire fundamental groupoid. Ours. Pair of projections and coset actions. Compare the discrete case of the fundamental groupoid theorem and our earlier constant-coefficient distinction. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Proposition 8.3 [prop:coeff28-vp] — proved with the hypotheses in the statement. For locally constant systems we apply the generating-set theorem under the form of Vop\v{e}nka's principle for the indexing universe. Refinement and verification. Cisinski, Scholium 4.2.17 p. 187 and Corollary 4.2.22 p. 188. The extra construction keeps the rank and applies to the full class of arrows as well. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.4 [thm:coeff28-reduced] — proved with the hypotheses in the statement. In the absence of a measurable cardinal in the indexing universe we obtain a locally constant class with no small family of generators. It detects a quotient of the second homotopy group. Refinement and verification. Christensen, Theorem 3.3, p. 6 and §6.1 pp. 12–13 for the reflector. Casacuberta, Scevenels and Smith, Proposition 6.2 p. 18. The coefficient transfer and second-degree test are separate. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.5 [thm:coeff28-literal] — proved with the hypotheses in the statement. For the same example, constant systems, full faithfulness and equivalence of restriction all fail the accessibility condition for arrows. All three satisfy it under the indicated form of Vop\v{e}nka's principle. Ours. XVI §5.3, pp. 75–79. Derivation using pointwise Kan formulas, the degree-one reduced power and the distinction from the degree-two test. The Stacks question preserves the earlier enhanced case. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Counterexample 8.7 [ce:coeff28-six] — proved with the hypotheses in the statement. Six group tests all fail reverse excision. Exactly four contain every integral homology equivalence. Ours. The two-cone test compared with the integral criterion of Bousfield, Theorems 5.2 and 5.5 and Lemma 6.1, pp. 137–139. The braid and free-group examples separate the other two tests. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Counterexample 8.8 [ce:coeff28-components] — proved with the hypotheses in the statement. Three different localizers above the fundamental groupoid test have only the trivial local group. Ours. Comparison with the component hypotheses of Casacuberta, Golasiński and Tonks, Theorems 2.6 and 2.7 pp. 12–13. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.9 [thm:coeff28-reflectors] — proved with the hypotheses in the statement. Between the fundamental groupoid and component tests we identify the accessible localizers by small orthogonality classes of groups and describe the generators in both directions. Refinement and verification. Casacuberta, Golasiński and Tonks, Theorems 2.6–2.7 pp. 12–13, 3.1 p. 14 and 3.3 p. 16. The translation into an interval of fundamental localizers is used with the specified group units. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Proposition 8.10 [prop:coeff28-laws] — proved with the hypotheses in the statement. For each of the abelian, metabelian and bounded nilpotent tests, one word on a bouquet and the collapse of the two-sphere suffice. Ours. Word laws combined with the generator correspondence of Theorem 8.9. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Lemma 8.11 [lem:coeff28-compact] — proved with the hypotheses in the statement. A compact group target gives a uniform bound on the sizes of the test arrows by finite obstructions to extension and uniqueness. Ours. Direct compactness proof. Compare Przeździecki, Definition 10 and Theorem 19, for the distinct target-localization argument. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.12 [thm:coeff28-countable] — proved with the hypotheses in the statement. For finite groups of prime power order at a fixed prime, and for all virtually abelian groups, countable groups suffice as sources and targets of the generating homomorphisms. Ours. H5.4 gives a cardinal bound by compact targets. The smaller bound uses the abelianizations of kernels over every finite group. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Counterexample 8.13 [ce:coeff28-arrows] — proved with the hypotheses in the statement. A pointed interval exhibits distinct derived squares with the same square in the homotopy category. This corrects the comparison after Definition~10 in Prze\'zdziecki's paper. Refinement and verification. Correction to the equivalence immediately following Definition 10, author p. 8. Hovey Theorems 5.1.3 p. 120 and 1.2.10 p. 13. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Corollary 8.14 [cor:coeff28-stable] — proved with the hypotheses in the statement. The stable closure of each of the six group tests consists of all arrows. Ours. Apply the earlier cofiber criterion to the sphere collapse. A circle detects properness of each original class. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.15 [thm:coeff28-fibrations] — proved with the hypotheses in the statement. For all six tests the intrinsic fibrations are characterized by simplex fibres, a boundary from the second homotopy group, and double cosets with their stabilizers. Ours. The groupoid fibration calculation of Casacuberta, Golasiński and Tonks, Proposition 1.1 pp. 4–5, supplies the strict replacement. The boundary test uses Hatcher Theorem 4.41 p. 376. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

- Theorem 8.16 [thm:coeff28-unipotent] — proved with the hypotheses in the statement. Finite dimensional rational unipotent groups give a localizer without small generators if there are no measurable cardinals in the indexing universe. The stated form of Vop\v{e}nka's principle gives small generators. Ours. Compare the reduced power in Casacuberta, Scevenels and Smith, Proposition 6.2, author p. 18. The Heisenberg obstruction uses Milne, Propositions 14.32 and 14.36, pp. 289 and 291. See records/coefficients28/scope.txt and records/coefficients28/COMPARISON.md.

## Mapping spaces from arbitrary vertical arrows — 2026-12-10T23:27:00.803306+00:00

- Counterexample 4.225 [ex:chains29-fullness] — proved with the stated hypotheses. A saturated marking can still give an inclusion of path categories that is not full and changes components at a fixed word. Ours. White in the 2024 MathOverflow answer separates long from forced short verticals. This example uses only identity markings. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Lemma 4.226 [lem:chains29-square] — proved with the stated hypotheses. One padded square replaces either mixed traversal by the other through a ladder with marked verticals. Ours. Guillén, Navarro, Pascual and Roig §1.2 and Theorem 1.2.1 pp.5–6 compute ordinary localization by arbitrary ladders with all isomorphisms marked. The displayed move uses only the two specified markings. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Lemma 4.227 [lem:chains29-reduction] — proved with the stated hypotheses. The marked path category maps to the hammock complex by reduction. We identify the precise simplicial map for all wide markings and both choices of total category. Refinement and verification. Dwyer–Kan, Calculating §2.1 p.19 and §§5.1–5.5 p.24. Dwyer, Hirschhorn, Kan and Smith 35.7 pp.103–105 use the opfibred convention. Arakawa–Cnossen 4.8 and 4.16 pp.33,35 assume a marking containing all equivalences. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Proposition 4.228 [prop:chains29-local] — proved with the stated hypotheses. Every word gives a local equivalence from the representable after freeing the starting point. The two signs give opposite adjunctions, and all words together give a local presheaf. Ours. Arakawa–Carranza–Kapulkin Propositions 1.2–3 p.3 and Theorem 2.2 pp.4–5. The initial edge in a mixed word need not come from a map out of the chosen final object. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Theorem 4.229 [thm:chains29-effect] — proved with the stated hypotheses. Evaluation of the unrestricted paths computes the localized mapping space, with the specified maps on both endpoints and coherent composition. Ours. Arakawa–Cnossen Notation 1.2 p.4 and proof of Proposition 1.22 p.10 give interval localization and junction selection with relative transformations. Here only the junctions must be fixed. Rezk, MathOverflow 231644 answer of 20 February 2016, observes dispensability. White, MathOverflow 351366 answer of 14 March 2024, explains the short cases. No all-word proof of this specified map was found in those threads or the targeted search. See COMPARISON.md. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Theorem 4.230 [thm:chains29-inclusion] — proved with the stated hypotheses. The observation of Rezk on vertical arrows holds for every wide marking. We identify the actual inclusion with the comparison under the given category and prove compatibility with the two maps from a projective sequence. Refinement and verification. Rezk, MathOverflow 231644 answer of 20 February 2016, observes dispensability. White, MathOverflow 351366 answer of 14 March 2024, explains the short cases. No all-word proof of this specified map was found in those threads or the targeted search. See COMPARISON.md. Rezk, MathOverflow 231644 answer of 20 February 2016, observes dispensability. White, MathOverflow 351366 answer of 14 March 2024, explains the short cases. No all-word proof of this specified map was found in those threads or the targeted search. See COMPARISON.md. The project statements are in RESIDUE E.1–2 and integration row 281. The Stacks project Tag 04VB introduces ordinary localization. The targeted searches found no matching arbitrary-poset formula or fixed-length contraction. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Proposition 4.231 [prop:chains29-invertible] — proved with the stated hypotheses. With invertible denominators the full category of paths contracts to the ordinary hom-set by a finite zigzag of transformations. Ours. Ordinary effects in Grothendieck VII pp.70–73. Dwyer–Kan, Simplicial §5.5 p.275 covers inverting all arrows. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Corollary 4.232 [cor:chains29-sign] — proved with the stated hypotheses. For a nonempty word of one sign we identify the contraction under every substitution and after testing by every diagram category. Ours. Grothendieck, Montpellier 157-2 VII pp.70–73, for ordinary effects. Earlier INDLOCAL C.5 gives the global criterion. Neither the components nor the global statement alone imply the comparison with arbitrary test categories. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Corollary 4.233 [cor:chains29-fractions] — proved with the stated hypotheses. The short fraction comparisons of Dwyer and Kan pass to unrestricted paths. Under two out of three the verticals of the indicated short words can already be unrestricted. Refinement and verification. Dwyer–Kan Definition 6.1 and Proposition 6.2 pp.25–26. Arakawa–Cnossen Definition 2.1 and Theorem 2.4 p.14 give a different test. The project comparison adds the inclusion in the unrestricted total. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Theorem 4.234 [thm:chains29-poset] — proved with the stated hypotheses. Inverting one strict arrow in a poset gives at most two classes at each pair and homotopy discrete mapping spaces. The marking is saturated. Ours. Rezk, MathOverflow 231644 answer of 20 February 2016, observes dispensability. White, MathOverflow 351366 answer of 14 March 2024, explains the short cases. No all-word proof of this specified map was found in those threads or the targeted search. See COMPARISON.md. The project statements are in RESIDUE E.1–2 and integration row 281. The Stacks project Tag 04VB introduces ordinary localization. The targeted searches found no matching arbitrary-poset formula or fixed-length contraction. Single marked strict arrow calculation. Integration row 281. The library is the special case of the three-object chain. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Proposition 4.235 [prop:chains29-fixed] — proved with the stated hypotheses. For a poset with one marked strict arrow each admissible component is contractible at every alternating length of at least two pairs. Ours. The project statements are in RESIDUE E.1–2 and integration row 281. The Stacks project Tag 04VB introduces ordinary localization. The targeted searches found no matching arbitrary-poset formula or fixed-length contraction. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Corollary 4.236 [cor:chains29-chain] — proved with the stated hypotheses. For the three-object chain the two classes at the middle object survive every padding and give the identity and the nonidentity idempotent of the walking retraction. Ours. The project statements are in RESIDUE E.1–2 and integration row 281. The Stacks project Tag 04VB introduces ordinary localization. The targeted searches found no matching arbitrary-poset formula or fixed-length contraction. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

- Proposition 4.237 [prop:chains29-finite] — proved with the stated hypotheses. For five finite shapes and the indicated endpoint pairs, the two truncated path constructions agree on homology in degrees zero and one over the field of two elements at both tested lengths. Ours. PATHS code and both archived JSON tables compared exactly. No other matched 132-case table in the targeted corpus. See records/independent_chains29/literature.tsv, PLACEMENT.tsv and records/paths29/COMPARISON.md.

## Five comparisons on coefficients — 2026-12-10T23:45:21.390673+00:00

- Proposition 8.17 [prop:coeff29-pairs] — proved with the stated hypotheses. Restriction on pairs of systems gives five tests. In the two mixed tests the constant occupies opposite positions. Refinement and verification. Definitions from Montpellier 157-1 scans 54–60, 93–94, 100, 107. A prederivator acts on locally constant objects. Only the two Kan comparisons require the corresponding adjunctions. The four possible choices of constant or locally constant in a Hom pair give separate inclusions. The nerve implication is Cisinski, Corollary 3.8 p. 607. This is one statement with A.1. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Corollary 8.18 [cor:coeff29-projection] — proved with the stated hypotheses. For a map to the point the three intermediate tests and the test on constants agree. Ours. Correction to the 11 November afterword in the Galois-coefficients prompt, line 30. Every object at the target point is constant, so no group projection can pass constants and fail full faithfulness. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Proposition 8.19 [prop:coeff29-cancellation] — proved with the stated hypotheses. The intermediate tests allow cancellation of the first map from a composite. All five tests are preserved by retracts. Ours. Composition and retracts follow by transporting pairs. Two out of three holds for constants and equivalence. For the middle tests only the cancellation with the first map and the composite is forced. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Counterexample 8.20 [ce:coeff29-action] — proved with the stated hypotheses. The action of the group of order two on itself disproves the missing cancellation for each intermediate test. Ours. The asserted universal localizer property is false. The section of the two-element group projection fails all three intermediate tests on the regular set. See also thm:locally-constant-relative-theorem-a for the full-faithfulness obstruction alone. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Theorem 8.21 [thm:coeff29-operations] — proved with the stated hypotheses. All five tests are preserved by finite products and can fail on countable products. A two-element lattice separates the converse for sums. Ours. Finite products in indexing variables use the shifted restriction and iterated Kan formulas. Both endpoint projections admit weak comparisons. Disjoint sums reflect four tests, while a two-element lattice conceals a failed constant test. Alternating paths disprove the countable product claim. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Proposition 8.22 [prop:coeff29-absolute] — proved with the stated hypotheses. The comma condition for locally constant systems extends the absolute comparison for model coefficients to arbitrary derivators. Refinement and verification. The slice equivalences with the point suffice for absolute Theorem A by descent or by the pointwise Kan argument extending Cisinski, Proposition 1.27 pp. 602–603. Relative constants are Cisinski 2008, Proposition 3.7 p. 620, typed at thm:coeff28-literal. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Proposition 8.23 [prop:coeff29-covers] — proved with the stated hypotheses. The direct cover test and the component test distinguish nonterminal coefficients from coefficients with distinct parallel arrows. Ours. Forward comparison of sieve covers and filtered closure hold for the three indicated classes. Nontriviality detects components for equivalence, nonthinness for constants and full faithfulness. The sum exception is proved in thm:coeff29-operations. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Proposition 8.24 [prop:coeff29-enhancement] — proved with the stated hypotheses. For restriction of local systems in complete and cocomplete coefficients the ordinary homotopy category detects full faithfulness and equivalence. Refinement and verification. The full image of completion gives systems on the classifying space. Adjunctions detect exactly the specified restriction on homotopy categories. Shared result with C.1. Shared with A.8. Cotensors recover all small mapping spaces for restriction. Essential surjectivity is detected on the homotopy category. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Corollary 8.25 [cor:coeff29-enhanced-descent] — proved with the stated hypotheses. The comma criterion gives relative descent for restriction before passing to homotopy categories. Refinement and verification. The actual enhanced restriction is a limit of the specified slice restrictions by comma resolutions and the Grothendieck construction. An alternative applies the ordinary relative theorem through Kan adjunctions. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Theorem 8.26 [thm:coeff29-tensors] — proved with the stated hypotheses. Tensors with the source, fibres and loop spaces distinguish the three levels for general complete and cocomplete coefficients. The connected field case of the fibre test is due to Chuang and Lazarev. Refinement and verification. The left counit is tensor with the homotopy fibre followed by augmentation. Free and cofree systems recover the same criterion for both Kan tests. In connected spaces with field coefficients see Chuang–Lazarev, Corollary 5.6 p. 7. The constant Hom comparison is represented by the tensor test on the original map. In the same theorem the unit on free systems gives the comparison on loops once components match. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Theorem 8.27 [thm:coeff29-types] — proved with the stated hypotheses. For truncated spaces the intermediate test requires surjectivity in one more degree. Equivalence of local systems requires an isomorphism there. Refinement and verification. For r-types constants detect through r, full faithfulness requires surjectivity one degree further, and equivalence requires isomorphism there. The complete Segal nerve proof is retained. Sets agree with prop:relations-local and thm:coeff28-ordinary. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Counterexample 8.28 [ce:coeff29-types] — proved with the stated hypotheses. An Eilenberg--Mac Lane space and its basepoint separate the three tests in each finite degree. Ours. The two directions between the point and a nonzero Eilenberg–Mac Lane space separate the finite-degree classes and refute two out of three. For unrestricted spaces the point tensor detects the map itself, as proved at thm:coeff29-types. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

- Theorem 8.29 [thm:coeff29-presentable] — proved with the stated hypotheses. With presentable coefficients all five tests give accessible subcategories of arrows, including the test of full faithfulness. The two fundamental localizers admit small generating sets. Ours. For every small-universe presentable enhancement the constant and equivalence localizers have small generating sets. All five full arrow categories satisfy literal accessibility, extending the integrated intermediate conclusion beyond the concrete list. Explicit bounds cover sets, groupoids, r-types, spaces, derived modules over any small unital ring, spectra and arbitrary small-spectrum localization. See integration 279 at thm:coeff28-literal. See records/independent_galois29/PRIMARY_LOCATORS.tsv, PLACEMENT.tsv and records/galois29/COMPARISON.md.

## Loop algebras, covers and stable coefficients — 2026-12-10T23:59:59.369599+00:00

- Corollary 8.31 [cor:coeff30-epi] — proved with the stated hypotheses. For a map of connected pointed spaces the multiplication of the derived tensor square tests full faithfulness even over an associative base. Refinement and verification. The counit on B detects a homological epimorphism over arbitrary associative k. For the connected commutative case Chuang–Lazarev Theorem 5.5 p. 6. The correction at a point target is cor:coeff29-projection. Both directions with an acyclic group are realized at ce:coeff30-strict. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Theorem 8.32 [thm:coeff30-covers] — proved with the stated hypotheses. Equivalence on derived modules tests the fundamental groupoid and homology of the universal covers with coefficients in the ground ring. Refinement and verification. The regular-module and monad tests give all classes. For the connected nonzero commutative loop and cover tests see Chuang–Lazarev Lemma 5.3 and Raptis–Rivera Theorem 5.3.4. The proof treats associative rings and arbitrary components. See rem:coeff30-components for two corrections to arguments in those sources. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Remark 8.33 [rem:coeff30-components] — proved with the stated hypotheses. One must translate the identity component to every component of a loop space. The graded multiplication also records the conjugation action. Ours.  See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Proposition 8.34 [prop:coeff30-primes] — proved with the stated hypotheses. The residue characteristics and the rational part of a ring determine its homology equivalences. Refinement and verification. All fields detect by tensor and by the universal coefficient argument. We specialize the connective reduction of Bousfield Proposition 4.1 p. 136 to the nonunit primes and characteristic of an arbitrary associative unital ring. A prime degree on the sphere detects strictness. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Corollary 8.35 [cor:coeff30-spectra] — proved with the stated hypotheses. For spectra, the three coefficient tests agree with the integral ones by connective detection and also by suspension. Refinement and verification. The first nonzero homotopy group of a connective cofiber is its first nonzero integral homology. The double suspension argument is independent. Integral loop detection uses prop:coeff30-primes. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Theorem 8.36 [thm:coeff30-local] — proved with the stated hypotheses. For localized spectra the fibre and loop tests use the original generalized homology theory, even without a connectivity bound. Ours. For every nonzero E use the localized sphere and the actual monad, or the universal tensor criterion. Split summands force the specified discrete group map to be bijective. Prime-to-p degree gives strict containment for Morava K-theory at every positive height. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Counterexample 8.37 [ce:coeff30-strict] — proved with the stated hypotheses. An integral acyclic complex with nontrivial fundamental group separates the comparisons uniformly over nonzero rings. Ours. Uniform strictness and failure of two out of three by both directions of an integral acyclic example. Hatcher Example 2.38 p. 142 supplies the presentation method. Includes finite permutation computations, the literal simplex category, the finite indexing model and the group witness. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Theorem 8.39 [thm:coeff30-schematic] — proved with the stated hypotheses. The rational comparison implies the schematic one in characteristic zero. Acyclic groups with no nontrivial finite-dimensional representations separate them. Refinement and verification. Toën Lemma 3.3.2 p. 79 gives the criterion. The implication is strict via a large simple acyclic group or Higman’s finite presentation. The sentence following Definition 3.1.1 p. 70 is corrected at rem:coeff30-toen by BC2 over Q. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Remark 8.40 [rem:coeff30-toen] — proved with the stated hypotheses. The map from the classifying space of a group of order two to the point passes ordinary rational cohomology but fails the schematic test. Ours.  See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

- Corollary 8.41 [cor:coeff30-table] — proved with the stated hypotheses. The simultaneous table distinguishes the three levels of tests for truncated spaces, modules and spectra, with empty shapes included. Ours. The five tests are consolidated by coefficient with augmentations, all basepoints, empty indexing categories, arbitrary small component sets and terminal coefficients. The table uses thm:coeff29-types for truncated and unrestricted spaces. See records/independent_coefficients30/source registers, PLACEMENT.tsv and records/stable30/COMPARISON.md.

## Homotopy fibres, reverse excision and fibrations — 2026-12-11T00:00:22.074955+00:00

- Lemma 8.42 [lem:fib30-comma] — proved with the stated hypotheses. Both pointwise Kan formulas for a Thomason fibration compute the actual base change comparisons of local systems on its strict fibres. Refinement and verification.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.43 [thm:fib30-bare] — proved with the stated hypotheses. Either comparison with all local coefficients detects full faithfulness. This requires exactly constant acyclicity of all homotopy fibres for every Der 1–4 derivator. Ours.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.44 [thm:fib30-loop] — proved with the stated hypotheses. For nontrivial bare coefficients, equivalence is detected by components and the constant comparison for the loop maps. Ours.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Corollary 8.45 [cor:fib30-thin] — proved with the stated hypotheses. Nonthin coefficients detect surjectivity on fundamental groups in the full-faithfulness test. For nontrivial thin coefficients this test detects surjectivity on components. Refinement and verification.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.46 [thm:fib30-reverse] — proved with the stated hypotheses. Both reverse implications fail for equivalence on systems with nontrivial coefficients. For full faithfulness only (6c) with thin coefficients survives. Stable constant homology satisfies both. Ours. Reverse excision for equivalence fails twice outside the trivial theory. For full faithfulness (6c) survives exactly in the thin case. Cone, simple-group and finite-complex proofs checked, with the independent order and nerve rerun. See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.47 [thm:fib30-literal] — proved with the stated hypotheses. For full faithfulness, clauses (7a), (7c) and the factorization assertion hold for all Der 1–4 coefficients, with a Grothendieck fibration as second factor. Ours. The two questions about full faithfulness are proved affirmatively by a fibre test, a strict Kan comparison and a Thomason factorization. The spectral question concerns equivalence on systems and is adjudicated separately at thm:spec30-prime. See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.48 [thm:fib30-section] — proved with the stated hypotheses. For nontrivial coefficients clause (7b) for full faithfulness holds precisely for ordinary weak equivalences, equivalently precisely when the class satisfies two out of three. Ours.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.49 [thm:fib30-strong] — proved with the stated hypotheses. Each of (7a,b,c) characterizes the minimum among component-preserving fundamental localizers, without accessibility. Refinement and verification. The three transport clauses characterize W∞ among component-preserving localizers. The graph, lifting and unit arguments establish the factorization criterion. The arithmetic, direct-projection and free-group obstructions agree. The separate full-faithfulness clause is strengthened to arbitrary derivators. See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.50 [thm:fib30-proper] — proved with the stated hypotheses. Intrinsic factorization implies generation by aspherical projections without accessibility and is equivalent to properness under accessibility. Refinement and verification.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Corollary 8.51 [cor:fib30-unit] — proved with the stated hypotheses. An accessible fundamental localizer is proper exactly when its unit fibres are aspherical. It suffices to test sources below any uncountable regular size whose filtered colimits the reflector preserves. Refinement and verification. The localization-unit criterion is proved for accessible fundamental localizers. A set of fibre projections on sources smaller than any uncountable regular preservation bound suffices. The unbounded criterion has prior forms in Berrick–Dror Farjoun and Rijke–Shulman–Spitters. See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Theorem 8.52 [thm:fib30-ring] — proved with the stated hypotheses. For a nonzero ring the local-system class has (7F) precisely when no prime is a unit. Constant homology has none of the four properties. Ours.  See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

- Corollary 8.53 [cor:fib30-sphere] — proved with the stated hypotheses. Cisinski’s sphere test passes at n at least r+1 for r-types and at no finite n for nonzero derived rings or ordinary spectra. Refinement and verification. The exact general statement is already printed as prop:localizer-sphere-test, Cisinski 9.2.17(a,b), pp. 369–370. The coefficient consequences are printed here under cor:fib30-sphere. See records/independent_fibration30/source registers, PLACEMENT.tsv and records/fibrations30/COMPARISON.md.

## A common source and a primewise test for properness — 2026-12-11T00:07:01.754057+00:00

- Theorem 8.54 [thm:spec30-countable] — proved with the stated hypotheses. One fixed simply connected space tests properness for every nonzero spectrum. Finite extensions over a fixed simplicial diagram give a countable bound independent of the coefficients. Ours.  See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

- Proposition 8.55 [prop:spec30-arithmetic] — proved with the stated hypotheses. Properness requires nonzero rationalization and nonzero cofiber of multiplication by each prime. The unit of one integral two-type detects both obstructions. Ours.  See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

- Lemma 8.56 [lem:spec30-divisible] — proved with the stated hypotheses. At finite positive transitional dimension, detection of the Pr\"ufer target implies locality in the presence of rational detection. Refinement and verification.  See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

- Theorem 8.57 [thm:spec30-prime] — proved with the stated hypotheses. At each prime of finite transitional dimension a single ordinary cohomology group on the specified fibre suffices, with coefficients determined by the divisible target. Ours.  See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

- Proposition 8.58 [prop:spec30-fracture] — proved with the stated hypotheses. With rational detection the primary part of the actual unit fibre can be computed after localizing the coefficient spectrum and the source at that prime. Ours.  See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

- Counterexample 8.59 [ce:spec30-morava] — proved with the stated hypotheses. The completion of the circle supplies an explicit two-type unit showing failure of properness at every finite positive Morava height. Refinement and verification. The localization of the circle at Morava homology, the explicit exterior-power check, the two local targets argument and the obstruction on the unit fibre. The p-adic locality step uses the modified section theorem. See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

- Counterexample 8.60 [ce:spec30-ku] — proved with the stated hypotheses. At height one the second homotopy group of a unit fibre is the Pr\"ufer group, including at the prime two. Equality of the homology equivalence tests at one prime suffices for the obstruction. Refinement and verification. The periodic complex K-theory comparison follows from the height-one theorem including the exceptional degree. The printed stable computation and the primary verification agree. The same obstruction holds at two and transfers to a single prime of a more general spectrum. See records/fibrations29/source registers, PLACEMENT.tsv and records/spectral30/COMPARISON.md.

## Fibre comparisons and finite failures of composition — 2026-12-11T00:22:21.368542+00:00

- Proposition 8.61 [prop:hot30-tests] — proved with the stated hypotheses. Universal preservation is closed under base change and composition for isomorphism-invariant classes. The restricted test is strictly weaker for components. Refinement and verification. Preservation for all tests is stable for isomorphism-invariant classes. With literal selected pullbacks a non-replete class can fail both assertions. See ce:hot30-zero for separation. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Theorem 8.62 [thm:hot30-images] — proved with the stated hypotheses. Restricted preservation for full faithfulness is equivalent to universal preservation and to either direct-image condition on local systems. Ours. Both universal weak conditions give the W^1 to W^c comparison. All local systems give precisely universal W^1 preservation for every derivator here by thm:fib30-bare. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.63 [ce:hot30-zero] — proved with the stated hypotheses. The regular two-sheeted cover satisfies both weak conditions for sets yet fails preservation of constant equivalences. Ours. Explicit regular two-sheet cover, products and coproducts, and diagonal comparison. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Theorem 8.64 [thm:hot30-unit] — proved with the stated hypotheses. The restricted constant test gives fibre formulas on every inverse image. A universal constant equivalence gives full faithfulness on all diagrams. Ours. The factorization mate proves the stronger arbitrary inverse-image formula. The second proof tests the comma augmentation on constants. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Proposition 8.67 [prop:hot30-fork] — proved with the stated hypotheses. Doubling a category along a cosieve preserves the three inclusion tests. Full faithfulness on the overlap already gives equivalence for either copy. Refinement and verification. The specified fork test and enhanced proof by the pullback of functor categories are included. No conclusion for other base changes from two inclusion tests. Forward cover gluing, pushout for the singly generated localizer, and promotion by the fold under full faithfulness. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.68 [ce:hot30-rational] — proved with the stated hypotheses. A regular covering followed by a universal rational equivalence can fail the weak rational conditions. Ours. Refuted by the finite two-sheet construction and by an alternative projective plane poset. The mathematical conclusion confirms the explicit doubt on p. 118. That page does not assert unqualified composition. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.69 [ce:hot30-twist] — proved with the stated hypotheses. A single twisted triangle kills the fibre involution. This obstructs composition of the restricted equivalence tests for sets and detection on fibres. Ours. Failure of restricted composition for W_1. Includes the fourteen- and six-object triangular twists, the trivialization on contractible bases, and a strict torus diagram with circle fibre. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.70 [ce:hot30-section] — proved with the stated hypotheses. A total weak equivalence between universal preservers of full faithfulness can fail full faithfulness at a point of the base. Ours. Second failure here. See ce:hot30-twist for the first. The positive conclusion is prop:hot30-sharp for all bare derivators. The qualification on p. 84 is true for Fib of the constant class and a base acyclic for constants. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.71 [par:hot30-mark] — proved with the stated hypotheses. Even a specified fibre of the reflected circle bundle admits distinct bundle automorphisms fixing that fibre pointwise. Refinement and verification.  See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.72 [ce:hot30-invariants] — proved with the stated hypotheses. Disconnected lifts can invalidate the restriction argument. The connected antipodal sphere example retains a mixed invariant in degree three. Ours. The two quotient errors, interpreting the premise nonvacuously, are here. See par:hot30-mark, par:hot30-sign, par:hot30-proper and par:hot30-internal. The last companion implication is false for constants, but the primary text expressly says cohomological, a true implication. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Proposition 8.73 [par:hot30-sign] — proved with the stated hypotheses. In the six-object sphere quotient the signs of arrow orbits multiply under composition. Refinement and verification.  See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Counterexample 8.74 [par:hot30-proper] — proved with the stated hypotheses. The inclusion of the terminal point in the interval satisfies the proper fibre formula but has a nonconstant comma diagram. Ours. The exact overlap E:BISITE:A.20 is printed once with the essential empty fibre and the right extension over a general cosieve. See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.

- Proposition 8.75 [par:hot30-internal] — proved with the stated hypotheses. The internal Hom argument uses cohomological equivalence, exactly as stated in the manuscript. Constants alone fail even with rational coefficients. Refinement and verification.  See records/independent_hot30/source registers, PLACEMENT.tsv and records/hot30/COMPARISON.md.
