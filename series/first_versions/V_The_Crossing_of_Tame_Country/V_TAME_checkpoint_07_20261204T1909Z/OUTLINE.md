# Book V: global mathematical outline

**Plan fixed after the complete primary reading and manuscript/source comparison; first-section writing and independent audit are the next gate.**

The five chapters retain the map’s subject progression. Within them the exposition follows mathematical prerequisites. The final chapter returns to the earlier drafts to test gluing, support detection and extension; it does not restate the complete final support theorems. All sections have one responsible primary reader. Classical proof checks can be supplied by another named reader and retain their actual scope.

The source records contain 1,257 distinct supplied primary pages. The 56 anchor relations refer to 18 distinct result identifiers; all are present. The following section index assigns every row of the five required records, followed by the detailed authored unit plans. Documentary pages with an explicit exclusion remain excluded and are listed at the end.

## Front. Scope and current findings

### The reach of the present reference work

Label: `sec:field-boundary`. Responsible reader: `root`.

**FIELD:** doi:10.1137/25M1807368 [row 14]; https://github.com/lsernau/grh-lean [row 17]; https://github.com/anthropics/formal-math/tree/main/vp-vnp [row 18]; https://github.com/openai/math [row 19]; hexagon:2610.00577;hexagon:2610.00572 [row 20]; https://github.com/1337isnot1337/solved-conjectures [row 21]; hexagon:2612.00240v1 [row 22]; https://github.com/google-deepmind/superhuman/tree/main/cohen_lenstra [row 23]; Project field-state smaller arithmetic and representation-theory developments [row 24].

**Unit The reach of the present reference work.**

**plan:** Place the supplied arithmetic, complexity, operator and period-image developments in their proper books without importing unexamined proofs. Explain precisely that no Book V theorem depends on them. Give current-data cutoff and separate theorem proof, source-reported checking, formalization report and independent editorial audit.

## V.1. Tame topology

### Admissible subsets and finite-valued functions

Label: `sec:tame-functions`. Responsible reader: `root`.

**READING:** 121: 004,005.

**IDEAS:** R-I01 [row 2].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Kaiser, T. (2026). The derivative of a constructible function is constructible. [row 4].

**FIELD:** doi:10.4153/S000843952610201X [row 13].

**Unit Admissible subsets and finite-valued functions.**

**plan:** Start from a Boolean subalgebra of P(X), prove its exact correspondence with finite-valued coefficient functions, and recover fibers by interpolation. State saturation over a domain and the failure over a general coefficient ring. Work the three-point and parity examples completely; distinguish the unrelated logarithmic meaning of constructible function.

### Closure, constructibility and finite complexity

Label: `sec:tame-structures`. Responsible reader: `root`.

**READING:** 121: 005,006,007,008,009,010; 120: 002.

**IDEAS:** R-I02 [row 3].

**RESULTS_CITED:** R:SA20:A.309 [row 35].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Coste, M. (1999). An introduction to o-minimal geometry. [row 3].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Closure, constructibility and finite complexity.**

**plan:** Define the closed lattice and constructible algebra; prove the dense-relative-interior lemma and topology reconstruction. Identify the missing lattice assumption in the preliminary wording. Give the point-in-line and finite-specialization examples, and explain why definable connectedness replaces ordinary connectedness over a noncomplete real closed field.

### Finite partitions and specialization

Label: `sec:cellular-partitions`. Responsible reader: `root`.

**READING:** 121: 011,012,013,014.

**IDEAS:** R-I03 [row 4].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Finite partitions and specialization.**

**plan:** Derive the finite T0 quotient and its open-map property from closure stability and distinct closures. Calculate every closed saturated set in the three-part interval. State carefully that cellular here neither means contractible nor gives a CW structure.

### Constructing the least adapted partition

Label: `sec:canonical-strata`. Responsible reader: `root`.

**READING:** 121: 015,016.

**IDEAS:** R-I04 [row 5].

**RESULTS_CITED:** V:PARTITIONS:1.1 [row 8].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Coste, M. (1999). An introduction to o-minimal geometry. [row 3]; Lipman, J. (2000). Equisingularity and simultaneous resolution of singularities. [row 5].

**FIELD:** hexagon:2611.00125v3 [row 2]; hexagon:2612.00409v1 [row 5].

**Unit Constructing the least adapted partition.**

**plan:** First reconstruct the boundary induction of 121, including the boundary traces added at the next stage. Then explain the stronger finite germ-test theorem through the dimension-decreasing witness and bounded Boolean iteration, with the connected and pure variants proved at their actual steps. Compare Lipman's pair-germ framework and Hua's completion without claiming priority for the elementary argument.

### What regularity sees

Label: `sec:regular-partitions`. Responsible reader: `root`.

**READING:** 121: 017,018.

**IDEAS:** R-I04 [row 5]; R-I05 [row 6].

**RESULTS_CITED:** V:PARTITIONS:1.2 [row 9]; V:PARTITIONS:5.1 [row 10]; V:PARTITIONS:5.2 [row 11]; V:PARTITIONS:6.1 [row 13]; V:PARTITIONS:6.2 [row 14]; V:PARTITIONS:6.3 [row 15].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Coste, M. (1999). An introduction to o-minimal geometry. [row 3]; Stasica, J. (2003). Smooth points of a semialgebraic set. [row 6]; Koike, S., & Shiota, M. (2007). Non-smooth points set of fibres of a semialgebraic mapping. [row 7]; Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8].

**FIELD:** hexagon:2612.00409v1 [row 5]; doi:10.5427/jsing.2023.26d [row 12].

**Unit What regularity sees.**

**plan:** Prove the embedded smooth and intrinsic PL corollaries from their precise inputs. Work the cusp, three-disk/sphere link, two-sheet weak-filtration and mixed-dimensional R³ examples. Show exactly why intrinsic regularity, smoothness in an embedding and equisingularity of the union have different tests.

### A current canonical construction from valued geometry

Label: `sec:risostrata`. Responsible reader: `root`.

**IDEAS:** R-I49 [row 50].

**RESULTS_CITED:** R:RISO:shadows [row 48].

**LITERATURE:** Bradley-Williams, D., & Halupczok, I. (2025). Riso-stratifications and a tree invariant. [row 30].

**FIELD:** doi:10.1007/s00029-025-01040-x [row 8].

**Unit A current canonical construction from valued geometry.**

**plan:** Define risometries and riso-trivial directions before the main statement. Explain the simultaneous definability induction using finite rigid cores and transverse fibers, then the shadow iteration and Whitney-b mechanism. Calculate the infinitesimal parabola; retain power boundedness and embedded-data limitations.

### Restriction and local admissibility

Label: `sec:tame-localization`. Responsible reader: `root`.

**READING:** 121: 019,020,021,022,023,024.

**IDEAS:** R-I06 [row 7].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Restriction and local admissibility.**

**plan:** Prove restriction to an admitted subset, give the explicit arbitrary-subset failure, and distinguish the local sheaf of subsets from a finite partition by local components. Prove the compact finite-subcover recovery with its basis hypothesis, and calculate the half-ray obstruction at the origin.

### Closed carrier systems

Label: `sec:local-partitions`. Responsible reader: `root`.

**READING:** 121: 048,049,050,051,052.

**IDEAS:** R-I11 [row 12].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Closed carrier systems.**

**plan:** Define locally finite closed constituents, intersection carriers and proper rare incidence. Calculate crossings of arcs and a nonlocally-finite accumulation. Relate the carrier system to the finite quotient already constructed, leaving ball-link conclusions to their own hypotheses.

### Mobility and the limits of cancellation

Label: `sec:equisingularity`. Responsible reader: `root`.

**READING:** 121: 026,027,028,030.

**IDEAS:** R-I07 [row 8].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Mobility and the limits of cancellation.**

**plan:** Define local product triviality and mobility. Prove the elementary product inequality, exhibit the Cantor failure of manifold mobility levels, and identify the unproved reverse cancellation assertion. Keep TOP, PL, analytic and algebraic categories separate throughout.

### Marked proper diagrams

Label: `sec:equisingular-partitions`. Responsible reader: `root`.

**READING:** 121: 031,032,033,034,035,036,037; 119: 153; 120: 025.

**IDEAS:** R-I08 [row 9].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Coste, M. (1999). An introduction to o-minimal geometry. [row 3]; Lipman, J. (2000). Equisingularity and simultaneous resolution of singularities. [row 5].

**Unit Marked proper diagrams.**

**plan:** Reconstruct the proposed privileged partition of a proper diagram and every added boundary mark in its induction. Explain Hardt triviality from the generic-fiber triangulation/finite spectral-cover proof idea. Distinguish the established finite base partition from the still stronger canonical simultaneous-triviality problem.

### Graphs and compact models

Label: `sec:tame-models`. Responsible reader: `root`.

**READING:** 121: 056,057,058,066; 120: 006,007,008,009.

**IDEAS:** R-I14 [row 15]; R-I18 [row 19].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Graphs and compact models.**

**plan:** Build composition from a fiber product and π13 image, tagged coproducts and graph recognition. Work the closed-graph/composition counterexample. Compare the all-compact model with the intended tame category and identify the missing recognition input.

### Faithfulness and graph descent

Label: `sec:tame-descent`. Responsible reader: `root`.

**READING:** 121: 002,054,059; 120: 009,012.

**IDEAS:** R-I12 [row 13].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Faithfulness and graph descent.**

**plan:** Use equalizers to prove faithfulness of conservative finite-limit compact-Hausdorff realization and the diagonal test for monomorphisms. Explain images and graph descent as additional axioms; compute a kernel-pair example. The constant-point functor separates left exactness from conservative realization.

### Recovering definability from coordinates

Label: `sec:coordinate-axioms`. Responsible reader: `root`.

**READING:** 121: 055,067,068,070,071,072; 120: 003,004,005,021,022,023,024.

**IDEAS:** R-I17 [row 18]; R-I19 [row 20].

**RESULTS_CITED:** R:SA20:A.301 [row 30]; R:SA20:A.302 [row 31]; R:SA20:A.305 [row 32]; R:SA20:A.306 [row 33]; R:SA20:A.308 [row 34].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Coste, M. (1999). An introduction to o-minimal geometry. [row 3]; van den Dries, L. (1998). Dense pairs of o-minimal structures. [row 32].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Recovering definability from coordinates.**

**plan:** Specify all arities and the full-field language, then prove projection/Boolean formula induction and the exact trace criterion. Compute Σti fi=1 for complements and F=(fi,fi gj) for collapse separation. Explain compact predicates/open core, dense-pair limitation, the omitted intersection axiom, and why different manuscript axiom lists must not be conflated.

### Closed gluing in coordinates

Label: `sec:tame-gluing`. Responsible reader: `root`.

**READING:** 121: 060,061,062,063,067,068,073; 120: 010,011,013,014,023,024.

**IDEAS:** R-I15 [row 16].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Closed gluing in coordinates.**

**plan:** Write both embeddings agreeing on Z and prove their images meet precisely on Z. Identify where extension and zero-locus separation enter. Compare the explicit compact construction with semialgebraic mapping-cylinder and finite definable pushout inputs, without silently inferring all quotients.

### Beyond a single compact model

Label: `sec:ind-tame-spaces`. Responsible reader: `root`.

**READING:** 121: 054,055; 120: 015,016,017,018,019,020.

**IDEAS:** R-I13 [row 14].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**FIELD:** Fields Institute, Gluing together definable sets [row 16].

**Unit Beyond a single compact model.**

**plan:** Construct the filtered model union and distinguish its final topology, locally admitted subsets and compact containment property. Calculate interval exhaustion and the Cantor counterexample. Treat the finite-cover versus arbitrary-cover issue in a form usable later for sites.

### Triangulation with prescribed data

Label: `sec:triangulation`. Responsible reader: `root`.

**READING:** 121: 065.

**IDEAS:** R-I16 [row 17].

**RESULTS_CITED:** V:PARTITIONS:5.3 [row 12].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Coste, M. (1999). An introduction to o-minimal geometry. [row 3]; Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8].

**FIELD:** hexagon:2612.00409v1 [row 5].

**Unit Triangulation with prescribed data.**

**plan:** Explain the conic face-compatibility step in marked triangulation. Work the square and round wall local homology, proving the failure of extending an arbitrary prescribed realization. Prove the positive PL-transition repair by extending boundary subdivisions simplex by simplex.

### Finite PL approximation and the topology one actually compares

Label: `sec:metric`. Responsible reader: `v2`.

**RESULTS_CITED:** E:VOL_IV_A_STRATIFIED:thm-metric-resolution [row 75]; E:VOL_IV_A_STRATIFIED:thm-metric-uniform [row 76]; E:VOL_IV_A_STRATIFIED:thm-metric-poly [row 77]; E:VOL_IV_A_STRATIFIED:thm-metric-tent [row 78]; E:VOL_IV_A_STRATIFIED:prop-metric-power [row 79]; E:VOL_IV_A_STRATIFIED:thm-metric-spatial [row 80]; E:VOL_IV_A_STRATIFIED:thm-metric-join [row 81]; E:VOL_IV_A_STRATIFIED:cor-metric-clock [row 82]; E:VOL_IV_A_STRATIFIED:thm-metric-formats [row 83]; E:VOL_IV_A_STRATIFIED:prop-metric-approximation [row 84]; E:VOL_IV_A_STRATIFIED:cor-metric-field [row 85].

**LITERATURE:** Barton, R., & Commelin, J. (2021). Model categories for o-minimal geometry. arXiv:2108.11952. [row 41]; Walsberg, E. (2015). On the topology of metric spaces definable in o-minimal expansions of fields. arXiv:1510.07291v2. [row 42]; May, J. P. (1967). Simplicial objects in algebraic topology. Van Nostrand Mathematical Studies11. D. Van Nostrand Company. [row 44]; Kocel-Cynk, B., Pawłucki, W., & Valette, A. (2014). A short geometric proof that Hausdorff limits are definable in any o-minimal structure. Advances in Geometry,14(1),49–58. DOI10.1515/advgeom-2013-0028. [row 45]; Kocel-Cynk, B., Pawłucki, W., & Valette, A. (2019). C^p-parametrization in o-minimal structures. Canadian Mathematical Bulletin,62(1),99–108. DOI10.4153/CMB-2018-030-x. [row 46].

**FIELD:** hexagon:2612.00405v1 [row 25]; arXiv:2608.14033 (Xiaoduo Wang) [row 29]; Barton–Commelin arXiv:2108.11952 [row 39]; Walsberg arXiv:1510.07291v2 [row 40]; May1967, Simplicial objects in algebraic topology [row 42]; Kocel-Cynk–Pawłucki–Valette2014, DOI10.1515/advgeom-2013-0028 [row 43]; Kocel-Cynk–Pawłucki–Valette2019, DOI10.4153/CMB-2018-030-x [row 44].

**Unit V2-M01.**

**result ids:** E:VOL_IV_A_STRATIFIED:prop-metric-approximation

**reader statement:** Prove the lower bound 1/(8m²) for an m-piece affine approximation of x² on [0,1], and explain why an endpoint-fixed definable isotopy can exist despite failure of infinitesimal PL approximation.

**proof plan:** Choose a longest affine interval of length at least 1/m. Its midpoint second difference for x² is half its squared length, whereas the error contributes at most four times the uniform error. Exhibit the isotopy separately.

**worked example:** For a positive infinitesimal ε, no standard finite m attains error ε. Nevertheless H_s(x)=(1−s)x²+sx is an endpoint-fixed semialgebraic isotopy through interval homeomorphisms.

**assumptions and status:** Every real closed field; a standard finite triangulation. Approximation failure is not failure of weak PL comparison.

**source locators:** IV_A metric Proposition 8.2; READING/v2_volume_manuscripts.md, metric; PL Example 8.1 is the later parameter analogue.

**field ids:** V2-F02

**bibliography keys:** V2Metric2026

**Unit V2-M02.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-spatial

**reader statement:** Factor a boundary-identity marked definable homeomorphism family U_p=s_p r_p⁻¹ so that both factors have a common spatial Lipschitz bound, retaining pointwise and setwise marks.

**proof plan:** Bound the number of monotonicity intervals on coordinate lines and compare variation by |V_f−V_g|≤2N‖f−g‖∞. Build mixed coordinate clocks from t+variation. Retain the evolving domain coordinate in the vector clock so that the first factor is controlled too.

**worked example:** In the identity family the vector (x,x) has raw clock 3t, hence normalization restores the identity. Work one coordinate through the two factors and verify the prescribed faces.

**assumptions and status:** Compact finite PL spatial polyhedron; normalized finite cubical model; continuous definable families. This is a spatial bound, prior to parameter regularization.

**source locators:** IV_A metric Theorem 3.1 and §3; the finite-variation construction is reconstructed directly in the volume proof, not attributed to the different KCPV coordinate-change proof.

**field ids:** V2-F02

**bibliography keys:** V2Metric2026

**Unit V2-M03.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-resolution

**reader statement:** For compact normalized definable P and F:P×Iⁿ→Iʳ with spatial bound K₀, construct finitely many tagged cubes I^D, D=dim P, mapping onto P with standard parameter bounds Cφ and C(1+K₀). State the compact-set Hausdorff version.

**proof plan:** Obtain generic gradient bounds by definable selection, uniform finiteness and a one-variable mean-value contradiction. Choose an almost maximal determinant basis including coordinate rows. Resolve the bounded finite witness graph with clocks, retain the parameter boundary, and induct on lower-dimensional remainders.

**worked example:** Explain why including the coordinate rows bounds all Cramer coefficients by 2, and why the conclusion permits K₀ to be an infinite field element while the prefactors are ordinary integers.

**assumptions and status:** Closed bounded definable data and fixed finite dimensions; the chart map is generally many-to-one. The 2026 dense-completion Hausdorff-limit lead is a recorded exclusion, not an input.

**source locators:** IV_A metric Theorem1.1 and §2; KCPV2014 Main Theorem and Proposition1 with their proof; KCPV2019 Lemma2.4,pp.102–103. Distinguish the classical bounded-source bijection from the compact closed-cube resolution and its standard constants.

**literature ids:** V2-L12;V2-L13

**field ids:** V2-F02;V2-F06;V2-F20;V2-F21

**bibliography keys:** V2Metric2026;V2KCPV2014;V2KCPV2019

**Unit V2-M04.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-uniform

**reader statement:** State uniform ordinary chart counts, dimensions, constants and finitely many chart formulas for fixed input formulas in a fixed complete o-minimal theory, valid in every model.

**proof plan:** Express each finite chart certificate first-order. Compactness supplies finitely many templates; pad chart numbers and dimensions, then choose the extra coefficients definably. Separate slicewise continuity from continuity of the template-selection parameter.

**worked example:** Compare one formula family with varying coefficients to an unrestricted succession of formulas of increasing complexity. Only the former has the stated uniform template list.

**assumptions and status:** Logical compactness gives existence, not an effective algorithm or a universal bound independent of formulas and theory.

**source locators:** IV_A metric Theorem 1.2 and uniformity proof; READING/v2_volume_manuscripts.md.

**field ids:** V2-F02

**bibliography keys:** V2Metric2026

**Unit V2-M05.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-join

**reader statement:** Resolve a compact definable surjection by a finite join with at most dim Y+1 slots, universally up to definable homotopy equivalence. Extend prescribed closed-boundary sections after enlargement, and isolate the additional Lipschitz hypothesis used for metric regularization.

**proof plan:** Induct on dimension using a section on an open stratum and the closure of its graph. Use full inverse-image double mapping cylinders and proper pushouts stable under every compact base change. Apply HEP and the join weights (t_i,t_i s_i); a weight at least 1/m gives the local estimate.

**worked example:** For a two-slot join, choose the heavier slot and derive the m(1+M₀)δ estimate. Explain why the resulting w is a homotopy inverse, not automatically a strict section of the original surjection.

**assumptions and status:** All topology is definable over the given real closed field. The metric clause is not inferred solely from the topological join statement.

**source locators:** IV_A metric Theorem 4.1; Barton–Commelin 6.17, 8.5–8.6, 9.28, 9.31 and supporting proofs; root Delfs–Knebusch mapping-cylinder check.

**literature ids:** V2-L08

**field ids:** V2-F02;V2-F16

**bibliography keys:** V2Metric2026;V2BartonCommelin2021

**Unit V2-M06.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-poly

**reader statement:** For a compact finite PL parameter pair (X,A), regularize a family already Hausdorff-Lipschitz on A by a Lipschitz selfmap g fixing A and homotopic to the identity rel A.

**proof plan:** Put the marked pair in coordinate-face form, extend the boundary map radially over each cell, and apply the relative cube result. Prove the three-segment cross-face estimate and glue finitely many cellwise bounds.

**worked example:** Work a square with its boundary marked: the radial formula agrees exactly on the boundary, whereas an arbitrary choice of a compact resolution does not supply that equality.

**assumptions and status:** The selfmap need not be injective. Constants may depend on the particular marked pair and may be field-valued in the relative clause.

**source locators:** IV_A metric Theorem 1.3 and §6; finite-join construction V2-M05.

**literature ids:** V2-L08

**field ids:** V2-F02

**bibliography keys:** V2Metric2026;V2BartonCommelin2021

**Unit V2-M07.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-metric-clock

**reader statement:** On an interval, choose an increasing Lipschitz homeomorphism fixing a prescribed finite set of times and making the family parameter-Lipschitz while retaining its original spatial coefficient.

**proof plan:** Extract monotone image intervals from compact charts by minimum-to-maximum segments. Subdivide at the prescribed times, select increasing restrictions, and glue their clocks.

**worked example:** Regularize √t+Lz while fixing t=1/2. Then place fixed times ε apart to show why the new parameter bound may grow like 1/ε.

**assumptions and status:** One-dimensional parameter order is essential; this statement does not extend to an arbitrary homeomorphic reparameterization of a square.

**source locators:** IV_A metric Corollary 6.1 and interval part of Theorem 1.3.

**field ids:** V2-F02

**bibliography keys:** V2Metric2026

**Unit V2-M08.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-tent

**reader statement:** Construct the based, nullhomotopic semialgebraic moving-tent family with uniform spatial bi-Lipschitz constants below 2. Prove that no homeomorphism of its parameter square makes the graph family Hausdorff-Lipschitz.

**proof plan:** Set r=‖p‖∞, θ=p/r and tent height r(1−r); shear a marked spatial coordinate by a tent times a boundary bump. Compare graph distance with angular displacement. A small parameter loop after any homeomorphism must wind through all angles, contradicting the Lipschitz diameter estimate.

**worked example:** Check slopes 7/8 to 9/8 and the angular bound by twelve times graph distance. Exhibit the noninjective radial collapse which does regularize the family.

**assumptions and status:** The obstruction also excludes the stated exact factorization by two forward parameter-Lipschitz families. It does not contradict finite resolutions or relative selfmap regularization.

**source locators:** IV_A metric Theorem 1.4 and §7; supplied targeted tent checks; current Hexagon reports a further Claude check, not independently read here.

**field ids:** V2-F02

**bibliography keys:** V2Metric2026

**Unit V2-M09.**

**result ids:** E:VOL_IV_A_STRATIFIED:prop-metric-power

**reader statement:** For the radial power m≥1 in the tent construction, prove the optimal Hölder exponent m/(m+1).

**proof plan:** Bound the difference by the smaller of a height term R^m and an angular term md+2d/R, then split at R=d^(1/(m+1)). For sharpness choose equal-radius parameters separated by one tent width.

**worked example:** With width w=R^m(1−R^m), the input distance is Rw and graph distance is at least w/12. Substitute and rule out every larger exponent.

**assumptions and status:** The exponents approach 1 without attaining a homeomorphic Lipschitz regularization. The sharpness family and constants are explicit.

**source locators:** IV_A metric Proposition 1.5 and its proof following the tent construction.

**field ids:** V2-F02

**bibliography keys:** V2Metric2026

**Unit V2-M10.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-metric-formats

**reader statement:** For each finite collection of definable formats of marked homeomorphisms, identify the resulting metric quotient with a Euclidean definable set and construct arbitrarily small strong local contractions with joint evaluation and inverse evaluation.

**proof plan:** Use compact graph trivializations to exclude an infinite definable metric-discrete subspace. Apply Walsberg’s all-field dichotomy, then contract a small open star in an affine triangulation; the affine model need not be locally closed.

**worked example:** Track a coefficient path through its graph, evaluation and inverse evaluation. Contrast a single finite format space with the unrestricted union of all formulas.

**assumptions and status:** Definable separability is the absence of an infinite definable discrete subspace, not ordinary countable separability. Walsberg’s local proof repairs are recorded explicitly.

**source locators:** IV_A metric Theorem 8.1; Walsberg Theorem 7.1, §7 through Lemma 7.24 and required §§2,5,6.

**literature ids:** V2-L09

**field ids:** V2-F02;V2-F17

**bibliography keys:** V2Metric2026;V2Walsberg2015

**Unit V2-M11.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-metric-field

**reader statement:** Prove that a same-language elementary extension induces a weak equivalence on full marked definable homeomorphism simplicial groups, and that countable languages admit countable weak models.

**proof plan:** Move each representative inside its own finite-format affine cell to base-field coefficients. For injectivity, express existence of one exact Moore filler by a first-order formula and transfer it. Use the simplicial-group cycle/boundary test, keeping exact faces.

**worked example:** Write a based k-cube representative and its one nullhomotopy filler; identify precisely which finite coefficient tuple and equations are transferred.

**assumptions and status:** The language and elementary embedding are fixed. No continuous global deformation of the entire unbounded format union is asserted.

**source locators:** IV_A metric Corollary 8.3; Walsberg finite-format step; May §17; Barton–Commelin comparison framework.

**literature ids:** V2-L08;V2-L09;V2-L11

**field ids:** V2-F02;V2-F16;V2-F17;V2-F19

**bibliography keys:** V2Metric2026;V2Walsberg2015;V2BartonCommelin2021;V2May1967

### Coefficient transfer for one-way PL diagrams

Label: `sec:pl`. Responsible reader: `v2`.

**RESULTS_CITED:** E:VOL_IV_A_STRATIFIED:thm-def-pl-comparison [row 68]; E:VOL_IV_A_STRATIFIED:prop-pl-coefficients [row 69]; E:VOL_IV_A_STRATIFIED:lem-standard-regularization [row 70]; E:VOL_IV_A_STRATIFIED:lem-marked-engulf [row 71]; E:VOL_IV_A_STRATIFIED:lem-def-prisms [row 72]; E:VOL_IV_A_STRATIFIED:prop-def-straighten [row 73]; E:VOL_IV_A_STRATIFIED:ex-pl-strip [row 74].

**LITERATURE:** Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8]; Rourke, C. P., & Sanderson, B. J. (1972). Introduction to piecewise-linear topology. Springer. [row 35]; Hamstrom, M.-E. (1974). Homotopy in homeomorphism spaces, TOP and PL. Bulletin AMS80(2),207–230. DOI10.1090/S0002-9904-1974-13433-6. [row 38]; Barton, R., & Commelin, J. (2021). Model categories for o-minimal geometry. arXiv:2108.11952. [row 41]; Walsberg, E. (2015). On the topology of metric spaces definable in o-minimal expansions of fields. arXiv:1510.07291v2. [row 42]; Mnëv, N. E. (2007). Combinatorial fiber bundles and fragmentation of a fiberwise PL homeomorphism. Journal of Mathematical Sciences,147(6),7155–7217. DOI10.1007/s10958-007-0537-z. [row 43]; May, J. P. (1967). Simplicial objects in algebraic topology. Van Nostrand Mathematical Studies11. D. Van Nostrand Company. [row 44].

**FIELD:** hexagon:2612.00405v1 [row 25]; hexagon:2612.00406v1 [row 26]; Hamstrom1974, DOI10.1090/S0002-9904-1974-13433-6 [row 36]; Barton–Commelin arXiv:2108.11952 [row 39]; Mnëv, DOI10.1007/s10958-007-0537-z; arXiv:0708.4039v3 [row 41]; May1967, Simplicial objects in algebraic topology [row 42].

**Unit V2-P01.**

**result ids:** E:VOL_IV_A_STRATIFIED:prop-pl-coefficients

**reader statement:** Prove coefficient-extension invariance of finite marked PL homeomorphism simplicial groups using simultaneous subdivisions with the correct diagram hypothesis.

**proof plan:** Treat domain, range and base as separate copies in a one-way tree. Encode finite affine incidence data and transfer it by quantifier elimination. Use the same base conjugacy for both copies and finish with relative coning.

**worked example:** Triangulate a map followed by a projection. Explain why allowing a directed loop or identifying the domain/range copies prematurely invalidates the simultaneous-subdivision argument.

**assumptions and status:** Rourke–Sanderson’s one-way tree condition matters unless every arrow is injective. Shiota’s finite field-transfer lemma is not a theorem about arbitrary cyclic diagrams.

**source locators:** IV_A PL Proposition 3.1; Shiota Lemmas 1.1–1.2; Rourke–Sanderson 2.12–2.17 and counterexamples pp.19–20.

**literature ids:** V2-L01;V2-L02

**field ids:** V2-F03

**bibliography keys:** V2PL2026;V2Shiota2010;V2RourkeSanderson1972

**Unit V2-P02.**

**result ids:** E:VOL_IV_A_STRATIFIED:lem-standard-regularization

**reader statement:** Obtain standard forward parameter-Lipschitz bounds for both factors of U=sr⁻¹ after a parameter selfmap fixing the prescribed PL boundary.

**proof plan:** Compress raw clock heights by the explicit piecewise-affine normalization T(d′,v), with slopes between 1/D and 1, chosen to preserve the identity raw clock 3t. Then use compact metric charts and finite joins.

**worked example:** Compute the two height regimes d′≤3 and d′≥3 and check their agreement. Show the identity family keeps its literal PL boundary values.

**assumptions and status:** A homotopic selfmap suffices; requiring a homeomorphism would contradict V2-M08. The standard-bound assertion is stronger than an unspecified field-valued bound.

**source locators:** IV_A PL Lemma 4.1; IV_A metric Theorems 1.1,3.1,4.1.

**field ids:** V2-F02;V2-F03

**bibliography keys:** V2PL2026;V2Metric2026

**Unit V2-P03.**

**result ids:** E:VOL_IV_A_STRATIFIED:lem-marked-engulf

**reader statement:** Enclose sufficiently small finite collections of closed stars in compatible disjoint marked PL balls, with strict nesting when the star collection grows properly.

**proof plan:** Double the spatial manifold and mark its boundary/seams by coordinate hyperplanes. Choose reverse finite scales, merge touching hulls in at most N−1 stages, and transfer finite configurations from real algebraic coefficients.

**worked example:** Use two touching supports to show why assigning one disjoint ball to each support fails, then build their merged enclosure and the strictly larger enclosure required on a higher parameter face.

**assumptions and status:** The enclosure is for a bounded collection, with all marks retained. The source’s partial statement-only test and its later source-exposed proof audit have different scopes.

**source locators:** IV_A PL Lemma 5.1 and its independent marked-ball report; READING/v2_volume_manuscripts.md; CHECK_EVENTS.

**literature ids:** V2-L10

**field ids:** V2-F03;V2-F18

**bibliography keys:** V2PL2026;V2Mnev2007

**Unit V2-P04.**

**result ids:** E:VOL_IV_A_STRATIFIED:lem-def-prisms

**reader statement:** Deform a standard parameter-Lipschitz family so that inverse images of a finite marked ball-cell system are constant over each parameter simplex.

**proof plan:** Define Hudson functions on a fine grid, then the R and A cutoff functions. Solve the contraction equation by definable minimum arguments rather than an infinite iteration. Confine active bands to a bounded number of stars and use strict nesting along faces.

**worked example:** Write the inverse of the one-band modification explicitly. At the final band check that the source cell remains exactly constant over the selected parameter simplex.

**assumptions and status:** Overlapping supports in different parameter directions require merged nested balls. Mnëv supplies the fragmentation mechanism; the definable-family prism geometry is checked in the volume proof.

**source locators:** IV_A PL Lemma 6.1; Mnëv Hudson functions and fragmentation passages; marked enclosures V2-P03.

**literature ids:** V2-L10

**field ids:** V2-F03;V2-F18

**bibliography keys:** V2PL2026;V2Mnev2007

**Unit V2-P05.**

**result ids:** E:VOL_IV_A_STRATIFIED:prop-def-straighten

**reader statement:** Straighten a based family to a jointly PL family through based families. For a general PL boundary, construct a PL filling with exactly the original boundary.

**proof plan:** Apply Shiota with a constant scalar and finitely many marked source cells, not by simultaneously triangulating an arbitrary vector projection. Cone matching product cells over common base barycentres. Restore general boundary values by a reversed PL boundary-track collar.

**worked example:** Follow one product cell from its marked source subdivision to the common-base cone, and verify exact boundary equality after the collar insertion.

**assumptions and status:** The general-boundary conclusion is an exact filling assertion; the proof does not assert a homotopy fixed on every prescribed nonconstant PL boundary throughout.

**source locators:** IV_A PL Proposition 7.1; Shiota Theorems 2.1–2.2, especially the relative and uniqueness clauses.

**literature ids:** V2-L01;V2-L02;V2-L10

**field ids:** V2-F03;V2-F18

**bibliography keys:** V2PL2026;V2Shiota2010;V2RourkeSanderson1972;V2Mnev2007

**Unit V2-P06.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-def-pl-comparison

**reader statement:** Conclude the weak equivalence from jointly PL to continuous definable marked concordances of a compact finite PL manifold over every o-minimal real closed field; include coefficient extension.

**proof plan:** Use based representatives for surjectivity on homotopy groups and exact PL-boundary fillers for injectivity. Translate the finite cube constructions into simplicial cycles and boundaries, and include boundary-side marks and disconnected components.

**worked example:** Carry one based loop through spatial factorization, standard regularization, prisms and coning, then show how a definable nullhomotopy supplies an exact PL filler.

**assumptions and status:** This does not compare the unrestricted topological homeomorphism group over an arbitrary field. Supplied early blind work reached only part of the full statement; later full readings were source-exposed.

**source locators:** IV_A PL Theorem 1.1; its full referee/revision reports; May §17; V2-P01–P05.

**literature ids:** V2-L01;V2-L02;V2-L11

**field ids:** V2-F03;V2-F19

**bibliography keys:** V2PL2026;V2May1967;V2Shiota2010;V2RourkeSanderson1972

**Unit V2-P07.**

**result ids:** E:VOL_IV_A_STRATIFIED:ex-pl-strip

**reader statement:** Construct a based nullhomotopic semialgebraic family of interval homeomorphisms on a parameter triangle with oscillation at least 1/16 on a simplex of every finite linear triangulation.

**proof plan:** Use the strip a=clamp((v−u²)/ε) and a boundary bump b. For an N-simplex triangulation choose N+1 points on v=u²+ε/2. Two share a simplex; their midpoint is above the strip by their squared horizontal separation divided by four.

**worked example:** At x=1/2 compute the endpoint values a=1/2, midpoint value a=1, and b=1, giving difference 1/16; verify derivative at least 1/2 and zero boundary amplitude.

**assumptions and status:** ε is positive infinitesimal; N is a standard finite integer. The conclusion concerns subdivisions of the original parameter triangle, and motivates the parameter change in V2-P02.

**source locators:** IV_A PL Example 8.1; supplied exact example check; current public Claude report is attributed separately.

**field ids:** V2-F03

**bibliography keys:** V2PL2026

### The choices retained by a collar

Label: `sec:collar-spaces`. Responsible reader: `root`.

**READING:** 119: 148,150.

**IDEAS:** R-I20 [row 21].

**RESULTS_CITED:** E:RESEARCH_SA20:A.106 [row 4]; V:COLLARS:1.1 [row 16].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8]; Armstrong, M. A. (1970). Collars and concordances of topological manifolds. [row 9]; Burghelea, D., & Lashof, R. (1974). The homotopy type of the space of diffeomorphisms. II. [row 19]; Courte, S., & Porcelli, N. (2025). On the parametrised Whitehead torsion of families of nearby Lagrangian submanifolds. [row 22].

**FIELD:** hexagon:2612.00413v1 [row 6].

**Unit The choices retained by a collar.**

**plan:** Define parametrized and unparametrized extendible collars and their finite parameter families. Give the explicit inserted-strip homotopy, inverse and relative compatibility. Identify the pseudoisotopy quotient and calculate a nonzero torus class from the classical coefficient group.

### Collapse and cone automorphisms

Label: `sec:cone-germs`. Responsible reader: `root`.

**READING:** 119: 149.

**IDEAS:** R-I21 [row 22].

**RESULTS_CITED:** E:RESEARCH_SA20:A.104 [row 3]; E:RESEARCH_SA20:A.111 [row 5]; V:COLLARS:1.2 [row 17].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Kuiper, N. H., & Lashof, R. K. (1966). Microbundles and bundles. II. Semisimplicial theory. [row 21].

**FIELD:** hexagon:2612.00413v1 [row 6].

**Unit Collapse and cone automorphisms.**

**plan:** Define base-fixed, base-setwise and vertex-fixed groups. Write radial compression, evaluation and its coning section. Derive the cylinder-collapse and inner-cone homotopy fibers; explain the actual rank-increasing germ map using Kuiper–Lashof rather than merely an abstract equivalence.

### Continuous families of outer faces

Label: `sec:collar-topology`. Responsible reader: `root`.

**IDEAS:** R-I23 [row 24].

**RESULTS_CITED:** V:COLLARS:5.1 [row 18]; V:COLLARS:5.2 [row 19].

**LITERATURE:** Edwards, R. D., & Kirby, R. C. (1971). Deformations of spaces of imbeddings. [row 10]; Chapman, T. A., & Ferry, S. (1979). Approximating homotopy equivalences by homeomorphisms. [row 11]; Chernavskii, A. V. (1969). Topological embeddings of manifolds. Doklady Akademii Nauk SSSR, 187(6), 1247–1250. [row 65].

**FIELD:** hexagon:2612.00413v1 [row 6].

**Unit Continuous families of outer faces.**

**plan:** State the real compact-open face theorem with its dimension/local-flatness hypotheses. Explain complete regularity, Chapman–Ferry bundle recognition and Edwards–Kirby local contractions. Work the polygonal hairpin and both escape arcs to show why Hausdorff convergence is weaker.

### A mapping cylinder and its markings

Label: `sec:tubular-collapse`. Responsible reader: `root`.

**READING:** 119: 151.

**IDEAS:** R-I22 [row 23].

**RESULTS_CITED:** V:COLLARS:5.3 [row 20]; V:COLLARS:6.1 [row 21]; V:COLLARS:6.2 [row 22]; V:COLLARS:6.3 [row 23].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8]; Delfs, H., & Knebusch, M. (1984). Separation, retractions and homotopy extension in semialgebraic spaces. [row 12].

**FIELD:** hexagon:2612.00413v1 [row 6].

**Unit A mapping cylinder and its markings.**

**plan:** Derive the scalar-triangulation radial formulas and the closed quotient model, including empty zero set and constant-zero cases. Explain the older barycentric retraction construction. Calculate the square cubic-map obstruction, full-bundle repair and disk/segment winding obstruction.

### Arbitrary bottom fibers

Label: `sec:collapse-automorphisms`. Responsible reader: `root`.

**IDEAS:** R-I24 [row 25].

**RESULTS_CITED:** V:COLLARS:7.1 [row 24]; V:COLLARS:7.2 [row 25]; V:COLLARS:7.3 [row 26].

**LITERATURE:** Edwards, R. D., & Kirby, R. C. (1971). Deformations of spaces of imbeddings. [row 10]; Siebenmann, L. C. (1972). Approximating cellular maps by homeomorphisms. [row 13].

**FIELD:** hexagon:2612.00413v1 [row 6].

**Unit Arbitrary bottom fibers.**

**plan:** Prove the neighborhood criterion for cell-like fibers and definable contractibility. Follow the approximation theorem's boundary/dimension clauses, normalize the top, and give the dyadic path construction proving the component isomorphism. Compute finite-fiber reduction and an explicit monotone circle collapse.

### Stable components and the dimension-five boundary

Label: `sec:pseudoisotopy-stability`. Responsible reader: `root`.

**IDEAS:** R-I25 [row 26].

**RESULTS_CITED:** V:COLLARS:8.1 [row 27]; V:COLLARS:8.2 [row 28].

**LITERATURE:** Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8]; Hatcher, A. E., & Wagoner, J. B. (1973). Pseudo-isotopies of compact manifolds. [row 14]; Igusa, K. (1984). What happens to Hatcher and Wagoner's formula for π0 C(M) when the first Postnikov invariant of M is nontrivial? [row 15]; Jahren, B. (2010). Pseudoisotopies and the Bökstedt trace. [row 16]; Hatcher, A. E. (1978). Concordance spaces, higher simple-homotopy theory, and applications. [row 17]; Waldhausen, F., Jahren, B., & Rognes, J. (2013). Spaces of PL manifolds and categories of simple maps. [row 18]; Burghelea, D., & Lashof, R. (1974). The homotopy type of the space of diffeomorphisms. II. [row 19]; Kirby, R. C., & Siebenmann, L. C. (1977). Foundational essays on topological manifolds, smoothings, and triangulations. [row 20]; Courte, S., & Porcelli, N. (2025). On the parametrised Whitehead torsion of families of nearby Lagrangian submanifolds. [row 22]; Galvin, D., & Nonino, I. (2025). Pseudo-isotopy versus isotopy for homeomorphisms of 4-manifolds. [row 23]; Igusa, K. (2021). Second obstruction to pseudoisotopy in dimension3. [row 33].

**FIELD:** hexagon:2612.00413v1 [row 6]; doi:10.1007/s00209-026-04025-4 [row 11].

**Unit Stable components and the dimension-five boundary.**

**plan:** Define the PL Whitehead assembly cofiber and full corrected obstruction sequence. Explain marked handle/lens realization, positive bending, local compatible smoothing, the three-handle stage and disjunction with r=2,k=0. Separate the dimension-six isomorphism from dimension-five surjectivity and retain the unknown kernel.

### Cycles representing the obstruction

Label: `sec:stable-cycles`. Responsible reader: `root`.

**IDEAS:** R-I26 [row 27].

**RESULTS_CITED:** V:COLLARS:8.3 [row 29].

**LITERATURE:** Waldhausen, F., Jahren, B., & Rognes, J. (2013). Spaces of PL manifolds and categories of simple maps. [row 18]; Gritschacher, S. (2026). Acyclicity in the group-completion theorem. [row 24].

**FIELD:** hexagon:2612.00413v1 [row 6]; arXiv:1709.02036v2 [row 10].

**Unit Cycles representing the obstruction.**

**plan:** Define both stabilization telescopes and their universal abelian covers. Explain why acyclic group completion applies and how Hurewicz gives the exact two-cycle quotient. Work an elementary cycle/boundary computation and distinguish countability from an algorithm deciding equality.

### A Casson–Sullivan class with the upper end free

Label: `sec:concordances`. Responsible reader: `v2`.

**RESULTS_CITED:** E:VOL_IV_A_STRATIFIED:thm-free-top-casson [row 57]; E:VOL_IV_A_STRATIFIED:thm-pseudoisotopy-three-sphere [row 58]; E:VOL_IV_A_STRATIFIED:cor-three-supported-casson [row 59]; E:VOL_IV_A_STRATIFIED:cor-three-infinite-rank [row 60]; E:VOL_IV_A_STRATIFIED:thm-sphere-finite-rank [row 61]; E:VOL_IV_A_STRATIFIED:cor-odd-projective-germs [row 62]; E:VOL_IV_A_STRATIFIED:thm-four-relative-casson [row 63]; E:VOL_IV_A_STRATIFIED:cor-four-trace-fibre [row 64]; E:VOL_IV_A_STRATIFIED:cor-four-supported-traces [row 65]; E:VOL_IV_A_STRATIFIED:cor-four-torus-traces [row 66]; E:VOL_IV_A_STRATIFIED:cor-aspherical-four-traces [row 67].

**LITERATURE:** Galvin, D. A. P. (2026). The Casson–Sullivan invariant for homeomorphisms of 4-manifolds. Compositio Mathematica162(11),2496–2544. DOI10.1017/S0010437X26103510. [row 37]; Hamstrom, M.-E. (1974). Homotopy in homeomorphism spaces, TOP and PL. Bulletin AMS80(2),207–230. DOI10.1090/S0002-9904-1974-13433-6. [row 38]; Ranicki, A. A. (1992). Algebraic L-theory and topological manifolds. Cambridge Tracts102. Author corrected text28January2018. [row 39]; Hambleton, I., Milgram, R. J., Taylor, L., & Williams, B. (1988). Surgery with finite fundamental group. Proceedings LMSs3-56(2),349–379. DOI10.1112/plms/s3-56.2.349. [row 40]; Gabai, D., Gay, D. T., Hartman, D., Krushkal, V., & Powell, M. (2026). Pseudo-isotopies of simply connected 4-manifolds. Forum of Mathematics, Pi, 14, e9. DOI 10.1017/fmp.2026.10026. [row 47]; Orson, P., Powell, M., & Randal-Williams, O. (2026). Smoothing topological pseudo-isotopies of 4-manifolds. arXiv:2507.16984v2; accepted for Journal für die reine und angewandte Mathematik,31October2026. [row 48].

**FIELD:** hexagon:2612.00407v1 [row 27]; Galvin, DOI10.1017/S0010437X26103510 [row 35]; Hamstrom1974, DOI10.1090/S0002-9904-1974-13433-6 [row 36]; Ranicki1992, corrected author text2018 [row 37]; Hambleton–Milgram–Taylor–Williams1988 [row 38]; Gabai–Gay–Hartman–Krushkal–Powell, DOI10.1017/fmp.2026.10026 [row 45]; Orson–Powell–Randal-Williams, arXiv2507.16984v2 / author manuscript [row 46].

**Unit V2-C01.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-free-top-casson

**reader statement:** For closed connected PL3 B define c_B:π₀P_TOP(B)→H²(B;F₂), natural and zero on the PL image. Prove surjectivity for oriented finite fundamental group and vanishing for T³.

**proof plan:** Normalize the moving top by a path to a PL endpoint, use joint PL normalization of loop traces, and derive independence/additivity from the relative class composition formula. Use Galvin’s relative realization with the finite-periodic group input; for T³ use deck correction and relative torus rigidity.

**worked example:** For S³/Q₈ compute dim H²(−;F₂)=2, hence a four-element quotient detected by c_B. Contrast T³, whose cohomology target is nonzero but invariant vanishes.

**assumptions and status:** The finite-group algebraic source is a named dependency: its exact theorem and periodic-group consequence were read, not its entire detection proof. Moving-end descent is the volume argument, not attributed to Galvin.

**source locators:** IV_A Casson Theorem 1.1, §§2–3,6; Galvin §§2.1–2.4,4.1–4.4; Hamstrom 3.1.2 and normalization antecedents; HMTW pp.349–353; Ranicki 18.5,24.16.

**literature ids:** V2-L04;V2-L05;V2-L06;V2-L07

**field ids:** V2-F04;V2-F12;V2-F13;V2-F14;V2-F15

**bibliography keys:** V2Casson2026;V2Galvin2026;V2Hamstrom1974;V2Ranicki1992;V2HMTW1988;V2Waldhausen1968

**Unit V2-C02.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-three-supported-casson

**reader statement:** Show that collared punctured finite-fundamental-group summands W_i support the Poincaré-dual images of j_*H₁(W_i;F₂) in the moving-end invariant.

**proof plan:** Compress the relative representatives into the collars, extend by the identity, and identify the cohomology image by excision and duality.

**worked example:** On a connected sum with a punctured S³/Q₈ summand, trace its two independent mod-2 one-cycles into the ambient manifold and compute the supported subspace.

**assumptions and status:** The result gives the stated supported image; it is not a complete computation of the concordance group or of all classes from infinite-group summands.

**source locators:** IV_A Casson Corollary 4.1; relative realization of V2-C01.

**literature ids:** V2-L04

**field ids:** V2-F04

**bibliography keys:** V2Casson2026;V2Galvin2026

**Unit V2-C03.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-three-infinite-rank

**reader statement:** For compact connected oriented PL3 B with infinite fundamental group, exhibit a countably generated free abelian subgroup of side-fixed PL concordance components surviving release of both ends to TOP.

**proof plan:** Transfer the cited smooth detection theorem through the appropriate relative PL smoothing comparison. Place representatives at disjoint heights to obtain commuting components; use rational independence to prove the integral subgroup is free.

**worked example:** For a manifold with infinite π₁, distinguish the detected infinite-rank subgroup from its finite-dimensional mod-2 Casson–Sullivan target.

**assumptions and status:** This is a classical detection input plus a comparison consequence. It makes no claim that the whole component group is free abelian.

**source locators:** IV_A Casson Corollary 5.1; Lin–Xie–Zhang Theorems C/D and Burghelea–Lashof I, root-owned source checks.

**field ids:** V2-F04

**bibliography keys:** V2Casson2026;V2LinXieZhang2026;V2BurgheleaLashofI1974

**Unit V2-C04.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-sphere-finite-rank

**reader statement:** For n≥2 identify P_TOP(Sⁿ) with the homotopy fibre of Y_n→Y_{n+1}, where Y_k=hofib(BO_k→BTOP_k); derive the stated vanishing through degree three for S⁴ in PL and TOP.

**proof plan:** Use joint germ extension to identify annular fibres, contract the global germ kernel by dilation, and prove that the cone/germ arrow is stabilization by translating along the unit ray and a chart homotopy. Apply precisely the available rank-four/rank-five connectivity bounds.

**worked example:** Write the radial chart (u,t)↦(hu,t) and track the stabilization arrow, then display the relevant segment of the fibre long exact sequence for n=4.

**assumptions and status:** A stable TOP/O computation alone does not determine the finite-rank result. The corrected four-dimensional smoothing input must be cited with its range.

**source locators:** IV_A Casson Theorem 7.1; root Edwards–Kirby/Kuiper–Lashof/Burghelea–Lashof checks; corrected 4D and rank5 sources cited there.

**literature ids:** V2-L14

**field ids:** V2-F04;V2-F22

**bibliography keys:** V2Casson2026;V2EdwardsKirby1971;V2KuiperLashofI1966;V2KuiperLashofII1966;V2BurgheleaLashofII1974;V2GGHKP2026;V2OPRW2026;V2FreedmanQuinn1990

**Unit V2-C05.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-pseudoisotopy-three-sphere

**reader statement:** Compute π_iP_PL(S³)=0 for i≤2, while π₀P_TOP(S³)=π₁P_TOP(S³)=0 and π₂P_TOP(S³)=F₂.

**proof plan:** Identify the annular fibre with the loop of the rank-four smoothing fibre using common compact-parameter germ neighborhoods. Combine the corrected rank-four connectivity with π₃(TOP/O)=F₂ and the PL comparison range.

**worked example:** Write the exact-sequence degrees explicitly so that the nonzero F₂ occurs in π₂ of the concordance space, not in its components.

**assumptions and status:** Use joint families, not a topology on individual germs without common neighborhoods. The supplied computation and reported later review do not replace the cited classical inputs.

**source locators:** IV_A Casson Theorem 1.2, sphere proof; Hamstrom joint-PL framework; root germ-extension checks.

**literature ids:** V2-L05;V2-L14

**field ids:** V2-F04;V2-F13;V2-F22

**bibliography keys:** V2Casson2026;V2Hamstrom1974;V2EdwardsKirby1971;V2Hatcher1983;V2GGHKP2026;V2BurgheleaLashofII1974;V2FreedmanQuinn1990

**Unit V2-C06.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-odd-projective-germs

**reader statement:** Identify π₀P_TOP(RP³) with the kernel of π₁ of the odd joint-germ group mapping to π₁ of the ordinary joint-germ group. Prove it is abelian and has a quotient F₂.

**proof plan:** Lift annuli to the antipodal cover; extend germs only over the free punctured shell. Compare the odd and ordinary fibrations and use the spherical space-form automorphism input.

**worked example:** Draw the exact sequence and distinguish the kernel’s F₂ quotient from an equality of the whole kernel with F₂.

**assumptions and status:** No equivariant extension is asserted across the fixed origin. The result is a kernel description and quotient statement, not a full group classification.

**source locators:** IV_A Casson Corollary 8.1; cited odd-space-form and isotopy inputs; Hamstrom joint-family conventions.

**literature ids:** V2-L05

**field ids:** V2-F04

**bibliography keys:** V2Casson2026;V2Hamstrom1974;V2BamlerKleiner2019;V2Cerf1961

**Unit V2-C07.**

**result ids:** E:VOL_IV_A_STRATIFIED:thm-four-relative-casson

**reader statement:** For closed PL4 B construct FH≃Map(B,K(F₂,1))→FP→FA. For eligible moving-end components define λ in H²(B;F₂)/J_B with kernel the PL image; state the assembly-dependent realization of the Bockstein kernel.

**proof plan:** Use the orbit of relative PL structures on B×R, normalize the upper end, and divide by traces of paths from identity to a PL endpoint. Separate this subgroup from traces of ordinary based loops. Apply block realization only under the stated quadratic assembly condition.

**worked example:** Compute the Bockstein obstruction for a chosen class and explain why absence of 2-torsion in H₁ removes that part of the restriction.

**assumptions and status:** Eligibility and the assembly hypothesis are indispensable. J_B includes paths ending at other PL components; computing ordinary loop traces alone does not compute J_B.

**source locators:** IV_A Casson Theorem 9.1; Galvin relative realization; root Kirby–Siebenmann structure-space check.

**literature ids:** V2-L04;V2-L15

**field ids:** V2-F04;V2-F12;V2-F23

**bibliography keys:** V2Casson2026;V2Galvin2026;V2KirbySiebenmann1977;V2OPRW2026

**Unit V2-C08.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-four-trace-fibre

**reader statement:** Lift the component obstruction to β:FA→Map(B,K(F₂,2)) and identify FP with hofib₀β.

**proof plan:** Represent relative structures on the open five-manifold by the orbit model. Factor a lifted path through its literal trace cylinder and a relative structure path, track the endpoint PL condition, and contract the residual free-end PL lift space.

**worked example:** Write D_s(x,t)=(γ_{s v(t)}(x),t) and the equality of pulled-back structures at s=1. Use it to identify a point of the homotopy fibre, not merely a vanishing cohomology class.

**assumptions and status:** The path-lifting ambiguity is treated as a contractible space. A component-level quotient argument by itself would be insufficient.

**source locators:** IV_A Casson Corollary 9.2 and the path-factorization proof.

**field ids:** V2-F04

**bibliography keys:** V2Casson2026;V2KirbySiebenmann1977

**Unit V2-C09.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-four-supported-traces

**reader statement:** For a collared simply connected codimension-zero W⊂B, realize the trace classes PD(j_*H₂(W;F₂)) by ordinary TOP automorphism loops. A surjective j_* kills the eligible quotient obstruction.

**proof plan:** Realize a relative block class on W, use the simply connected free-top isotopy theorem to obtain an upper-end loop, identify its trace with the relative class, and extend through the collar by identity.

**worked example:** For B=C#k(S¹×S³), use a punctured simply connected C and compute when its H₂ maps onto the ambient H₂.

**assumptions and status:** The simply connected hypothesis is used in the isotopy step. This is a supported trace construction, not a general classification of automorphism loops.

**source locators:** IV_A Casson Corollary 9.3; Galvin relative block realization; Gabai–Gay–Hartman–Krushkal–Powell Theorem 1.5 as cited.

**literature ids:** V2-L04;V2-L14;V2-L15

**field ids:** V2-F04;V2-F12;V2-F22;V2-F23

**bibliography keys:** V2Casson2026;V2Galvin2026;V2GGHKP2026;V2OPRW2026

**Unit V2-C10.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-four-torus-traces

**reader statement:** Show ordinary based TOP automorphism loops of T⁴ have zero trace. Compute the two-end PL→TOP comparison: onto on π₀ and π₁ with kernels F₂⁴ and F₂, and isomorphisms in higher degrees.

**proof plan:** Lift torus cylinders to the universal cover, correct the deck translation, and apply relative topological rigidity in total dimension at least five. Kill the relevant low orbit maps and read the fibre exact sequence.

**worked example:** Calculate H¹(T⁴;F₂)=F₂⁴ and H⁰(T⁴;F₂)=F₂, then place them in the two different exact-sequence degrees.

**assumptions and status:** Vanishing of ordinary loop traces does not establish that all paths from identity to other PL components have zero trace.

**source locators:** IV_A Casson Corollary 9.4; Ranicki Theorems 18.5 and 24.16 with the total-dimension condition.

**literature ids:** V2-L06

**field ids:** V2-F04;V2-F14

**bibliography keys:** V2Casson2026;V2Ranicki1992

**Unit V2-C11.**

**result ids:** E:VOL_IV_A_STRATIFIED:cor-aspherical-four-traces

**reader statement:** For closed oriented aspherical PL4 B with Wh(π)=0, separate the conclusions from injective A₇, from adding injective A₈, and from injective A₆,A₇ plus central elements evaluable by based PL loops.

**proof plan:** Kill only the relevant normal-invariant degree by assembly injectivity. Handle higher parameters equivariantly; in degree zero perform the central deck correction using an actual PL loop. Read the resulting kernels H¹ and H⁰ and the higher isomorphisms.

**worked example:** Make a hypothesis-to-conclusion table: A₇ gives the component kernel; A₈ adds the π₁ and higher comparison; A₆ and the evaluation condition give component surjectivity and zero ordinary-loop traces.

**assumptions and status:** Do not replace injectivity of specific assembly maps by an unqualified asphericity assertion or identify the normal-invariant calculation with the whole structure set.

**source locators:** IV_A Casson Corollary 9.5; Ranicki connective assembly framework.

**literature ids:** V2-L06

**field ids:** V2-F04;V2-F14

**bibliography keys:** V2Casson2026;V2Ranicki1992

### The low-dimensional frontier

Label: `sec:low-dimensional-concordance`. Responsible reader: `root`.

**IDEAS:** R-I50 [row 51].

**RESULTS_CITED:** R:LIN:AB [row 49]; R:LIN:CD [row 50].

**LITERATURE:** Lin, J., Xie, Y., & Zhang, B. (2026). Pseudo-isotopies of 3-manifolds with infinite fundamental groups. [row 31].

**FIELD:** arXiv:2602.09454v1 [row 7].

**Unit The low-dimensional frontier.**

**plan:** State Lin–Xie–Zhang A–D and their separate targets. Explain the embedding-space action, Dax/barbell invariant, irreducible cover cases and free-product coefficient detection. Work one nonzero coefficient obstruction, record the local proof repairs, and make clear why this does not assert injectivity of every smooth-to-TOP comparison.

## V.2. Jordan, immersions and pseudolines

### Three arcs, their Jordan cycles and the regions between them

Label: `sec:jordan`. Responsible reader: `v2`.

**READING:** 71: 003,011,014,017,019.

**IDEAS:** V2-71-THETA [row 54]; V2-71-BRAID [row 59].

**FIELD:** arXiv:2604.26812, A proof of Jordan curve theorem based on the sweepline algorithm for trapezoidal decomposition of a polygon [row 34].

**Unit V2-J01.**

**idea ids:** V2-71-THETA

**reader statement:** Define the theta configuration of three simple arcs with common endpoints and disjoint interiors. Identify its three pairwise Jordan cycles and the complementary regions with consistent side labels.

**proof plan:** Choose one cycle as the reference separation, locate the third arc in one complementary component, and split that component. Work through the source’s corrected side names before using any gluing diagram.

**worked example:** Draw a three-edge theta graph and record which two arcs bound each region, including the exterior region. Compare the changed labels on scans 014 and 017.

**assumptions and status:** The manuscript invokes Jordan separation; it is not a proof of the general Jordan theorem. The 2026 sweepline lead remains excluded because its primary proof was not retrieved.

**source locators:** 71 scans 003,014,017 in French and English; READING/71.md and flags.

**field ids:** V2-F11

**source pages:** 71:003,014,017

**Unit V2-J02.**

**idea ids:** V2-71-BRAID

**reader statement:** Compute the source automorphism t(a)=aba⁻¹, t(b)=a and identify its square as conjugation by ab.

**proof plan:** Substitute twice without commuting the generators; then translate the result into the based boundary-loop convention and explain the inverse when λ₀ab=1.

**worked example:** Write t²(a)=(ab)a(ab)⁻¹ and t²(b)=(ab)b(ab)⁻¹. Use the boundary relation to express this as conjugation by λ₀⁻¹.

**assumptions and status:** Basepoint and multiplication conventions must be explicit. The calculation does not establish an arbitrary mapping-class presentation.

**source locators:** 71 scan 011; READING/71.md.

**source pages:** 71:011

### Regular pieces and the locally closed complement test

Label: `sec:cuttings`. Responsible reader: `v2`.

**READING:** 71: 006,007,008,010,012,013; 81: 014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,032,033,034,035,036,037,038,039,040.

**IDEAS:** V2-71-REGULAR [row 55]; V2-71-LOCALCLOSED [row 56]; V2-71-CUT [row 57]; V2-71-FLAGS [row 58]; V2-81-TREE [row 61]; V2-81-ADJ [row 62]; V2-81-HEMISPHERES [row 63]; V2-81-ORDER [row 64].

**LITERATURE:** Shiota, M. (2010). PL and differential topology in o-minimal structure. [row 8].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit V2-K01.**

**idea ids:** V2-71-REGULAR;V2-71-LOCALCLOSED

**reader statement:** Separate the density and regular-closedness hypotheses in the proposed reconstruction by open and closed pieces. Prove the criterion for the complement of A to be locally closed when A is relatively open in a closed K.

**proof plan:** Expand the complements and isolate A∩∂K. Prove both directions of the ambient-closedness criterion, and test the six-piece reconstruction before treating it as an equivalence.

**worked example:** Use U=V=∅ to detect the missing density condition; use X=R, K={0}, A=K, A′=∅ to detect missing regular-closedness. Work one valid interval example afterwards.

**assumptions and status:** Retain the source’s proposed statement and the repaired hypotheses separately. No global cutting construction follows merely from Boolean set identities.

**source locators:** 71 scans 008,010,012; READING/71.md and flags.

**source pages:** 71:008,010,012

**Unit V2-K02.**

**idea ids:** V2-71-CUT;V2-71-FLAGS

**reader statement:** Define the proposed cut by separating the two sides of a boundary and describe the pushout map that restores the original space. Explain what the cancelled flags were intended to encode.

**proof plan:** State the topology on the doubled locus and check the gluing map in an interval model. Isolate the shrink-invariance question. Translate the flag sketch into an incidence problem without treating a crossed-out simplicial claim as proved.

**worked example:** Cut a circle at one point to get an interval with two distinct endpoints, then reglue them. Compare what changes if only a set-theoretic doubled point, without the side topology, is specified.

**assumptions and status:** The primary supplies a construction programme and partial arguments. A later PL marked comparison needs its own finite polyhedral hypotheses; Shiota does not automatically settle every topological cut.

**source locators:** 71 scans 006,007,013; Shiota marked compact scope as a later comparison only.

**literature ids:** V2-L01

**source pages:** 71:006,007,013

**bibliography keys:** V2Shiota2010

**Unit V2-K03.**

**idea ids:** V2-81-TREE

**reader statement:** For the stated finite family of disjoint connected two-sided closed separators, reconstruct the n+1 sign regions and the associated dual tree.

**proof plan:** Add separators one at a time: the new connected separator lies on one side of every old separator and splits one sign region. Record vertex splitting and the edge labelled by the new separator.

**worked example:** Work three ordered points on a line, list all four sign words and draw the labelled dual tree. Then explain why a sign region need not be a connected component without extra assumptions.

**assumptions and status:** Open sides do not require local connectedness, but connectivity of all sign intersections is a separate assertion. Keep the source hypotheses visible throughout the induction.

**source locators:** 81 scans 014–025; READING/81.md.

**source pages:** 81:014–025

**Unit V2-K04.**

**idea ids:** V2-81-ADJ

**reader statement:** Give the exact adjacency rule in the dual tree and show that the printed proposed formula fails even after correcting its index typo.

**proof plan:** Evaluate both sides on a three-separator line example. Identify the missing requirement that the selected sign region actually meets the specified separator in its frontier.

**worked example:** Use separators at −2,−1,0 and the region (−1,0): its two adjacent labels differ from the formula’s candidates even though the earlier separators lie on the same side of the final separator.

**assumptions and status:** This is a fully checked small counterexample to the literal formula. It does not refute the preceding n+1 tree count.

**source locators:** 81 scan 025; Hua Part 21, relevant cote81 passage; READING/v2_hua_field.md.

**field ids:** V2-F01

**source pages:** 81:025

**bibliography keys:** V2Hua2026

**Unit V2-K05.**

**idea ids:** V2-81-HEMISPHERES

**reader statement:** Reconstruct the axioms for closed hemispheres and their complements, then distinguish disjointness from cross-containment and locate the whole-space degeneracy.

**proof plan:** Check the axioms one by one on the finite interval model. Keep the boundary intersection and containment conditions separate, and identify which implication requires a nondegeneracy clause.

**worked example:** On [0,3] take H₁⁺=[1,2], H₁⁻=[0,1]∪[2,3], H₂⁺=[2,3], H₂⁻=[0,2]. Compute the relevant containments and the intersection {2}.

**assumptions and status:** This diagnoses the literal abstract axioms. Do not silently import geometric hemispheres of a round sphere into the definition.

**source locators:** 81 scans 026–030,032–038; Hua Part 21; READING/81.md.

**field ids:** V2-F01

**source pages:** 81:026–038

**bibliography keys:** V2Hua2026

**Unit V2-K06.**

**idea ids:** V2-81-ORDER

**reader statement:** Define the involutive order extracted from a separator system. Replace the false claim that every principal upper set is a chain by the bounded-interval property actually justified.

**proof plan:** Use disjointness/complementation to determine comparisons and the order-reversing involution. Exhibit branching above a singleton and prove why fixing an upper endpoint removes that branch.

**worked example:** On {0,1,2,3}, use the singleton/complement pairs for 1,2,3; show {1} lies below two incomparable complements and list the resulting bounded intervals.

**assumptions and status:** The smaller interval statement must not be presented as the original stronger one. Later tree reconstructions require their full hypotheses.

**source locators:** 81 scans 039–040; Hua Part 21; READING/81.md.

**field ids:** V2-F01

**source pages:** 81:039–040

**bibliography keys:** V2Hua2026

### Cyclic noncrossing and the strict convex-hull test

Label: `sec:noncrossing`. Responsible reader: `v2`.

**READING:** 81: 041,042,043,044,045,046,047,048,049,050,051,052,053.

**IDEAS:** V2-81-NONCROSS [row 65]; V2-81-CORES [row 66]; V2-81-PEEL [row 67]; V2-81-LINEAR [row 68].

**FIELD:** hexagon:2611.00125v3 [row 2]; arXiv:2604.14458 (Dougherty–Root) [row 32]; Dougherty et al., Noncrossing partitions from cones and semicircles, DOI10.1016/j.disc.2025.114782 [row 33].

**Unit V2-N01.**

**idea ids:** V2-81-NONCROSS

**reader statement:** Define noncrossing blocks by the absence of four cyclically alternating points from two distinct blocks, and prove the geometric test for points in strictly convex position.

**proof plan:** Translate alternating endpoints into crossing chords. Conversely, use the cyclic order around a strictly convex polygon to extract alternating vertices from an intersection of the appropriate convex hulls.

**worked example:** Draw crossing pairs {0,2},{1,3} on a four-point circle, then a nested/disjoint six-point configuration. State exactly what fails when collinear hull configurations are allowed.

**assumptions and status:** The recent hull/cone papers are recorded comparison leads only: their enumeration and decomposition proofs were not used. Strict convexity belongs to this proposition.

**source locators:** 81 scans 041–044; READING/81.md; FIELD exclusions V2-F09 and V2-F10.

**field ids:** V2-F09;V2-F10

**source pages:** 81:041–044

**Unit V2-N02.**

**idea ids:** V2-81-CORES

**reader statement:** Construct cores from a laminar segment system with endpoint avoidance, explain the resulting noncrossing family, and show that forgetting the enclosing segments is not injective.

**proof plan:** Remove the smaller retained segments from each enclosing segment and verify the endpoint conditions. Compare two different hull systems with exactly the same residual cores.

**worked example:** On a four-cycle use {{0,1,2},{1},{3}} and {{2,3,0},{3},{1}}. Both yield {{0,2},{1},{3}}. Compare the six-point variant in Hua without conflating the witnesses.

**assumptions and status:** This refutes uniqueness of the segment data from cores, not the noncrossing property of the cores. No novelty or unverified formalization claim is attached to the example.

**source locators:** 81 scans 045–048; Hua Part 21 cote81; READING/81.md and v2_hua_field.md.

**field ids:** V2-F01;V2-F09;V2-F10

**source pages:** 81:045–048

**bibliography keys:** V2Hua2026

**Unit V2-N03.**

**idea ids:** V2-81-PEEL

**reader statement:** Define the end segments called onglets, state the saturation procedure, and isolate the induction needed to reconstruct a segment system from cores.

**proof plan:** Show how deleting a terminal segment changes the residual family and which endpoint choices must be retained for reinsertion. Explain why at least two blocks and the noncoarse cases need explicit treatment.

**worked example:** Peel a nested cyclic family with two terminal segments, record its residual blocks at each stage, and exhibit the ambiguity when reinserting the final segment.

**assumptions and status:** The notebook’s induction is unfinished. The text may provide the finite worked procedure but must not claim a proved global uniqueness or existence theorem absent an additional argument.

**source locators:** 81 scans 049–051; READING/81.md.

**source pages:** 81:049–051

**Unit V2-N04.**

**idea ids:** V2-81-LINEAR

**reader statement:** Translate the cyclic constructions to a linear order, define the interval cores and hull reconstruction, and distinguish proper containment from equality.

**proof plan:** Order the endpoints, subtract strictly contained intervals, and verify which components survive. Compare the linear hull choice with the cyclic ambiguity from V2-N02.

**worked example:** On I={0,...,8}, intervals[0,6],[1,5],[2,4] and singleton{8} give cores{0,6},{1,5},{2,3,4},{8}, residue{7}; optionally adjoin{7}. Parent=hull(core) prevents changing a fixed core’s endpoints; the ambiguity is optional residue, not an arbitrary outer-interval change.

**assumptions and status:** The source does not establish a canonical inverse from cores. Endpoint and proper-inclusion conventions determine the formula.

**source locators:** 81 scans 052–053; READING/81.md.

**source pages:** 81:052–053

### Marking, deleting and counting arrangement orbits

Label: `sec:pseudolines`. Responsible reader: `v2`.

**READING:** 80: 003,004,005,006,007,008,010,012,013,014,015,017,018,019,021,023,025,027,029,032,033,034,035,036,037,038,039,040,041,042,043,044,045,046,047,048,049,050,051,052,053,054,055,057,058,059,061,062,063,064,065,066,067,068,069,070,071,073.

**IDEAS:** V2-80-MARK [row 70]; V2-80-COUNT [row 71]; V2-80-STEIN [row 72]; V2-80-SIGNS [row 73]; V2-80-CRUCIAL [row 74]; V2-80-LATTICE [row 75]; V2-80-NUMBER [row 76]; V2-80-TORSOR [row 77]; V2-80-ROTATION [row 78]; V2-80-FAITHFUL [row 79]; V2-80-EULER [row 80]; V2-80-EMBED [row 81]; V2-80-MODULI [row 82].

**LITERATURE:** Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. Discrete & Computational Geometry,10,23–45. [row 36].

**FIELD:** hexagon:2611.00125v3 [row 2]; Rote, NumPSLA, DOI10.57717/cgt.v5i3.88 [row 30].

**Unit V2-A01.**

**idea ids:** V2-80-MARK

**reader statement:** Define the marking/deletion conventions and derive the source orbit counts 2n/N and 4n/N under the stated automorphism action.

**proof plan:** Specify whether an orientation, side or bank is marked. Count the free marking choices and divide by the stabilizer order only after checking the action.

**worked example:** For n=3,N=6 obtain 2 in the relevant convention; for n=4,N=2 obtain 8. Identify which extra binary marking doubles a count.

**assumptions and status:** Orbit arithmetic does not classify all arrangements. The current NumPSLA software paper is a peripheral excluded lead, with no imported enumeration count.

**source locators:** 80 scans 003–008; READING/80.md.

**field ids:** V2-F07

**source pages:** 80:003–008

**Unit V2-A02.**

**idea ids:** V2-80-COUNT

**reader statement:** Audit the written face numbers independently of any redrawing: seven triangles, twenty-four quadrilaterals and six pentagons have odd total face degree 147 and cannot be a closed cellular arrangement.

**proof plan:** Compute total faces and the edge-incidence sum. Compare Hua’s amended 10,21,6 counts, which give 144, with V=36,E=72,F=37. Keep authentication of the amended picture separate from arithmetical consistency.

**worked example:** Perform both sums explicitly and verify Euler characteristic 1 for the corrected count. State what combinatorial incidence data would be needed to certify the drawing itself.

**assumptions and status:** The odd-degree contradiction is conclusive for the written counts. The later redrawing is not independently authenticated merely by passing Euler arithmetic.

**source locators:** 80 scans 010,012–015; Hua Part18 relevant discussion; READING/80.md and v2_hua_field.md.

**field ids:** V2-F01

**source pages:** 80:010,012–015

**bibliography keys:** V2Hua2026

**Unit V2-A03.**

**idea ids:** V2-80-STEIN

**reader statement:** Explain the source’s factorization through connected fibres and correct the direction of the universal comparison map.

**proof plan:** Define the quotient by connected components of fibres, write f as the two successive maps, and test a competing factorization against the quotient universal property.

**worked example:** Use a map from two intervals to an interval that identifies selected values; write the factorization diagram with every arrow typed.

**assumptions and status:** This local note is retained because it clarifies a proposed construction; no general compactness-free Stein factorization theorem is inferred.

**source locators:** 80 scan 011; READING/80.md and flags.

**source pages:** 80:011

**Unit V2-A04.**

**idea ids:** V2-80-SIGNS

**reader statement:** Define the covector signs of a face and the specialization relation, then show that an arbitrary upward extension of a sign word need not be realized.

**proof plan:** Translate each sign into simultaneous linear inequalities for an actual arrangement and compare these constraints with the abstract coordinatewise order.

**worked example:** For forms x,y,x+y,z, the word 000+ is realizable, while ++−+ is impossible because x+y cannot be negative when x,y are positive.

**assumptions and status:** A formal poset of sign words exceeds the realized face poset unless covector compatibility is imposed.

**source locators:** 80 scans 017–019; READING/80.md.

**source pages:** 80:017–019

**Unit V2-A05.**

**idea ids:** V2-80-CRUCIAL;V2-80-NUMBER

**reader statement:** Reconstruct the small-arrangement classifications and the proposed crucial/numbering claim. Separate the false unrestricted claim, the corrected exclusion of two-pencil configurations, and the abstract 1D realizability problem.

**proof plan:** Check all incidences of the Fano seven-line abstract skeleton and of Hua’s six real lines. In the latter, list the triple points, bound the union of two pencils, and check every five-line subset. Identify its II₃,₂ subarrangement before assessing the corrected claim.

**worked example:** Use Hua’s six forms y, x+y−z, x, 2x−y, 3x−y−3z, 5x−y+z. For the Fano triples verify seven triple points and no five simple lines, while explicitly declining to call it a real pseudoline arrangement.

**assumptions and status:** The source’s abstract 1D definition lacks the needed surface compatibility. The real witness refutes the unboxed theorem but does not refute the repaired theorem excluding II₃,₂.

**source locators:** 80 scans021,023,025,027,029; exact checks logs/80_counterexamples.json and logs/v2_hua_finite.json; Hua Part18:708–842.

**field ids:** V2-F01

**source pages:** 80:021–025,027,029

**bibliography keys:** V2Hua2026

**Unit V2-A06.**

**idea ids:** V2-80-LATTICE

**reader statement:** Give a realizable II₃,₂ arrangement with no binogons whose two closed projective facets meet in two vertices and no edge.

**proof plan:** Use five explicit line forms, count the two pencil sizes 3 and 2, verify the joining line is absent, and enumerate vertices, edges and faces under the source definition of binogon.

**worked example:** For y−z,y,y+z,x,x−z take sign regions +++++ and +++−− with affine witnesses (2,2,1) and (−1,2,1). Their closed projective intersections are the two pencil points. Compute V=8,E=17,F=10.

**assumptions and status:** This is a real projective incidence check, independent of the Fano abstract test. It refutes the stated intersection-cell implication under the notebook’s binogon convention.

**source locators:** 80 scans025,027; READING/80.md; scripts/check_80_counterexamples.py and its finite output.

**source pages:** 80:025,027

**Unit V2-A07.**

**idea ids:** V2-80-TORSOR

**reader statement:** Reconstruct the sign torsors and triangle parity which distinguish the actual three-line cell system from its unstructured incidence graph.

**proof plan:** Build the eight sign vertices, twelve edges and six square faces in the cube model, then pass to the antipodal projective quotient. Determine which graph automorphisms preserve the required parity.

**worked example:** Compute the bare graph automorphism order 48 and the parity-preserving order 24; identify the selected four of the eight triangular possibilities.

**assumptions and status:** Forgetting torsor/parity data enlarges automorphisms and loses the face structure. A bare incidence graph is not the full arrangement object.

**source locators:** 80 scans032–039; READING/80.md.

**source pages:** 80:032–039

**Unit V2-A08.**

**idea ids:** V2-80-ROTATION

**reader statement:** Translate the local orientation, parity and cyclic-order data into a rotation system, and identify what the draft axioms A1–A5 do and do not enforce.

**proof plan:** At each vertex list the cyclic incident half-edges and the compatibility under reversing a line orientation. Follow a face walk and test whether the same local choices close globally.

**worked example:** Work a triple crossing with two possible cyclic orders and show how the parity/torsor data distinguish their induced boundary walks.

**assumptions and status:** The axioms are exploratory and do not yet constitute a global realizability theorem. Retain all cancelled alternatives and late modifications in the explanatory comparison.

**source locators:** 80 scans040–050; READING/80.md and flags.

**source pages:** 80:040–050

**Unit V2-A09.**

**idea ids:** V2-80-FAITHFUL

**reader statement:** State the reconstruction/automorphism question for already realizable arrangements separately from existence of a surface for every proposed abstract skeleton.

**proof plan:** Compare the notebook’s map data with oriented-matroid reorientations and chirotope compatibility. Read Hua’s earlier generalized-map discussion together with its later same-separation reorientation supplement, without promoting an intermediate partial argument to a complete earlier proof.

**worked example:** Return to the Fano skeleton: its incidence conditions alone do not supply the missing compatible oriented surface. Contrast this with a three-line realized example whose automorphisms preserve signs.

**assumptions and status:** Hua’s formalization is source-reported; this run did not rerun Lean or authenticate every linked commit. Classical representation theorems remain external dependencies when invoked.

**source locators:** 80 scans051–055; Hua Part18 and later supplementary claims described in READING/v2_hua_field.md; Sturmfels–Ziegler extension-space framework for the later comparison.

**literature ids:** V2-L03

**field ids:** V2-F01

**source pages:** 80:051–055

**bibliography keys:** V2Hua2026;V2SturmfelsZiegler1993

**Unit V2-A10.**

**idea ids:** V2-80-EULER

**reader statement:** Derive the conditional vertex/edge/face arithmetic for the source’s ten-line example, while specifying the local-link and cellularity assumptions required before Euler characteristic applies.

**proof plan:** Count incidences at multiple vertices, derive E from the degrees, and independently sum polygon boundary degrees. Only then substitute the projective-plane Euler characteristic.

**worked example:** With five quadruple and fifteen double points obtain V=20,E=50,F=31. The proposed 25 triangles, five quadrilaterals and one pentagon give total degree 100=2E.

**assumptions and status:** These compatible counts do not prove that the arrangement exists or that the abstract gluing is a surface.

**source locators:** 80 scans057–059; READING/80.md.

**source pages:** 80:057–059

**Unit V2-A11.**

**idea ids:** V2-80-EMBED

**reader statement:** State the topological definition of a pseudoline in the projective plane and identify the embeddedness and local cyclic-order conditions missing from weaker loop descriptions.

**proof plan:** Lift to the sphere or use the nontrivial mod-2 homotopy class, then distinguish essentiality from injectivity. Check intersections and the cyclic ordering around each vertex before deriving an arrangement cell structure.

**worked example:** Add a small kink to an essential loop: the homotopy class remains nontrivial, but embeddedness fails. Show exactly which proposed characterization admits it.

**assumptions and status:** A homotopical loop condition alone is insufficient. The later gluing model must retain the full local data, not merely the one-dimensional incidence count.

**source locators:** 80 scans061–071; READING/80.md.

**source pages:** 80:061–071

**Unit V2-A12.**

**idea ids:** V2-80-MODULI

**reader statement:** Explain the two parameters of five actual projective lines in general position and the rigidity of an ordered four-line projective frame.

**proof plan:** Normalize four lines by projective coordinates; write the fifth in the residual coordinates. Count dimensions and verify that an automorphism fixing the ordered frame is the identity.

**worked example:** Choose an explicit coordinate frame and write a fifth line aX+bY+cZ=0 up to scale, excluding the finitely many forbidden incidences.

**assumptions and status:** This is a calculation for actual projective lines, not a moduli classification of arbitrary pseudoline arrangements.

**source locators:** 80 scan073; READING/80.md.

**source pages:** 80:073

### Five relative-position spaces and their critical weights

Label: `sec:deployment`. Responsible reader: `v2`.

**READING:** 80: 011; 154: 002,003,004,005,007,009,010,012,013,014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,031,032,033,034,035,036,037,038,039,040,041,042,043,044,045,046,047,048,049,050,051,052,053,054,055,056,057,058,059,060,061,062,063,064,065,066,067,068,069,070,071,072,073,074,075,076,077,078,079,080,081,082,083,084,085,086,087,088,089,090,091,092,093,094,095,096,097,098,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176.

**IDEAS:** V2-154-VARIANTS [row 83]; V2-154-SPEC [row 84]; V2-154-POLYGONS [row 85]; V2-154-DUAL [row 86]; V2-154-CHORDS [row 87]; V2-154-EXCEPTION [row 88]; V2-154-SIGNS [row 89]; V2-154-DIHEDRAL [row 90]; V2-154-FOURGLUE [row 91]; V2-154-RESTART [row 92]; V2-154-STRAIGHT [row 93]; V2-154-CUTMONODROMY [row 94]; V2-154-CELLULAR [row 95]; V2-154-TWISTS [row 96]; V2-154-ROTATION [row 97]; V2-154-ENDPOINTS [row 98]; V2-154-COLLAR [row 99]; V2-154-COUNTS [row 100]; V2-154-TESTS [row 101]; V2-154-SPINDLE [row 102]; V2-154-INVOLUTIONS [row 103]; V2-154-FRAMES [row 104]; V2-154-SWEEP [row 105]; V2-154-BLOCKING [row 106]; V2-154-OBSTRUCTION [row 107]; V2-154-SPINDLEISOTOPY [row 108]; V2-154-CUBE [row 109]; V2-154-SWEEPCOND [row 110]; V2-154-DUALSIGNS [row 111]; V2-154-RETRACTED [row 112]; V2-154-CHANNELS [row 113]; V2-154-AXIOMS [row 114]; V2-154-CLOSURE [row 115]; V2-154-RESOLVEDMODEL [row 116].

**RESULTS_CITED:** E:VOL_IV_B_COMBINATORIAL:prop-surface-surface-counts [row 86]; E:VOL_IV_B_COMBINATORIAL:thm-relpos-boundary [row 87]; E:VOL_IV_B_COMBINATORIAL:thm-relpos-comparison [row 88].

**LITERATURE:** Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. Discrete & Computational Geometry,10,23–45. [row 36].

**FIELD:** hexagon:2611.00125v3 [row 2]; IV_B relative_position final (recovered Dec3) [row 28]; Rote, NumPSLA, DOI10.57717/cgt.v5i3.88 [row 30]; arXiv:2610.03808v2 (Tilen Marc) [row 31].

**Unit V2-D01.**

**idea ids:** V2-154-VARIANTS

**reader statement:** Introduce the five variants of the relative-position space, their ordinary and critical points, weights and ends, and the initial disk/Möbius alternatives.

**proof plan:** Make a comparison table of the retained marks, omitted boundary points and intended quotient maps. Explain how each variant changes the local neighbourhood, before any global surface claim.

**worked example:** Work a single critical contact and list its weights and adjacent sectors in each variant.

**assumptions and status:** Scan001 is a nonmathematical cover recorded in READING; it supplies no exposition content. Missing scan011 is not silently reconstructed.

**source locators:** 154 scans001–010; READING/154.md and working reconstruction.

**source pages:** 154:001–010

**Unit V2-D02.**

**idea ids:** V2-154-SPEC

**reader statement:** Define the specialization/generization graph and distinguish it from ordinary topological adjacency in a critical corridor.

**proof plan:** Track each elementary degeneration with its direction. Compare the proposed adjacency rule against the local corridor with multiple critical incidences.

**worked example:** Draw a corridor with its two boundary choices and compute which arrows are specializations, which are generizations, and which undirected adjacencies have neither status.

**assumptions and status:** The graph combines different relations; an undirected cycle does not automatically give a directed closure or a principal specialization order.

**source locators:** 154 scans012–015; READING/154.md.

**source pages:** 154:012–015

**Unit V2-D03.**

**idea ids:** V2-154-POLYGONS

**reader statement:** Define the weighted polygons, immediate versus expanded neighbours, and the local continuation rule used to assemble relative positions.

**proof plan:** Expand one weighted contact into its individual flags, compare the immediate and expanded boundary words, and follow the unique local continuation around a candidate circuit.

**worked example:** Use a polygon with one repeated weighted contact to show how the number of named boundary flags differs from the number of geometrically distinct vertices.

**assumptions and status:** Uniqueness of a local continuation does not imply trivial monodromy or a globally flat assembly.

**source locators:** 154 scans016–025; READING/154.md.

**source pages:** 154:016–025

**Unit V2-D04.**

**idea ids:** V2-154-DUAL;V2-154-CHORDS

**reader statement:** Build the straight-line dual-plane model, its disk/Möbius descriptions and collar/flag dictionary. Explain the reflected endpoint rule for a packet of contact chords.

**proof plan:** Translate primal contacts into dual incidence conditions, then label the two banks and both extreme old-line names. Compare the retained reflection rule with the rejected same-name continuation.

**worked example:** For a two-contact packet, list the two endpoints before and after reflection, keeping bank and old-line labels distinct.

**assumptions and status:** Straight duality is a testing model; it does not represent every pseudoline extension. Rejected continuation rules stay visible as rejected proposals.

**source locators:** 154 scans026–040, especially shared scan034; READING/154.md and flags.

**source pages:** 154:026–040

**Unit V2-D05.**

**idea ids:** V2-154-EXCEPTION

**reader statement:** Define the marked endpoint intervals and the K/L exceptional data, and describe the fold behaviour over a critical circle.

**proof plan:** Compute the inverse image of the exceptional locus and compare a folded interval with its marked endpoints. Track which labels survive the quotient.

**worked example:** Work the smallest exceptional circle and record its two banks, interval ends and fold preimages.

**assumptions and status:** Topological folding, label exchange and coorientation are separate data; later axioms add conditions not yet present here.

**source locators:** 154 scans041–047; READING/154.md.

**source pages:** 154:041–047

**Unit V2-D06.**

**idea ids:** V2-154-SIGNS

**reader statement:** Reconstruct the colored subdivision and prove the sign propagation is unique when a globally consistent assignment exists.

**proof plan:** Fix one sign, propagate across each coloured adjacency and compute the product around every face. Distinguish the uniqueness argument from the face-consistency existence conditions.

**worked example:** Follow one closed face walk; an odd product forces inconsistency despite locally unique choices.

**assumptions and status:** No existence theorem follows from the statement that a solution, if present, is unique.

**source locators:** 154 scans048–055; READING/154.md.

**source pages:** 154:048–055

**Unit V2-D07.**

**idea ids:** V2-154-DIHEDRAL

**reader statement:** Compute the full permutation monodromy generated by reflections σ_ℓ(t)=ℓ−t mod 2n, and compare it with its coarser parity character.

**proof plan:** Multiply consecutive reflections explicitly to obtain the rotations ±(n−1), determine the generated rotation subgroup by a gcd calculation, and then project to the sign character.

**worked example:** Choose even and odd n to show a nontrivial even rotation can have trivial sign character. Explain why parity alone cannot certify closure.

**assumptions and status:** The permutation action, its quotient character and geometric monodromy are related but distinct invariants.

**source locators:** 154 scans056–064; READING/154.md.

**source pages:** 154:056–064

**Unit V2-D08.**

**idea ids:** V2-154-FOURGLUE;V2-154-RESTART

**reader statement:** Compare A1,A2,B1,B2: immersion, fold, or failure of a map/local model. Explain why the manuscript restarts the construction on stable positions.

**proof plan:** Check the map near each gluing seam and the endpoint identification separately. Follow the exceptional circuit through the local tests and locate the failure in B2.

**worked example:** Use one labelled two-bank neighbourhood to display all four choices and compute whether the two adjacent charts agree on the seam.

**assumptions and status:** This is an elimination of local candidates, not a proof that every remaining global circuit closes.

**source locators:** 154 scans065–077; READING/154.md.

**source pages:** 154:065–077

**Unit V2-D09.**

**idea ids:** V2-154-STRAIGHT

**reader statement:** Use actual straight dual lines to test the relative-position construction and state the limit of that test for pseudoline extensions.

**proof plan:** Compute a concrete straight configuration, its contacts and boundary labels. Identify which steps use linear coordinates and therefore cannot be transported to a general topological arrangement without an argument.

**worked example:** Compare the straight model of a small arrangement with a hypothetical extension specified only by its incidence order.

**assumptions and status:** Passing a realizable straight example does not settle existence or uniqueness for every pseudoline extension.

**source locators:** 154 scans078–084; READING/154.md.

**source pages:** 154:078–084

**Unit V2-D10.**

**idea ids:** V2-154-CUTMONODROMY

**reader statement:** Distinguish the monodromy of the cut object from the completed one and explain the role of an odd reflection.

**proof plan:** Write the boundary transport word before completion, then add the endpoint identification and recompute the action. Compare it with the sign character from V2-D07.

**worked example:** Work a word whose completion adds a reflection, changing orientation type even though the open transport is a rotation.

**assumptions and status:** A computation for the cut object cannot be substituted for the completed gluing without the final identification.

**source locators:** 154 scans085–087; READING/154.md.

**source pages:** 154:085–087

**Unit V2-D11.**

**idea ids:** V2-154-CELLULAR

**reader statement:** Refute the proposed classification of curves by the set of visited facets in a cellular decomposition.

**proof plan:** Give two embedded torus curves with the same visited cells but different homology. Explain which ordered crossing and winding information the facet set forgets.

**worked example:** In T² compare (t,t+1/3) and (t,2t+1/3), with homology (1,1) and (1,2), while checking that they visit the same three specified facets.

**assumptions and status:** The example addresses the literal coarse invariant; it does not refute classifications using the full ordered crossing word and endpoint data.

**source locators:** 154 scans088–093; READING/154.md; corresponding finite-cell counterexample in secondary comparison.

**field ids:** V2-F01

**source pages:** 154:088–093

**bibliography keys:** V2Hua2026

**Unit V2-D12.**

**idea ids:** V2-154-TWISTS

**reader statement:** Define the exceptional twist and derive τ_X=a^ντ_deployment with the source’s orientation convention.

**proof plan:** Separate each exceptional contribution, compose the corresponding transports, and verify how the exponent changes under reversal. Work the pentagon locally.

**worked example:** For one and then two exceptional contacts compute the additional powers of a and compare the resulting endpoint permutation.

**assumptions and status:** The local pentagon computation does not establish all global relations of a deployment groupoid.

**source locators:** 154 scans094–098,100–103; READING/154.md; scan099 absent.

**source pages:** 154:094–103

**Unit V2-D13.**

**idea ids:** V2-154-ROTATION

**reader statement:** Define the three operations on local flags and verify the ordinary four-cycle describing a surface corner.

**proof plan:** List the flags in order and apply each operation, then compare the composite with the boundary walk. Correct the numerical slip on scan105 while retaining the original transcription in FLAGS.

**worked example:** Compute the full four-flag orbit at an ordinary contact and its two opposite-edge pairings.

**assumptions and status:** A valid ordinary corner does not automatically settle the exceptional corners or the global manifold property.

**source locators:** 154 scans104–110; READING/154.md and FLAGS/154 entries.

**source pages:** 154:104–110

**Unit V2-D14.**

**idea ids:** V2-154-ENDPOINTS;V2-154-COLLAR

**reader statement:** Distinguish multiplicity, geometric length, endpoint name and actual vertex in the boundary bookkeeping. Reconstruct the signed boundary and explain the cancelled collar attempt.

**proof plan:** Trace a repeated label through the quotient, count genuine vertices after identifications, and compare the signed boundary pieces. Mark the whole scan118 construction as cancelled.

**worked example:** Use a boundary word with a repeated name to show how deleting a name can leave a geometric hole or merge two formal endpoints incorrectly.

**assumptions and status:** Cancelled material records an attempted route, not a surviving theorem. The eventual surface proof uses separately specified endpoint reflections.

**source locators:** 154 scans111–119, especially cancelled118; READING/154.md.

**source pages:** 154:111–119

**Unit V2-D15.**

**idea ids:** V2-154-COUNTS;V2-154-TESTS

**reader statement:** Derive E=2V and χ=F−V under the stated four-valent cellular assumptions, then reconstruct the small-boundary and local-interval experiments.

**proof plan:** Count incidences with multiplicities and check each tested local boundary. Separate the notebook symbol g=1−χ from ordinary orientable genus and from nonorientable crosscap number.

**worked example:** For a hypothetical four-valent cellulation compute V,E,F,χ and both possible genus conventions; use a small boundary case to test the incidence assumptions before substitution.

**assumptions and status:** The experiments are not an exhaustive classification. The recovered IV_B result proves its local manifold assumptions before using these counts.

**source locators:** 154 scans120–132; IV_B surface comparison V2-D24; READING/154.md.

**source pages:** 154:120–132

**Unit V2-D16.**

**idea ids:** V2-154-SPINDLE;V2-154-INVOLUTIONS;V2-154-FRAMES

**reader statement:** Define the spindle sign Ω=a∧σ, its transformed sign, and the four involutions used in the frame calculus. Explain the distinction between a permutation orbit and a geometric cell.

**proof plan:** Reverse both orientations and track the signs. Check the stated adjacent commutations of involutions, then iterate the frame permutations and identify what additional realization data would be needed.

**worked example:** Compute one full frame orbit under the four involutions and compare it with the proposed stable-position labels.

**assumptions and status:** The frame-to-stable correspondence is unfinished. No cell decomposition follows from orbit enumeration alone.

**source locators:** 154 scans133–140; READING/154.md.

**source pages:** 154:133–140

**Unit V2-D17.**

**idea ids:** V2-154-SWEEP;V2-154-BLOCKING

**reader statement:** Reconstruct the partial wiring/sweep procedures, the count 3·C(n,4) of disjoint edge pairs, and the direct-blocking tests that decide which next moves are allowed.

**proof plan:** Derive the disjoint-pair count by subtracting pairs sharing a vertex. Replay the displayed adjacent-transposition words exactly, compute endpoints and inversion numbers, and locate repeated crossings.

**worked example:** The archive142 word (supplied scan143) sends ABCDEFG to GAEDCFB with thirteen inversions. In the archive145 reading (scan146), the ninth move repeats CF; a shorter seven-move word has the same endpoint. Keep the ink uncertainty explicit.

**assumptions and status:** A partial reduced word is not a complete reversal or a global sweep proof. The 2026 flip-distance paper is excluded because minimum distance answers a different question.

**source locators:** 154 scans141–150; scripts/check_v2_hua_finite.py; Hua Part21 relevant154 passage.

**field ids:** V2-F01;V2-F08

**source pages:** 154:141–150

**bibliography keys:** V2Hua2026

**Unit V2-D18.**

**idea ids:** V2-154-OBSTRUCTION;V2-154-SPINDLEISOTOPY;V2-154-SWEEPCOND

**reader statement:** State the manuscript’s explicit unresolved endpoint-choice obstruction, its asserted spindle-isotopy/semistability relation, and the later local critical tests I1–I3.

**proof plan:** Locate the precise point where local moves no longer decide a global continuation. Compare the two proposed formulations and test I1–I3 on the previously computed wiring examples.

**worked example:** Give a partially swept configuration with two admissible local endpoint choices and explain what a closure proof would have to choose and preserve.

**assumptions and status:** The asserted equivalence and local tests are not promoted to a global existence theorem. A faithful exposition keeps the explicit unknown from scan151.

**source locators:** 154 scans151–153,155–156; Hua Part21 comparison; READING/154.md.

**field ids:** V2-F01

**source pages:** 154:151–153,155–156

**bibliography keys:** V2Hua2026

**Unit V2-D19.**

**idea ids:** V2-154-CUBE

**reader statement:** For ν independent contacts identify the local cubical face poset and compute 3^ν faces, 2^ν vertices and ν2^(ν−1) edges.

**proof plan:** Give each contact the three states negative, zero and positive; count all words and those with zero or one zero coordinate. Explain the remaining question about principal specializations.

**worked example:** For ν=3 list the 27 faces by dimension and compute eight vertices and twelve edges. Compare these with the 2ν boundary ports of the surface polygon, which are different objects.

**assumptions and status:** Independence is a hypothesis. The cube face count does not itself settle the global specialization order or the eventual selected-square surface.

**source locators:** 154 scan154; recovered IV_B cube comparison V2-D25.

**source pages:** 154:154

**Unit V2-D20.**

**idea ids:** V2-154-DUALSIGNS;V2-154-RETRACTED

**reader statement:** Compute the sign changes under bank and direction reversal in the dual triangle picture, then explain the boundary correspondence whose proposed L∪K₀ repair was cancelled.

**proof plan:** Track each orientation choice independently to derive the minus sign. Compare the surviving boundary assignments with the crossed-out union and state precisely what was retracted.

**worked example:** Reverse a bank, then a direction, on one labelled dual triangle and compute all four sign combinations.

**assumptions and status:** The crossed-out formula cannot be used as a definitive repaired axiom.

**source locators:** 154 scans157–162; READING/154.md and flags.

**source pages:** 154:157–162

**Unit V2-D21.**

**idea ids:** V2-154-CHANNELS;V2-154-AXIOMS

**reader statement:** Define the marked-disk channels and bank correspondences, and incorporate the later K/L coorientation condition and weighted multiplicity count.

**proof plan:** Follow a channel through each marked disk and verify the bank map at its endpoints. Compare the late axiom with the earlier exceptional data to identify the genuinely added condition.

**worked example:** Draw a two-channel disk and compute its bank permutation and weighted face contribution.

**assumptions and status:** The late axiom supplies extra data; it is not proved redundant. Local channel correspondences still do not supply a global closure proof.

**source locators:** 154 scans163–171; READING/154.md.

**source pages:** 154:163–171

**Unit V2-D22.**

**idea ids:** V2-154-CLOSURE

**reader statement:** Reconstruct the final numbered assemblies and explain why five displayed states, with the last equal to the first, give a four-step return mixing specialization and generization rather than proving directed closure.

**proof plan:** Assign a direction and relation type to every edge in the displayed sequence, then check whether the composite is a valid directed path in either relation.

**worked example:** Write 1→2→3→4→5=1 with spec,gen,gen,spec labels; reverse the middle two arrows to express all edges as specializations.

**assumptions and status:** A mixed cycle is a recorded configuration, not a proof of the sought closure, principal specialization or sweep theorem.

**source locators:** 154 scans172–176; READING/154.md.

**source pages:** 154:172–176

**Unit V2-D23.**

**idea ids:** V2-154-RESOLVEDMODEL

**result ids:** E:VOL_IV_B_COMBINATORIAL:thm-relpos-boundary

**reader statement:** For a simple nonpencil rank-three arrangement define ordinary unoriented extension contact counts c_j, F(t)=Σc_jt^j and b=Σ_v μ(v). Prove F(−1)=1−n and F′(−1)=b, including the signed vertex identity.

**proof plan:** Use the precise Sturmfels–Ziegler contraction of extension posets and its full inverse-image slices. Separate ordinary cubical intervals from parallel polygons, quotient by extension reorientation, and take Euler characteristics of the global and contact-circle models.

**worked example:** At one old vertex v calculate the alternating local sum Σ_{D∋v}(−1)^(ν(D)−1)=μ(v), then sum over vertices to obtain the derivative identity.

**assumptions and status:** Ordinary extensions may meet several old vertices; nonloop and nonparallel exclusions matter. The recovered manuscript is in preparation; its A–C enumeration proofs were not read in this run.

**source locators:** Recovered IV_B relative_position main definitions and relpos_boundary.tex, Theorem D; Sturmfels–Ziegler Lemma3.2, Proposition3.9/Corollary3.12, §4 and Corollary4.5.

**literature ids:** V2-L03

**field ids:** V2-F05

**source pages:** 154:007,120

**bibliography keys:** V2RelPos2026;V2SturmfelsZiegler1993

**Unit V2-D24.**

**idea ids:** V2-154-RESOLVEDMODEL

**result ids:** E:VOL_IV_B_COMBINATORIAL:prop-surface-surface-counts

**reader statement:** For the stated reflection and exceptional-endpoint rules prove that the relative-position complex is a regular closed connected nonorientable surface. Then compute E=2F′(1)+2b, V=F′(1)+b and h=n+1+4Σ_{k≥1}k c_{2k+1}.

**proof plan:** Check the ordinary four-face contact diamond and the exceptional Möbius band, with distinct corners and named banks. Establish connectedness and nonorientability before counting. Apply V2-D23 to transform χ=F(1)−F′(1)−b into the crosscap formula.

**worked example:** Conditionally on the supplied six-line polynomial F=74+132t+57t²+4t³, compute F(1)=267,F′(1)=258,b=30,V=288,E=576,χ=−21,h=23.

**assumptions and status:** This proves the specified model, not every gluing proposed in cote154. The polynomial is an illustrative supplied input, not an independently checked enumeration theorem. Old anchor789.13 is replaced by Theorem E.

**source locators:** Recovered IV_B relpos_surface.tex, Theorem E (thm-relpos-surface), main concordance and referee; old prop-surface-surface-counts; READING/154_volume_anchor.md.

**literature ids:** V2-L03

**field ids:** V2-F05

**source pages:** 154:007,120

**bibliography keys:** V2RelPos2026;V2SturmfelsZiegler1993

**Unit V2-D25.**

**idea ids:** V2-154-RESOLVEDMODEL

**result ids:** E:VOL_IV_B_COMBINATORIAL:thm-relpos-comparison

**reader statement:** Replace the parallel disks by Möbius bands to obtain B≃#^{n+1}RP². Identify the surface as the selected-square subcomplex containing the full one-skeleton; prove π₁-surjectivity, its stated normal kernel and the homotopy-equivalence criterion of no three-contact extension.

**proof plan:** Carry marked meridians through the contraction sectors, prove the punctured-projective-plane model, and compare the selected squares with the full midpoint-cube two-skeleton. Count omitted square boundaries and explain the higher cubical cells.

**worked example:** Compute the number 2F″(1)−F′(1)+b of omitted-square generators in the stated presentation and N_k=(2^k/k!)F^(k)(1) for higher cube faces; contrast the n+1 crosscaps of B with h=23 in the six-line example.

**assumptions and status:** The kernel is normally generated by specified loops, not asserted free on those generators. The marked-puncture argument is essential; abstract homotopy equivalence without meridians would not suffice.

**source locators:** Recovered IV_B relpos_comparison.tex, Theorem F; full D–F referee chain; Sturmfels–Ziegler extension-space contractions.

**literature ids:** V2-L03

**field ids:** V2-F05

**source pages:** 154:007,120

**bibliography keys:** V2RelPos2026;V2SturmfelsZiegler1993

### External and nested polygon gluings

Label: `sec:gluing`. Responsible reader: `v2`.

**READING:** 81: 054,055.

**IDEAS:** V2-71-GLUE [row 60]; V2-81-GLUE [row 69].

**LITERATURE:** Rourke, C. P., & Sanderson, B. J. (1972). Introduction to piecewise-linear topology. Springer. [row 35].

**Unit V2-G01.**

**idea ids:** V2-71-GLUE

**reader statement:** Distinguish the source’s external and nested Jordan-polygon gluings, fixing boundary orientations and the meaning of the complementary region.

**proof plan:** Start from the theta side convention, specify the boundary identification and check which regions are retained after gluing. Supply labelled diagrams so that the picture does not silently choose an orientation.

**worked example:** Glue two disks along a boundary interval in the external configuration, then draw the nested version and compare the induced orientations.

**assumptions and status:** Only the stated polygonal identifications are treated. A diagram without attaching maps is not a general surface-gluing theorem.

**source locators:** 71 scan 019, with scans003/014/017 conventions; READING/71.md.

**source pages:** 71:019

**Unit V2-G02.**

**idea ids:** V2-81-GLUE

**reader statement:** Compute the source’s three face changes −2,−2,0 and derive the genus formulas with the number of connected components kept explicit.

**proof plan:** Count vertices, edges and faces before and after each identification. Use χ=2c−2G in the orientable case; determine c before solving for the sum G of genera.

**worked example:** Obtain g₁+g₂, g₁+g₂ and g₁+g₂−1 in the connected cases, then derive G=g₁+g₂+c−2 in the relevant general gluing. Give a case where assuming connectedness changes the answer.

**assumptions and status:** Unlabelled sketches do not prove the surface or orientability hypotheses. The later relative-position surface has its own local-link proof before any Euler count.

**source locators:** 81 scans 054–055; Rourke–Sanderson simultaneous subdivision as the PL comparison; IV_B surface unit V2-D24.

**literature ids:** V2-L02

**source pages:** 81:054–055

**bibliography keys:** V2RourkeSanderson1972

## V.3. Stratified spaces and stratified topoi

### The two Euler characteristics and the end contribution

Label: `sec:euler`. Responsible reader: `v3`.

**READING:** 93: 055,056,058,060,062,064,066,068.

**IDEAS:** v3-I02 [row 191]; v3-I03 [row 192]; v3-I04 [row 193]; v3-I58 [row 247].

**RESULTS_CITED:** F:2611.24879:Th1.2 [row 199].

**LITERATURE:** Pinheiro,L.H.,Sampaio,J.E.,& da Silva,E.C.(2026). Gauss–Bonnet theorem for o-minimal surfaces with isolated singularities. arXiv:2611.24879v1. [row 72].

**FIELD:** arXiv:0909.4054 [row 68]; arXiv:2611.24879v1 [row 71].

**Unit The two Euler characteristics and the end contribution.**

**order:** 1

**primary ranges:** 93:055–068

**ideas:** v3-I02;v3-I03;v3-I04;v3-I58

**results:** F:2611.24879:Th1.2

**literature:** Pinheiro,L.H.,Sampaio,J.E.,& da Silva,E.C.(2026). Gauss–Bonnet theorem for o-minimal surfaces with isolated singularities. arXiv:2611.24879v1.

**field:** arXiv:0909.4054;arXiv:2611.24879v1

**exposition sequence:** Define the two finiteness conditions and justify the two additivity sequences before any cell formula. Derive the sphere recurrence, Euclidean values, interval and circle examples. Work the rank-one monodromy complex and explain the finite-cell local-coefficient rank argument. Remove a conical end from a compactification to derive χ−χ_c=χ(link), keeping compact-core and excision assumptions explicit. End with the bounded current surface comparison: state the exact Euclidean closedness, purity and isolated C²-singularity hypotheses, explain curvature through boundary terms, and compute the cuspidal horn. Metric density is never substituted for χ(link). Forms reader writes that current comparison from its complete primary proof reading.

### Strata, closed pieces, incidence, and genuine links

Label: `sec:stratified`. Responsible reader: `v3`.

**READING:** 150: 002,003,004,005,038,039,040,041,042,043,044,045,046,047,048,049,051,052,053,054,055,056,057,058,067,068,069,070,071,072,089,090,092,093,094; 151: 045,046,047,048,049,050,051,052,053,054,055,056.

**IDEAS:** v3-I05 [row 194]; v3-I07 [row 196]; v3-I09 [row 198]; v3-I10 [row 199]; v3-I11 [row 200]; v3-I20 [row 209]; v3-I53 [row 242]; v3-I54 [row 243].

**RESULTS_CITED:** E:RESEARCH_SA10:C2.01 [row 153]; E:RESEARCH_SA10:C2.04 [row 154]; E:RESEARCH_SA10:A4.2 [row 159]; E:RESEARCH_SA10:A4.3 [row 160]; E:RESEARCH_SA10:C2.02 [row 172]; V:TUBES:thm-stable-intersections [row 177]; V:TUBES:prop-closed-reconstruction [row 182]; V:SINGULAR:thm-fibre-product [row 190]; V:SINGULAR:lem-fibre-pages [row 191]; V:SINGULAR:lem-fibre-control [row 192]; V:SINGULAR:ex-fibre-cannon [row 193]; V:SINGULAR:prop-fibre-regular [row 194]; V:SINGULAR:cor-fibre-multiple [row 195].

**LITERATURE:** Ferry, S. (1978). Strongly regular mappings with compact ANR fibers are Hurewicz fiberings. Pacific Journal of Mathematics,75(2),373–382. [row 66]; Funar, L. (2021). Maps with finitely many critical points into high dimensional manifolds. Revista Matemática Complutense,34; arXiv:1906.00718. [row 69].

**FIELD:** 2612.00412v1 [row 58]; 2612.00410v1 [row 59]; arXiv:1603.03016 [row 62]; Husch1976:doi10.1090/S0002-9939-1976-0448349-7 [row 69]; Husch1978:MathScand43:44–48 [row 70].

**Unit Strata, closed pieces, incidence, and genuine links.**

**order:** 3

**primary ranges:** 150:001–017,025–031,042–071;151:045–056

**ideas:** v3-I05;v3-I07;v3-I09;v3-I10;v3-I11;v3-I20;v3-I53;v3-I54

**results:** E:RESEARCH_SA10:C2.01;E:RESEARCH_SA10:C2.04;E:RESEARCH_SA10:A4.2;E:RESEARCH_SA10:A4.3;E:RESEARCH_SA10:C2.02;V:TUBES:thm-stable-intersections;V:TUBES:prop-closed-reconstruction;V:SINGULAR:thm-fibre-product;V:SINGULAR:lem-fibre-pages;V:SINGULAR:lem-fibre-control;V:SINGULAR:ex-fibre-cannon;V:SINGULAR:prop-fibre-regular;V:SINGULAR:cor-fibre-multiple

**literature:** Ferry, S. (1978). Strongly regular mappings with compact ANR fibers are Hurewicz fiberings. Pacific Journal of Mathematics,75(2),373–382.;Funar, L. (2021). Maps with finitely many critical points into high dimensional manifolds. Revista Matemática Complutense,34; arXiv:1906.00718.

**field:** 2612.00412v1;2612.00410v1;arXiv:1603.03016;Husch1976:doi10.1090/S0002-9939-1976-0448349-7;Husch1978:MathScand43:44–48

**exposition sequence:** Develop the common-lower closed-family condition and least-index partition first. Separate ordinary quotient reconstruction from embedding of abstract pieces; work the transposition hexagon and prove the geometric-meet repair. Build the graded source/target flag category with typed composition; the smooth twisted-corner model tests exactly the source equality. Classify the stable-graph intersection property without discarding the distinction between graph isomorphism types and actual contractions. Then test the strength of the link axiom by reconstructing the singular-fibre theorem: page, controlled collapse, disk replacement, smooth height and comparison with facewise submersions. Root owns the full Charney–Lee/Jansen continuation and primary Kock–Moerdijk comparison.

### Rooted words, darts, contours, and trees

Label: `sec:word-types`. Responsible reader: `v3`.

**READING:** 152: 003,004,005,007,008,010,011,013.

**IDEAS:** v3-I23 [row 212]; v3-I24 [row 213].

**LITERATURE:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3. [row 71].

**FIELD:** hexagon:2611.00125v3 [row 2]; arXiv:2608.27630 [row 63]; arXiv:2609.11599 [row 64]; arXiv:2604.24677 [row 65].

**Unit Rooted words, darts, contours, and trees.**

**order:** 8

**primary ranges:** 152:003–005,007–008,010–011,013

**ideas:** v3-I23;v3-I24

**results:** No separate owned result row

**literature:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3.

**field:** 2611.00125v3;arXiv:2608.27630;arXiv:2609.11599;arXiv:2604.24677

**exposition sequence:** Specify the marked disk, root and chord data before reductions. Separate the unfinished reduction conventions from the complete dart dictionary. Fix one composition convention, calculate the six-dart star, and prove that the correct face permutation is rσ. Show why one face does not imply a tree, then derive the noncrossing polygon pairing/tree correspondence by an outermost chord induction. State only an object equivalence until morphisms are defined. Recent random-map and extremal-rotation papers are recorded as outside this theorem chain.

### Constructible sheaves, normal inertia, and exit categories

Label: `sec:stratified-topoi`. Responsible reader: `v3`.

**READING:** 150: 059,060,061,062,063,077,078,079,080,081,082,083,095,096,097,098,099; 151: 002,027,028,029,030,031,032,033,034,035,036,037,038,039,040,041,042,043,044,070,072,073,074,075.

**IDEAS:** v3-I13 [row 202]; v3-I18 [row 207]; v3-I19 [row 208]; v3-I22 [row 211]; v3-I57 [row 246]; v3-I59 [row 248].

**RESULTS_CITED:** E:RESEARCH_SA10:B2.2 [row 158]; V:TUBES:prop-recursive-exits [row 186]; V:TUBES:prop-exit-flags [row 187]; V:TUBES:ex-sphere-exits [row 188]; V:TUBES:cor-truncated-exits [row 189]; L:LURIE:A9.3 [row 200]; F:HPT:0.3.1 [row 201]; F:HPT:0.4.2 [row 202]; L:LURIE:A7.1 [row 203].

**LITERATURE:** Volpe, M. (2025). Verdier duality on conically smooth stratified spaces. Algebraic & Geometric Topology,25(2),919–950. [row 70]; Haine, P. J., Porta, M., & Teyssier, J.-B. (2026). Exodromy beyond conicality (arXiv:2401.12825v2). Accepted for Journal of Topology according to the current primary record. [row 73]; Lurie, J. (2017). Higher Algebra (18 September 2017 manuscript). [row 74].

**FIELD:** 2612.00412v1 [row 58]; arXiv:2401.12825 [row 60]; arXiv:1807.03281 [row 61].

**Unit Constructible sheaves, normal inertia, and exit categories.**

**order:** 7

**primary ranges:** 150:052–088;151:027–044,052–061,069–075

**ideas:** v3-I13;v3-I18;v3-I19;v3-I22;v3-I57;v3-I59

**results:** E:RESEARCH_SA10:B2.2;V:TUBES:prop-recursive-exits;V:TUBES:prop-exit-flags;V:TUBES:ex-sphere-exits;V:TUBES:cor-truncated-exits;L:LURIE:A9.3;F:HPT:0.3.1;F:HPT:0.4.2;L:LURIE:A7.1

**literature:** Volpe, M. (2025). Verdier duality on conically smooth stratified spaces. Algebraic & Geometric Topology,25(2),919–950.;Lurie, J. (2017). Higher Algebra (18 September 2017 manuscript).;Haine, P. J., Porta, M., & Teyssier, J.-B. (2026). Exodromy beyond conicality (arXiv:2401.12825v2). Accepted for Journal of Topology according to the current primary record.

**field:** 2612.00412v1;arXiv:2401.12825;arXiv:1807.03281

**exposition sequence:** Use the root’s directly reconstructed open/closed sheaf triple as the elementary starting point. Compute normal inertia with transgression and retain groupoids for disconnected links. Work the sphere at set, groupoid and full exit levels, including the A-gerbe calculation. Refute unrestricted shape preservation with Set←C2-Set→Set. Define a proper recursive conical presentation before its mapping-cylinder category formula; use the checked Volpe cone and actual open-cover inputs. Explain the flag Segal and full functor-category universal properties, then truncated exodromy under the operative theorem’s exact hypotheses. Give Lurie A.9.3 with exact geometric hypotheses and the checked conical-chart/recollement proof mechanism. Then explain intrinsic hypersheaf exodromy, prove the HPT coarsening formula through coarse-constructible limit closure and atomic localization, and compute the noncommuting triangle for the nonconical circle. Define categorical finiteness and explain its generator calculation, followed by compact subanalytic triangulation and the real-algebraic compactification argument. Central proof reductions and exact current version are now checked in audit/v3_EXODROMY_SOURCE_READING.md. Explain A.7.1 separately: open restriction of fixed-chain spaces is a homotopy pullback after replacing paths by short germs; stratumwise ordinary-space descent gives the infinity-categorical colimit. Its hypotheses do not include the extra assumptions of A.9.3.

### Finite comparisons, hypercovers, and the height of descent

Label: `sec:hypercoverings`. Responsible reader: `v3`.

**READING:** 150: 084,091; 151: 003,005,007,009,011,012,013,014,015,017,018,019,020,021,022,023,024,025.

**IDEAS:** v3-I12 [row 201]; v3-I14 [row 203]; v3-I15 [row 204]; v3-I16 [row 205]; v3-I17 [row 206]; v3-I52 [row 241].

**RESULTS_CITED:** E:RESEARCH_SA10:B5.2 [row 155]; E:RESEARCH_SA10:B5.5 [row 156]; E:RESEARCH_SA10:B6.1 [row 157]; E:RESEARCH_SA10:B5.1 [row 162]; E:RESEARCH_SA10:B5.3 [row 163]; E:RESEARCH_SA10:B5.4 [row 164]; E:RESEARCH_SA10:B5.6 [row 165]; E:RESEARCH_SA10:B5.7 [row 166]; E:RESEARCH_SA10:B5.8 [row 167]; E:RESEARCH_SA10:B5.9 [row 168]; E:RESEARCH_SA10:B5.10 [row 169]; E:RESEARCH_SA10:B6.2 [row 170]; E:RESEARCH_SA10:B6.3 [row 171]; V:TUBES:thm-pointwise-descent [row 175]; V:TUBES:cor-sharp-intersections [row 176].

**LITERATURE:** Grandis, M. (2001). Finite sets and symmetric simplicial sets. Theory and Applications of Categories,8(8),244–252. [row 67]; Macpherson, A. W. (2020). An alternative to hypercovers. arXiv:2008.11912v2. [row 68]; Lurie, J. (2017). Higher Algebra (18 September 2017 manuscript). [row 74].

**FIELD:** 2612.00412v1 [row 58].

**Unit Finite comparisons, hypercovers, and the height of descent.**

**order:** 6

**primary ranges:** 150:072–099;151:003–025

**ideas:** v3-I12;v3-I14;v3-I15;v3-I16;v3-I17;v3-I52

**results:** E:RESEARCH_SA10:B5.2;E:RESEARCH_SA10:B5.5;E:RESEARCH_SA10:B6.1;E:RESEARCH_SA10:B5.1;E:RESEARCH_SA10:B5.3;E:RESEARCH_SA10:B5.4;E:RESEARCH_SA10:B5.6;E:RESEARCH_SA10:B5.7;E:RESEARCH_SA10:B5.8;E:RESEARCH_SA10:B5.9;E:RESEARCH_SA10:B5.10;E:RESEARCH_SA10:B6.2;E:RESEARCH_SA10:B6.3;V:TUBES:thm-pointwise-descent;V:TUBES:cor-sharp-intersections

**literature:** Grandis, M. (2001). Finite sets and symmetric simplicial sets. Theory and Applications of Categories,8(8),244–252.;Macpherson, A. W. (2020). An alternative to hypercovers. arXiv:2008.11912v2.;Lurie, J. (2017). Higher Algebra (18 September 2017 manuscript), TheoremA.3.1, pp.1412–1417, checked by read_v2.

**field:** 2612.00412v1

**exposition sequence:** Start with coordinate face, degeneracy and permutation maps. Work the corrected low-degree normal form and the all-degree missing-relation countermodel. Define the coend extension and prove the forest/full-flatness distinction using local elements and the two-cone diagonal. Draw the ordinary and symmetric implication patterns only after the explicit Čech, Δ[1], C2 and continuous-simplex examples. Distinguish derived, ordinary simplicial and affine symmetric realization. Give slice shapes, hypercompletion and the Artin–Mazur target separately; work the matching-degree cocycle examples and all-index subdivision criterion. Finally prove the open-diagram membership theorem, its point-supported necessity and sharp n+3 intersection bound; compare Macpherson’s stronger atlas hypothesis. Explain the closed-flag spectral sequence through its stalk resolution.

### Gluing a sheaf across a closed part

Label: `sec:recollement`. Responsible reader: `root`.

**READING:** 121: 039.

**IDEAS:** R-I09 [row 10].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; The Stacks Project Authors. (2026). Sheaves on spaces. [row 34]; Haine, P. J., Porta, M., & Teyssier, J.-B. (2026). Exodromy beyond conicality (arXiv:2401.12825v2). Accepted for Journal of Topology according to the current primary record. [row 73].

**FIELD:** doi:10.1007/s00032-024-00404-w [row 15].

**Unit Gluing a sheaf across a closed part.**

**plan:** Define the open and closed restrictions and their comparison through nearby sections. Construct the sheaf from the triple by the fiber-product condition and prove inverse recovery. Work the half-interval with two distinct gluing maps; keep the draft's unconstructed left adjoint as a separate question.

### Neighbourhood germs and the missing overlap maps

Label: `sec:tubes`. Responsible reader: `v3`.

**READING:** 150: 007,008,010,012,013,014,015,016,017,018,019,020,021,022,023,024,030,032,033,034,035,036,037,064,065,066,073,074,075,076,085,086,087,088; 151: 057,058,059,060,061,062,063,064,065,066,067,068,069,071.

**IDEAS:** v3-I06 [row 195]; v3-I21 [row 210]; v3-I55 [row 244]; v3-I56 [row 245].

**RESULTS_CITED:** E:RESEARCH_SA10:A1.3 [row 161]; V:TUBES:prop-synchronized-tubes [row 178]; V:TUBES:prop-tube-collapse [row 179]; V:TUBES:prop-tube-basechange [row 180]; V:TUBES:prop-normal-map [row 181]; V:TUBES:ex-tube-parallel-rotations [row 183]; V:TUBES:prop-uniform-tube [row 184]; V:TUBES:prop-tame-germ [row 185].

**LITERATURE:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3. [row 71].

**FIELD:** hexagon:2611.00125v3 [row 2]; 2612.00412v1 [row 58].

**Unit Neighbourhood germs and the missing overlap maps.**

**order:** 5

**primary ranges:** 150:018–024,072–091;151:057–075

**ideas:** v3-I06;v3-I21;v3-I55;v3-I56

**results:** E:RESEARCH_SA10:A1.3;V:TUBES:prop-synchronized-tubes;V:TUBES:prop-tube-collapse;V:TUBES:prop-tube-basechange;V:TUBES:prop-normal-map;V:TUBES:ex-tube-parallel-rotations;V:TUBES:prop-uniform-tube;V:TUBES:prop-tame-germ

**literature:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3.

**field:** 2611.00125v3;2612.00412v1

**exposition sequence:** Define the pro-neighbourhood and punctured pro-neighbourhood before using any limit. Compute their collapsed inverse limits and the exact pullback-cofinality criterion. Work the doubled-support pullback failure and introduce the fixed-index removal formula. Build synchronized actual open intersections, then give the successor and full-incidence counterexamples with their sheaf arrows. Explain uniform representation through recollement and the Hawaiian earring. Finish with the weaker forward-tame homotopy-link theorem, explicitly separate from conical charts. The circle parallel-arrow example is stated once at its parent-owned primary locus and cross-referenced here.

### Collar data and controlled recursive cuts

Label: `sec:collars`. Responsible reader: `v3`.

**READING:** 150: 025,026,027,028,029,031,050; 156-2: 014.

**IDEAS:** v3-I08 [row 197].

**RESULTS_CITED:** E:RESEARCH_SA10:C2.03 [row 173]; E:RESEARCH_SA10:C2.05 [row 174].

**LITERATURE:** Albin, P., Leichtnam, É., Mazzeo, R., & Piazza, P. (2012). The signature package on Witt spaces. Annales scientifiques de l’École Normale Supérieure,45(2),241–310. [row 75]; Albin, P. (2016). On the Hodge theory of stratified spaces. arXiv:1603.04106v1. [row 76].

**Unit Collar data and controlled recursive cuts.**

**order:** 4

**primary ranges:** 150:032–041,065–071;156-2:002–005

**ideas:** v3-I08

**results:** E:RESEARCH_SA10:C2.03;E:RESEARCH_SA10:C2.05

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Distinguish collar parametrization, collar image, marked outer face and retained retraction. Give the one-radius perturbation counterexample and identify the additional all-level control identity. Present the marked-cone ambiguity before describing a valid reconstruction category. Root supplies the full collar-space and concordance results; this section cross-refers to them rather than restating the theorems under weaker hypotheses.

### A three-level resolved boundary

Label: `sec:resolved-strata`. Responsible reader: `root`.

**READING:** 121: 041,042,043,044,045,046,047; 119: 152.

**IDEAS:** R-I10 [row 11].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Albin, P., Leichtnam, É., Mazzeo, R., & Piazza, P. (2012). The signature package on Witt spaces. Annales scientifiques de l’École Normale Supérieure,45(2),241–310. [row 75]; Albin, P. (2016). On the Hodge theory of stratified spaces. arXiv:1603.04106v1. [row 76].

**Unit A three-level resolved boundary.**

**plan:** Introduce dimensions r,r+s,r+s+t and all resolved pieces before the diagram. Compute both link-fiber dimensions, identify the shared boundary, form the middle gluing and then the outer collapse. Work a product-cone model so the compatibility conditions have concrete content.

### Local relations and effective quotient topoi

Label: `sec:foliation-topoi`. Responsible reader: `root`.

**READING:** 119: 145,146.

**IDEAS:** R-I27 [row 28].

**RESULTS_CITED:** E:RESEARCH_SA20:A.701 [row 2]; R:SA20:A.702 [row 36]; R:SA20:A.703 [row 37]; R:SA20:A.704 [row 38].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2]; Kock, A., & Moerdijk, I. (1992). Every étendue comes from a local equivalence relation. [row 25].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Local relations and effective quotient topoi.**

**plan:** Define local equivalence relations, invariant sheaves, local kernels and marked geometric morphisms. Compute the circle torsor counterexample. Explain the Kock–Moerdijk étale-atlas construction and the four SA20 recognition statements with their essential-image conditions and marked/unmarked Hom distinction.

### Logical coordinates for an étendue

Label: `sec:topos-coordinates`. Responsible reader: `root`.

**IDEAS:** R-I28 [row 29].

**RESULTS_CITED:** R:WRIGLEY:coordinates [row 47].

**LITERATURE:** Wrigley, J. L. (2026). On the theories classified by an étendue. [row 26].

**FIELD:** doi:10.1112/blms.70430 [row 9].

**Unit Logical coordinates for an étendue.**

**plan:** Define geometric theory, coordinate object, coordinate type and strong uniform rigidity. Explain the localic slice/reflection proof and coherent specialization. Work finite-field basis tuples and torsors; distinguish ordinary rigidity from the stronger condition.

### Forgetting a marking as a test of categorical strata

Label: `sec:charney-lee`. Responsible reader: `root`.

**IDEAS:** R-I29 [row 30].

**RESULTS_CITED:** R:CHARNEY:1.1 [row 44]; R:CHARNEY:5.2 [row 45]; R:CHARNEY:6.1 [row 46].

**LITERATURE:** Jansen, M. Ø. (2023). Moduli stack of stable curves from a stratified homotopy viewpoint. [row 27]; Maltsiniotis, G. (2009). Asphericity structures, smooth functors, and fibrations. [row 28]; Kent, R. P., Leininger, C. J., & Schleimer, S. (2009). Trees and mapping class groups. [row 29].

**FIELD:** hexagon:2611.01423v2 [row 3].

**Unit Forgetting a marking as a test of categorical strata.**

**plan:** Define the entrance/exit conventions, multicurves, twist subgroups and right cosets. Derive normalized outgoing and incoming categories, tail/bridge alternatives, BZ obstruction and tree contraction. Compute the plumbing meridians, Kan-extension variance and genus-two no-infimum example with a compact diagram.

### Two meanings of stratification

Label: `sec:crystals-placement`. Responsible reader: `root`.

**IDEAS:** R-I51 [row 52].

**FIELD:** hexagon:2612.00027v2 [row 4].

**Unit Two meanings of stratification.**

**plan:** Explain why a coherent infinitesimal stratification is descent along infinitesimal diagonal neighborhoods, whereas this book's strata are topological pieces. State only the placement and scope boundary; the current crystal comparison is fully read for this decision but its proofs belong to Book II.

## V.4. Towards a geometry of forms

### Orientations, sides, and global transport

Label: `sec:orientation`. Responsible reader: `v3`.

**READING:** 93: 031,033; 151: 037; 156-1: 015,016,017,018.

**IDEAS:** v3-I01 [row 190]; v3-I27 [row 216].

**Unit Orientations, sides, and global transport.**

**order:** 2

**primary ranges:** 93:031,033;151:029–034;156-1:016–023

**ideas:** v3-I01;v3-I27

**results:** No separate owned result row

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Begin with the orientation sheaf and its étale space, distinguished from a chosen global section. Derive the endpoint signs of an interval, the normal-side pairing, and the orientation local-system tensor formula in the locally flat setting. Later connect the segment-direction quotient to this model, retaining the primary noncollapse and global-consistency gaps. Do not silently use two sides for arbitrary wild codimension-one embeddings.

### Segment axioms and partial orders

Label: `sec:networks`. Responsible reader: `v3`.

**READING:** 156-1: 002,003,004,005,006,007,008,009,010,011,012,013,014,015,019,020,021,022,023,024,025,026,027; 156-2: 010.

**IDEAS:** v3-I25 [row 214]; v3-I26 [row 215]; v3-I28 [row 217]; v3-I35 [row 224].

**RESULTS_CITED:** R:V3:1561-restriction [row 196]; R:V3:1561-weak-F6 [row 197].

**LITERATURE:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3. [row 71].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Segment axioms and partial orders.**

**order:** 9

**primary ranges:** 156-1:002–015,024–027;156-3:007–017

**ideas:** v3-I25;v3-I26;v3-I28;v3-I35

**results:** R:V3:1561-restriction;R:V3:1561-weak-F6

**literature:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3.

**field:** 2611.00125v3

**exposition sequence:** Give the raw segment model and distinguish the evolving axiom versions. Reconstruct the bounded partial order with the additional F3′ local-filter condition and show its nontotal strict-cone example. Prove the arbitrary-restriction failure with all retained and omitted points specified. Separate weak interior-union F6 from full-union F6 using doubled terminal endpoints. Recover betweenness from unordered cut pieces and orient it with one anchor, including the comparability condition in weak degeneracies. Refer global direction transport back to orientation rather than claiming its unproved quotient theorem.

### Rives, moderate parts, and incomplete cut spaces

Label: `sec:network-cuttings`. Responsible reader: `v3`.

**READING:** 156-2: 007,008,009,015,016,017,018,019; 156-3: 002,003,004,005,006,007,008,009,010,011,012,013,014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,031,032,033,034,035,036,037,038,039,040,041.

**IDEAS:** v3-I31 [row 220]; v3-I32 [row 221]; v3-I33 [row 222]; v3-I34 [row 223]; v3-I36 [row 225]; v3-I37 [row 226]; v3-I38 [row 227].

**LITERATURE:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3. [row 71].

**FIELD:** hexagon:2611.00125v3 [row 2]; arXiv:2112.06859 [row 66]; arXiv:1803.00394 [row 67].

**Unit Rives, moderate parts, and incomplete cut spaces.**

**order:** 11

**primary ranges:** 156-2:005–019;156-3:002–006,018–041

**ideas:** v3-I31;v3-I32;v3-I33;v3-I34;v3-I36;v3-I37;v3-I38

**results:** No separate owned result row

**literature:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3.

**field:** 2611.00125v3;arXiv:2112.06859;arXiv:1803.00394

**exposition sequence:** Define cutting loci with overlap cores and side germs, then the Boolean algebra of rives and its relative spectrum. Prove the germ injection and retain the precise scope of open iff zero; paracompact surjectivity and general cut-space regularity remain distinct questions. Work the twin-point topology and strict/weak product filter examples. Explain failures of unrestricted hulls and interval normal forms. Compute the 4-,8-,32-element Boolean algebras separately, and exhibit the extra directional inverse-limit thread. End by identifying which proposed categorical and network reconstructions remain unproved.

### Closed ends, strings, and conical realization

Label: `sec:realization`. Responsible reader: `v3`.

**READING:** 156-2: 002,003,004,005,006,007,011,012,013,014.

**IDEAS:** v3-I29 [row 218]; v3-I30 [row 219].

**Unit Closed ends, strings, and conical realization.**

**order:** 10

**primary ranges:** 156-2:002–014

**ideas:** v3-I29;v3-I30

**results:** No separate owned result row

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Construct the quotient by a closed locus and identify precisely what a regular conic neighbourhood requires. Work both the disconnected two-interval string and the nonpunctual end example. Separate unreduced from reduced strings, unordered from ordered ends, and intrinsic quotient data from ambient-neighbourhood coverage. Do not assert uniqueness of an interval realization without its reduction and finiteness assumptions.

### Least carriers, residuals, and incidence subfigures

Label: `sec:figures`. Responsible reader: `forms`.

**READING:** 156-5: 002,003,004,005,006,007,008,009,010,011,012,013,014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,031,032,033,034,035,036,037,038,039,040,041,042,043,044,045,046,047,048,049.

**IDEAS:** forms-I01 [row 117]; forms-I02 [row 118]; forms-I03 [row 119]; forms-I04 [row 120]; forms-I05 [row 121]; forms-I06 [row 122]; forms-I72 [row 123]; forms-I73 [row 124]; forms-I07 [row 125]; forms-I08 [row 126]; forms-I09 [row 127]; forms-I10 [row 128]; forms-I11 [row 129]; forms-I70 [row 188].

**RESULTS_CITED:** E:RESEARCH_SA21:SA21-B-C4-false [row 89]; FORMS:deSilva:2.4.10 [row 147]; FORMS:deSilva:4.2.1 [row 148]; FORMS:deSilva:6.1.1 [row 149].

**LITERATURE:** Grothendieck, A. (1986). Vers une géométrie des formes, cotes 156-5, 156-8, 156-9. [row 49]; RESEARCH_SA21. (2026, November 19). Recovered source study of cote 156. [row 50]; Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés, Version 3. Hexagon 2611.00125v3. [row 52]; de Silva, V. (2026, October 10). Topological realizations of finite posets. arXiv:2610.15099v1. [row 63].

**FIELD:** hexagon:2611.00125v3 [row 2]; de Silva, arXiv:2610.15099v1 [row 53].

**Unit F01.**

**idea ids:** forms-I01;forms-I02

**result ids:** FORMS:deSilva:2.4.10

**reader statement:** Define a figure by its retained subsets, nonempty residual pieces, and least containing stratum. Prove the exact correspondence with the finite carrier map to its incidence poset; characterize incidence subfigures as lower families.

**proof plan:** For each point choose its least carrier, prove X_p=m⁻¹(↓p), and identify the residual as m⁻¹(p). Show that taking a lower family retains every lower face. Separate finite intersection coverage from any infinite version; the latter needs an actual least-carrier hypothesis.

**worked example:** On L={a,b,c} use strata {a}, {a,b}, L. Compute all three residuals, the map m, all lower subfigures, and the four raw subcollections that fail incidence closure. Then use an exhausted top stratum to exhibit an empty residual.

**assumptions and status:** De Silva permits empty residuals; the primary retained-stratum convention does not. Do not equate an arbitrary indexed family, an admissible figure, and its incidence-closed subfigure lattice.

**source locators:** 156-5/002–009; READING/156-5.md, initial ranges; de Silva Propositions 2.4.9–2.4.10; FIELD_forms_realization_current.md §2.

**Unit F02.**

**idea ids:** forms-I03;forms-I04

**result ids:** E:RESEARCH_SA21:SA21-B-C4-false

**reader statement:** State the conditions under which two figures glue, then explain why the full model is not globally connected under the proposed incidence axiom C4. Give the component classification, not just the first counterexample.

**proof plan:** Check least carriers and residual coverage in the glued family. For C4 isolate the elementary top figure and the pairs attached to a co-singleton; prove the remaining figures are linked when at least two unused points supply a bridge. Treat the two-point ground set separately.

**worked example:** Glue two closed intervals along their common endpoint and list the resulting strata. Independently enumerate the five elementary figures on a two-point set and exhibit components of sizes 1,2,2; on three points draw the bridge requiring two unused points.

**assumptions and status:** Bounded joins are not unrestricted unions. The primary C4 proposal is refuted; the recovered SA21 classification supplies the replacement. Do not infer a product decomposition from the false connectedness assertion.

**source locators:** 156-5/010–015; SA21 axioms Theorem 3.1 and Corollary 3.2, source lines 1465–1569; SUPPORTS_reconstruction.md §16; Hua Part 28 lines 183–270.

**Unit F03.**

**idea ids:** forms-I05;forms-I06;forms-I07;forms-I72;forms-I73

**reader statement:** Compute powerset and regular-open support prototypes and distinguish memberwise geometry from familywise finiteness. Separate incidence inclusion from refinement, define the carrier map of a refinement, and prove how restriction deletes strata whose residuals disappear. Explain jointly labelled common refinements with the correct factorization direction.

**proof plan:** Track a refined point through its unique coarse carrier. For restriction, compute surviving residuals before deciding which strata remain. For two subdivisions, use pairs of coarse labels and verify the induced lower relations and carrier factorizations explicitly.

**worked example:** Subdivide a closed interval at one point; list both incidence orders. Pull the figure back to one endpoint and then to both endpoints, showing how an elementary interval becomes either one point or two components. Combine two different breakpoint subdivisions and calculate both carrier fibres.

**assumptions and status:** A pullback need not preserve elementary type even when its support is nonempty. The corrected direction at 156-5/026 must be stated algebraically; the English page is absent and the French reading remains the source.

**source locators:** 156-5/016–031; READING/156-5.md corresponding ranges and flags; compare 156-8/055–059 and 156-9/130–132 without duplicating their full later discussion.

**Unit F04.**

**idea ids:** forms-I08;forms-I09;forms-I10

**reader statement:** Translate the figure into the closed-lower Alexandrov convention. State and prove the coarsest extension of a prescribed finer topology on a closed part, while distinguishing the stronger uniqueness claim that fails.

**proof plan:** Compute closures as principal lower sets and show the reversal between refinement and inclusion of specialization relations. Construct the least admissible extension relation and prove its universal property. Test the literal closure formula and the weaker finality conditions against the small counterexample.

**worked example:** Use a,c below b on three points. Separate a and c on the closed part, list all admissible extension orders, compute the closure of b in the coarsest extension and in the extension with c isolated, and order the choices.

**assumptions and status:** State which equivalence of topological presentations forgets empty labels. A coarsest extension is not the same as a unique extension under weaker restriction/finality conditions. Root’s separate SA21 uniqueness anchor should be cross-referenced rather than silently assumed.

**source locators:** 156-5/032–046; READING/156-5.md; Hua Part 28 lines 183–270; de Silva Proposition 3.1.1 for the topology convention; root-owned SA21 extension records.

**Unit F05.**

**idea ids:** forms-I11;forms-I70

**result ids:** FORMS:deSilva:4.2.1;FORMS:deSilva:6.1.1

**reader statement:** Explain how a finite carrier system becomes a CL realization after adding link cofibrancy and contractible pieces. State the carrier extension theorem, uniqueness up to carried homotopy, and the lower-fibre form of finite Quillen A.

**proof plan:** Prove the elementary extension lemma by contraction and the homotopy extension property. Add minimal missing indices, using separation to identify the attaching link. Use a product interval for uniqueness. Push a CL realization along an order map and identify its new pieces with realizations of the lower fibres.

**worked example:** Build the order complex of the three-stratum chain. Compute lower links and cone pieces. Give a carrier map whose comma fibres each have a terminal element, write their contractions, and contrast a map with a two-point discrete fibre.

**assumptions and status:** Finiteness, cofibrations, contractible pieces, and the direction of the fibre are actual hypotheses. Nonempty fibres alone are insufficient. Attribute Quillen A classically and the recent CL proof organization to de Silva; make no novelty claim.

**source locators:** 156-5/047–049; de Silva Theorems 4.2.1, 5.1.3, 6.1.1–6.1.2; FIELD_forms_realization_current.md §§3–4.

### Finite tame covers and the opposite nerve

Label: `sec:forms-realization`. Responsible reader: `forms`.

**RESULTS_CITED:** FORMS:deSilva:7.3.1 [row 150].

**LITERATURE:** de Silva, V. (2026, October 10). Topological realizations of finite posets. arXiv:2610.15099v1. [row 63].

**FIELD:** de Silva, arXiv:2610.15099v1 [row 53].

**Unit R01.**

**idea ids:** forms-I70

**result ids:** FORMS:deSilva:7.3.1

**reader statement:** Explain why a finite good cover in a closed tame class makes its union a CL realization of the opposite nerve.

**proof plan:** Assign a point the full set of cover members containing it. Verify this is least in the opposite order, identify the carrier pieces as intersections, and use the tame cofibration and contractibility assumptions. State the naturality map with its cover labels.

**worked example:** For three closed arcs forming a good cover of a circle, calculate the nonempty intersection labels and the cycle nerve; identify each carrier label and check that triple intersection is empty.

**assumptions and status:** This is a comparison written by the reader of the source, not a second primary-reading line. Retain finite cover, closed-set, and cofibration assumptions; do not extend to an arbitrary infinite singleton cover.

**source locators:** de Silva Theorems 7.3.1–7.3.2; FIELD_forms_realization_current.md §5; 156-5 least-carrier and homotopy passages supply the primary point of comparison.

### From retained subsets to abstract elemental objects

Label: `sec:figures-and-strata`. Responsible reader: `root`.

**READING:** 156-4: 002,003,004,088,089; 156-6: 002,035,036.

**IDEAS:** R-I30 [row 31]; R-I36 [row 37]; R-I39 [row 40].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit From retained subsets to abstract elemental objects.**

**plan:** Reconstruct the early finite figure/residual calculus before invoking the later axioms. Calculate a nested interval and the failure of arbitrary subcollections. Cross-reference the final figure presentation already explained by the primary reader, separating duplicate formulations from new restrictions.

### Three orders and a deployment

Label: `sec:forms-order`. Responsible reader: `root`.

**READING:** 156-4: 005,009,010,011,012,013,060,061; 156-6: 003,004,005,006,007,008,010,015,016,017,018,021.

**IDEAS:** R-I37 [row 38].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Three orders and a deployment.**

**plan:** Define incidence, refinement and open refinement with their types, then JF and ΩF. Explain finite type versus arbitrary lower families, extra affine presentation data and antisymmetry. Calculate a finite interval deployment and an infinite antichain below a maximum.

### Constituents and bounded joins

Label: `sec:forms-lattices`. Responsible reader: `root`.

**READING:** 156-4: 054,055,056,057,058,062,063,064,065,066; 156-6: 012.

**IDEAS:** R-I33 [row 34]; R-I34 [row 35].

**RESULTS_CITED:** R:SA21:prime-representation [row 51].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Constituents and bounded joins.**

**plan:** Explain exactly where the early irreducibility condition was replaced by complete join primality. Derive the downset representation in the valid case and use M3 as a pointer to the full final-configuration theorem, stated once by the later-section writer. Do not attribute the invalid early hypothesis to the corrected page.

### Least carriers and restricted figures

Label: `sec:forms-refinement`. Responsible reader: `root`.

**READING:** 156-4: 014,015,016,017,018,019,040,041,042,043,044,045,046,047,048,049,050,051,052,053,070,071,072,073,074,076,077,078,079,080,081,082,083,084,085,086,087; 156-6: 006,011,013,014,016,020,021,022,023,024,026,027,028,029,030,031,032,033,034,051,065,066,067.

**IDEAS:** R-I31 [row 32]; R-I32 [row 33]; R-I35 [row 36]; R-I38 [row 39]; R-I42 [row 43].

**RESULTS_CITED:** E:RESEARCH_SA21:SA21-B-preliminary-admissibility [row 6]; R:SA21:Atstar [row 39]; R:SA21:C-carriers [row 40]; R:SA21:carrier-calculus [row 52]; R:SA21:C6-C8 [row 53]; R:SA21:Cont-bridge [row 54].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Least carriers and restricted figures.**

**plan:** Present the preliminary infinite-family counterexample, shortened C6–C8 countermodel, corrected five-condition local system and pulled-back residual rule. Work all small models with relations displayed, and prove carrier composition and the exact refinement implications that survive.

### Internal witnesses and local representation

Label: `sec:forms-loci`. Responsible reader: `root`.

**READING:** 156-6: 007,046,047,051,055,072,073,093,094.

**IDEAS:** R-I41 [row 42].

**RESULTS_CITED:** R:PRIMARY:local-shadow [row 55].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Internal witnesses and local representation.**

**plan:** Define loci, the small shadow model and the local representation axiom. Prove the trivial-refinement degeneration and distinguish injective shadows from order reflection. Calculate the two-atom lattice map and its failure to preserve meets.

### Compatibility and disjointness

Label: `sec:forms-compatibility`. Responsible reader: `root`.

**READING:** 156-4: 006,007,008,029,030,031,032,059,060,061; 156-6: 009,019,025,054,056,057,058,059,060,061,062,063,064,073,078,079,090.

**IDEAS:** R-I43 [row 44].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Compatibility and disjointness.**

**plan:** State both locus-detection and compatible-open-stratum disjointness axioms. Prove hereditary disjointness and least common carrier identities with the actual compatibility assumptions. Work the two-arc circle and distinguish strict simplicial presentation from the geometric figure.

### Maps of lower-set lattices

Label: `sec:forms-morphisms`. Responsible reader: `root`.

**READING:** 156-6: 037,038,039,040,041,042,043,044,045,048,049,050,051,052,053,092,093,094.

**IDEAS:** R-I40 [row 41].

**RESULTS_CITED:** R:HUA:downset-inverse-image [row 56].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Maps of lower-set lattices.**

**plan:** Give the complete union/intersection representation theorem by a unique order-map inverse image, including the least-witness argument. Calculate why finite unions admit the point-at-infinity counterexample and why preorders lose uniqueness. Refer forward to saturated support correspondences as a different morphism category.

### Three relations and the evolving axiom lists

Label: `sec:workshops`. Responsible reader: `forms`.

**READING:** 156-8: 002,003,004,006,008,009,010,011,012,013,014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,031,032,033,034,035,039,040,042,043,044,045,046,047,048,049,050,051,052,053,054,055,056,057,058,059,068,069,070,071,072,073,074,075,076,077,078,079,080,081,082,083,084,085,086,087,088,089,090,091,092,093,094,095,096,097,098,099,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127; 156-9: 002,003,004,005,006,007,008,009,010,011,012,013,014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,031,032,033,034,035,036,037,038,039,040,041,042,043,044,045,046,047,048,049,050,051,052,053,054,055,056,057,058,059,060,076,077,078,079,080,081,082,083,084,085,086,087,088,109,111,113,115,116,117,118,119,120,121,122,123,124,125,126,127,128,138,139.

**IDEAS:** forms-I12 [row 130]; forms-I13 [row 131]; forms-I14 [row 132]; forms-I15 [row 133]; forms-I16 [row 134]; forms-I17 [row 135]; forms-I18 [row 136]; forms-I19 [row 137]; forms-I20 [row 138]; forms-I22 [row 140]; forms-I23 [row 141]; forms-I24 [row 142]; forms-I25 [row 143]; forms-I26 [row 144]; forms-I27 [row 145]; forms-I28 [row 146]; forms-I29 [row 147]; forms-I30 [row 148]; forms-I31 [row 149]; forms-I32 [row 150]; forms-I33 [row 151]; forms-I34 [row 152]; forms-I35 [row 153]; forms-I36 [row 154]; forms-I37 [row 155]; forms-I38 [row 156]; forms-I39 [row 157]; forms-I40 [row 158]; forms-I41 [row 159]; forms-I43 [row 161]; forms-I50 [row 168]; forms-I51 [row 169]; forms-I52 [row 170]; forms-I53 [row 171]; forms-I54 [row 172]; forms-I55 [row 173]; forms-I56 [row 174]; forms-I60 [row 178]; forms-I62 [row 180]; forms-I63 [row 181]; forms-I64 [row 182]; forms-I65 [row 183]; forms-I66 [row 184]; forms-I69 [row 187].

**RESULTS_CITED:** E:RESEARCH_SA21:SA21-B-M3 [row 90]; V:SUPPORTS:thm-forms-puncture [row 91]; V:SUPPORTS:thm-forms-class [row 92]; V:SUPPORTS:thm-forms-completion [row 93]; V:SUPPORTS:cor-forms-harding [row 94]; V:SUPPORTS:lem-forms-delete [row 95]; V:SUPPORTS:lem-forms-trace [row 96]; V:SUPPORTS:cor-forms-kcomplete [row 97]; V:SUPPORTS:ex-forms-square [row 98]; V:SUPPORTS:prop-forms-block [row 99]; V:SUPPORTS:prop-forms-flags [row 100]; V:SUPPORTS:ex-forms-openparts [row 101]; V:SUPPORTS:prop-forms-events [row 102]; V:SUPPORTS:prop-forms-cells [row 103]; V:SUPPORTS:ex-forms-torus [row 104]; V:SUPPORTS:rem-forms-powerset [row 105]; V:SUPPORTS:prop-forms-cellrefine [row 106]; E:RESEARCH_SA21:SA21-A01 [row 109]; E:RESEARCH_SA21:SA21-A02 [row 110]; E:RESEARCH_SA21:SA21-A03 [row 111]; E:RESEARCH_SA21:SA21-A04 [row 112]; E:RESEARCH_SA21:SA21-A05 [row 113]; E:RESEARCH_SA21:SA21-A05a [row 114]; E:RESEARCH_SA21:SA21-A06 [row 115]; E:RESEARCH_SA21:SA21-A07 [row 116]; E:RESEARCH_SA21:SA21-A08 [row 117]; E:RESEARCH_SA21:SA21-A09 [row 118]; E:RESEARCH_SA21:SA21-A10 [row 119]; E:RESEARCH_SA21:SA21-A11 [row 120]; E:RESEARCH_SA21:SA21-A12 [row 121]; E:RESEARCH_SA21:SA21-A13 [row 122]; E:RESEARCH_SA21:SA21-A14 [row 123]; E:RESEARCH_SA21:SA21-A14a [row 124]; E:RESEARCH_SA21:SA21-A15 [row 125]; E:RESEARCH_SA21:SA21-A16 [row 126]; E:RESEARCH_SA21:SA21-A17 [row 127]; E:RESEARCH_SA21:SA21-A18 [row 128]; E:RESEARCH_SA21:SA21-A19 [row 129]; E:RESEARCH_SA21:SA21-A20 [row 130]; E:RESEARCH_SA21:SA21-A21 [row 131]; E:RESEARCH_SA21:SA21-A23 [row 133]; E:RESEARCH_SA21:SA21-A24 [row 134]; E:RESEARCH_SA21:SA21-A25 [row 135]; E:RESEARCH_SA21:SA21-A26 [row 136]; E:RESEARCH_SA21:SA21-A27a [row 137]; E:RESEARCH_SA21:SA21-A27 [row 138]; E:RESEARCH_SA21:SA21-A28 [row 139]; FORMS:primary:1569-139 [row 140]; FORMS:primary:1569-120 [row 141]; FORMS:JencaCorrection:1 [row 143]; FORMS:HJL:2.5 [row 144]; FORMS:Bjorner:3.1 [row 145]; FORMS:Winskel:2.8-2.10 [row 146].

**LITERATURE:** Grothendieck, A. (1986). Vers une géométrie des formes, cotes 156-5, 156-8, 156-9. [row 49]; RESEARCH_SA21. (2026, November 19). Recovered source study of cote 156. [row 50]; Hexagon 2612.00411v1. (2026, December 4). Jenča’s conjecture on interval orthogonality and Grothendieck’s support lattices. [row 51]; Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés, Version 3. Hexagon 2611.00125v3. [row 52]; Jenča, G. (2023). Orthogonality spaces associated with posets. Order, 40, 575–588. [row 53]; Harding, J. (1991). Orthmodular lattices whose MacNeille completions are not orthomodular. Order, 8(1), 93–103. doi:10.1007/BF00385817. [row 54]; Harding, J., & Kornell, A. (2024). Completely hereditarily atomic OMLs. Mathematica Slovaca, 74, 1107–1126. doi:10.1515/ms-2024-0080. [row 55]; Jenča, G. (2026). Correction: N-free posets and orthomodularity. Order, 43, Article 28. doi:10.1007/s11083-026-09742-3. [row 59]; Harding, J., Jenča, G., & Lindenhovius, B. (2026). From orthoposets to orthomodular posets. arXiv:2607.01259. [row 60]; Björner, A. (1984). Posets, regular CW complexes and Bruhat order. European Journal of Combinatorics, 5, 7–16. doi:10.1016/S0195-6698(84)80012-8. [row 61]; Winskel, G. (1989, April). An introduction to event structures. DAIMI Report Series, 18(278). doi:10.7146/dpb.v18i278.6655. [row 62].

**FIELD:** hexagon:2611.00125v3 [row 2]; 2612.00411v1 [row 47]; Jenča, doi:10.1007/s11083-026-09742-3; proof source arXiv:2607.19423 [row 49]; Harding–Jenča–Lindenhovius, arXiv:2607.01259 [row 50].

**Unit W01.**

**idea ids:** forms-I12;forms-I13;forms-I14;forms-I16

**reader statement:** Introduce incidence, full refinement, primitive internal disjointness, and the derived open refinement with their exact types. Present the strong common-parent axiom, its later comparable-pair weakening, and the conditions needed for local reconstruction.

**proof plan:** Prove least-carrier composition and the terminal-factor property under the strong list. Check the five-object countermodel to the shortened local list by writing every relation. Check the three-object common-parent example separating strong Mag4 from Mag4′. Keep the two locus axioms distinct.

**worked example:** Work first with a segment, its endpoints, and an interior subsegment. Then give the finite matrices for p,q,z,u,t showing pρu and uρt but not pρt. For a,b<c with identity open relation verify the weakened clause and show the missing a⊥b requirement.

**assumptions and status:** Axiom names change through the manuscript. Match formulas before importing a theorem or the earlier At13 witness. The omitted transitivity and missing locus nonemptiness are mathematical gaps, not automatically transcription slips.

**source locators:** 156-8/002–017,024–033; READING/156-8.md local reconstruction and weak Mag4 comparisons; exact recovered SA21 local axioms; root 156-6/082–086 for the later witness comparison.

**Unit W02.**

**idea ids:** forms-I17;forms-I18;forms-I19;forms-I20;forms-I22

**result ids:** E:RESEARCH_SA21:SA21-A20

**reader statement:** Separate prefigures, incidence-closed figures, indexed presentations, and external shadow representations. State exactly when an indexed family presents a figure and why faithful shadow data need not be fully faithful.

**proof plan:** Derive the monotonicity, nonempty-residual, and local-coverage requirements. Check external disjointness preservation separately from reflection of compatibility. Compute pullback by surviving residuals, and isolate the absent witness that blocks full faithfulness.

**worked example:** Use two discrete objects with no primitive disjointness but disjoint singleton shadows. Use the shadows {p}⊂{p,q} to show a faithful order embedding without a q-locus. Duplicate a label to produce an empty residual, and pull an interval back to its two endpoints.

**assumptions and status:** Do not identify a shadow inclusion with an incidence relation unless the model reflects it. Geometric support may remain nonempty while the top elementary object disappears. Compare the intrinsic faithful condition in W05 separately.

**source locators:** 156-8/034–073; SA21-A20, Theorem/Counterexample 1.22; READING/156-8.md; 156-9/130–132 provides the later continuation.

**Unit W03.**

**idea ids:** forms-I15

**result ids:** E:RESEARCH_SA21:SA21-B-M3;V:SUPPORTS:prop-forms-events;FORMS:Winskel:2.8-2.10

**reader statement:** State the finite configuration representation with distributive principal ideals, finite generation, and the compatibility rule. Explain the difference between equality-irreducibility and bounded-join primality.

**proof plan:** Use distributivity to write m=(m∧G)∨(m∧H), obtaining primality. Prove deployment sends bounded joins to unions, then build each finite lower clique by successive compatible joins. Recover distributivity from the downset representation. Relate finite configurations to compact elements of Winskel’s full configuration domain.

**worked example:** Compute deployments in M3 and show that joining two atoms introduces the third. Compare the volume’s order 0<d<a,b,c<1 and its missing clique {d,a,b}. Reconstruct a small prime event structure and list all its finite configurations.

**assumptions and status:** Compatibility is common upper bound; conflict is its failure. Primitive internal disjointness is a different relation. The figure poset need not itself contain all directed unions; the all-configuration domain is a completion.

**source locators:** 156-8/018–023; root 156-4/054–060; SA21-B-M3; supports Proposition 6.1; Winskel Definitions 2.1–2.9 and Theorems 2.8,2.10; FIELD_forms_events_adjointable.md §1.

**Unit W04.**

**idea ids:** forms-I23;forms-I41;forms-I43

**result ids:** E:RESEARCH_SA21:SA21-A01;E:RESEARCH_SA21:SA21-A02;E:RESEARCH_SA21:SA21-A03;E:RESEARCH_SA21:SA21-A04;E:RESEARCH_SA21:SA21-A21;E:RESEARCH_SA21:SA21-A25;FORMS:JencaCorrection:1

**reader statement:** Construct the complete ortholattice of polar-closed supports, identify spatios with that lattice structure, and distinguish removing a radical from identifying redundant points. State the Dacey basis test and the singleton-closure test for Booleanity.

**proof plan:** Prove triple polarity, closure, intersection meets, closure-of-union joins, and the complement identities. Reconstruct the order from orthogonality in a complete ortholattice. Prove the trace criterion for a dense generating orthosubspace. Derive the basis and pairwise tests in the precise SA21 formulations; present cographs only as a sufficient class.

**worked example:** Enumerate all polars for a four-vertex path, an edgeless two-point graph, and a complete orthogonality graph. Compute their singleton closures, bases, and failed or valid orthomodular identities. Give the five-vertex Boolean comparability example that refutes the converse cograph criterion.

**assumptions and status:** Every orthoset gives an ortholattice, not automatically an orthomodular or Boolean lattice. A radical/null convention changes the bottom subset but not the intended reduced support algebra. Dense presentations require the stated polar-generation test.

**source locators:** 156-8/074–081; 156-9/051–060,076–088; SA21-A01–A04,A21,A25; SUPPORTS_reconstruction.md §§1,17; Jenča 2022 Theorem 3.3.

**Unit W05.**

**idea ids:** forms-I24

**result ids:** E:RESEARCH_SA21:SA21-A12;E:RESEARCH_SA21:SA21-A13;E:RESEARCH_SA21:SA21-A14;E:RESEARCH_SA21:SA21-A14a;E:RESEARCH_SA21:SA21-A15

**reader statement:** State the exact restriction-to-loci theorem, the criterion for an atomic singleton support, and the regular-open realization under intrinsic faithfulness. Separate these from external shadow faithfulness and the mere presence of nondisjoint loci.

**proof plan:** Use MagL2 to replace each polar test by locus tests. Translate polar closure into interior-of-closure in the associated Alexandrov topology. Show atomicity is the absence of a strictly smaller nonzero singleton closure, equivalently the precise neighborhood condition. Check the faithfulness criterion with distinct atomic locus supports.

**worked example:** Calculate all Alexandrov open sets and regular opens for a short incidence chain. Compare an antichain, a dense order with no isolated points, and an order with isolated and nonisolated points; compute which point-symbol supports are atoms.

**assumptions and status:** The external two-shadow example from W02 remains a counterexample to an unqualified faithfulness equivalence. The atom criterion uses the exact direction of inclusion of orthogonality neighborhoods. The 156-7 all-family complement-exactness deduction is owned by v3 and should be cross-referenced once.

**source locators:** 156-8/082–089; SA21-A12–A15 and A14a; Hua Part 28 interval point-support passage; new_findings/1567_080_support_comparison.md for the separately assigned weaker hypothesis.

**Unit W06.**

**idea ids:** forms-I33;forms-I37;forms-I39;forms-I40

**result ids:** E:RESEARCH_SA21:SA21-A23

**reader statement:** Explain the programme of tame, spatial, and Boolean classes and the name change at scan 038. State spatial reconstruction only for the target retaining nonzero orthogonal labels, incidence order, and unique carriers. Treat sums, products, and co-supports as constructions whose closure conditions must be checked.

**proof plan:** Construct the ordered deployment object and recover incidence and carrier maps from it. Identify exactly which step fails after forgetting the order or residual condition. For a sum or product, verify closure under carriers rather than inferring the workshop from a product of figure sets.

**worked example:** Take two disjoint intervals and their sum; compare the figure sets and support lattices. Give two different ordered deployments with the same unlabelled shadow family and calculate the incidence information lost by forgetting the labels.

**assumptions and status:** The opening class diagram is a programme, not an already proved equivalence theorem. The words magasin and atelier swap roles; retain a notation table tied to formulas. Spatial reconstruction does not follow from the untyped set of support labels.

**source locators:** 156-9/002–004,029–033,038–050; SA21-A23, Theorem 1.25; READING/156-9.md spatial reconstruction ranges.

**Unit W07.**

**idea ids:** forms-I25;forms-I27;forms-I28;forms-I31;forms-I34;forms-I35;forms-I36

**result ids:** E:RESEARCH_SA21:SA21-A05;E:RESEARCH_SA21:SA21-A05a;E:RESEARCH_SA21:SA21-A14a

**reader statement:** Define point and open-interval symbols, their incidence, full/open refinement, and positional disjointness. Prove the strong workshop assertions for every poset, then identify the extra order hypotheses for faithfulness and divisibility. Extend the notation carefully to rays and end markers.

**proof plan:** Check each relation directly against endpoints; prove carrier existence by endpoint comparison. Classify finite positional chains, endpoint closure, and the five vertex types. Recompute the canceled V-poset polar calculation and isolate the part that actually survives. For rays, prove assertions only with their stated endpoint assumptions.

**worked example:** Write full relation tables for a three-point chain and for a,c<b. Compute {p_a}⊥={p_b,i_ab}, its double polar, and the support of i_ab. Remove an internal point and an outer endpoint, then compute Ψ, Δ, boundary, and lacuna. Give a connected order without global extrema that still has a finite lower ray.

**assumptions and status:** Do not impose a total order merely to define the workshop. Faithfulness, atomic point supports, and divisibility require different conditions. Internal and outer boundary conventions differ between the source ranges; show both rather than merging their formulas.

**source locators:** 156-8/090–110,119–127; 156-9/005–028; SA21 interval_axioms.tex and interval_atoms.tex, SA21-A05,A05a,A14a; Hua Part 28 lines 440–end.

**Unit W08.**

**idea ids:** forms-I26;forms-I29

**result ids:** V:SUPPORTS:prop-forms-flags;E:RESEARCH_SA21:SA21-A09;E:RESEARCH_SA21:SA21-A10

**reader statement:** Prove that finite positional interval prefigures have the stated Boolean support calculus for all their subfamilies. Explain how adjacent interval composition works at the polar level and why the infinite extension is false.

**proof plan:** Order the finite endpoint list, separate elementary cells, and compute the polar of each omitted portion. Show each subfamily and complementary subfamily give the required support decomposition. Prove the three-piece composition identity by equal polars. Identify the finite step that fails for an infinite prefigure.

**worked example:** List the 2^(n−1) full flag choices for n=3, with all supports and components. Compare {i_ab,p_b,i_bc} with i_ac. Work through the SA21 infinite counterexample completely, showing a maximal family whose support omits the required limiting contribution.

**assumptions and status:** Do not transfer finite Supp1 to arbitrary infinite figures. The all-poset polar identity and the simpler geometric classification have different hypotheses; the latter uses H where the former does not.

**source locators:** 156-8/097–102,111–115; supports Proposition 5.1; SA21-A09–A10; SUPPORTS_reconstruction.md §8.

**Unit W09.**

**idea ids:** forms-I62;forms-I63;forms-I64

**result ids:** V:SUPPORTS:thm-forms-completion;V:SUPPORTS:thm-forms-class;V:SUPPORTS:lem-forms-trace;V:SUPPORTS:cor-forms-kcomplete;E:RESEARCH_SA21:SA21-A06;E:RESEARCH_SA21:SA21-A26;E:RESEARCH_SA21:SA21-A27a;E:RESEARCH_SA21:SA21-A27

**reader statement:** State the split-order identification, the MacNeille completion of Kalmbach’s even-chain orthoposet, the chain-finite conditional-lattice characterization of orthomodularity, and the separate active-core criterion for Booleanity.

**proof plan:** Represent each point as the adjacent split quotient and each interval as the corresponding longer quotient. Decompose an arbitrary quotient into at most three distinguished pieces, proving trace and extension preserve polars. Establish join/meet density for the Kalmbach embedding. For chain-finite sufficiency, complete the endpoint blocks without infinite chains; for necessity, build the missing-join Dacey obstruction. Prove K(L) completeness exactly when every chain is finite.

**worked example:** Compute S(L) for a three-point chain and a V-poset. List the even-chain elements for a small bounded lattice. Use an infinite bounded height-two lattice to distinguish chain-finite from finite and refute the overly strong finite-cardinality completeness sentence.

**assumptions and status:** Conditional lattice means joins/meets for bounded pairs; arbitrary pairs need not be bounded. Keep the point-free quotient logic separate from full point-and-interval supports. Credit Harding–Kornell Proposition 3.13 for the earlier positive chain-finite completion direction.

**source locators:** supports Theorems 1.2–1.3, Lemma 4.1, Corollary 4.2; SA21-A06,A26–A27a; Harding–Kornell 2024 Proposition 3.13; SUPPORTS_reconstruction.md §§2,5–6.

**Unit W10.**

**idea ids:** forms-I65;forms-I66

**result ids:** V:SUPPORTS:thm-forms-puncture;V:SUPPORTS:lem-forms-delete;V:SUPPORTS:cor-forms-harding;V:SUPPORTS:prop-forms-block;E:RESEARCH_SA21:SA21-A28

**reader statement:** Explain how dense endpoint approximation can preserve interval logic while deleting a join. State the countable puncture theorem, the exact deletion hypothesis, Harding’s separation criterion, and the corrected principal-block spanning assertion.

**proof plan:** Prove tests against a removed endpoint can be replaced by tests from surviving approximants on both sides. Compute the missing join in D×D minus the origin and use the complete product lattice to obtain orthomodularity. Derive the infinite bounded-lattice criterion through the split order and Harding. For arbitrary bases in a lattice block, use endpoint cuts instead of a finite enumeration.

**worked example:** Write D={0}∪{±1/n}, exhibit two elements whose join would be the deleted origin, and trace the quotient tests approaching it. Compute the countable ladder obstruction. On two disjoint two-element chains, show why an unbounded quotient block is not closed; contrast a bounded nonlattice block whose maximal family fails to span.

**assumptions and status:** Both one-sided approximation conditions matter. Jenča v1 Corollary 4.5 needs boundedness, while its Lemma 4.6 has a separate arbitrary-basis problem. State the corrected scopes without claiming that every later version repeats the v1 error.

**source locators:** supports Theorem 1.1, Lemma 3.1, Corollary 1.4, Proposition 4.4; Harding 1991 Proposition 2.1 pp. 96–97; Jenča 2022 v1 Corollary 4.5/Lemma 4.6; SA21-A28; SUPPORTS_reconstruction.md §§3–4,7.

**Unit W11.**

**idea ids:** forms-I50;forms-I52

**result ids:** E:RESEARCH_SA21:SA21-A08;E:RESEARCH_SA21:SA21-A16;E:RESEARCH_SA21:SA21-A17;E:RESEARCH_SA21:SA21-A18;E:RESEARCH_SA21:SA21-A19;FORMS:HJL:2.5

**reader statement:** State both splitting identities for a comparable pair to lie in one Boolean subalgebra. Distinguish the clique two-neighborhood condition, the full figure support condition with incidence coverage, and Supp1 for every spatial figure, which is equivalent to global orthomodularity.

**proof plan:** Build the three possibly nonzero Boolean pieces from a comparable pair and prove both identities are necessary and sufficient. Translate the support operations into the two-neighborhood witness condition. Encode an arbitrary comparable pair by a two-stratum spatial figure for the global converse. Verify the hexagon and five-cycle counterexamples against the exact old and new axiom lists.

**worked example:** For a small Boolean algebra compute the three pieces explicitly and identify the fourth region as zero. Then use the four-vertex path and five-cycle to enumerate closed sets and demonstrate the failed relative complement. Compare with the square workshop, whose actual figures satisfy local conditions despite a globally nonorthomodular lattice.

**assumptions and status:** One splitting identity is insufficient in a general ortholattice. Universal quantification over spatial figures is stronger than over the actual figures of a fixed workshop. No old axiom label is transferred to a later list without matching its formula.

**source locators:** 156-9/109,111,115–117; SA21-A08,A16–A19; HJL comparable-pair lemma only; READING/156-9.md; SUPPORTS_reconstruction.md §17.

**Unit W12.**

**idea ids:** forms-I51;forms-I53

**result ids:** V:SUPPORTS:ex-forms-square;V:SUPPORTS:ex-forms-openparts;E:RESEARCH_SA21:SA21-A07;E:RESEARCH_SA21:SA21-A11;E:RESEARCH_SA21:SA21-A24;FORMS:primary:1569-120

**reader statement:** Compute the square interval supports, reconstruct the ten-element diagram, and distinguish the older eight-stratum open-support model. Use these calculations to explain the failed simplification of the flag commensurability criterion.

**proof plan:** Enumerate polar-closed sets and identify an actual orthomodular-law failure in each relevant model. For the ten-element order, give the eight Boolean-block unions plus the two extra elements and verify joins/complements. Compute the flag residual family and show that its admissibility alone does not force both adjacent splitting identities.

**worked example:** List the twenty square supports and compare its trivial point-free quotient logic. For the ten-element lattice, calculate a′<a with a∧C(a′)=0 and the resulting zero residual. In the older eight-stratum model, calculate separately the failed meet and relative-complement expressions.

**assumptions and status:** Do not call every nonorthomodular diagram the hexagon. The old model uses a different polarity on whole figures; replacing it by primitive internal disjointness changes the statement. A zero residual can satisfy admissibility while hiding the missing Boolean splitting.

**source locators:** 156-9/113,118–122; supports Example 4.3 and Example 5.2; SA21-A07,A11,A24; new finding FORMS:primary:1569-120; SUPPORTS_reconstruction.md §§8–9,17.

**Unit W13.**

**idea ids:** forms-I30;forms-I38;forms-I54;forms-I55

**reader statement:** Present constructible supports, finite lower ideals over refinement, moderation, saturation, and the requested transitivity of figure refinement as a research programme with explicit proved and unproved boundaries.

**proof plan:** Define each proposed class before comparing it with the complete polar lattice. Explain which finite unions/intersections are available and why completeness alone does not imply constructibility or a least closed envelope. At scan 123, state the exact dependence on commensurability and record the older counterexample locator without pretending its missing proof has been recovered.

**worked example:** In a dense interval compare finite unions of cell supports with an arbitrary subset of singleton shadows. Compute the finite lower ideals generated by two refinements. Formulate the least-envelope question on that example and show which operation leaves the constructible class.

**assumptions and status:** The secondary index item MP-SA21-116 records an older 18-element nontransitivity model, but its exact argument was not recovered in this run. Keep that limitation visible and do not manufacture a worked counterexample from its title. The complete support lattice is not automatically a compactology or a moderation theorem.

**source locators:** 156-8/116–118; 156-9/034–037,123–128; READING/156-9.md constructibility and unresolved older-model comparison; source recovery inventory.

**Unit W14.**

**idea ids:** forms-I56;forms-I60

**result ids:** FORMS:primary:1569-139

**reader statement:** Under the exact joint Boolean hypotheses, prove fibrewise support coverage equivalent to equality of total supports. Separate this from the later locus and incidence-maximality tests, and explain the role of the earlier At13 witness condition.

**proof plan:** Decompose the two figure supports in their common Boolean algebra and compare each carrier fibre. Then verify every relation and axiom in the four-object candidate model before computing its polars and maximal refinements. Show precisely how older At13 supplies the absent locus witness in the repaired implication.

**worked example:** Use M={P,Q,R,X}, open P<X and R<X, primitive P⊥Q only. List the six figures and four closed supports; compute |R|=|X|=top, the maximal refinement {P} below {X}, and its strictly smaller support. Identify the external witness Q and the absence of a disjoint open locus in X.

**assumptions and status:** The countermodel remains a candidate finding pending independent review; an older three-stratum failure was already recorded. Do not claim priority or contradiction with the concrete definable-cell theorem. Distinguish primitive disjointness, compatibility, refinement, and supports throughout.

**source locators:** 156-9/130–132,138–139; new_findings/1569_subdivision_countermodel.md and its certificate; root 156-6/082–086 and At13; old MP-SA21-123 history.

**Unit W15.**

**idea ids:** forms-I32;forms-I69

**result ids:** V:SUPPORTS:prop-forms-cells;V:SUPPORTS:ex-forms-torus;V:SUPPORTS:rem-forms-powerset;V:SUPPORTS:prop-forms-cellrefine;FORMS:Bjorner:3.1

**reader statement:** State the signed regular-cell realization theorem with spherical lower intervals, then contrast it with finite definable frontier-cell partitions and the simpler powerset-support model.

**proof plan:** Attach regular cells using Björner’s lower spheres; orient them by the prescribed fundamental boundary cycle. Prove singleton shadows force the full powerset support lattice. For definable subdivisions, retain outside cells when extending over a closed part and apply compatible triangulation to obtain finite common refinement.

**worked example:** Compute edge endpoint signs and triangle cancellation. Give the 9-vertex, 27-edge, 18-triangle torus obstruction to a formal three-cell. Refine a closed interval at two independent breakpoint sets and compute the coarsest extension over a closed subinterval. Include a definable cell whose closure is not a regular ball.

**assumptions and status:** Signed diamonds alone do not imply a sphere. Definable cells need not have ball closures. Closed-union and frontier assumptions are used in coarsest extension. The original Björner proof was read here; Coste’s original proof was read by root, with the conic face-compatibility step recorded there.

**source locators:** 156-8/004–006 for oriented maquettes; 156-5/016–031 and 156-8/024–028 for refinement/polyhedral comparisons; 156-9/124–128 for the tame agenda; supports Propositions 6.2,6.5, Example 6.3, Remark 6.4; Björner Proposition 3.1; Coste Theorem 4.4; FIELD_forms_realization_current.md §1.

### Maps on strata and extension to figures

Label: `sec:workshop-morphisms`. Responsible reader: `forms`.

**READING:** 156-8: 036,037,038,041,060,061,062,063,064,065,066,067; 156-9: 061,062,063,064,065,066,067,068,069,070,071,072,073,074,075,089,090,091,092,093,094,095,096,097,098,099,100,101,102,103,104,105,106,107,108,130,131,132,133,134,135,136,137,140.

**IDEAS:** forms-I21 [row 139]; forms-I42 [row 160]; forms-I44 [row 162]; forms-I45 [row 163]; forms-I46 [row 164]; forms-I47 [row 165]; forms-I48 [row 166]; forms-I49 [row 167]; forms-I57 [row 175]; forms-I58 [row 176]; forms-I59 [row 177]; forms-I61 [row 179]; forms-I67 [row 185]; forms-I68 [row 186]; forms-I71 [row 189].

**RESULTS_CITED:** V:SUPPORTS:prop-forms-corresp [row 107]; V:SUPPORTS:cor-forms-span [row 108]; E:RESEARCH_SA21:SA21-A22 [row 132]; FORMS:Craig-Haviar:2.5-repair [row 142]; FORMS:PasekaVetterlein:6.7 [row 151]; FORMS:PasekaVetterlein:6.9 [row 152].

**LITERATURE:** Grothendieck, A. (1986). Vers une géométrie des formes, cotes 156-5, 156-8, 156-9. [row 49]; RESEARCH_SA21. (2026, November 19). Recovered source study of cote 156. [row 50]; Hexagon 2612.00411v1. (2026, December 4). Jenča’s conjecture on interval orthogonality and Grothendieck’s support lattices. [row 51]; Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés, Version 3. Hexagon 2611.00125v3. [row 52]; Pinzón, C., Quintero, S., Ramírez, S., Rueda, C., & Valencia, F. (2022). Counting and computing join-endomorphisms in lattices (revisited). arXiv:2211.00781. [row 56]; Ischi, B. (2010). Orthocomplemented weak tensor products. Algebra Universalis, 64, 379–396. arXiv:1109.1658. [row 57]; Craig, A., & Haviar, M. (2026). Dual spaces of ortholattices. Order, 43, Article 38. doi:10.1007/s11083-026-09748-x. [row 58]; Harding, J., Jenča, G., & Lindenhovius, B. (2026). From orthoposets to orthomodular posets. arXiv:2607.01259. [row 60]; Paseka, J., & Vetterlein, T. (2025). Categories of orthosets and adjointable maps. International Journal of Theoretical Physics, 64, Article 164. doi:10.1007/s10773-025-06031-4. [row 64].

**FIELD:** hexagon:2611.00125v3 [row 2]; 2612.00411v1 [row 47]; Craig & Haviar, doi:10.1007/s11083-026-09748-x [row 48]; Harding–Jenča–Lindenhovius, arXiv:2607.01259 [row 50]; Paseka and Vetterlein, doi:10.1007/s10773-025-06031-4 [row 54].

**Unit M01.**

**idea ids:** forms-I21

**reader statement:** State the compatibility and carrier preservation conditions under which an elementary-object map extends to figures. Explain why an arbitrary monotone map need not supply that extension.

**proof plan:** Apply the proposed map to all constituents of a figure and check that they have a common target figure. Prove incidence closure and the carrier identities under the added conditions. Show the failure before imposing them.

**worked example:** Choose two compatible source strata whose chosen target images are incompatible. Compute the image family and show that no target figure contains it; repair the map by changing one target or imposing the exact compatibility condition.

**assumptions and status:** Order preservation, disjointness preservation, compatibility preservation, and support descent are separate properties. Keep this elementary extension theorem distinct from the later saturated-correspondence theorem.

**source locators:** 156-8/036–038,041,060–067; READING/156-8.md comorphism and restricted homomorphism ranges; later 156-9/061–075 comparison.

**Unit M02.**

**idea ids:** forms-I42

**reader statement:** Reconstruct the failed successive attempts to define a support map from a point or stratum map, then state the closed-inverse-test and singleton-closure consistency requirements that repair descent.

**proof plan:** For a proposed image operation, compare two generating subsets with the same polar closure. Identify when their image closures differ. Derive the closed inverse-test condition by testing against every target point; distinguish sufficient adjointability from the more general final relation conditions.

**worked example:** Give a finite map preserving the displayed disjointness pairs but sending equal source singleton supports to unequal target supports. List the offending inverse orthogonal set and show it is not closed.

**assumptions and status:** The earlier failed formulas are part of the mathematical development, not alternative accepted definitions. A pointwise map can preserve disjointness yet fail the closure equation needed for a support map.

**source locators:** 156-9/061–075; READING/156-9.md successive descent attempts; SA21 support correspondence lemmas; Paseka–Vetterlein Lemma 3.5 as the later comparison in M07.

**Unit M03.**

**idea ids:** forms-I44

**result ids:** E:RESEARCH_SA21:SA21-A22

**reader statement:** State the equivalence between the final saturated correspondences and complete join maps of support lattices, with closed rows, closed columns, the correct cograph convention, and dagger C f^r C.

**proof plan:** Construct the complete join map from a saturated relation and recover the relation from its singleton tests. Prove the two constructions inverse. Derive the right adjoint from the inverse polar tests and obtain the dagger by conjugating with complements. Verify composition through the induced join maps.

**worked example:** For small Boolean powersets, write a relation matrix, calculate the induced direct-image join map, its right adjoint, its dagger, and the closed cograph rows. Compute the composite with a second relation and verify the variance.

**assumptions and status:** A closed cograph is not the graph of a function. Closedness of all fibres alone does not identify it with a polar-closed set for the OR-product relation. Use only the final two-sided conditions, not the abandoned earlier definition.

**source locators:** 156-9/089–100; SA21-A22 Theorem 1.24; SUPPORTS_reconstruction.md §13; Hua Part 28 scoped correspondence statement.

**Unit M04.**

**idea ids:** forms-I45;forms-I46;forms-I47;forms-I67

**result ids:** V:SUPPORTS:prop-forms-corresp;V:SUPPORTS:cor-forms-span

**reader statement:** Show that complete join maps form a complete lattice while its meet and orthocomplement behavior differ from naive pointwise formulas. Compare the closed-row/column lattice with the OR-product support lattice and state the rectangular count and span obstruction.

**proof plan:** Derive the atom and coatom classification for Sup(M_n,M_m), including the matching terms. Reproduce Pinzón’s square-factor count and separate its prior 234 from the volume’s rectangular formula. Use unequal atom/coatom counts to rule out orthocomplementation; compare with Ischi’s earlier qualitative theorem under weak connectedness. Prove complement-preserving legs restrict span factorizations.

**worked example:** For n=m=4 compute 1+20+4+209=234 maps, 40 atoms, and 16 coatoms; separately enumerate the 114 OR-product supports. Give an explicit complete join map failing the restricted span factorization and compute why the required dagger-preservation identities would force an isomorphism.

**assumptions and status:** Do not attribute the number 234 as a new volume discovery. The OR-product and closed-fibre product have different definitions. The span obstruction concerns legs preserving arbitrary joins and complement, not all conceivable relational factorizations.

**source locators:** 156-9/101–104; supports Proposition 7.1 and Corollary 7.2; Pinzón et al. Theorem 1; Ischi Theorem 4.9; SUPPORTS_reconstruction.md §§14–15; FIELD_forms_classical_current.md.

**Unit M05.**

**idea ids:** forms-I48;forms-I49

**result ids:** V:SUPPORTS:cor-forms-span

**reader statement:** Classify the Boolean-powerset specializations of the different map laws by relations, partial functions, total functions, and disjoint nonempty rows. Prove that complement preservation by both a map and its dagger forces an isomorphism.

**proof plan:** Translate each lattice law into a statement about the relation rows and columns. Compute top preservation, disjointness, and complement preservation independently. Use the adjoint equations and both complement laws to derive inverse composites.

**worked example:** Take a relation on two- and three-point sets and vary one row from empty to singleton to a two-point set, recording which laws change. Reproduce the O6 example preserving orthogonality and top but failing complement.

**assumptions and status:** Top preservation plus orthogonality preservation is weaker than complement preservation outside the Boolean case. Do not promote one-sided complement preservation to invertibility.

**source locators:** 156-9/105–108; supports Corollary 7.2 and its preceding argument; Hua Part 28 final correspondence passage.

**Unit M06.**

**idea ids:** forms-I57;forms-I58;forms-I59;forms-I61

**reader statement:** Explain the special relation encoding inverse image of a partial function, the pointed convention for a null object, and the limited kernel/excision conclusions actually proved. Present the canceled quotient-order proposal as a distinct lifting problem.

**proof plan:** Type the partial inverse-image relation and compare it with a general workshop morphism. Check pointed incidence when adjoining zero. Prove the kernel is lower for the appropriate open relation, then exhibit why that need not make it polar closed. Carry out maquette excision explicitly; isolate the missing universal proof in a general workshop.

**worked example:** Use a partial function undefined on one source point, calculate its relation and kernel, and form the pointed quotient in the maquette case. Give a kernel lower in the open relation but not closed under double polarity. Compare generated quotient order with the stronger requirement that every comparable pair lift.

**assumptions and status:** General universal excision remains unproved in these pages. A generated order does not automatically lift all comparable pairs. Do not insert a polar-closed kernel or a universal quotient without its missing hypotheses.

**source locators:** 156-9/133–137,140; READING/156-9.md null-object, kernel, excision, and canceled final-page ranges; related primary pullback at 130–132.

**Unit M07.**

**idea ids:** forms-I68;forms-I71

**result ids:** FORMS:Craig-Haviar:2.5-repair;FORMS:PasekaVetterlein:6.7;FORMS:PasekaVetterlein:6.9

**reader statement:** Compare the final correspondence calculus with Craig–Haviar’s compact relational duality for general bounded ortholattices and Paseka–Vetterlein’s category of adjointable point maps. State each result at its actual strength and explain its different data.

**proof plan:** For Craig–Haviar, identify maximal disjoint filter–ideal pairs, the directed edge relation, and complement involution; supply the local separation repair to Lemma 2.5, while naming the imported general bounded-lattice representation. For adjointable maps, transfer polar tests, prove closure compatibility and the faithful dagger functor, then recover fullness only under atom-or-zero preservation in both directions.

**worked example:** For M4 list its twelve ordered unequal atom-pair dual points, edge condition a≠d, and complement involution. Separately compute the B2→B4 top-to-top join map and show that it has a saturated relation but no point-map lift from one proper point to two orthogonal proper points.

**assumptions and status:** Craig–Haviar is refereed and published 27 November 2026; its local proof repair is not a refutation of its theorem or a new duality. Paseka–Vetterlein’s general functor is faithful and essentially surjective, not generally full. Neither source identifies arbitrary saturated relations with function graphs.

**source locators:** Craig–Haviar Lemma 2.5, Proposition 4.2, Theorems 4.3–4.4; new_findings/Craig_Haviar_Lemma_2_5_repair.md; Paseka–Vetterlein Proposition 2.4, Lemmas 3.5–3.7, Theorems 6.7,6.9; FIELD_forms_events_adjointable.md §2.

## V.5. Analysis situs: testing the earlier axiom systems

### The two orders and the final primitive disjointness theory

Label: `sec:atelier-axioms`. Responsible reader: `v3`.

**READING:** 156-7: 002,003,004,005,006,007,008,009,010,011,012,013,014,015,016,017,018,019,020,021,022,023,024,025,026,027,028,029,030,031,032,033,034,035,051,052,061,102,109,110,111.

**IDEAS:** v3-I39 [row 228]; v3-I40 [row 229]; v3-I51 [row 240].

**Unit The two orders and the final primitive disjointness theory.**

**order:** 12

**primary ranges:** 156-7:002–018,102–114

**ideas:** v3-I39;v3-I40;v3-I51

**results:** No separate owned result row

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Introduce coarse faces and fine refinement with the carrier and restriction conventions. Compare equality irreducibility with bounded-join primality using M3, linking to the parent/forms complete representation proof. Keep the optional polyhedral and local Boolean conditions separate. On returning to the final Mag axioms, explain why a formal open stratum may survive without a locus in its interior; do not identify the later primitive-disjointness theory with the earlier stronger atlas convention.

### Formal strata versus point shadows

Label: `sec:atelier-examples`. Responsible reader: `v3`.

**READING:** 156-7: 054,070,071.

**IDEAS:** v3-I46 [row 235].

**Unit Formal strata versus point shadows.**

**order:** 13

**primary ranges:** 156-7:070–075

**ideas:** v3-I46

**results:** No separate owned result row

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Build the point-and-interval atelier with the common-endpoint compatibility rule. Count the formal cells of a chain and the eight-element Boolean algebra for one edge, then compare it with the four subsets of two geometric endpoints. Use this calculation to explain the distinct external-support axioms: coverage, point separation, exact disjointness, compatible overlaps and subdivision invariance. The connected-locus condition in the string example is stated literally and not replaced by connected ends.

### Loci, dense tests, and recognition

Label: `sec:atelier-reconstruction`. Responsible reader: `v3`.

**READING:** 156-7: 036,037,038,040,041,042,043,044,045,046,047,048,049,050,053,103,104,105,106,107,108,112,113,114.

**IDEAS:** v3-I41 [row 230]; v3-I42 [row 231]; v3-I43 [row 232].

**Unit Loci, dense tests, and recognition.**

**order:** 14

**primary ranges:** 156-7:019–050

**ideas:** v3-I41;v3-I42;v3-I43

**results:** No separate owned result row

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Prove the optional implication diagram with its hypotheses, showing why minimal loci restrict to zero or themselves. Reconstruct carriers using the strengthened ML1 and explain uniqueness for compatible internal carriers. Describe the maximal compatible-lower-set atelier and the additional freedom in infinite admission. Generalize to dense tests using induced restrictions. Reproduce the failed graph-only inference on scan050 and show the two axioms explicitly added there; do not claim that withdrawal refutes the stronger earlier minimal-locus theorem.

### Polarity, Boolean shadows, and failed complements

Label: `sec:atelier-supports`. Responsible reader: `v3`.

**READING:** 156-7: 062,063,064,065,066,067,068,069,083,084,085,086,087,088,089,090,091,092,093,094,095,096,097,098,099,100,101.

**IDEAS:** v3-I45 [row 234]; v3-I47 [row 236]; v3-I48 [row 237]; v3-I49 [row 238]; v3-I50 [row 239].

**RESULTS_CITED:** R:V3:1567-shadow-completion [row 198].

**LITERATURE:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3. [row 71].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit Polarity, Boolean shadows, and failed complements.**

**order:** 16

**primary ranges:** 156-7:062–069,076–101

**ideas:** v3-I45;v3-I47;v3-I48;v3-I49;v3-I50

**results:** R:V3:1567-shadow-completion

**literature:** Hua, M. (2026). Grothendieck Montpellier. Énoncés des lectures modernisées démontrés. Hexagon2611.00125v3.

**field:** 2611.00125v3

**exposition sequence:** Derive the complete ortholattice directly from polarity, compute MO2 and O6, and state the dense-test restriction theorem with its detection assumption. Give the all-family complement-exactness completion once, as an elementary consequence of the primary lemma: a complete Boolean subalgebra and the quotient by indistinguishability; singleton realization then gives the full powerset. Distinguish weak-product and strict-coordinate two-strand models with their actual polar shadows. Compare the three open-stratum notions and the failure of L1 as a repair for Boolean subfigures, using the checked SA21/supports results owned by forms. None of these elementary clarifications is promoted as a new research theorem.

### What a realization map has to remember

Label: `sec:atelier-realization`. Responsible reader: `v3`.

**READING:** 156-7: 039,055,056,057,058,059,060,072,073,074,075,076,077,078,079,080,081,082.

**IDEAS:** v3-I44 [row 233].

**Unit What a realization map has to remember.**

**order:** 15

**primary ranges:** 156-7:051–061

**ideas:** v3-I44

**results:** No separate owned result row

**literature:** Global/shared source dependencies as described in OUTLINE_v3.md

**field:** No separate adopted field theorem

**exposition sequence:** Separate local subfigure bijections, global injectivity, and reflection of compatibility or refinement. Use the t versus t² decorations to locate the failed cross-figure equality step. Prove that global injectivity repairs that step but still does not determine the stronger polyhedral refinement. Explain the meet-without-join descending-upper-bound example and the finite versus infinite admission distinction.

### Which unions the axioms supply

Label: `sec:forms-gluing`. Responsible reader: `root`.

**READING:** 156-6: 068,069,070,071,074,075,076,077,080,081,091.

**IDEAS:** R-I44 [row 45]; R-I45 [row 46].

**RESULTS_CITED:** R:SA21:Sigma-gate [row 41].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Which unions the axioms supply.**

**plan:** Separate finite gluing, directed spanning and arbitrary compatible unions. Give the three-object failure of a converse, the seven-object restricted-deployment model and the infinite locally stationary family. Prove the conditional restriction closure criterion, not a universal gluing assertion.

### What a shadow forgets

Label: `sec:forms-supports`. Responsible reader: `root`.

**READING:** 156-4: 020,021,022,023,024,025,026,027,028,033,034,035,036,037,038,039,066,067,068,069,075; 156-6: 082,083,084.

**IDEAS:** R-I36 [row 37]; R-I52 [row 53].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**FIELD:** hexagon:2611.00125v3 [row 2].

**Unit What a shadow forgets.**

**plan:** Use the early empty-residual and equal-shadow examples to identify the missing internal witnesses. Explain how this motivates the final support axioms without re-stating the complete ortholattice theorem. Keep primitive disjointness, polar closure and external point shadows distinct.

### Subdivision and extension

Label: `sec:forms-subdivision`. Responsible reader: `root`.

**READING:** 156-6: 085,086,087,088,089.

**IDEAS:** R-I46 [row 47]; R-I47 [row 48]; R-I48 [row 49].

**RESULTS_CITED:** E:RESEARCH_SA21:SA21-B-extension-unique [row 7]; R:SA21:extension-exists [row 42]; R:SA21:deployment-unique [row 43].

**LITERATURE:** Grothendieck, A. Montpellier manuscripts, cotes 121,119,120,156-4,156-6. [row 2].

**Unit Subdivision and extension.**

**plan:** Prove the local-witness subdivision criteria and their restriction/transitivity consequences. Explain the Zorn existence argument under full hypotheses, then the two-object failure of uniqueness and the surviving deployment-order formula. Work the strict-triangle boundary obstruction, finite-join non-Boolean example and final thick/quasidense distinctions.

## Explicit documentary or scope exclusions

- READING row 2, 121/121_scan001.tex: Institutional cover only; excluded from mathematical exposition.
- READING row 67, 119/119_scan144.tex: No exposition: administrative wrapper without mathematics.
- READING row 76, 120/120_scan001.tex: No exposition: modern wrapper.
- READING row 212, 154/his_french/154/154_scan001.tex: Excluded from mathematical exposition; cover recorded for coverage
- READING row 217, 154/his_french/154/154_scan006.tex: Excluded from mathematical exposition; nonmathematical reused-paper content
- READING row 219, 154/his_french/154/154_scan008.tex: Excluded from mathematical exposition; nonmathematical reused-paper content
- READING row 396, 150/150_scan001.tex: Cover excluded from mathematical exposition.
- READING row 403, 150/150_scan009.tex: Administrative content excluded.
- READING row 493, 151/151_scan001.tex: Excluded: cover.
- READING row 562, 152/152_scan001.tex: not used: cover
- READING row 568, 152/152_scan009.tex: not used: nonmathematical leaf
- READING row 572, 156-1/156-1_scan001.tex: not used: cover
- READING row 599, 156-2/156-2_scan001.tex: not used: cover
