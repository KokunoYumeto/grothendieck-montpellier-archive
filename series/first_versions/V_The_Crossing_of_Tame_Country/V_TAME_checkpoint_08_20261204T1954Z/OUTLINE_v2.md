# Jordan, cutting, deployment, and the metric/PL/concordance comparisons: detailed outline

This is the Part B planning map, not POST prose. It follows the completed paired French/English readings of cotes 71, 81, 80 and 154, the complete three assigned IV_A manuscripts and reports, and the specified D–F part of the recovered IV_B manuscript. The root’s first-section adequacy audit remains a gate before general drafting. There are 80 substantive units below. Each of the 32 owned result records has a distinct proof destination; all 63 owned IDEA records and all literature/field rows are mapped.

## Order and ownership

In V.1 the recommended internal order is metric normalization (M01–M11), joint PL comparison (P01–P07), and concordance obstructions (C01–C11). These modern-paper units belong beside the root/read_v3 treatment of the primary tame-topology pages. This reader does not claim to have read cotes119/121; their primary motivation must be supplied by that primary reader. The approximation and tent examples explain why parameter changes and homotopy comparisons are needed before the positive comparison theorem is stated.

V.2 proceeds through Jordan configurations (J01–J02), cutting and separator systems (K01–K06), noncrossing cores (N01–N04), polygon/surface gluing (G01–G02), pseudoline reconstruction (A01–A12), and relative positions/deployment (D01–D25). This preserves the mathematical progression of MAP’s 71→81→80→154 while moving the short gluing computations next to the hypotheses they require. Every supplied primary page has an explicit destination. Absent scan numbers are not invented. The cote154 cover is recorded but omitted from mathematical exposition.

Each unit states what the reader will learn, the proof or reconstruction to be supplied, a concrete calculation, and the hypotheses/status that prevent overstatement. A primary question, cancelled attempt, arithmetically consistent drawing, finite counterexample, and later proved theorem are different kinds of evidence. No unit obtains a surface merely from Euler arithmetic, a global sweep from local moves, or a full independent proof from a source-exposed referee report.

## Source and checking conventions

`V2-L01` onward refer to the current row order of `v2_LITERATURE.tsv`; `V2-F01` onward refer to `v2_FIELD.tsv`. Their exact crosswalk appears after the units. These aliases supplement the required schemas without altering them. The recent leads assigned only for exclusion remain in the audit records; they do not supply theorem premises or priority claims. Bibliography keys identify intended citations; entries shared with the root may be merged without changing their scope.

The current public IV_A records are Hexagon2612.00405v1,2612.00406v1,2612.00407v1, all posted4December2026. Hua2611.00125v3 was posted24November2026, with the second part internally revised23November. The recovered IV_B final dated3December2026 has no verified public identifier and stays in preparation. Source-reported later Claude checks are distinct from the supplied same-model reports and from this run’s own proof reading. No Lean certificate was rerun here.

## Mathematical units

### V2-M01. Finite PL approximation and the topology one actually compares

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:prop-metric-approximation.

**Reader statement.** Prove the lower bound 1/(8m²) for an m-piece affine approximation of x² on [0,1], and explain why an endpoint-fixed definable isotopy can exist despite failure of infinitesimal PL approximation.

**Proof and reconstruction plan.** Choose a longest affine interval of length at least 1/m. Its midpoint second difference for x² is half its squared length, whereas the error contributes at most four times the uniform error. Exhibit the isotopy separately.

**Worked calculation.** For a positive infinitesimal ε, no standard finite m attains error ε. Nevertheless H_s(x)=(1−s)x²+sx is an endpoint-fixed semialgebraic isotopy through interval homeomorphisms.

**Hypotheses, status and limits.** Every real closed field; a standard finite triangulation. Approximation failure is not failure of weak PL comparison.

**Exact source route.** IV_A metric Proposition 8.2; READING/v2_volume_manuscripts.md, metric; PL Example 8.1 is the later parameter analogue.

Literature: none. Field: V2-F02. Bibliography: V2Metric2026.

### V2-M02. Spatial factorization by finite variation clocks

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-spatial.

**Reader statement.** Factor a boundary-identity marked definable homeomorphism family U_p=s_p r_p⁻¹ so that both factors have a common spatial Lipschitz bound, retaining pointwise and setwise marks.

**Proof and reconstruction plan.** Bound the number of monotonicity intervals on coordinate lines and compare variation by |V_f−V_g|≤2N‖f−g‖∞. Build mixed coordinate clocks from t+variation. Retain the evolving domain coordinate in the vector clock so that the first factor is controlled too.

**Worked calculation.** In the identity family the vector (x,x) has raw clock 3t, hence normalization restores the identity. Work one coordinate through the two factors and verify the prescribed faces.

**Hypotheses, status and limits.** Compact finite PL spatial polyhedron; normalized finite cubical model; continuous definable families. This is a spatial bound, prior to parameter regularization.

**Exact source route.** IV_A metric Theorem 3.1 and §3; the finite-variation construction is reconstructed directly in the volume proof, not attributed to the different KCPV coordinate-change proof.

Literature: none. Field: V2-F02. Bibliography: V2Metric2026.

### V2-M03. Compact parameter resolutions with standard bounds

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-resolution.

**Reader statement.** For compact normalized definable P and F:P×Iⁿ→Iʳ with spatial bound K₀, construct finitely many tagged cubes I^D, D=dim P, mapping onto P with standard parameter bounds Cφ and C(1+K₀). State the compact-set Hausdorff version.

**Proof and reconstruction plan.** Obtain generic gradient bounds by definable selection, uniform finiteness and a one-variable mean-value contradiction. Choose an almost maximal determinant basis including coordinate rows. Resolve the bounded finite witness graph with clocks, retain the parameter boundary, and induct on lower-dimensional remainders.

**Worked calculation.** Explain why including the coordinate rows bounds all Cramer coefficients by 2, and why the conclusion permits K₀ to be an infinite field element while the prefactors are ordinary integers.

**Hypotheses, status and limits.** Closed bounded definable data and fixed finite dimensions; the chart map is generally many-to-one. The 2026 dense-completion Hausdorff-limit lead is a recorded exclusion, not an input.

**Exact source route.** IV_A metric Theorem1.1 and §2; KCPV2014 Main Theorem and Proposition1 with their proof; KCPV2019 Lemma2.4,pp.102–103. Distinguish the classical bounded-source bijection from the compact closed-cube resolution and its standard constants.

Literature: V2-L12;V2-L13. Field: V2-F02;V2-F06;V2-F20;V2-F21. Bibliography: V2Metric2026;V2KCPV2014;V2KCPV2019.

### V2-M04. Uniformity across a fixed formula family

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-uniform.

**Reader statement.** State uniform ordinary chart counts, dimensions, constants and finitely many chart formulas for fixed input formulas in a fixed complete o-minimal theory, valid in every model.

**Proof and reconstruction plan.** Express each finite chart certificate first-order. Compactness supplies finitely many templates; pad chart numbers and dimensions, then choose the extra coefficients definably. Separate slicewise continuity from continuity of the template-selection parameter.

**Worked calculation.** Compare one formula family with varying coefficients to an unrestricted succession of formulas of increasing complexity. Only the former has the stated uniform template list.

**Hypotheses, status and limits.** Logical compactness gives existence, not an effective algorithm or a universal bound independent of formulas and theory.

**Exact source route.** IV_A metric Theorem 1.2 and uniformity proof; READING/v2_volume_manuscripts.md.

Literature: none. Field: V2-F02. Bibliography: V2Metric2026.

### V2-M05. Finite joins and the relative extension mechanism

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-join.

**Reader statement.** Resolve a compact definable surjection by a finite join with at most dim Y+1 slots, universally up to definable homotopy equivalence. Extend prescribed closed-boundary sections after enlargement, and isolate the additional Lipschitz hypothesis used for metric regularization.

**Proof and reconstruction plan.** Induct on dimension using a section on an open stratum and the closure of its graph. Use full inverse-image double mapping cylinders and proper pushouts stable under every compact base change. Apply HEP and the join weights (t_i,t_i s_i); a weight at least 1/m gives the local estimate.

**Worked calculation.** For a two-slot join, choose the heavier slot and derive the m(1+M₀)δ estimate. Explain why the resulting w is a homotopy inverse, not automatically a strict section of the original surjection.

**Hypotheses, status and limits.** All topology is definable over the given real closed field. The metric clause is not inferred solely from the topological join statement.

**Exact source route.** IV_A metric Theorem 4.1; Barton–Commelin 6.17, 8.5–8.6, 9.28, 9.31 and supporting proofs; root Delfs–Knebusch mapping-cylinder check.

Literature: V2-L08. Field: V2-F02;V2-F16. Bibliography: V2Metric2026;V2BartonCommelin2021.

### V2-M06. Relative regularization on a finite polyhedral pair

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-poly.

**Reader statement.** For a compact finite PL parameter pair (X,A), regularize a family already Hausdorff-Lipschitz on A by a Lipschitz selfmap g fixing A and homotopic to the identity rel A.

**Proof and reconstruction plan.** Put the marked pair in coordinate-face form, extend the boundary map radially over each cell, and apply the relative cube result. Prove the three-segment cross-face estimate and glue finitely many cellwise bounds.

**Worked calculation.** Work a square with its boundary marked: the radial formula agrees exactly on the boundary, whereas an arbitrary choice of a compact resolution does not supply that equality.

**Hypotheses, status and limits.** The selfmap need not be injective. Constants may depend on the particular marked pair and may be field-valued in the relative clause.

**Exact source route.** IV_A metric Theorem 1.3 and §6; finite-join construction V2-M05.

Literature: V2-L08. Field: V2-F02. Bibliography: V2Metric2026;V2BartonCommelin2021.

### V2-M07. Increasing interval clocks with prescribed fixed times

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-metric-clock.

**Reader statement.** On an interval, choose an increasing Lipschitz homeomorphism fixing a prescribed finite set of times and making the family parameter-Lipschitz while retaining its original spatial coefficient.

**Proof and reconstruction plan.** Extract monotone image intervals from compact charts by minimum-to-maximum segments. Subdivide at the prescribed times, select increasing restrictions, and glue their clocks.

**Worked calculation.** Regularize √t+Lz while fixing t=1/2. Then place fixed times ε apart to show why the new parameter bound may grow like 1/ε.

**Hypotheses, status and limits.** One-dimensional parameter order is essential; this statement does not extend to an arbitrary homeomorphic reparameterization of a square.

**Exact source route.** IV_A metric Corollary 6.1 and interval part of Theorem 1.3.

Literature: none. Field: V2-F02. Bibliography: V2Metric2026.

### V2-M08. A square family that defeats every homeomorphic clock

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-tent.

**Reader statement.** Construct the based, nullhomotopic semialgebraic moving-tent family with uniform spatial bi-Lipschitz constants below 2. Prove that no homeomorphism of its parameter square makes the graph family Hausdorff-Lipschitz.

**Proof and reconstruction plan.** Set r=‖p‖∞, θ=p/r and tent height r(1−r); shear a marked spatial coordinate by a tent times a boundary bump. Compare graph distance with angular displacement. A small parameter loop after any homeomorphism must wind through all angles, contradicting the Lipschitz diameter estimate.

**Worked calculation.** Check slopes 7/8 to 9/8 and the angular bound by twelve times graph distance. Exhibit the noninjective radial collapse which does regularize the family.

**Hypotheses, status and limits.** The obstruction also excludes the stated exact factorization by two forward parameter-Lipschitz families. It does not contradict finite resolutions or relative selfmap regularization.

**Exact source route.** IV_A metric Theorem 1.4 and §7; supplied targeted tent checks; current Hexagon reports a further Claude check, not independently read here.

Literature: none. Field: V2-F02. Bibliography: V2Metric2026.

### V2-M09. The sharp radial Hölder exponent

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:prop-metric-power.

**Reader statement.** For the radial power m≥1 in the tent construction, prove the optimal Hölder exponent m/(m+1).

**Proof and reconstruction plan.** Bound the difference by the smaller of a height term R^m and an angular term md+2d/R, then split at R=d^(1/(m+1)). For sharpness choose equal-radius parameters separated by one tent width.

**Worked calculation.** With width w=R^m(1−R^m), the input distance is Rw and graph distance is at least w/12. Substitute and rule out every larger exponent.

**Hypotheses, status and limits.** The exponents approach 1 without attaining a homeomorphic Lipschitz regularization. The sharpness family and constants are explicit.

**Exact source route.** IV_A metric Proposition 1.5 and its proof following the tent construction.

Literature: none. Field: V2-F02. Bibliography: V2Metric2026.

### V2-M10. Finite formats as definable metric spaces

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-metric-formats.

**Reader statement.** For each finite collection of definable formats of marked homeomorphisms, identify the resulting metric quotient with a Euclidean definable set and construct arbitrarily small strong local contractions with joint evaluation and inverse evaluation.

**Proof and reconstruction plan.** Use compact graph trivializations to exclude an infinite definable metric-discrete subspace. Apply Walsberg’s all-field dichotomy, then contract a small open star in an affine triangulation; the affine model need not be locally closed.

**Worked calculation.** Track a coefficient path through its graph, evaluation and inverse evaluation. Contrast a single finite format space with the unrestricted union of all formulas.

**Hypotheses, status and limits.** Definable separability is the absence of an infinite definable discrete subspace, not ordinary countable separability. Walsberg’s local proof repairs are recorded explicitly.

**Exact source route.** IV_A metric Theorem 8.1; Walsberg Theorem 7.1, §7 through Lemma 7.24 and required §§2,5,6.

Literature: V2-L09. Field: V2-F02;V2-F17. Bibliography: V2Metric2026;V2Walsberg2015.

### V2-M11. Elementary extensions and exact simplicial fillers

Section: `sec:metric`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-metric-field.

**Reader statement.** Prove that a same-language elementary extension induces a weak equivalence on full marked definable homeomorphism simplicial groups, and that countable languages admit countable weak models.

**Proof and reconstruction plan.** Move each representative inside its own finite-format affine cell to base-field coefficients. For injectivity, express existence of one exact Moore filler by a first-order formula and transfer it. Use the simplicial-group cycle/boundary test, keeping exact faces.

**Worked calculation.** Write a based k-cube representative and its one nullhomotopy filler; identify precisely which finite coefficient tuple and equations are transferred.

**Hypotheses, status and limits.** The language and elementary embedding are fixed. No continuous global deformation of the entire unbounded format union is asserted.

**Exact source route.** IV_A metric Corollary 8.3; Walsberg finite-format step; May §17; Barton–Commelin comparison framework.

Literature: V2-L08;V2-L09;V2-L11. Field: V2-F02;V2-F16;V2-F17;V2-F19. Bibliography: V2Metric2026;V2Walsberg2015;V2BartonCommelin2021;V2May1967.

### V2-P01. Coefficient transfer for one-way PL diagrams

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:prop-pl-coefficients.

**Reader statement.** Prove coefficient-extension invariance of finite marked PL homeomorphism simplicial groups using simultaneous subdivisions with the correct diagram hypothesis.

**Proof and reconstruction plan.** Treat domain, range and base as separate copies in a one-way tree. Encode finite affine incidence data and transfer it by quantifier elimination. Use the same base conjugacy for both copies and finish with relative coning.

**Worked calculation.** Triangulate a map followed by a projection. Explain why allowing a directed loop or identifying the domain/range copies prematurely invalidates the simultaneous-subdivision argument.

**Hypotheses, status and limits.** Rourke–Sanderson’s one-way tree condition matters unless every arrow is injective. Shiota’s finite field-transfer lemma is not a theorem about arbitrary cyclic diagrams.

**Exact source route.** IV_A PL Proposition 3.1; Shiota Lemmas 1.1–1.2; Rourke–Sanderson 2.12–2.17 and counterexamples pp.19–20.

Literature: V2-L01;V2-L02. Field: V2-F03. Bibliography: V2PL2026;V2Shiota2010;V2RourkeSanderson1972.

### V2-P02. Standard parameter bounds while preserving a PL boundary

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:lem-standard-regularization.

**Reader statement.** Obtain standard forward parameter-Lipschitz bounds for both factors of U=sr⁻¹ after a parameter selfmap fixing the prescribed PL boundary.

**Proof and reconstruction plan.** Compress raw clock heights by the explicit piecewise-affine normalization T(d′,v), with slopes between 1/D and 1, chosen to preserve the identity raw clock 3t. Then use compact metric charts and finite joins.

**Worked calculation.** Compute the two height regimes d′≤3 and d′≥3 and check their agreement. Show the identity family keeps its literal PL boundary values.

**Hypotheses, status and limits.** A homotopic selfmap suffices; requiring a homeomorphism would contradict V2-M08. The standard-bound assertion is stronger than an unspecified field-valued bound.

**Exact source route.** IV_A PL Lemma 4.1; IV_A metric Theorems 1.1,3.1,4.1.

Literature: none. Field: V2-F02;V2-F03. Bibliography: V2PL2026;V2Metric2026.

### V2-P03. Nested marked balls for overlapping support stars

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:lem-marked-engulf.

**Reader statement.** Enclose sufficiently small finite collections of closed stars in compatible disjoint marked PL balls, with strict nesting when the star collection grows properly.

**Proof and reconstruction plan.** Double the spatial manifold and mark its boundary/seams by coordinate hyperplanes. Choose reverse finite scales, merge touching hulls in at most N−1 stages, and transfer finite configurations from real algebraic coefficients.

**Worked calculation.** Use two touching supports to show why assigning one disjoint ball to each support fails, then build their merged enclosure and the strictly larger enclosure required on a higher parameter face.

**Hypotheses, status and limits.** The enclosure is for a bounded collection, with all marks retained. The source’s partial statement-only test and its later source-exposed proof audit have different scopes.

**Exact source route.** IV_A PL Lemma 5.1 and its independent marked-ball report; READING/v2_volume_manuscripts.md; CHECK_EVENTS.

Literature: V2-L10. Field: V2-F03;V2-F18. Bibliography: V2PL2026;V2Mnev2007.

### V2-P04. Hudson fragmentation and literal parameter prisms

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:lem-def-prisms.

**Reader statement.** Deform a standard parameter-Lipschitz family so that inverse images of a finite marked ball-cell system are constant over each parameter simplex.

**Proof and reconstruction plan.** Define Hudson functions on a fine grid, then the R and A cutoff functions. Solve the contraction equation by definable minimum arguments rather than an infinite iteration. Confine active bands to a bounded number of stars and use strict nesting along faces.

**Worked calculation.** Write the inverse of the one-band modification explicitly. At the final band check that the source cell remains exactly constant over the selected parameter simplex.

**Hypotheses, status and limits.** Overlapping supports in different parameter directions require merged nested balls. Mnëv supplies the fragmentation mechanism; the definable-family prism geometry is checked in the volume proof.

**Exact source route.** IV_A PL Lemma 6.1; Mnëv Hudson functions and fragmentation passages; marked enclosures V2-P03.

Literature: V2-L10. Field: V2-F03;V2-F18. Bibliography: V2PL2026;V2Mnev2007.

### V2-P05. Marked scalar straightening and exact boundary fillings

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:prop-def-straighten.

**Reader statement.** Straighten a based family to a jointly PL family through based families. For a general PL boundary, construct a PL filling with exactly the original boundary.

**Proof and reconstruction plan.** Apply Shiota with a constant scalar and finitely many marked source cells, not by simultaneously triangulating an arbitrary vector projection. Cone matching product cells over common base barycentres. Restore general boundary values by a reversed PL boundary-track collar.

**Worked calculation.** Follow one product cell from its marked source subdivision to the common-base cone, and verify exact boundary equality after the collar insertion.

**Hypotheses, status and limits.** The general-boundary conclusion is an exact filling assertion; the proof does not assert a homotopy fixed on every prescribed nonconstant PL boundary throughout.

**Exact source route.** IV_A PL Proposition 7.1; Shiota Theorems 2.1–2.2, especially the relative and uniqueness clauses.

Literature: V2-L01;V2-L02;V2-L10. Field: V2-F03;V2-F18. Bibliography: V2PL2026;V2Shiota2010;V2RourkeSanderson1972;V2Mnev2007.

### V2-P06. The weak comparison of concordance simplicial groups

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-def-pl-comparison.

**Reader statement.** Conclude the weak equivalence from jointly PL to continuous definable marked concordances of a compact finite PL manifold over every o-minimal real closed field; include coefficient extension.

**Proof and reconstruction plan.** Use based representatives for surjectivity on homotopy groups and exact PL-boundary fillers for injectivity. Translate the finite cube constructions into simplicial cycles and boundaries, and include boundary-side marks and disconnected components.

**Worked calculation.** Carry one based loop through spatial factorization, standard regularization, prisms and coning, then show how a definable nullhomotopy supplies an exact PL filler.

**Hypotheses, status and limits.** This does not compare the unrestricted topological homeomorphism group over an arbitrary field. Supplied early blind work reached only part of the full statement; later full readings were source-exposed.

**Exact source route.** IV_A PL Theorem 1.1; its full referee/revision reports; May §17; V2-P01–P05.

Literature: V2-L01;V2-L02;V2-L11. Field: V2-F03;V2-F19. Bibliography: V2PL2026;V2May1967;V2Shiota2010;V2RourkeSanderson1972.

### V2-P07. The infinitesimal strip defeating every original linear mesh

Section: `sec:pl`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:ex-pl-strip.

**Reader statement.** Construct a based nullhomotopic semialgebraic family of interval homeomorphisms on a parameter triangle with oscillation at least 1/16 on a simplex of every finite linear triangulation.

**Proof and reconstruction plan.** Use the strip a=clamp((v−u²)/ε) and a boundary bump b. For an N-simplex triangulation choose N+1 points on v=u²+ε/2. Two share a simplex; their midpoint is above the strip by their squared horizontal separation divided by four.

**Worked calculation.** At x=1/2 compute the endpoint values a=1/2, midpoint value a=1, and b=1, giving difference 1/16; verify derivative at least 1/2 and zero boundary amplitude.

**Hypotheses, status and limits.** ε is positive infinitesimal; N is a standard finite integer. The conclusion concerns subdivisions of the original parameter triangle, and motivates the parameter change in V2-P02.

**Exact source route.** IV_A PL Example 8.1; supplied exact example check; current public Claude report is attributed separately.

Literature: none. Field: V2-F03. Bibliography: V2PL2026.

### V2-C01. A Casson–Sullivan class with the upper end free

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-free-top-casson.

**Reader statement.** For closed connected PL3 B define c_B:π₀P_TOP(B)→H²(B;F₂), natural and zero on the PL image. Prove surjectivity for oriented finite fundamental group and vanishing for T³.

**Proof and reconstruction plan.** Normalize the moving top by a path to a PL endpoint, use joint PL normalization of loop traces, and derive independence/additivity from the relative class composition formula. Use Galvin’s relative realization with the finite-periodic group input; for T³ use deck correction and relative torus rigidity.

**Worked calculation.** For S³/Q₈ compute dim H²(−;F₂)=2, hence a four-element quotient detected by c_B. Contrast T³, whose cohomology target is nonzero but invariant vanishes.

**Hypotheses, status and limits.** The finite-group algebraic source is a named dependency: its exact theorem and periodic-group consequence were read, not its entire detection proof. Moving-end descent is the volume argument, not attributed to Galvin.

**Exact source route.** IV_A Casson Theorem 1.1, §§2–3,6; Galvin §§2.1–2.4,4.1–4.4; Hamstrom 3.1.2 and normalization antecedents; HMTW pp.349–353; Ranicki 18.5,24.16.

Literature: V2-L04;V2-L05;V2-L06;V2-L07. Field: V2-F04;V2-F12;V2-F13;V2-F14;V2-F15. Bibliography: V2Casson2026;V2Galvin2026;V2Hamstrom1974;V2Ranicki1992;V2HMTW1988;V2Waldhausen1968.

### V2-C02. Classes supported in punctured finite-group summands

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-three-supported-casson.

**Reader statement.** Show that collared punctured finite-fundamental-group summands W_i support the Poincaré-dual images of j_*H₁(W_i;F₂) in the moving-end invariant.

**Proof and reconstruction plan.** Compress the relative representatives into the collars, extend by the identity, and identify the cohomology image by excision and duality.

**Worked calculation.** On a connected sum with a punctured S³/Q₈ summand, trace its two independent mod-2 one-cycles into the ambient manifold and compute the supported subspace.

**Hypotheses, status and limits.** The result gives the stated supported image; it is not a complete computation of the concordance group or of all classes from infinite-group summands.

**Exact source route.** IV_A Casson Corollary 4.1; relative realization of V2-C01.

Literature: V2-L04. Field: V2-F04. Bibliography: V2Casson2026;V2Galvin2026.

### V2-C03. Infinite rank surviving release of both ends

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-three-infinite-rank.

**Reader statement.** For compact connected oriented PL3 B with infinite fundamental group, exhibit a countably generated free abelian subgroup of side-fixed PL concordance components surviving release of both ends to TOP.

**Proof and reconstruction plan.** Transfer the cited smooth detection theorem through the appropriate relative PL smoothing comparison. Place representatives at disjoint heights to obtain commuting components; use rational independence to prove the integral subgroup is free.

**Worked calculation.** For a manifold with infinite π₁, distinguish the detected infinite-rank subgroup from its finite-dimensional mod-2 Casson–Sullivan target.

**Hypotheses, status and limits.** This is a classical detection input plus a comparison consequence. It makes no claim that the whole component group is free abelian.

**Exact source route.** IV_A Casson Corollary 5.1; Lin–Xie–Zhang Theorems C/D and Burghelea–Lashof I, root-owned source checks.

Literature: none. Field: V2-F04. Bibliography: V2Casson2026;V2LinXieZhang2026;V2BurgheleaLashofI1974.

### V2-C04. Spheres and the actual finite-rank stabilization map

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-sphere-finite-rank.

**Reader statement.** For n≥2 identify P_TOP(Sⁿ) with the homotopy fibre of Y_n→Y_{n+1}, where Y_k=hofib(BO_k→BTOP_k); derive the stated vanishing through degree three for S⁴ in PL and TOP.

**Proof and reconstruction plan.** Use joint germ extension to identify annular fibres, contract the global germ kernel by dilation, and prove that the cone/germ arrow is stabilization by translating along the unit ray and a chart homotopy. Apply precisely the available rank-four/rank-five connectivity bounds.

**Worked calculation.** Write the radial chart (u,t)↦(hu,t) and track the stabilization arrow, then display the relevant segment of the fibre long exact sequence for n=4.

**Hypotheses, status and limits.** A stable TOP/O computation alone does not determine the finite-rank result. The corrected four-dimensional smoothing input must be cited with its range.

**Exact source route.** IV_A Casson Theorem 7.1; root Edwards–Kirby/Kuiper–Lashof/Burghelea–Lashof checks; corrected 4D and rank5 sources cited there.

Literature: none. Field: V2-F04. Bibliography: V2Casson2026;V2EdwardsKirby1971;V2KuiperLashofI1966;V2KuiperLashofII1966;V2BurgheleaLashofII1974;V2GGHKP2026;V2OPRW2026;V2FreedmanQuinn1990.

### V2-C05. The first TOP concordance class of S³

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-pseudoisotopy-three-sphere.

**Reader statement.** Compute π_iP_PL(S³)=0 for i≤2, while π₀P_TOP(S³)=π₁P_TOP(S³)=0 and π₂P_TOP(S³)=F₂.

**Proof and reconstruction plan.** Identify the annular fibre with the loop of the rank-four smoothing fibre using common compact-parameter germ neighborhoods. Combine the corrected rank-four connectivity with π₃(TOP/O)=F₂ and the PL comparison range.

**Worked calculation.** Write the exact-sequence degrees explicitly so that the nonzero F₂ occurs in π₂ of the concordance space, not in its components.

**Hypotheses, status and limits.** Use joint families, not a topology on individual germs without common neighborhoods. The supplied computation and reported later review do not replace the cited classical inputs.

**Exact source route.** IV_A Casson Theorem 1.2, sphere proof; Hamstrom joint-PL framework; root germ-extension checks.

Literature: V2-L05. Field: V2-F04;V2-F13. Bibliography: V2Casson2026;V2Hamstrom1974;V2EdwardsKirby1971;V2Hatcher1983;V2GGHKP2026;V2BurgheleaLashofII1974;V2FreedmanQuinn1990.

### V2-C06. Odd germs and concordances of RP³

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-odd-projective-germs.

**Reader statement.** Identify π₀P_TOP(RP³) with the kernel of π₁ of the odd joint-germ group mapping to π₁ of the ordinary joint-germ group. Prove it is abelian and has a quotient F₂.

**Proof and reconstruction plan.** Lift annuli to the antipodal cover; extend germs only over the free punctured shell. Compare the odd and ordinary fibrations and use the spherical space-form automorphism input.

**Worked calculation.** Draw the exact sequence and distinguish the kernel’s F₂ quotient from an equality of the whole kernel with F₂.

**Hypotheses, status and limits.** No equivariant extension is asserted across the fixed origin. The result is a kernel description and quotient statement, not a full group classification.

**Exact source route.** IV_A Casson Corollary 8.1; cited odd-space-form and isotopy inputs; Hamstrom joint-family conventions.

Literature: V2-L05. Field: V2-F04. Bibliography: V2Casson2026;V2Hamstrom1974;V2BamlerKleiner2019;V2Cerf1961.

### V2-C07. Four-dimensional comparison and the trace quotient

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:thm-four-relative-casson.

**Reader statement.** For closed PL4 B construct FH≃Map(B,K(F₂,1))→FP→FA. For eligible moving-end components define λ in H²(B;F₂)/J_B with kernel the PL image; state the assembly-dependent realization of the Bockstein kernel.

**Proof and reconstruction plan.** Use the orbit of relative PL structures on B×R, normalize the upper end, and divide by traces of paths from identity to a PL endpoint. Separate this subgroup from traces of ordinary based loops. Apply block realization only under the stated quadratic assembly condition.

**Worked calculation.** Compute the Bockstein obstruction for a chosen class and explain why absence of 2-torsion in H₁ removes that part of the restriction.

**Hypotheses, status and limits.** Eligibility and the assembly hypothesis are indispensable. J_B includes paths ending at other PL components; computing ordinary loop traces alone does not compute J_B.

**Exact source route.** IV_A Casson Theorem 9.1; Galvin relative realization; root Kirby–Siebenmann structure-space check.

Literature: V2-L04. Field: V2-F04;V2-F12. Bibliography: V2Casson2026;V2Galvin2026;V2KirbySiebenmann1977.

### V2-C08. The full trace map and its homotopy fibre

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-four-trace-fibre.

**Reader statement.** Lift the component obstruction to β:FA→Map(B,K(F₂,2)) and identify FP with hofib₀β.

**Proof and reconstruction plan.** Represent relative structures on the open five-manifold by the orbit model. Factor a lifted path through its literal trace cylinder and a relative structure path, track the endpoint PL condition, and contract the residual free-end PL lift space.

**Worked calculation.** Write D_s(x,t)=(γ_{s v(t)}(x),t) and the equality of pulled-back structures at s=1. Use it to identify a point of the homotopy fibre, not merely a vanishing cohomology class.

**Hypotheses, status and limits.** The path-lifting ambiguity is treated as a contractible space. A component-level quotient argument by itself would be insufficient.

**Exact source route.** IV_A Casson Corollary 9.2 and the path-factorization proof.

Literature: none. Field: V2-F04. Bibliography: V2Casson2026;V2KirbySiebenmann1977.

### V2-C09. Ordinary-loop traces supported on simply connected pieces

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-four-supported-traces.

**Reader statement.** For a collared simply connected codimension-zero W⊂B, realize the trace classes PD(j_*H₂(W;F₂)) by ordinary TOP automorphism loops. A surjective j_* kills the eligible quotient obstruction.

**Proof and reconstruction plan.** Realize a relative block class on W, use the simply connected free-top isotopy theorem to obtain an upper-end loop, identify its trace with the relative class, and extend through the collar by identity.

**Worked calculation.** For B=C#k(S¹×S³), use a punctured simply connected C and compute when its H₂ maps onto the ambient H₂.

**Hypotheses, status and limits.** The simply connected hypothesis is used in the isotopy step. This is a supported trace construction, not a general classification of automorphism loops.

**Exact source route.** IV_A Casson Corollary 9.3; Galvin relative block realization; Gabai–Gay–Hartman–Krushkal–Powell Theorem 1.5 as cited.

Literature: V2-L04. Field: V2-F04;V2-F12. Bibliography: V2Casson2026;V2Galvin2026;V2GGHKP2026.

### V2-C10. The two-end comparison for the four-torus

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-four-torus-traces.

**Reader statement.** Show ordinary based TOP automorphism loops of T⁴ have zero trace. Compute the two-end PL→TOP comparison: onto on π₀ and π₁ with kernels F₂⁴ and F₂, and isomorphisms in higher degrees.

**Proof and reconstruction plan.** Lift torus cylinders to the universal cover, correct the deck translation, and apply relative topological rigidity in total dimension at least five. Kill the relevant low orbit maps and read the fibre exact sequence.

**Worked calculation.** Calculate H¹(T⁴;F₂)=F₂⁴ and H⁰(T⁴;F₂)=F₂, then place them in the two different exact-sequence degrees.

**Hypotheses, status and limits.** Vanishing of ordinary loop traces does not establish that all paths from identity to other PL components have zero trace.

**Exact source route.** IV_A Casson Corollary 9.4; Ranicki Theorems 18.5 and 24.16 with the total-dimension condition.

Literature: V2-L06. Field: V2-F04;V2-F14. Bibliography: V2Casson2026;V2Ranicki1992.

### V2-C11. Aspherical four-manifolds: what each assembly hypothesis buys

Section: `sec:concordances`. Primary pages: none.

IDEAS: none. RESULTS: E:VOL_IV_A_STRATIFIED:cor-aspherical-four-traces.

**Reader statement.** For closed oriented aspherical PL4 B with Wh(π)=0, separate the conclusions from injective A₇, from adding injective A₈, and from injective A₆,A₇ plus central elements evaluable by based PL loops.

**Proof and reconstruction plan.** Kill only the relevant normal-invariant degree by assembly injectivity. Handle higher parameters equivariantly; in degree zero perform the central deck correction using an actual PL loop. Read the resulting kernels H¹ and H⁰ and the higher isomorphisms.

**Worked calculation.** Make a hypothesis-to-conclusion table: A₇ gives the component kernel; A₈ adds the π₁ and higher comparison; A₆ and the evaluation condition give component surjectivity and zero ordinary-loop traces.

**Hypotheses, status and limits.** Do not replace injectivity of specific assembly maps by an unqualified asphericity assertion or identify the normal-invariant calculation with the whole structure set.

**Exact source route.** IV_A Casson Corollary 9.5; Ranicki connective assembly framework.

Literature: V2-L06. Field: V2-F04;V2-F14. Bibliography: V2Casson2026;V2Ranicki1992.

### V2-J01. Three arcs, their Jordan cycles and the regions between them

Section: `sec:jordan`. Primary pages: 71:003,014,017.

IDEAS: V2-71-THETA. RESULTS: none.

**Reader statement.** Define the theta configuration of three simple arcs with common endpoints and disjoint interiors. Identify its three pairwise Jordan cycles and the complementary regions with consistent side labels.

**Proof and reconstruction plan.** Choose one cycle as the reference separation, locate the third arc in one complementary component, and split that component. Work through the source’s corrected side names before using any gluing diagram.

**Worked calculation.** Draw a three-edge theta graph and record which two arcs bound each region, including the exterior region. Compare the changed labels on scans 014 and 017.

**Hypotheses, status and limits.** The manuscript invokes Jordan separation; it is not a proof of the general Jordan theorem. The 2026 sweepline lead remains excluded because its primary proof was not retrieved.

**Exact source route.** 71 scans 003,014,017 in French and English; READING/71.md and flags.

Literature: none. Field: V2-F11. Bibliography: none.

### V2-J02. A braid action computed in the free group

Section: `sec:jordan`. Primary pages: 71:011.

IDEAS: V2-71-BRAID. RESULTS: none.

**Reader statement.** Compute the source automorphism t(a)=aba⁻¹, t(b)=a and identify its square as conjugation by ab.

**Proof and reconstruction plan.** Substitute twice without commuting the generators; then translate the result into the based boundary-loop convention and explain the inverse when λ₀ab=1.

**Worked calculation.** Write t²(a)=(ab)a(ab)⁻¹ and t²(b)=(ab)b(ab)⁻¹. Use the boundary relation to express this as conjugation by λ₀⁻¹.

**Hypotheses, status and limits.** Basepoint and multiplication conventions must be explicit. The calculation does not establish an arbitrary mapping-class presentation.

**Exact source route.** 71 scan 011; READING/71.md.

Literature: none. Field: none. Bibliography: none.

### V2-K01. Regular pieces and the locally closed complement test

Section: `sec:cuttings`. Primary pages: 71:008,010,012.

IDEAS: V2-71-REGULAR;V2-71-LOCALCLOSED. RESULTS: none.

**Reader statement.** Separate the density and regular-closedness hypotheses in the proposed reconstruction by open and closed pieces. Prove the criterion for the complement of A to be locally closed when A is relatively open in a closed K.

**Proof and reconstruction plan.** Expand the complements and isolate A∩∂K. Prove both directions of the ambient-closedness criterion, and test the six-piece reconstruction before treating it as an equivalence.

**Worked calculation.** Use U=V=∅ to detect the missing density condition; use X=R, K={0}, A=K, A′=∅ to detect missing regular-closedness. Work one valid interval example afterwards.

**Hypotheses, status and limits.** Retain the source’s proposed statement and the repaired hypotheses separately. No global cutting construction follows merely from Boolean set identities.

**Exact source route.** 71 scans 008,010,012; READING/71.md and flags.

Literature: none. Field: none. Bibliography: none.

### V2-K02. Doubling a boundary and the unfinished flag construction

Section: `sec:cuttings`. Primary pages: 71:006,007,013.

IDEAS: V2-71-CUT;V2-71-FLAGS. RESULTS: none.

**Reader statement.** Define the proposed cut by separating the two sides of a boundary and describe the pushout map that restores the original space. Explain what the cancelled flags were intended to encode.

**Proof and reconstruction plan.** State the topology on the doubled locus and check the gluing map in an interval model. Isolate the shrink-invariance question. Translate the flag sketch into an incidence problem without treating a crossed-out simplicial claim as proved.

**Worked calculation.** Cut a circle at one point to get an interval with two distinct endpoints, then reglue them. Compare what changes if only a set-theoretic doubled point, without the side topology, is specified.

**Hypotheses, status and limits.** The primary supplies a construction programme and partial arguments. A later PL marked comparison needs its own finite polyhedral hypotheses; Shiota does not automatically settle every topological cut.

**Exact source route.** 71 scans 006,007,013; Shiota marked compact scope as a later comparison only.

Literature: V2-L01. Field: none. Bibliography: V2Shiota2010.

### V2-K03. Disjoint separators and the dual sign tree

Section: `sec:cuttings`. Primary pages: 81:014–025.

IDEAS: V2-81-TREE. RESULTS: none.

**Reader statement.** For the stated finite family of disjoint connected two-sided closed separators, reconstruct the n+1 sign regions and the associated dual tree.

**Proof and reconstruction plan.** Add separators one at a time: the new connected separator lies on one side of every old separator and splits one sign region. Record vertex splitting and the edge labelled by the new separator.

**Worked calculation.** Work three ordered points on a line, list all four sign words and draw the labelled dual tree. Then explain why a sign region need not be a connected component without extra assumptions.

**Hypotheses, status and limits.** Open sides do not require local connectedness, but connectivity of all sign intersections is a separate assertion. Keep the source hypotheses visible throughout the induction.

**Exact source route.** 81 scans 014–025; READING/81.md.

Literature: none. Field: none. Bibliography: none.

### V2-K04. Why the proposed adjacency formula overcounts

Section: `sec:cuttings`. Primary pages: 81:025.

IDEAS: V2-81-ADJ. RESULTS: none.

**Reader statement.** Give the exact adjacency rule in the dual tree and show that the printed proposed formula fails even after correcting its index typo.

**Proof and reconstruction plan.** Evaluate both sides on a three-separator line example. Identify the missing requirement that the selected sign region actually meets the specified separator in its frontier.

**Worked calculation.** Use separators at −2,−1,0 and the region (−1,0): its two adjacent labels differ from the formula’s candidates even though the earlier separators lie on the same side of the final separator.

**Hypotheses, status and limits.** This is a fully checked small counterexample to the literal formula. It does not refute the preceding n+1 tree count.

**Exact source route.** 81 scan 025; Hua Part 21, relevant cote81 passage; READING/v2_hua_field.md.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-K05. Closed hemispheres and the degenerate whole-space case

Section: `sec:cuttings`. Primary pages: 81:026–038.

IDEAS: V2-81-HEMISPHERES. RESULTS: none.

**Reader statement.** Reconstruct the axioms for closed hemispheres and their complements, then distinguish disjointness from cross-containment and locate the whole-space degeneracy.

**Proof and reconstruction plan.** Check the axioms one by one on the finite interval model. Keep the boundary intersection and containment conditions separate, and identify which implication requires a nondegeneracy clause.

**Worked calculation.** On [0,3] take H₁⁺=[1,2], H₁⁻=[0,1]∪[2,3], H₂⁺=[2,3], H₂⁻=[0,2]. Compute the relevant containments and the intersection {2}.

**Hypotheses, status and limits.** This diagnoses the literal abstract axioms. Do not silently import geometric hemispheres of a round sphere into the definition.

**Exact source route.** 81 scans 026–030,032–038; Hua Part 21; READING/81.md.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-K06. Involutive orders: branching upper sets and chain intervals

Section: `sec:cuttings`. Primary pages: 81:039–040.

IDEAS: V2-81-ORDER. RESULTS: none.

**Reader statement.** Define the involutive order extracted from a separator system. Replace the false claim that every principal upper set is a chain by the bounded-interval property actually justified.

**Proof and reconstruction plan.** Use disjointness/complementation to determine comparisons and the order-reversing involution. Exhibit branching above a singleton and prove why fixing an upper endpoint removes that branch.

**Worked calculation.** On {0,1,2,3}, use the singleton/complement pairs for 1,2,3; show {1} lies below two incomparable complements and list the resulting bounded intervals.

**Hypotheses, status and limits.** The smaller interval statement must not be presented as the original stronger one. Later tree reconstructions require their full hypotheses.

**Exact source route.** 81 scans 039–040; Hua Part 21; READING/81.md.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-N01. Cyclic noncrossing and the strict convex-hull test

Section: `sec:noncrossing`. Primary pages: 81:041–044.

IDEAS: V2-81-NONCROSS. RESULTS: none.

**Reader statement.** Define noncrossing blocks by the absence of four cyclically alternating points from two distinct blocks, and prove the geometric test for points in strictly convex position.

**Proof and reconstruction plan.** Translate alternating endpoints into crossing chords. Conversely, use the cyclic order around a strictly convex polygon to extract alternating vertices from an intersection of the appropriate convex hulls.

**Worked calculation.** Draw crossing pairs {0,2},{1,3} on a four-point circle, then a nested/disjoint six-point configuration. State exactly what fails when collinear hull configurations are allowed.

**Hypotheses, status and limits.** The recent hull/cone papers are recorded comparison leads only: their enumeration and decomposition proofs were not used. Strict convexity belongs to this proposition.

**Exact source route.** 81 scans 041–044; READING/81.md; FIELD exclusions V2-F09 and V2-F10.

Literature: none. Field: V2-F09;V2-F10. Bibliography: none.

### V2-N02. Laminar segments, cores and nonuniqueness

Section: `sec:noncrossing`. Primary pages: 81:045–048.

IDEAS: V2-81-CORES. RESULTS: none.

**Reader statement.** Construct cores from a laminar segment system with endpoint avoidance, explain the resulting noncrossing family, and show that forgetting the enclosing segments is not injective.

**Proof and reconstruction plan.** Remove the smaller retained segments from each enclosing segment and verify the endpoint conditions. Compare two different hull systems with exactly the same residual cores.

**Worked calculation.** On a four-cycle use {{0,1,2},{1},{3}} and {{2,3,0},{3},{1}}. Both yield {{0,2},{1},{3}}. Compare the six-point variant in Hua without conflating the witnesses.

**Hypotheses, status and limits.** This refutes uniqueness of the segment data from cores, not the noncrossing property of the cores. No novelty or unverified formalization claim is attached to the example.

**Exact source route.** 81 scans 045–048; Hua Part 21 cote81; READING/81.md and v2_hua_field.md.

Literature: none. Field: V2-F01;V2-F09;V2-F10. Bibliography: V2Hua2026.

### V2-N03. Onglets, saturation and the unfinished peeling induction

Section: `sec:noncrossing`. Primary pages: 81:049–051.

IDEAS: V2-81-PEEL. RESULTS: none.

**Reader statement.** Define the end segments called onglets, state the saturation procedure, and isolate the induction needed to reconstruct a segment system from cores.

**Proof and reconstruction plan.** Show how deleting a terminal segment changes the residual family and which endpoint choices must be retained for reinsertion. Explain why at least two blocks and the noncoarse cases need explicit treatment.

**Worked calculation.** Peel a nested cyclic family with two terminal segments, record its residual blocks at each stage, and exhibit the ambiguity when reinserting the final segment.

**Hypotheses, status and limits.** The notebook’s induction is unfinished. The text may provide the finite worked procedure but must not claim a proved global uniqueness or existence theorem absent an additional argument.

**Exact source route.** 81 scans 049–051; READING/81.md.

Literature: none. Field: none. Bibliography: none.

### V2-N04. Linear cores and proper containment

Section: `sec:noncrossing`. Primary pages: 81:052–053.

IDEAS: V2-81-LINEAR. RESULTS: none.

**Reader statement.** Translate the cyclic constructions to a linear order, define the interval cores and hull reconstruction, and distinguish proper containment from equality.

**Proof and reconstruction plan.** Order the endpoints, subtract strictly contained intervals, and verify which components survive. Compare the linear hull choice with the cyclic ambiguity from V2-N02.

**Worked calculation.** Use intervals [0,6], [1,5], [2,4] and singleton {8} on {0,...,8}; compute cores and residue {7}, then optionally adjoin {7}. Parent=hull(core) fixes each parent once its own core is fixed; the remaining ambiguity is the residue.

**Hypotheses, status and limits.** The source does not establish a canonical inverse from cores. Endpoint and proper-inclusion conventions determine the formula.

**Exact source route.** 81 scans 052–053; READING/81.md.

Literature: none. Field: none. Bibliography: none.

### V2-G01. External and nested polygon gluings

Section: `sec:gluing`. Primary pages: 71:019.

IDEAS: V2-71-GLUE. RESULTS: none.

**Reader statement.** Distinguish the source’s external and nested Jordan-polygon gluings, fixing boundary orientations and the meaning of the complementary region.

**Proof and reconstruction plan.** Start from the theta side convention, specify the boundary identification and check which regions are retained after gluing. Supply labelled diagrams so that the picture does not silently choose an orientation.

**Worked calculation.** Glue two disks along a boundary interval in the external configuration, then draw the nested version and compare the induced orientations.

**Hypotheses, status and limits.** Only the stated polygonal identifications are treated. A diagram without attaching maps is not a general surface-gluing theorem.

**Exact source route.** 71 scan 019, with scans003/014/017 conventions; READING/71.md.

Literature: none. Field: none. Bibliography: none.

### V2-G02. Face changes and the component correction in genus arithmetic

Section: `sec:gluing`. Primary pages: 81:054–055.

IDEAS: V2-81-GLUE. RESULTS: none.

**Reader statement.** Compute the source’s three face changes −2,−2,0 and derive the genus formulas with the number of connected components kept explicit.

**Proof and reconstruction plan.** Count vertices, edges and faces before and after each identification. Use χ=2c−2G in the orientable case; determine c before solving for the sum G of genera.

**Worked calculation.** Obtain g₁+g₂, g₁+g₂ and g₁+g₂−1 in the connected cases, then derive G=g₁+g₂+c−2 in the relevant general gluing. Give a case where assuming connectedness changes the answer.

**Hypotheses, status and limits.** Unlabelled sketches do not prove the surface or orientability hypotheses. The later relative-position surface has its own local-link proof before any Euler count.

**Exact source route.** 81 scans 054–055; Rourke–Sanderson simultaneous subdivision as the PL comparison; IV_B surface unit V2-D24.

Literature: V2-L02. Field: none. Bibliography: V2RourkeSanderson1972.

### V2-A01. Marking, deleting and counting arrangement orbits

Section: `sec:pseudolines`. Primary pages: 80:003–008.

IDEAS: V2-80-MARK. RESULTS: none.

**Reader statement.** Define the marking/deletion conventions and derive the source orbit counts 2n/N and 4n/N under the stated automorphism action.

**Proof and reconstruction plan.** Specify whether an orientation, side or bank is marked. Count the free marking choices and divide by the stabilizer order only after checking the action.

**Worked calculation.** For n=3,N=6 obtain 2 in the relevant convention; for n=4,N=2 obtain 8. Identify which extra binary marking doubles a count.

**Hypotheses, status and limits.** Orbit arithmetic does not classify all arrangements. The current NumPSLA software paper is a peripheral excluded lead, with no imported enumeration count.

**Exact source route.** 80 scans 003–008; READING/80.md.

Literature: none. Field: V2-F07. Bibliography: none.

### V2-A02. A nine-curve drawing and an impossible face sum

Section: `sec:pseudolines`. Primary pages: 80:010,012–015.

IDEAS: V2-80-COUNT. RESULTS: none.

**Reader statement.** Audit the written face numbers independently of any redrawing: seven triangles, twenty-four quadrilaterals and six pentagons have odd total face degree 147 and cannot be a closed cellular arrangement.

**Proof and reconstruction plan.** Compute total faces and the edge-incidence sum. Compare Hua’s amended 10,21,6 counts, which give 144, with V=36,E=72,F=37. Keep authentication of the amended picture separate from arithmetical consistency.

**Worked calculation.** Perform both sums explicitly and verify Euler characteristic 1 for the corrected count. State what combinatorial incidence data would be needed to certify the drawing itself.

**Hypotheses, status and limits.** The odd-degree contradiction is conclusive for the written counts. The later redrawing is not independently authenticated merely by passing Euler arithmetic.

**Exact source route.** 80 scans 010,012–015; Hua Part18 relevant discussion; READING/80.md and v2_hua_field.md.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-A03. The direction of the Stein-factorization map

Section: `sec:pseudolines`. Primary pages: 80:011.

IDEAS: V2-80-STEIN. RESULTS: none.

**Reader statement.** Explain the source’s factorization through connected fibres and correct the direction of the universal comparison map.

**Proof and reconstruction plan.** Define the quotient by connected components of fibres, write f as the two successive maps, and test a competing factorization against the quotient universal property.

**Worked calculation.** Use a map from two intervals to an interval that identifies selected values; write the factorization diagram with every arrow typed.

**Hypotheses, status and limits.** This local note is retained because it clarifies a proposed construction; no general compactness-free Stein factorization theorem is inferred.

**Exact source route.** 80 scan 011; READING/80.md and flags.

Literature: none. Field: none. Bibliography: none.

### V2-A04. Sign vectors, face closure and unrealizable sign extensions

Section: `sec:pseudolines`. Primary pages: 80:017–019.

IDEAS: V2-80-SIGNS. RESULTS: none.

**Reader statement.** Define the covector signs of a face and the specialization relation, then show that an arbitrary upward extension of a sign word need not be realized.

**Proof and reconstruction plan.** Translate each sign into simultaneous linear inequalities for an actual arrangement and compare these constraints with the abstract coordinatewise order.

**Worked calculation.** For forms x,y,x+y,z, the word 000+ is realizable, while ++−+ is impossible because x+y cannot be negative when x,y are positive.

**Hypotheses, status and limits.** A formal poset of sign words exceeds the realized face poset unless covector compatibility is imposed.

**Exact source route.** 80 scans 017–019; READING/80.md.

Literature: none. Field: none. Bibliography: none.

### V2-A05. Small arrangements, the two-pencil exception and the numbering test

Section: `sec:pseudolines`. Primary pages: 80:021–025,027,029.

IDEAS: V2-80-CRUCIAL;V2-80-NUMBER. RESULTS: none.

**Reader statement.** Reconstruct the small-arrangement classifications and the proposed crucial/numbering claim. Separate the false unrestricted claim, the corrected exclusion of two-pencil configurations, and the abstract 1D realizability problem.

**Proof and reconstruction plan.** Check all incidences of the Fano seven-line abstract skeleton and of Hua’s six real lines. In the latter, list the triple points, bound the union of two pencils, and check every five-line subset. Identify its II₃,₂ subarrangement before assessing the corrected claim.

**Worked calculation.** Use Hua’s six forms y, x+y−z, x, 2x−y, 3x−y−3z, 5x−y+z. For the Fano triples verify seven triple points and no five simple lines, while explicitly declining to call it a real pseudoline arrangement.

**Hypotheses, status and limits.** The source’s abstract 1D definition lacks the needed surface compatibility. The real witness refutes the unboxed theorem but does not refute the repaired theorem excluding II₃,₂.

**Exact source route.** 80 scans021,023,025,027,029; exact checks logs/80_counterexamples.json and logs/v2_hua_finite.json; Hua Part18:708–842.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-A06. Why absence of binogons does not make the face intersections cells

Section: `sec:pseudolines`. Primary pages: 80:025,027.

IDEAS: V2-80-LATTICE. RESULTS: none.

**Reader statement.** Give a realizable II₃,₂ arrangement with no binogons whose two closed projective facets meet in two vertices and no edge.

**Proof and reconstruction plan.** Use five explicit line forms, count the two pencil sizes 3 and 2, verify the joining line is absent, and enumerate vertices, edges and faces under the source definition of binogon.

**Worked calculation.** For y−z,y,y+z,x,x−z take sign regions +++++ and +++−− with affine witnesses (2,2,1) and (−1,2,1). Their closed projective intersections are the two pencil points. Compute V=8,E=17,F=10.

**Hypotheses, status and limits.** This is a real projective incidence check, independent of the Fano abstract test. It refutes the stated intersection-cell implication under the notebook’s binogon convention.

**Exact source route.** 80 scans025,027; READING/80.md; scripts/check_80_counterexamples.py and its finite output.

Literature: none. Field: none. Bibliography: none.

### V2-A07. Three-line sign torsors and the missing parity condition

Section: `sec:pseudolines`. Primary pages: 80:032–039.

IDEAS: V2-80-TORSOR. RESULTS: none.

**Reader statement.** Reconstruct the sign torsors and triangle parity which distinguish the actual three-line cell system from its unstructured incidence graph.

**Proof and reconstruction plan.** Build the eight sign vertices, twelve edges and six square faces in the cube model, then pass to the antipodal projective quotient. Determine which graph automorphisms preserve the required parity.

**Worked calculation.** Compute the bare graph automorphism order 48 and the parity-preserving order 24; identify the selected four of the eight triangular possibilities.

**Hypotheses, status and limits.** Forgetting torsor/parity data enlarges automorphisms and loses the face structure. A bare incidence graph is not the full arrangement object.

**Exact source route.** 80 scans032–039; READING/80.md.

Literature: none. Field: none. Bibliography: none.

### V2-A08. Local rotations, orientations and the incomplete axioms

Section: `sec:pseudolines`. Primary pages: 80:040–050.

IDEAS: V2-80-ROTATION. RESULTS: none.

**Reader statement.** Translate the local orientation, parity and cyclic-order data into a rotation system, and identify what the draft axioms A1–A5 do and do not enforce.

**Proof and reconstruction plan.** At each vertex list the cyclic incident half-edges and the compatibility under reversing a line orientation. Follow a face walk and test whether the same local choices close globally.

**Worked calculation.** Work a triple crossing with two possible cyclic orders and show how the parity/torsor data distinguish their induced boundary walks.

**Hypotheses, status and limits.** The axioms are exploratory and do not yet constitute a global realizability theorem. Retain all cancelled alternatives and late modifications in the explanatory comparison.

**Exact source route.** 80 scans040–050; READING/80.md and flags.

Literature: none. Field: none. Bibliography: none.

### V2-A09. Full faithfulness among realizable arrangements versus existence

Section: `sec:pseudolines`. Primary pages: 80:051–055.

IDEAS: V2-80-FAITHFUL. RESULTS: none.

**Reader statement.** State the reconstruction/automorphism question for already realizable arrangements separately from existence of a surface for every proposed abstract skeleton.

**Proof and reconstruction plan.** Compare the notebook’s map data with oriented-matroid reorientations and chirotope compatibility. Read Hua’s earlier generalized-map discussion together with its later same-separation reorientation supplement, without promoting an intermediate partial argument to a complete earlier proof.

**Worked calculation.** Return to the Fano skeleton: its incidence conditions alone do not supply the missing compatible oriented surface. Contrast this with a three-line realized example whose automorphisms preserve signs.

**Hypotheses, status and limits.** Hua’s formalization is source-reported; this run did not rerun Lean or authenticate every linked commit. Classical representation theorems remain external dependencies when invoked.

**Exact source route.** 80 scans051–055; Hua Part18 and later supplementary claims described in READING/v2_hua_field.md; Sturmfels–Ziegler extension-space framework for the later comparison.

Literature: V2-L03. Field: V2-F01. Bibliography: V2Hua2026;V2SturmfelsZiegler1993.

### V2-A10. Euler arithmetic after the local links have been proved

Section: `sec:pseudolines`. Primary pages: 80:057–059.

IDEAS: V2-80-EULER. RESULTS: none.

**Reader statement.** Derive the conditional vertex/edge/face arithmetic for the source’s ten-line example, while specifying the local-link and cellularity assumptions required before Euler characteristic applies.

**Proof and reconstruction plan.** Count incidences at multiple vertices, derive E from the degrees, and independently sum polygon boundary degrees. Only then substitute the projective-plane Euler characteristic.

**Worked calculation.** With five quadruple and fifteen double points obtain V=20,E=50,F=31. The proposed 25 triangles, five quadrilaterals and one pentagon give total degree 100=2E.

**Hypotheses, status and limits.** These compatible counts do not prove that the arrangement exists or that the abstract gluing is a surface.

**Exact source route.** 80 scans057–059; READING/80.md.

Literature: none. Field: none. Bibliography: none.

### V2-A11. Embedded essential curves and local cyclic compatibility

Section: `sec:pseudolines`. Primary pages: 80:061–071.

IDEAS: V2-80-EMBED. RESULTS: none.

**Reader statement.** State the topological definition of a pseudoline in the projective plane and identify the embeddedness and local cyclic-order conditions missing from weaker loop descriptions.

**Proof and reconstruction plan.** Lift to the sphere or use the nontrivial mod-2 homotopy class, then distinguish essentiality from injectivity. Check intersections and the cyclic ordering around each vertex before deriving an arrangement cell structure.

**Worked calculation.** Add a small kink to an essential loop: the homotopy class remains nontrivial, but embeddedness fails. Show exactly which proposed characterization admits it.

**Hypotheses, status and limits.** A homotopical loop condition alone is insufficient. The later gluing model must retain the full local data, not merely the one-dimensional incidence count.

**Exact source route.** 80 scans061–071; READING/80.md.

Literature: none. Field: none. Bibliography: none.

### V2-A12. Five actual lines and their projective moduli

Section: `sec:pseudolines`. Primary pages: 80:073.

IDEAS: V2-80-MODULI. RESULTS: none.

**Reader statement.** Explain the two parameters of five actual projective lines in general position and the rigidity of an ordered four-line projective frame.

**Proof and reconstruction plan.** Normalize four lines by projective coordinates; write the fifth in the residual coordinates. Count dimensions and verify that an automorphism fixing the ordered frame is the identity.

**Worked calculation.** Choose an explicit coordinate frame and write a fifth line aX+bY+cZ=0 up to scale, excluding the finitely many forbidden incidences.

**Hypotheses, status and limits.** This is a calculation for actual projective lines, not a moduli classification of arbitrary pseudoline arrangements.

**Exact source route.** 80 scan073; READING/80.md.

Literature: none. Field: none. Bibliography: none.

### V2-D01. Five relative-position spaces and their critical weights

Section: `sec:deployment`. Primary pages: 154:001–010.

IDEAS: V2-154-VARIANTS. RESULTS: none.

**Reader statement.** Introduce the five variants of the relative-position space, their ordinary and critical points, weights and ends, and the initial disk/Möbius alternatives.

**Proof and reconstruction plan.** Make a comparison table of the retained marks, omitted boundary points and intended quotient maps. Explain how each variant changes the local neighbourhood, before any global surface claim.

**Worked calculation.** Work a single critical contact and list its weights and adjacent sectors in each variant.

**Hypotheses, status and limits.** Scan001 is a nonmathematical cover recorded in READING; it supplies no exposition content. Missing scan011 is not silently reconstructed.

**Exact source route.** 154 scans001–010; READING/154.md and working reconstruction.

Literature: none. Field: none. Bibliography: none.

### V2-D02. Specialization, generization and critical corridors

Section: `sec:deployment`. Primary pages: 154:012–015.

IDEAS: V2-154-SPEC. RESULTS: none.

**Reader statement.** Define the specialization/generization graph and distinguish it from ordinary topological adjacency in a critical corridor.

**Proof and reconstruction plan.** Track each elementary degeneration with its direction. Compare the proposed adjacency rule against the local corridor with multiple critical incidences.

**Worked calculation.** Draw a corridor with its two boundary choices and compute which arrows are specializations, which are generizations, and which undirected adjacencies have neither status.

**Hypotheses, status and limits.** The graph combines different relations; an undirected cycle does not automatically give a directed closure or a principal specialization order.

**Exact source route.** 154 scans012–015; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D03. Weighted polygons and the distinction between local continuation and flatness

Section: `sec:deployment`. Primary pages: 154:016–025.

IDEAS: V2-154-POLYGONS. RESULTS: none.

**Reader statement.** Define the weighted polygons, immediate versus expanded neighbours, and the local continuation rule used to assemble relative positions.

**Proof and reconstruction plan.** Expand one weighted contact into its individual flags, compare the immediate and expanded boundary words, and follow the unique local continuation around a candidate circuit.

**Worked calculation.** Use a polygon with one repeated weighted contact to show how the number of named boundary flags differs from the number of geometrically distinct vertices.

**Hypotheses, status and limits.** Uniqueness of a local continuation does not imply trivial monodromy or a globally flat assembly.

**Exact source route.** 154 scans016–025; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D04. The straight dual picture and reflected contact packets

Section: `sec:deployment`. Primary pages: 154:026–040.

IDEAS: V2-154-DUAL;V2-154-CHORDS. RESULTS: none.

**Reader statement.** Build the straight-line dual-plane model, its disk/Möbius descriptions and collar/flag dictionary. Explain the reflected endpoint rule for a packet of contact chords.

**Proof and reconstruction plan.** Translate primal contacts into dual incidence conditions, then label the two banks and both extreme old-line names. Compare the retained reflection rule with the rejected same-name continuation.

**Worked calculation.** For a two-contact packet, list the two endpoints before and after reflection, keeping bank and old-line labels distinct.

**Hypotheses, status and limits.** Straight duality is a testing model; it does not represent every pseudoline extension. Rejected continuation rules stay visible as rejected proposals.

**Exact source route.** 154 scans026–040, especially shared scan034; READING/154.md and flags.

Literature: none. Field: none. Bibliography: none.

### V2-D05. Exceptional circles, marked intervals and the K/L distinction

Section: `sec:deployment`. Primary pages: 154:041–047.

IDEAS: V2-154-EXCEPTION. RESULTS: none.

**Reader statement.** Define the marked endpoint intervals and the K/L exceptional data, and describe the fold behaviour over a critical circle.

**Proof and reconstruction plan.** Compute the inverse image of the exceptional locus and compare a folded interval with its marked endpoints. Track which labels survive the quotient.

**Worked calculation.** Work the smallest exceptional circle and record its two banks, interval ends and fold preimages.

**Hypotheses, status and limits.** Topological folding, label exchange and coorientation are separate data; later axioms add conditions not yet present here.

**Exact source route.** 154 scans041–047; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D06. Colored subdivisions and conditional sign uniqueness

Section: `sec:deployment`. Primary pages: 154:048–055.

IDEAS: V2-154-SIGNS. RESULTS: none.

**Reader statement.** Reconstruct the colored subdivision and prove the sign propagation is unique when a globally consistent assignment exists.

**Proof and reconstruction plan.** Fix one sign, propagate across each coloured adjacency and compute the product around every face. Distinguish the uniqueness argument from the face-consistency existence conditions.

**Worked calculation.** Follow one closed face walk; an odd product forces inconsistency despite locally unique choices.

**Hypotheses, status and limits.** No existence theorem follows from the statement that a solution, if present, is unique.

**Exact source route.** 154 scans048–055; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D07. Dihedral monodromy and what its sign character forgets

Section: `sec:deployment`. Primary pages: 154:056–064.

IDEAS: V2-154-DIHEDRAL. RESULTS: none.

**Reader statement.** Compute the full permutation monodromy generated by reflections σ_ℓ(t)=ℓ−t mod 2n, and compare it with its coarser parity character.

**Proof and reconstruction plan.** Multiply consecutive reflections explicitly to obtain the rotations ±(n−1), determine the generated rotation subgroup by a gcd calculation, and then project to the sign character.

**Worked calculation.** Choose even and odd n to show a nontrivial even rotation can have trivial sign character. Explain why parity alone cannot certify closure.

**Hypotheses, status and limits.** The permutation action, its quotient character and geometric monodromy are related but distinct invariants.

**Exact source route.** 154 scans056–064; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D08. Four gluing choices and the restart on stable positions

Section: `sec:deployment`. Primary pages: 154:065–077.

IDEAS: V2-154-FOURGLUE;V2-154-RESTART. RESULTS: none.

**Reader statement.** Compare A1,A2,B1,B2: immersion, fold, or failure of a map/local model. Explain why the manuscript restarts the construction on stable positions.

**Proof and reconstruction plan.** Check the map near each gluing seam and the endpoint identification separately. Follow the exceptional circuit through the local tests and locate the failure in B2.

**Worked calculation.** Use one labelled two-bank neighbourhood to display all four choices and compute whether the two adjacent charts agree on the seam.

**Hypotheses, status and limits.** This is an elimination of local candidates, not a proof that every remaining global circuit closes.

**Exact source route.** 154 scans065–077; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D09. What the straight dual-plane test can establish

Section: `sec:deployment`. Primary pages: 154:078–084.

IDEAS: V2-154-STRAIGHT. RESULTS: none.

**Reader statement.** Use actual straight dual lines to test the relative-position construction and state the limit of that test for pseudoline extensions.

**Proof and reconstruction plan.** Compute a concrete straight configuration, its contacts and boundary labels. Identify which steps use linear coordinates and therefore cannot be transported to a general topological arrangement without an argument.

**Worked calculation.** Compare the straight model of a small arrangement with a hypothetical extension specified only by its incidence order.

**Hypotheses, status and limits.** Passing a realizable straight example does not settle existence or uniqueness for every pseudoline extension.

**Exact source route.** 154 scans078–084; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D10. Cut and completed monodromy

Section: `sec:deployment`. Primary pages: 154:085–087.

IDEAS: V2-154-CUTMONODROMY. RESULTS: none.

**Reader statement.** Distinguish the monodromy of the cut object from the completed one and explain the role of an odd reflection.

**Proof and reconstruction plan.** Write the boundary transport word before completion, then add the endpoint identification and recompute the action. Compare it with the sign character from V2-D07.

**Worked calculation.** Work a word whose completion adds a reflection, changing orientation type even though the open transport is a rotation.

**Hypotheses, status and limits.** A computation for the cut object cannot be substituted for the completed gluing without the final identification.

**Exact source route.** 154 scans085–087; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D11. Visited facets do not determine a curve or its isotopy class

Section: `sec:deployment`. Primary pages: 154:088–093.

IDEAS: V2-154-CELLULAR. RESULTS: none.

**Reader statement.** Refute the proposed classification of curves by the set of visited facets in a cellular decomposition.

**Proof and reconstruction plan.** Give two embedded torus curves with the same visited cells but different homology. Explain which ordered crossing and winding information the facet set forgets.

**Worked calculation.** In T² compare (t,t+1/3) and (t,2t+1/3), with homology (1,1) and (1,2), while checking that they visit the same three specified facets.

**Hypotheses, status and limits.** The example addresses the literal coarse invariant; it does not refute classifications using the full ordered crossing word and endpoint data.

**Exact source route.** 154 scans088–093; READING/154.md; corresponding finite-cell counterexample in secondary comparison.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-D12. Exceptional twists and the local pentagon calculation

Section: `sec:deployment`. Primary pages: 154:094–103.

IDEAS: V2-154-TWISTS. RESULTS: none.

**Reader statement.** Define the exceptional twist and derive τ_X=a^ντ_deployment with the source’s orientation convention.

**Proof and reconstruction plan.** Separate each exceptional contribution, compose the corresponding transports, and verify how the exponent changes under reversal. Work the pentagon locally.

**Worked calculation.** For one and then two exceptional contacts compute the additional powers of a and compare the resulting endpoint permutation.

**Hypotheses, status and limits.** The local pentagon computation does not establish all global relations of a deployment groupoid.

**Exact source route.** 154 scans094–098,100–103; READING/154.md; scan099 absent.

Literature: none. Field: none. Bibliography: none.

### V2-D13. Cross, reverse and successor around an ordinary vertex

Section: `sec:deployment`. Primary pages: 154:104–110.

IDEAS: V2-154-ROTATION. RESULTS: none.

**Reader statement.** Define the three operations on local flags and verify the ordinary four-cycle describing a surface corner.

**Proof and reconstruction plan.** List the flags in order and apply each operation, then compare the composite with the boundary walk. Correct the numerical slip on scan105 while retaining the original transcription in FLAGS.

**Worked calculation.** Compute the full four-flag orbit at an ordinary contact and its two opposite-edge pairings.

**Hypotheses, status and limits.** A valid ordinary corner does not automatically settle the exceptional corners or the global manifold property.

**Exact source route.** 154 scans104–110; READING/154.md and FLAGS/154 entries.

Literature: none. Field: none. Bibliography: none.

### V2-D14. Endpoint multiplicities, lost names and a cancelled collar

Section: `sec:deployment`. Primary pages: 154:111–119.

IDEAS: V2-154-ENDPOINTS;V2-154-COLLAR. RESULTS: none.

**Reader statement.** Distinguish multiplicity, geometric length, endpoint name and actual vertex in the boundary bookkeeping. Reconstruct the signed boundary and explain the cancelled collar attempt.

**Proof and reconstruction plan.** Trace a repeated label through the quotient, count genuine vertices after identifications, and compare the signed boundary pieces. Mark the whole scan118 construction as cancelled.

**Worked calculation.** Use a boundary word with a repeated name to show how deleting a name can leave a geometric hole or merge two formal endpoints incorrectly.

**Hypotheses, status and limits.** Cancelled material records an attempted route, not a surviving theorem. The eventual surface proof uses separately specified endpoint reflections.

**Exact source route.** 154 scans111–119, especially cancelled118; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D15. Conditional surface counts and the small-boundary tests

Section: `sec:deployment`. Primary pages: 154:120–132.

IDEAS: V2-154-COUNTS;V2-154-TESTS. RESULTS: none.

**Reader statement.** Derive E=2V and χ=F−V under the stated four-valent cellular assumptions, then reconstruct the small-boundary and local-interval experiments.

**Proof and reconstruction plan.** Count incidences with multiplicities and check each tested local boundary. Separate the notebook symbol g=1−χ from ordinary orientable genus and from nonorientable crosscap number.

**Worked calculation.** For a hypothetical four-valent cellulation compute V,E,F,χ and both possible genus conventions; use a small boundary case to test the incidence assumptions before substitution.

**Hypotheses, status and limits.** The experiments are not an exhaustive classification. The recovered IV_B result proves its local manifold assumptions before using these counts.

**Exact source route.** 154 scans120–132; IV_B surface comparison V2-D24; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D16. Spindles, four involutions and permutation frames

Section: `sec:deployment`. Primary pages: 154:133–140.

IDEAS: V2-154-SPINDLE;V2-154-INVOLUTIONS;V2-154-FRAMES. RESULTS: none.

**Reader statement.** Define the spindle sign Ω=a∧σ, its transformed sign, and the four involutions used in the frame calculus. Explain the distinction between a permutation orbit and a geometric cell.

**Proof and reconstruction plan.** Reverse both orientations and track the signs. Check the stated adjacent commutations of involutions, then iterate the frame permutations and identify what additional realization data would be needed.

**Worked calculation.** Compute one full frame orbit under the four involutions and compare it with the proposed stable-position labels.

**Hypotheses, status and limits.** The frame-to-stable correspondence is unfinished. No cell decomposition follows from orbit enumeration alone.

**Exact source route.** 154 scans133–140; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D17. Sweeping words and blocking tests

Section: `sec:deployment`. Primary pages: 154:141–150.

IDEAS: V2-154-SWEEP;V2-154-BLOCKING. RESULTS: none.

**Reader statement.** Reconstruct the partial wiring/sweep procedures, the count 3·C(n,4) of disjoint edge pairs, and the direct-blocking tests that decide which next moves are allowed.

**Proof and reconstruction plan.** Derive the disjoint-pair count by subtracting pairs sharing a vertex. Replay the displayed adjacent-transposition words exactly, compute endpoints and inversion numbers, and locate repeated crossings.

**Worked calculation.** The archive142 word (supplied scan143) sends ABCDEFG to GAEDCFB with thirteen inversions. In the archive145 reading (scan146), the ninth move repeats CF; a shorter seven-move word has the same endpoint. Keep the ink uncertainty explicit.

**Hypotheses, status and limits.** A partial reduced word is not a complete reversal or a global sweep proof. The 2026 flip-distance paper is excluded because minimum distance answers a different question.

**Exact source route.** 154 scans141–150; scripts/check_v2_hua_finite.py; Hua Part21 relevant154 passage.

Literature: none. Field: V2-F01;V2-F08. Bibliography: V2Hua2026.

### V2-D18. The unresolved endpoint choice and local sweep conditions

Section: `sec:deployment`. Primary pages: 154:151–153,155–156.

IDEAS: V2-154-OBSTRUCTION;V2-154-SPINDLEISOTOPY;V2-154-SWEEPCOND. RESULTS: none.

**Reader statement.** State the manuscript’s explicit unresolved endpoint-choice obstruction, its asserted spindle-isotopy/semistability relation, and the later local critical tests I1–I3.

**Proof and reconstruction plan.** Locate the precise point where local moves no longer decide a global continuation. Compare the two proposed formulations and test I1–I3 on the previously computed wiring examples.

**Worked calculation.** Give a partially swept configuration with two admissible local endpoint choices and explain what a closure proof would have to choose and preserve.

**Hypotheses, status and limits.** The asserted equivalence and local tests are not promoted to a global existence theorem. A faithful exposition keeps the explicit unknown from scan151.

**Exact source route.** 154 scans151–153,155–156; Hua Part21 comparison; READING/154.md.

Literature: none. Field: V2-F01. Bibliography: V2Hua2026.

### V2-D19. The contact cube and its face counts

Section: `sec:deployment`. Primary pages: 154:154.

IDEAS: V2-154-CUBE. RESULTS: none.

**Reader statement.** For ν independent contacts identify the local cubical face poset and compute 3^ν faces, 2^ν vertices and ν2^(ν−1) edges.

**Proof and reconstruction plan.** Give each contact the three states negative, zero and positive; count all words and those with zero or one zero coordinate. Explain the remaining question about principal specializations.

**Worked calculation.** For ν=3 list the 27 faces by dimension and compute eight vertices and twelve edges. Compare these with the 2ν boundary ports of the surface polygon, which are different objects.

**Hypotheses, status and limits.** Independence is a hypothesis. The cube face count does not itself settle the global specialization order or the eventual selected-square surface.

**Exact source route.** 154 scan154; recovered IV_B cube comparison V2-D25.

Literature: none. Field: none. Bibliography: none.

### V2-D20. Dual signs and the retracted boundary formula

Section: `sec:deployment`. Primary pages: 154:157–162.

IDEAS: V2-154-DUALSIGNS;V2-154-RETRACTED. RESULTS: none.

**Reader statement.** Compute the sign changes under bank and direction reversal in the dual triangle picture, then explain the boundary correspondence whose proposed L∪K₀ repair was cancelled.

**Proof and reconstruction plan.** Track each orientation choice independently to derive the minus sign. Compare the surviving boundary assignments with the crossed-out union and state precisely what was retracted.

**Worked calculation.** Reverse a bank, then a direction, on one labelled dual triangle and compute all four sign combinations.

**Hypotheses, status and limits.** The crossed-out formula cannot be used as a definitive repaired axiom.

**Exact source route.** 154 scans157–162; READING/154.md and flags.

Literature: none. Field: none. Bibliography: none.

### V2-D21. Marked disks, channels and the late coorientation axiom

Section: `sec:deployment`. Primary pages: 154:163–171.

IDEAS: V2-154-CHANNELS;V2-154-AXIOMS. RESULTS: none.

**Reader statement.** Define the marked-disk channels and bank correspondences, and incorporate the later K/L coorientation condition and weighted multiplicity count.

**Proof and reconstruction plan.** Follow a channel through each marked disk and verify the bank map at its endpoints. Compare the late axiom with the earlier exceptional data to identify the genuinely added condition.

**Worked calculation.** Draw a two-channel disk and compute its bank permutation and weighted face contribution.

**Hypotheses, status and limits.** The late axiom supplies extra data; it is not proved redundant. Local channel correspondences still do not supply a global closure proof.

**Exact source route.** 154 scans163–171; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D22. The final numbered assemblies and the mixed four-step return

Section: `sec:deployment`. Primary pages: 154:172–176.

IDEAS: V2-154-CLOSURE. RESULTS: none.

**Reader statement.** Reconstruct the final numbered assemblies and explain why the four-step return, displayed with its initial state repeated, mixes specialization and generization rather than proving directed closure.

**Proof and reconstruction plan.** Assign a direction and relation type to every edge in the displayed sequence, then check whether the composite is a valid directed path in either relation.

**Worked calculation.** Write 1→2→3→4→5=1 with spec,gen,gen,spec labels; reverse the middle two arrows to express all edges as specializations.

**Hypotheses, status and limits.** A mixed cycle is a recorded configuration, not a proof of the sought closure, principal specialization or sweep theorem.

**Exact source route.** 154 scans172–176; READING/154.md.

Literature: none. Field: none. Bibliography: none.

### V2-D23. The contact polynomial and its boundary identities

Section: `sec:deployment`. Primary pages: 154:007,120.

IDEAS: V2-154-RESOLVEDMODEL. RESULTS: E:VOL_IV_B_COMBINATORIAL:thm-relpos-boundary.

**Reader statement.** For a simple nonpencil rank-three arrangement define ordinary unoriented extension contact counts c_j, F(t)=Σc_jt^j and b=Σ_v μ(v). Prove F(−1)=1−n and F′(−1)=b, including the signed vertex identity.

**Proof and reconstruction plan.** Use the precise Sturmfels–Ziegler contraction of extension posets and its full inverse-image slices. Separate ordinary cubical intervals from parallel polygons, quotient by extension reorientation, and take Euler characteristics of the global and contact-circle models.

**Worked calculation.** At one old vertex v calculate the alternating local sum Σ_{D∋v}(−1)^(ν(D)−1)=μ(v), then sum over vertices to obtain the derivative identity.

**Hypotheses, status and limits.** Ordinary extensions may meet several old vertices; nonloop and nonparallel exclusions matter. The recovered manuscript is in preparation; its A–C enumeration proofs were not read in this run.

**Exact source route.** Recovered IV_B relative_position main definitions and relpos_boundary.tex, Theorem D; Sturmfels–Ziegler Lemma3.2, Proposition3.9/Corollary3.12, §4 and Corollary4.5.

Literature: V2-L03. Field: V2-F05. Bibliography: V2RelPos2026;V2SturmfelsZiegler1993.

### V2-D24. A specified gluing that really is a regular nonorientable surface

Section: `sec:deployment`. Primary pages: 154:007,120.

IDEAS: V2-154-RESOLVEDMODEL. RESULTS: E:VOL_IV_B_COMBINATORIAL:prop-surface-surface-counts.

**Reader statement.** For the stated reflection and exceptional-endpoint rules prove that the relative-position complex is a regular closed connected nonorientable surface. Then compute E=2F′(1)+2b, V=F′(1)+b and h=n+1+4Σ_{k≥1}k c_{2k+1}.

**Proof and reconstruction plan.** Check the ordinary four-face contact diamond and the exceptional Möbius band, with distinct corners and named banks. Establish connectedness and nonorientability before counting. Apply V2-D23 to transform χ=F(1)−F′(1)−b into the crosscap formula.

**Worked calculation.** Conditionally on the supplied six-line polynomial F=74+132t+57t²+4t³, compute F(1)=267,F′(1)=258,b=30,V=288,E=576,χ=−21,h=23.

**Hypotheses, status and limits.** This proves the specified model, not every gluing proposed in cote154. The polynomial is an illustrative supplied input, not an independently checked enumeration theorem. Old anchor789.13 is replaced by Theorem E.

**Exact source route.** Recovered IV_B relpos_surface.tex, Theorem E (thm-relpos-surface), main concordance and referee; old prop-surface-surface-counts; READING/154_volume_anchor.md.

Literature: V2-L03. Field: V2-F05. Bibliography: V2RelPos2026;V2SturmfelsZiegler1993.

### V2-D25. The selected-square surface and the full extension topology

Section: `sec:deployment`. Primary pages: 154:007,120.

IDEAS: V2-154-RESOLVEDMODEL. RESULTS: E:VOL_IV_B_COMBINATORIAL:thm-relpos-comparison.

**Reader statement.** Replace the parallel disks by Möbius bands to obtain B≃#^{n+1}RP². Identify the surface as the selected-square subcomplex containing the full one-skeleton; prove π₁-surjectivity, its stated normal kernel and the homotopy-equivalence criterion of no three-contact extension.

**Proof and reconstruction plan.** Carry marked meridians through the contraction sectors, prove the punctured-projective-plane model, and compare the selected squares with the full midpoint-cube two-skeleton. Count omitted square boundaries and explain the higher cubical cells.

**Worked calculation.** Compute the number 2F″(1)−F′(1)+b of omitted-square generators in the stated presentation and N_k=(2^k/k!)F^(k)(1) for higher cube faces; contrast the n+1 crosscaps of B with h=23 in the six-line example.

**Hypotheses, status and limits.** The kernel is normally generated by specified loops, not asserted free on those generators. The marked-puncture argument is essential; abstract homotopy equivalence without meridians would not suffice.

**Exact source route.** Recovered IV_B relpos_comparison.tex, Theorem F; full D–F referee chain; Sturmfels–Ziegler extension-space contractions.

Literature: V2-L03. Field: V2-F05. Bibliography: V2RelPos2026;V2SturmfelsZiegler1993.

## Literature crosswalk

| Alias | Exact work/record | Outline destinations |
|---|---|---|

| V2-L01 | Shiota, M. (2010). PL and differential topology in o-minimal structure. arXiv:1002.1508v3. | V2-P01, V2-P05, V2-P06, V2-K02 |

| V2-L02 | Rourke, C. P., & Sanderson, B. J. (1972). Introduction to piecewise-linear topology. Springer. | V2-P01, V2-P05, V2-P06, V2-G02 |

| V2-L03 | Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. Discrete & Computational Geometry,10,23–45. | V2-A09, V2-D23, V2-D24, V2-D25 |

| V2-L04 | Galvin, D. A. P. (2026). The Casson–Sullivan invariant for homeomorphisms of 4-manifolds. Compositio Mathematica162(11),2496–2544. DOI10.1017/S0010437X26103510. | V2-C01, V2-C02, V2-C07, V2-C09 |

| V2-L05 | Hamstrom, M.-E. (1974). Homotopy in homeomorphism spaces, TOP and PL. Bulletin AMS80(2),207–230. DOI10.1090/S0002-9904-1974-13433-6. | V2-C01, V2-C05, V2-C06 |

| V2-L06 | Ranicki, A. A. (1992). Algebraic L-theory and topological manifolds. Cambridge Tracts102. Author corrected text28January2018. | V2-C01, V2-C10, V2-C11 |

| V2-L07 | Hambleton, I., Milgram, R. J., Taylor, L., & Williams, B. (1988). Surgery with finite fundamental group. Proceedings LMSs3-56(2),349–379. DOI10.1112/plms/s3-56.2.349. | V2-C01 |

| V2-L08 | Barton, R., & Commelin, J. (2021). Model categories for o-minimal geometry. arXiv:2108.11952. | V2-M05, V2-M06, V2-M11 |

| V2-L09 | Walsberg, E. (2015). On the topology of metric spaces definable in o-minimal expansions of fields. arXiv:1510.07291v2. | V2-M10, V2-M11 |

| V2-L10 | Mnëv, N. E. (2007). Combinatorial fiber bundles and fragmentation of a fiberwise PL homeomorphism. Journal of Mathematical Sciences,147(6),7155–7217. DOI10.1007/s10958-007-0537-z. | V2-P03, V2-P04, V2-P05 |

| V2-L11 | May, J. P. (1967). Simplicial objects in algebraic topology. Van Nostrand Mathematical Studies11. D. Van Nostrand Company. | V2-M11, V2-P06 |

| V2-L12 | Kocel-Cynk, B., Pawłucki, W., & Valette, A. (2014). A short geometric proof that Hausdorff limits are definable in any o-minimal structure. Advances in Geometry,14(1),49–58. DOI10.1515/advgeom-2013-0028. | V2-M03 |

| V2-L13 | Kocel-Cynk, B., Pawłucki, W., & Valette, A. (2019). C^p-parametrization in o-minimal structures. Canadian Mathematical Bulletin,62(1),99–108. DOI10.4153/CMB-2018-030-x. | V2-M03 |


## Field crosswalk and exclusions

| Alias | Exact source/record | Decision and scope | Outline destinations |
|---|---|---|---|

| V2-F01 | hexagon:2611.00125v3 | include with exact scope and edition/primary distinction | V2-K04, V2-K05, V2-K06, V2-N02, V2-A02, V2-A05, V2-A09, V2-D11, V2-D17, V2-D18 |

| V2-F02 | hexagon:2612.00405v1 | include normalized compact resolutions, relative metric results and obstruction | V2-M01, V2-M02, V2-M03, V2-M04, V2-M05, V2-M06, V2-M07, V2-M08, V2-M09, V2-M10, V2-M11, V2-P02 |

| V2-F03 | hexagon:2612.00406v1 | include weak comparison and its actual prism/relative proof | V2-P01, V2-P02, V2-P03, V2-P04, V2-P05, V2-P06, V2-P07 |

| V2-F04 | hexagon:2612.00407v1 | include with exact dimension/boundary/assembly hypotheses | V2-C01, V2-C02, V2-C03, V2-C04, V2-C05, V2-C06, V2-C07, V2-C08, V2-C09, V2-C10, V2-C11 |

| V2-F05 | IV_B relative_position final (recovered Dec3) | include TheoremsD–F for anchored surface statement | V2-D23, V2-D24, V2-D25 |

| V2-F06 | arXiv:2608.14033 (Xiaoduo Wang) | considered; exclude from theorem reliance because dense-completion limits answer a different question from compact parameter resolution | V2-M03 |

| V2-F07 | Rote, NumPSLA, DOI10.57717/cgt.v5i3.88 | considered; exclude from proof-bearing exposition because enumeration software is peripheral to the local/global reconstruction questions | V2-A01 |

| V2-F08 | arXiv:2610.03808v2 (Tilen Marc) | considered; exclude from theorem reliance because minimum flip distance is different from existence of sweeps and the source endpoint obstruction | V2-D17 |

| V2-F09 | arXiv:2604.14458 (Dougherty–Root) | considered; exclude from proof reliance at this stage because hull-configuration Boolean covers extend beyond the cyclic source problem | V2-N01, V2-N02 |

| V2-F10 | Dougherty et al., Noncrossing partitions from cones and semicircles, DOI10.1016/j.disc.2025.114782 | considered; exclude from proof reliance because new enumeration of partly collinear hull configurations is not needed for the source core-map and peeling issues | V2-N01, V2-N02 |

| V2-F11 | arXiv:2604.26812, A proof of Jordan curve theorem based on the sweepline algorithm for trapezoidal decomposition of a polygon | considered; exclude from reliance pending primary text and exact theorem scope | V2-J01 |

| V2-F12 | Galvin, DOI10.1017/S0010437X26103510 | include as primary relative realization input; distinguish the supplied moving-end descent | V2-C01, V2-C07, V2-C09 |

| V2-F13 | Hamstrom1974, DOI10.1090/S0002-9904-1974-13433-6 | include exact joint-family/identity-component result, not a stronger whole-group assertion | V2-C01, V2-C05 |

| V2-F14 | Ranicki1992, corrected author text2018 | include relative torus rigidity in total dimensions≥5 | V2-C01, V2-C10, V2-C11 |

| V2-F15 | Hambleton–Milgram–Taylor–Williams1988 | include exact theorem/decoration and finite-periodic Sylow fact as a classical source dependency | V2-C01 |

| V2-F16 | Barton–Commelin arXiv:2108.11952 | include the five exact finite definable topology inputs | V2-M05, V2-M11 |

| V2-F17 | Walsberg arXiv:1510.07291v2 | include precise all-field dichotomy with proof-reading qualifications | V2-M10, V2-M11 |

| V2-F18 | Mnëv, DOI10.1007/s10958-007-0537-z; arXiv:0708.4039v3 | include exact prism/Hudson/separation mechanisms; keep real PL scope | V2-P03, V2-P04, V2-P05 |

| V2-F19 | May1967, Simplicial objects in algebraic topology | include exact Kan and Moore single-filler criterion | V2-M11, V2-P06 |

| V2-F20 | Kocel-Cynk–Pawłucki–Valette2014, DOI10.1515/advgeom-2013-0028 | include as classical bounded-source resolution; distinguish compact-source and exact relative additions | V2-M03 |

| V2-F21 | Kocel-Cynk–Pawłucki–Valette2019, DOI10.4153/CMB-2018-030-x | include Lemma2.4 generic derivative/boundary mechanism only | V2-M03 |


## Classical dependencies and completed bounded follow-up

The personally read proof routes for Shiota, Rourke–Sanderson, Sturmfels–Ziegler, Galvin, Hamstrom, Ranicki, Barton–Commelin and Walsberg are specified in `READING/v2_classical_sources.md`. HMTW is explicitly a statement/roadmap and periodic-group paragraph reading, not a full independent reconstruction of its algebraic detection proof. The root’s checks of Edwards–Kirby, Kirby–Siebenmann, Kuiper–Lashof, Burghelea–Lashof, Lin–Xie–Zhang and Delfs–Knebusch may be cited with that ownership and exact scope. Other cited sphere and space-form inputs remain classical dependencies unless separately recorded as proof-read.

The bounded follow-up is now complete. Mnëv’s pp.21–27 give the prism cells and full product-coning extension proof; pp.67–68 give relative prism surgery; §§12–13,pp.84–90 give the Hudson systems and small-ball separation. May’s printed pp.67–69 give the complete Kan and Moore single-filler proofs; images were inspected to resolve the last-face convention and duplicated Proposition17.3 numbering. The Kocel-Cynk–Pawłucki–Valette2014 author manuscript was read in full,pp.1–10: its bounded-source Lipschitz bijection is a precise classical precursor, with a different derivative-witness coordinate-change proof. Their2019 pp.99–103 were read through the complete Lemma2.4 generic boundary-extension proof. That selected reading does not claim their entire higher-derivative parametrization theorem or every earlier Lipschitz-cell foundation was re-proved. Exact source-route and local indexing repairs are recorded in the classical reading memorandum.

## Coverage and drafting gate

`audit/v2_outline_coverage.json` checks exact IDEA/result identifiers, literature/field aliases and every supplied primary page against the authored destinations. It checks serialization and coverage, not mathematical validity. The mathematical audit remains the detailed source records, finite incidence checks, referee-scope distinctions and subsequent first-section adequacy review. Section writing should start only after that shared gate and should preserve the explicit hypotheses and open-question labels above.

## Supplementary bounded concordance reading

The drafting-stage primary checks are recorded in READING/v2_concordance_classical_followup.md. They add literature rows V2-L14 (Gabai–Gay–Hartman–Krushkal–Powell) and V2-L15 (Orson–Powell–Randal-Williams), with field rows V2-F22 and V2-F23. V2-L14/F22 map to units C04, C05 and C09; V2-L15/F23 map to C07 and C09. The TSV carries these exact mappings. These bounded readings preserve the existing mathematical units and their hypotheses; they do not add a new theorem claim.
