"""Serialize an authored outline; the prose below is not extracted or summarized by code."""
from pathlib import Path
import csv, json, re

BASE = Path('/workspace/scratch/ee2aa507d31a/deliverables')
units = []
A = 'E:VOL_IV_A_STRATIFIED:'
B = 'E:VOL_IV_B_COMBINATORIAL:'

def unit(code, section, title, ideas, results, reader, proof, example, scope,
         sources, literature='', field='', pages='', bib=''):
    units.append(dict(unit=code, section=section, title=title,
        idea_ids=ideas or 'none', result_ids=results or 'none',
        reader_statement=reader, proof_plan=proof, worked_example=example,
        assumptions_and_status=scope, source_locators=sources,
        literature_ids=literature or 'none', field_ids=field or 'none',
        source_pages=pages or 'none', bibliography_keys=bib or 'none'))

# V.1. These are secondary-paper units. The root/read_v3 primary reader supplies
# the corresponding 119/121 motivation. No unread primary page is claimed here.
unit('V2-M01','sec:metric','Finite PL approximation and the topology one actually compares','',A+'prop-metric-approximation',
 'Prove the lower bound 1/(8m²) for an m-piece affine approximation of x² on [0,1], and explain why an endpoint-fixed definable isotopy can exist despite failure of infinitesimal PL approximation.',
 'Choose a longest affine interval of length at least 1/m. Its midpoint second difference for x² is half its squared length, whereas the error contributes at most four times the uniform error. Exhibit the isotopy separately.',
 'For a positive infinitesimal ε, no standard finite m attains error ε. Nevertheless H_s(x)=(1−s)x²+sx is an endpoint-fixed semialgebraic isotopy through interval homeomorphisms.',
 'Every real closed field; a standard finite triangulation. Approximation failure is not failure of weak PL comparison.',
 'IV_A metric Proposition 8.2; READING/v2_volume_manuscripts.md, metric; PL Example 8.1 is the later parameter analogue.',
 field='V2-F02',bib='V2Metric2026')
unit('V2-M02','sec:metric','Spatial factorization by finite variation clocks','',A+'thm-metric-spatial',
 'Factor a boundary-identity marked definable homeomorphism family U_p=s_p r_p⁻¹ so that both factors have a common spatial Lipschitz bound, retaining pointwise and setwise marks.',
 'Bound the number of monotonicity intervals on coordinate lines and compare variation by |V_f−V_g|≤2N‖f−g‖∞. Build mixed coordinate clocks from t+variation. Retain the evolving domain coordinate in the vector clock so that the first factor is controlled too.',
 'In the identity family the vector (x,x) has raw clock 3t, hence normalization restores the identity. Work one coordinate through the two factors and verify the prescribed faces.',
 'Compact finite PL spatial polyhedron; normalized finite cubical model; continuous definable families. This is a spatial bound, prior to parameter regularization.',
 'IV_A metric Theorem 3.1 and §3; source proof reconstructs the finite-variation method.',
 field='V2-F02',bib='V2Metric2026;V2KCPV2019')
unit('V2-M03','sec:metric','Compact parameter resolutions with standard bounds','',A+'thm-metric-resolution',
 'For compact normalized definable P and F:P×Iⁿ→Iʳ with spatial bound K₀, construct finitely many tagged cubes I^D, D=dim P, mapping onto P with standard parameter bounds Cφ and C(1+K₀). State the compact-set Hausdorff version.',
 'Obtain generic gradient bounds by definable selection, uniform finiteness and a one-variable mean-value contradiction. Choose an almost maximal determinant basis including coordinate rows. Resolve the bounded finite witness graph with clocks, retain the parameter boundary, and induct on lower-dimensional remainders.',
 'Explain why including the coordinate rows bounds all Cramer coefficients by 2, and why the conclusion permits K₀ to be an infinite field element while the prefactors are ordinary integers.',
 'Closed bounded definable data and fixed finite dimensions; the chart map is generally many-to-one. The 2026 dense-completion Hausdorff-limit lead is a recorded exclusion, not an input.',
 'IV_A metric Theorem 1.1 and §2; classical finite-variation/parametrization input to be matched to Kocel-Cynk–Pawłucki–Valette.',
 field='V2-F02;V2-F06',bib='V2Metric2026;V2KCPV2019')
unit('V2-M04','sec:metric','Uniformity across a fixed formula family','',A+'thm-metric-uniform',
 'State uniform ordinary chart counts, dimensions, constants and finitely many chart formulas for fixed input formulas in a fixed complete o-minimal theory, valid in every model.',
 'Express each finite chart certificate first-order. Compactness supplies finitely many templates; pad chart numbers and dimensions, then choose the extra coefficients definably. Separate slicewise continuity from continuity of the template-selection parameter.',
 'Compare one formula family with varying coefficients to an unrestricted succession of formulas of increasing complexity. Only the former has the stated uniform template list.',
 'Logical compactness gives existence, not an effective algorithm or a universal bound independent of formulas and theory.',
 'IV_A metric Theorem 1.2 and uniformity proof; READING/v2_volume_manuscripts.md.',
 field='V2-F02',bib='V2Metric2026')
unit('V2-M05','sec:metric','Finite joins and the relative extension mechanism','',A+'thm-metric-join',
 'Resolve a compact definable surjection by a finite join with at most dim Y+1 slots, universally up to definable homotopy equivalence. Extend prescribed closed-boundary sections after enlargement, and isolate the additional Lipschitz hypothesis used for metric regularization.',
 'Induct on dimension using a section on an open stratum and the closure of its graph. Use full inverse-image double mapping cylinders and proper pushouts stable under every compact base change. Apply HEP and the join weights (t_i,t_i s_i); a weight at least 1/m gives the local estimate.',
 'For a two-slot join, choose the heavier slot and derive the m(1+M₀)δ estimate. Explain why the resulting w is a homotopy inverse, not automatically a strict section of the original surjection.',
 'All topology is definable over the given real closed field. The metric clause is not inferred solely from the topological join statement.',
 'IV_A metric Theorem 4.1; Barton–Commelin 6.17, 8.5–8.6, 9.28, 9.31 and supporting proofs; root Delfs–Knebusch mapping-cylinder check.',
 literature='V2-L08',field='V2-F02;V2-F16',bib='V2Metric2026;V2BartonCommelin2021')
unit('V2-M06','sec:metric','Relative regularization on a finite polyhedral pair','',A+'thm-metric-poly',
 'For a compact finite PL parameter pair (X,A), regularize a family already Hausdorff-Lipschitz on A by a Lipschitz selfmap g fixing A and homotopic to the identity rel A.',
 'Put the marked pair in coordinate-face form, extend the boundary map radially over each cell, and apply the relative cube result. Prove the three-segment cross-face estimate and glue finitely many cellwise bounds.',
 'Work a square with its boundary marked: the radial formula agrees exactly on the boundary, whereas an arbitrary choice of a compact resolution does not supply that equality.',
 'The selfmap need not be injective. Constants may depend on the particular marked pair and may be field-valued in the relative clause.',
 'IV_A metric Theorem 1.3 and §6; finite-join construction V2-M05.',
 literature='V2-L08',field='V2-F02',bib='V2Metric2026;V2BartonCommelin2021')
unit('V2-M07','sec:metric','Increasing interval clocks with prescribed fixed times','',A+'cor-metric-clock',
 'On an interval, choose an increasing Lipschitz homeomorphism fixing a prescribed finite set of times and making the family parameter-Lipschitz while retaining its original spatial coefficient.',
 'Extract monotone image intervals from compact charts by minimum-to-maximum segments. Subdivide at the prescribed times, select increasing restrictions, and glue their clocks.',
 'Regularize √t+Lz while fixing t=1/2. Then place fixed times ε apart to show why the new parameter bound may grow like 1/ε.',
 'One-dimensional parameter order is essential; this statement does not extend to an arbitrary homeomorphic reparameterization of a square.',
 'IV_A metric Corollary 6.1 and interval part of Theorem 1.3.',
 field='V2-F02',bib='V2Metric2026')
unit('V2-M08','sec:metric','A square family that defeats every homeomorphic clock','',A+'thm-metric-tent',
 'Construct the based, nullhomotopic semialgebraic moving-tent family with uniform spatial bi-Lipschitz constants below 2. Prove that no homeomorphism of its parameter square makes the graph family Hausdorff-Lipschitz.',
 'Set r=‖p‖∞, θ=p/r and tent height r(1−r); shear a marked spatial coordinate by a tent times a boundary bump. Compare graph distance with angular displacement. A small parameter loop after any homeomorphism must wind through all angles, contradicting the Lipschitz diameter estimate.',
 'Check slopes 7/8 to 9/8 and the angular bound by twelve times graph distance. Exhibit the noninjective radial collapse which does regularize the family.',
 'The obstruction also excludes the stated exact factorization by two forward parameter-Lipschitz families. It does not contradict finite resolutions or relative selfmap regularization.',
 'IV_A metric Theorem 1.4 and §7; supplied targeted tent checks; current Hexagon reports a further Claude check, not independently read here.',
 field='V2-F02',bib='V2Metric2026')
unit('V2-M09','sec:metric','The sharp radial Hölder exponent','',A+'prop-metric-power',
 'For the radial power m≥1 in the tent construction, prove the optimal Hölder exponent m/(m+1).',
 'Bound the difference by the smaller of a height term R^m and an angular term md+2d/R, then split at R=d^(1/(m+1)). For sharpness choose equal-radius parameters separated by one tent width.',
 'With width w=R^m(1−R^m), the input distance is Rw and graph distance is at least w/12. Substitute and rule out every larger exponent.',
 'The exponents approach 1 without attaining a homeomorphic Lipschitz regularization. The sharpness family and constants are explicit.',
 'IV_A metric Proposition 1.5 and its proof following the tent construction.',
 field='V2-F02',bib='V2Metric2026')
unit('V2-M10','sec:metric','Finite formats as definable metric spaces','',A+'thm-metric-formats',
 'For each finite collection of definable formats of marked homeomorphisms, identify the resulting metric quotient with a Euclidean definable set and construct arbitrarily small strong local contractions with joint evaluation and inverse evaluation.',
 'Use compact graph trivializations to exclude an infinite definable metric-discrete subspace. Apply Walsberg’s all-field dichotomy, then contract a small open star in an affine triangulation; the affine model need not be locally closed.',
 'Track a coefficient path through its graph, evaluation and inverse evaluation. Contrast a single finite format space with the unrestricted union of all formulas.',
 'Definable separability is the absence of an infinite definable discrete subspace, not ordinary countable separability. Walsberg’s local proof repairs are recorded explicitly.',
 'IV_A metric Theorem 8.1; Walsberg Theorem 7.1, §7 through Lemma 7.24 and required §§2,5,6.',
 literature='V2-L09',field='V2-F02;V2-F17',bib='V2Metric2026;V2Walsberg2015')
unit('V2-M11','sec:metric','Elementary extensions and exact simplicial fillers','',A+'cor-metric-field',
 'Prove that a same-language elementary extension induces a weak equivalence on full marked definable homeomorphism simplicial groups, and that countable languages admit countable weak models.',
 'Move each representative inside its own finite-format affine cell to base-field coefficients. For injectivity, express existence of one exact Moore filler by a first-order formula and transfer it. Use the simplicial-group cycle/boundary test, keeping exact faces.',
 'Write a based k-cube representative and its one nullhomotopy filler; identify precisely which finite coefficient tuple and equations are transferred.',
 'The language and elementary embedding are fixed. No continuous global deformation of the entire unbounded format union is asserted.',
 'IV_A metric Corollary 8.3; Walsberg finite-format step; May §17; Barton–Commelin comparison framework.',
 literature='V2-L08;V2-L09',field='V2-F02;V2-F16;V2-F17',bib='V2Metric2026;V2Walsberg2015;V2BartonCommelin2021;V2May1967')

unit('V2-P01','sec:pl','Coefficient transfer for one-way PL diagrams','',A+'prop-pl-coefficients',
 'Prove coefficient-extension invariance of finite marked PL homeomorphism simplicial groups using simultaneous subdivisions with the correct diagram hypothesis.',
 'Treat domain, range and base as separate copies in a one-way tree. Encode finite affine incidence data and transfer it by quantifier elimination. Use the same base conjugacy for both copies and finish with relative coning.',
 'Triangulate a map followed by a projection. Explain why allowing a directed loop or identifying the domain/range copies prematurely invalidates the simultaneous-subdivision argument.',
 'Rourke–Sanderson’s one-way tree condition matters unless every arrow is injective. Shiota’s finite field-transfer lemma is not a theorem about arbitrary cyclic diagrams.',
 'IV_A PL Proposition 3.1; Shiota Lemmas 1.1–1.2; Rourke–Sanderson 2.12–2.17 and counterexamples pp.19–20.',
 literature='V2-L01;V2-L02',field='V2-F03',bib='V2PL2026;V2Shiota2010;V2RourkeSanderson1972')
unit('V2-P02','sec:pl','Standard parameter bounds while preserving a PL boundary','',A+'lem-standard-regularization',
 'Obtain standard forward parameter-Lipschitz bounds for both factors of U=sr⁻¹ after a parameter selfmap fixing the prescribed PL boundary.',
 'Compress raw clock heights by the explicit piecewise-affine normalization T(d′,v), with slopes between 1/D and 1, chosen to preserve the identity raw clock 3t. Then use compact metric charts and finite joins.',
 'Compute the two height regimes d′≤3 and d′≥3 and check their agreement. Show the identity family keeps its literal PL boundary values.',
 'A homotopic selfmap suffices; requiring a homeomorphism would contradict V2-M08. The standard-bound assertion is stronger than an unspecified field-valued bound.',
 'IV_A PL Lemma 4.1; IV_A metric Theorems 1.1,3.1,4.1.',
 field='V2-F02;V2-F03',bib='V2PL2026;V2Metric2026')
unit('V2-P03','sec:pl','Nested marked balls for overlapping support stars','',A+'lem-marked-engulf',
 'Enclose sufficiently small finite collections of closed stars in compatible disjoint marked PL balls, with strict nesting when the star collection grows properly.',
 'Double the spatial manifold and mark its boundary/seams by coordinate hyperplanes. Choose reverse finite scales, merge touching hulls in at most N−1 stages, and transfer finite configurations from real algebraic coefficients.',
 'Use two touching supports to show why assigning one disjoint ball to each support fails, then build their merged enclosure and the strictly larger enclosure required on a higher parameter face.',
 'The enclosure is for a bounded collection, with all marks retained. The source’s partial statement-only test and its later source-exposed proof audit have different scopes.',
 'IV_A PL Lemma 5.1 and its independent marked-ball report; READING/v2_volume_manuscripts.md; CHECK_EVENTS.',
 field='V2-F03',bib='V2PL2026;V2Mnev2007')
unit('V2-P04','sec:pl','Hudson fragmentation and literal parameter prisms','',A+'lem-def-prisms',
 'Deform a standard parameter-Lipschitz family so that inverse images of a finite marked ball-cell system are constant over each parameter simplex.',
 'Define Hudson functions on a fine grid, then the R and A cutoff functions. Solve the contraction equation by definable minimum arguments rather than an infinite iteration. Confine active bands to a bounded number of stars and use strict nesting along faces.',
 'Write the inverse of the one-band modification explicitly. At the final band check that the source cell remains exactly constant over the selected parameter simplex.',
 'Overlapping supports in different parameter directions require merged nested balls. Mnëv supplies the fragmentation mechanism; the definable-family prism geometry is checked in the volume proof.',
 'IV_A PL Lemma 6.1; Mnëv Hudson functions and fragmentation passages; marked enclosures V2-P03.',
 field='V2-F03',bib='V2PL2026;V2Mnev2007')
unit('V2-P05','sec:pl','Marked scalar straightening and exact boundary fillings','',A+'prop-def-straighten',
 'Straighten a based family to a jointly PL family through based families. For a general PL boundary, construct a PL filling with exactly the original boundary.',
 'Apply Shiota with a constant scalar and finitely many marked source cells, not by simultaneously triangulating an arbitrary vector projection. Cone matching product cells over common base barycentres. Restore general boundary values by a reversed PL boundary-track collar.',
 'Follow one product cell from its marked source subdivision to the common-base cone, and verify exact boundary equality after the collar insertion.',
 'The general-boundary conclusion is an exact filling assertion; the proof does not assert a homotopy fixed on every prescribed nonconstant PL boundary throughout.',
 'IV_A PL Proposition 7.1; Shiota Theorems 2.1–2.2, especially the relative and uniqueness clauses.',
 literature='V2-L01;V2-L02',field='V2-F03',bib='V2PL2026;V2Shiota2010;V2RourkeSanderson1972')
unit('V2-P06','sec:pl','The weak comparison of concordance simplicial groups','',A+'thm-def-pl-comparison',
 'Conclude the weak equivalence from jointly PL to continuous definable marked concordances of a compact finite PL manifold over every o-minimal real closed field; include coefficient extension.',
 'Use based representatives for surjectivity on homotopy groups and exact PL-boundary fillers for injectivity. Translate the finite cube constructions into simplicial cycles and boundaries, and include boundary-side marks and disconnected components.',
 'Carry one based loop through spatial factorization, standard regularization, prisms and coning, then show how a definable nullhomotopy supplies an exact PL filler.',
 'This does not compare the unrestricted topological homeomorphism group over an arbitrary field. Supplied early blind work reached only part of the full statement; later full readings were source-exposed.',
 'IV_A PL Theorem 1.1; its full referee/revision reports; May §17; V2-P01–P05.',
 literature='V2-L01;V2-L02',field='V2-F03',bib='V2PL2026;V2May1967;V2Shiota2010;V2RourkeSanderson1972')
unit('V2-P07','sec:pl','The infinitesimal strip defeating every original linear mesh','',A+'ex-pl-strip',
 'Construct a based nullhomotopic semialgebraic family of interval homeomorphisms on a parameter triangle with oscillation at least 1/16 on a simplex of every finite linear triangulation.',
 'Use the strip a=clamp((v−u²)/ε) and a boundary bump b. For an N-simplex triangulation choose N+1 points on v=u²+ε/2. Two share a simplex; their midpoint is above the strip by their squared horizontal separation divided by four.',
 'At x=1/2 compute the endpoint values a=1/2, midpoint value a=1, and b=1, giving difference 1/16; verify derivative at least 1/2 and zero boundary amplitude.',
 'ε is positive infinitesimal; N is a standard finite integer. The conclusion concerns subdivisions of the original parameter triangle, and motivates the parameter change in V2-P02.',
 'IV_A PL Example 8.1; supplied exact example check; current public Claude report is attributed separately.',
 field='V2-F03',bib='V2PL2026')

unit('V2-C01','sec:concordances','A Casson–Sullivan class with the upper end free','',A+'thm-free-top-casson',
 'For closed connected PL3 B define c_B:π₀P_TOP(B)→H²(B;F₂), natural and zero on the PL image. Prove surjectivity for oriented finite fundamental group and vanishing for T³.',
 'Normalize the moving top by a path to a PL endpoint, use joint PL normalization of loop traces, and derive independence/additivity from the relative class composition formula. Use Galvin’s relative realization with the finite-periodic group input; for T³ use deck correction and relative torus rigidity.',
 'For S³/Q₈ compute dim H²(−;F₂)=2, hence a four-element quotient detected by c_B. Contrast T³, whose cohomology target is nonzero but invariant vanishes.',
 'The finite-group algebraic source is a named dependency: its exact theorem and periodic-group consequence were read, not its entire detection proof. Moving-end descent is the volume argument, not attributed to Galvin.',
 'IV_A Casson Theorem 1.1, §§2–3,6; Galvin §§2.1–2.4,4.1–4.4; Hamstrom 3.1.2 and normalization antecedents; HMTW pp.349–353; Ranicki 18.5,24.16.',
 literature='V2-L04;V2-L05;V2-L06;V2-L07',field='V2-F04;V2-F12;V2-F13;V2-F14;V2-F15',bib='V2Casson2026;V2Galvin2026;V2Hamstrom1974;V2Ranicki1992;V2HMTW1988')
unit('V2-C02','sec:concordances','Classes supported in punctured finite-group summands','',A+'cor-three-supported-casson',
 'Show that collared punctured finite-fundamental-group summands W_i support the Poincaré-dual images of j_*H₁(W_i;F₂) in the moving-end invariant.',
 'Compress the relative representatives into the collars, extend by the identity, and identify the cohomology image by excision and duality.',
 'On a connected sum with a punctured S³/Q₈ summand, trace its two independent mod-2 one-cycles into the ambient manifold and compute the supported subspace.',
 'The result gives the stated supported image; it is not a complete computation of the concordance group or of all classes from infinite-group summands.',
 'IV_A Casson Corollary 4.1; relative realization of V2-C01.',
 literature='V2-L04',field='V2-F04',bib='V2Casson2026;V2Galvin2026')
unit('V2-C03','sec:concordances','Infinite rank surviving release of both ends','',A+'cor-three-infinite-rank',
 'For compact connected oriented PL3 B with infinite fundamental group, exhibit a countably generated free abelian subgroup of side-fixed PL concordance components surviving release of both ends to TOP.',
 'Transfer the cited smooth detection theorem through the appropriate relative PL smoothing comparison. Place representatives at disjoint heights to obtain commuting components; use rational independence to prove the integral subgroup is free.',
 'For a manifold with infinite π₁, distinguish the detected infinite-rank subgroup from its finite-dimensional mod-2 Casson–Sullivan target.',
 'This is a classical detection input plus a comparison consequence. It makes no claim that the whole component group is free abelian.',
 'IV_A Casson Corollary 5.1; Lin–Xie–Zhang Theorems C/D and Burghelea–Lashof I, root-owned source checks.',
 field='V2-F04',bib='V2Casson2026;V2LinXieZhang2026;V2BurgheleaLashofI1974')
unit('V2-C04','sec:concordances','Spheres and the actual finite-rank stabilization map','',A+'thm-sphere-finite-rank',
 'For n≥2 identify P_TOP(Sⁿ) with the homotopy fibre of Y_n→Y_{n+1}, where Y_k=hofib(BO_k→BTOP_k); derive the stated vanishing through degree three for S⁴ in PL and TOP.',
 'Use joint germ extension to identify annular fibres, contract the global germ kernel by dilation, and prove that the cone/germ arrow is stabilization by translating along the unit ray and a chart homotopy. Apply precisely the available rank-four/rank-five connectivity bounds.',
 'Write the radial chart (u,t)↦(hu,t) and track the stabilization arrow, then display the relevant segment of the fibre long exact sequence for n=4.',
 'A stable TOP/O computation alone does not determine the finite-rank result. The corrected four-dimensional smoothing input must be cited with its range.',
 'IV_A Casson Theorem 7.1; root Edwards–Kirby/Kuiper–Lashof/Burghelea–Lashof checks; corrected 4D and rank5 sources cited there.',
 field='V2-F04',bib='V2Casson2026;V2EdwardsKirby1971;V2KuiperLashofI1966;V2KuiperLashofII1966;V2BurgheleaLashofII1974;V2GGHKP2026;V2OPRW2026')
unit('V2-C05','sec:concordances','The first TOP concordance class of S³','',A+'thm-pseudoisotopy-three-sphere',
 'Compute π_iP_PL(S³)=0 for i≤2, while π₀P_TOP(S³)=π₁P_TOP(S³)=0 and π₂P_TOP(S³)=F₂.',
 'Identify the annular fibre with the loop of the rank-four smoothing fibre using common compact-parameter germ neighborhoods. Combine the corrected rank-four connectivity with π₃(TOP/O)=F₂ and the PL comparison range.',
 'Write the exact-sequence degrees explicitly so that the nonzero F₂ occurs in π₂ of the concordance space, not in its components.',
 'Use joint families, not a topology on individual germs without common neighborhoods. The supplied computation and reported later review do not replace the cited classical inputs.',
 'IV_A Casson Theorem 1.2, sphere proof; Hamstrom joint-PL framework; root germ-extension checks.',
 literature='V2-L05',field='V2-F04;V2-F13',bib='V2Casson2026;V2Hamstrom1974;V2EdwardsKirby1971;V2Hatcher1983;V2GGHKP2026;V2BurgheleaLashofII1974')
unit('V2-C06','sec:concordances','Odd germs and concordances of RP³','',A+'cor-odd-projective-germs',
 'Identify π₀P_TOP(RP³) with the kernel of π₁ of the odd joint-germ group mapping to π₁ of the ordinary joint-germ group. Prove it is abelian and has a quotient F₂.',
 'Lift annuli to the antipodal cover; extend germs only over the free punctured shell. Compare the odd and ordinary fibrations and use the spherical space-form automorphism input.',
 'Draw the exact sequence and distinguish the kernel’s F₂ quotient from an equality of the whole kernel with F₂.',
 'No equivariant extension is asserted across the fixed origin. The result is a kernel description and quotient statement, not a full group classification.',
 'IV_A Casson Corollary 8.1; cited odd-space-form and isotopy inputs; Hamstrom joint-family conventions.',
 literature='V2-L05',field='V2-F04',bib='V2Casson2026;V2Hamstrom1974;V2BamlerKleiner2019;V2Cerf1961')
unit('V2-C07','sec:concordances','Four-dimensional comparison and the trace quotient','',A+'thm-four-relative-casson',
 'For closed PL4 B construct FH≃Map(B,K(F₂,1))→FP→FA. For eligible moving-end components define λ in H²(B;F₂)/J_B with kernel the PL image; state the assembly-dependent realization of the Bockstein kernel.',
 'Use the orbit of relative PL structures on B×R, normalize the upper end, and divide by traces of paths from identity to a PL endpoint. Separate this subgroup from traces of ordinary based loops. Apply block realization only under the stated quadratic assembly condition.',
 'Compute the Bockstein obstruction for a chosen class and explain why absence of 2-torsion in H₁ removes that part of the restriction.',
 'Eligibility and the assembly hypothesis are indispensable. J_B includes paths ending at other PL components; computing ordinary loop traces alone does not compute J_B.',
 'IV_A Casson Theorem 9.1; Galvin relative realization; root Kirby–Siebenmann structure-space check.',
 literature='V2-L04',field='V2-F04;V2-F12',bib='V2Casson2026;V2Galvin2026;V2KirbySiebenmann1977')
unit('V2-C08','sec:concordances','The full trace map and its homotopy fibre','',A+'cor-four-trace-fibre',
 'Lift the component obstruction to β:FA→Map(B,K(F₂,2)) and identify FP with hofib₀β.',
 'Represent relative structures on the open five-manifold by the orbit model. Factor a lifted path through its literal trace cylinder and a relative structure path, track the endpoint PL condition, and contract the residual free-end PL lift space.',
 'Write D_s(x,t)=(γ_{s v(t)}(x),t) and the equality of pulled-back structures at s=1. Use it to identify a point of the homotopy fibre, not merely a vanishing cohomology class.',
 'The path-lifting ambiguity is treated as a contractible space. A component-level quotient argument by itself would be insufficient.',
 'IV_A Casson Corollary 9.2 and the path-factorization proof.',
 field='V2-F04',bib='V2Casson2026;V2KirbySiebenmann1977')
unit('V2-C09','sec:concordances','Ordinary-loop traces supported on simply connected pieces','',A+'cor-four-supported-traces',
 'For a collared simply connected codimension-zero W⊂B, realize the trace classes PD(j_*H₂(W;F₂)) by ordinary TOP automorphism loops. A surjective j_* kills the eligible quotient obstruction.',
 'Realize a relative block class on W, use the simply connected free-top isotopy theorem to obtain an upper-end loop, identify its trace with the relative class, and extend through the collar by identity.',
 'For B=C#k(S¹×S³), use a punctured simply connected C and compute when its H₂ maps onto the ambient H₂.',
 'The simply connected hypothesis is used in the isotopy step. This is a supported trace construction, not a general classification of automorphism loops.',
 'IV_A Casson Corollary 9.3; Galvin relative block realization; Gabai–Gay–Hartman–Krushkal–Powell Theorem 1.5 as cited.',
 literature='V2-L04',field='V2-F04;V2-F12',bib='V2Casson2026;V2Galvin2026;V2GGHKP2026')
unit('V2-C10','sec:concordances','The two-end comparison for the four-torus','',A+'cor-four-torus-traces',
 'Show ordinary based TOP automorphism loops of T⁴ have zero trace. Compute the two-end PL→TOP comparison: onto on π₀ and π₁ with kernels F₂⁴ and F₂, and isomorphisms in higher degrees.',
 'Lift torus cylinders to the universal cover, correct the deck translation, and apply relative topological rigidity in total dimension at least five. Kill the relevant low orbit maps and read the fibre exact sequence.',
 'Calculate H¹(T⁴;F₂)=F₂⁴ and H⁰(T⁴;F₂)=F₂, then place them in the two different exact-sequence degrees.',
 'Vanishing of ordinary loop traces does not establish that all paths from identity to other PL components have zero trace.',
 'IV_A Casson Corollary 9.4; Ranicki Theorems 18.5 and 24.16 with the total-dimension condition.',
 literature='V2-L06',field='V2-F04;V2-F14',bib='V2Casson2026;V2Ranicki1992')
unit('V2-C11','sec:concordances','Aspherical four-manifolds: what each assembly hypothesis buys','',A+'cor-aspherical-four-traces',
 'For closed oriented aspherical PL4 B with Wh(π)=0, separate the conclusions from injective A₇, from adding injective A₈, and from injective A₆,A₇ plus central elements evaluable by based PL loops.',
 'Kill only the relevant normal-invariant degree by assembly injectivity. Handle higher parameters equivariantly; in degree zero perform the central deck correction using an actual PL loop. Read the resulting kernels H¹ and H⁰ and the higher isomorphisms.',
 'Make a hypothesis-to-conclusion table: A₇ gives the component kernel; A₈ adds the π₁ and higher comparison; A₆ and the evaluation condition give component surjectivity and zero ordinary-loop traces.',
 'Do not replace injectivity of specific assembly maps by an unqualified asphericity assertion or identify the normal-invariant calculation with the whole structure set.',
 'IV_A Casson Corollary 9.5; Ranicki connective assembly framework.',
 literature='V2-L06',field='V2-F04;V2-F14',bib='V2Casson2026;V2Ranicki1992')

# V.2. Primary sequence, organized mathematically while retaining every page.
unit('V2-J01','sec:jordan','Three arcs, their Jordan cycles and the regions between them','V2-71-THETA','',
 'Define the theta configuration of three simple arcs with common endpoints and disjoint interiors. Identify its three pairwise Jordan cycles and the complementary regions with consistent side labels.',
 'Choose one cycle as the reference separation, locate the third arc in one complementary component, and split that component. Work through the source’s corrected side names before using any gluing diagram.',
 'Draw a three-edge theta graph and record which two arcs bound each region, including the exterior region. Compare the changed labels on scans 014 and 017.',
 'The manuscript invokes Jordan separation; it is not a proof of the general Jordan theorem. The 2026 sweepline lead remains excluded because its primary proof was not retrieved.',
 '71 scans 003,014,017 in French and English; READING/71.md and flags.',
 field='V2-F11',pages='71:003,014,017')
unit('V2-J02','sec:jordan','A braid action computed in the free group','V2-71-BRAID','',
 'Compute the source automorphism t(a)=aba⁻¹, t(b)=a and identify its square as conjugation by ab.',
 'Substitute twice without commuting the generators; then translate the result into the based boundary-loop convention and explain the inverse when λ₀ab=1.',
 'Write t²(a)=(ab)a(ab)⁻¹ and t²(b)=(ab)b(ab)⁻¹. Use the boundary relation to express this as conjugation by λ₀⁻¹.',
 'Basepoint and multiplication conventions must be explicit. The calculation does not establish an arbitrary mapping-class presentation.',
 '71 scan 011; READING/71.md.',pages='71:011')
unit('V2-K01','sec:cuttings','Regular pieces and the locally closed complement test','V2-71-REGULAR;V2-71-LOCALCLOSED','',
 'Separate the density and regular-closedness hypotheses in the proposed reconstruction by open and closed pieces. Prove the criterion for the complement of A to be locally closed when A is relatively open in a closed K.',
 'Expand the complements and isolate A∩∂K. Prove both directions of the ambient-closedness criterion, and test the six-piece reconstruction before treating it as an equivalence.',
 'Use U=V=∅ to detect the missing density condition; use X=R, K={0}, A=K, A′=∅ to detect missing regular-closedness. Work one valid interval example afterwards.',
 'Retain the source’s proposed statement and the repaired hypotheses separately. No global cutting construction follows merely from Boolean set identities.',
 '71 scans 008,010,012; READING/71.md and flags.',pages='71:008,010,012')
unit('V2-K02','sec:cuttings','Doubling a boundary and the unfinished flag construction','V2-71-CUT;V2-71-FLAGS','',
 'Define the proposed cut by separating the two sides of a boundary and describe the pushout map that restores the original space. Explain what the cancelled flags were intended to encode.',
 'State the topology on the doubled locus and check the gluing map in an interval model. Isolate the shrink-invariance question. Translate the flag sketch into an incidence problem without treating a crossed-out simplicial claim as proved.',
 'Cut a circle at one point to get an interval with two distinct endpoints, then reglue them. Compare what changes if only a set-theoretic doubled point, without the side topology, is specified.',
 'The primary supplies a construction programme and partial arguments. A later PL marked comparison needs its own finite polyhedral hypotheses; Shiota does not automatically settle every topological cut.',
 '71 scans 006,007,013; Shiota marked compact scope as a later comparison only.',
 literature='V2-L01',pages='71:006,007,013',bib='V2Shiota2010')
unit('V2-K03','sec:cuttings','Disjoint separators and the dual sign tree','V2-81-TREE','',
 'For the stated finite family of disjoint connected two-sided closed separators, reconstruct the n+1 sign regions and the associated dual tree.',
 'Add separators one at a time: the new connected separator lies on one side of every old separator and splits one sign region. Record vertex splitting and the edge labelled by the new separator.',
 'Work three ordered points on a line, list all four sign words and draw the labelled dual tree. Then explain why a sign region need not be a connected component without extra assumptions.',
 'Open sides do not require local connectedness, but connectivity of all sign intersections is a separate assertion. Keep the source hypotheses visible throughout the induction.',
 '81 scans 014–025; READING/81.md.',pages='81:014–025')
unit('V2-K04','sec:cuttings','Why the proposed adjacency formula overcounts','V2-81-ADJ','',
 'Give the exact adjacency rule in the dual tree and show that the printed proposed formula fails even after correcting its index typo.',
 'Evaluate both sides on a three-separator line example. Identify the missing requirement that the selected sign region actually meets the specified separator in its frontier.',
 'Use separators at −2,−1,0 and the region (−1,0): its two adjacent labels differ from the formula’s candidates even though the earlier separators lie on the same side of the final separator.',
 'This is a fully checked small counterexample to the literal formula. It does not refute the preceding n+1 tree count.',
 '81 scan 025; Hua Part 21, relevant cote81 passage; READING/v2_hua_field.md.',
 field='V2-F01',pages='81:025',bib='V2Hua2026')
unit('V2-K05','sec:cuttings','Closed hemispheres and the degenerate whole-space case','V2-81-HEMISPHERES','',
 'Reconstruct the axioms for closed hemispheres and their complements, then distinguish disjointness from cross-containment and locate the whole-space degeneracy.',
 'Check the axioms one by one on the finite interval model. Keep the boundary intersection and containment conditions separate, and identify which implication requires a nondegeneracy clause.',
 'On [0,3] take H₁⁺=[1,2], H₁⁻=[0,1]∪[2,3], H₂⁺=[2,3], H₂⁻=[0,2]. Compute the relevant containments and the intersection {2}.',
 'This diagnoses the literal abstract axioms. Do not silently import geometric hemispheres of a round sphere into the definition.',
 '81 scans 026–030,032–038; Hua Part 21; READING/81.md.',
 field='V2-F01',pages='81:026–038',bib='V2Hua2026')
unit('V2-K06','sec:cuttings','Involutive orders: branching upper sets and chain intervals','V2-81-ORDER','',
 'Define the involutive order extracted from a separator system. Replace the false claim that every principal upper set is a chain by the bounded-interval property actually justified.',
 'Use disjointness/complementation to determine comparisons and the order-reversing involution. Exhibit branching above a singleton and prove why fixing an upper endpoint removes that branch.',
 'On {0,1,2,3}, use the singleton/complement pairs for 1,2,3; show {1} lies below two incomparable complements and list the resulting bounded intervals.',
 'The smaller interval statement must not be presented as the original stronger one. Later tree reconstructions require their full hypotheses.',
 '81 scans 039–040; Hua Part 21; READING/81.md.',
 field='V2-F01',pages='81:039–040',bib='V2Hua2026')

unit('V2-N01','sec:noncrossing','Cyclic noncrossing and the strict convex-hull test','V2-81-NONCROSS','',
 'Define noncrossing blocks by the absence of four cyclically alternating points from two distinct blocks, and prove the geometric test for points in strictly convex position.',
 'Translate alternating endpoints into crossing chords. Conversely, use the cyclic order around a strictly convex polygon to extract alternating vertices from an intersection of the appropriate convex hulls.',
 'Draw crossing pairs {0,2},{1,3} on a four-point circle, then a nested/disjoint six-point configuration. State exactly what fails when collinear hull configurations are allowed.',
 'The recent hull/cone papers are recorded comparison leads only: their enumeration and decomposition proofs were not used. Strict convexity belongs to this proposition.',
 '81 scans 041–044; READING/81.md; FIELD exclusions V2-F09 and V2-F10.',
 field='V2-F09;V2-F10',pages='81:041–044')
unit('V2-N02','sec:noncrossing','Laminar segments, cores and nonuniqueness','V2-81-CORES','',
 'Construct cores from a laminar segment system with endpoint avoidance, explain the resulting noncrossing family, and show that forgetting the enclosing segments is not injective.',
 'Remove the smaller retained segments from each enclosing segment and verify the endpoint conditions. Compare two different hull systems with exactly the same residual cores.',
 'On a four-cycle use {{0,1,2},{1},{3}} and {{2,3,0},{3},{1}}. Both yield {{0,2},{1},{3}}. Compare the six-point variant in Hua without conflating the witnesses.',
 'This refutes uniqueness of the segment data from cores, not the noncrossing property of the cores. No novelty or unverified formalization claim is attached to the example.',
 '81 scans 045–048; Hua Part 21 cote81; READING/81.md and v2_hua_field.md.',
 field='V2-F01;V2-F09;V2-F10',pages='81:045–048',bib='V2Hua2026')
unit('V2-N03','sec:noncrossing','Onglets, saturation and the unfinished peeling induction','V2-81-PEEL','',
 'Define the end segments called onglets, state the saturation procedure, and isolate the induction needed to reconstruct a segment system from cores.',
 'Show how deleting a terminal segment changes the residual family and which endpoint choices must be retained for reinsertion. Explain why at least two blocks and the noncoarse cases need explicit treatment.',
 'Peel a nested cyclic family with two terminal segments, record its residual blocks at each stage, and exhibit the ambiguity when reinserting the final segment.',
 'The notebook’s induction is unfinished. The text may provide the finite worked procedure but must not claim a proved global uniqueness or existence theorem absent an additional argument.',
 '81 scans 049–051; READING/81.md.',pages='81:049–051')
unit('V2-N04','sec:noncrossing','Linear cores and proper containment','V2-81-LINEAR','',
 'Translate the cyclic constructions to a linear order, define the interval cores and hull reconstruction, and distinguish proper containment from equality.',
 'Order the endpoints, subtract strictly contained intervals, and verify which components survive. Compare the linear hull choice with the cyclic ambiguity from V2-N02.',
 'Use three nested intervals and an isolated singleton; compute each residual core, then change the outer interval while keeping the same residual data.',
 'The source does not establish a canonical inverse from cores. Endpoint and proper-inclusion conventions determine the formula.',
 '81 scans 052–053; READING/81.md.',pages='81:052–053')

unit('V2-G01','sec:gluing','External and nested polygon gluings','V2-71-GLUE','',
 'Distinguish the source’s external and nested Jordan-polygon gluings, fixing boundary orientations and the meaning of the complementary region.',
 'Start from the theta side convention, specify the boundary identification and check which regions are retained after gluing. Supply labelled diagrams so that the picture does not silently choose an orientation.',
 'Glue two disks along a boundary interval in the external configuration, then draw the nested version and compare the induced orientations.',
 'Only the stated polygonal identifications are treated. A diagram without attaching maps is not a general surface-gluing theorem.',
 '71 scan 019, with scans003/014/017 conventions; READING/71.md.',pages='71:019')
unit('V2-G02','sec:gluing','Face changes and the component correction in genus arithmetic','V2-81-GLUE','',
 'Compute the source’s three face changes −2,−2,0 and derive the genus formulas with the number of connected components kept explicit.',
 'Count vertices, edges and faces before and after each identification. Use χ=2c−2G in the orientable case; determine c before solving for the sum G of genera.',
 'Obtain g₁+g₂, g₁+g₂ and g₁+g₂−1 in the connected cases, then derive G=g₁+g₂+c−2 in the relevant general gluing. Give a case where assuming connectedness changes the answer.',
 'Unlabelled sketches do not prove the surface or orientability hypotheses. The later relative-position surface has its own local-link proof before any Euler count.',
 '81 scans 054–055; Rourke–Sanderson simultaneous subdivision as the PL comparison; IV_B surface unit V2-D24.',
 literature='V2-L02',pages='81:054–055',bib='V2RourkeSanderson1972')

unit('V2-A01','sec:pseudolines','Marking, deleting and counting arrangement orbits','V2-80-MARK','',
 'Define the marking/deletion conventions and derive the source orbit counts 2n/N and 4n/N under the stated automorphism action.',
 'Specify whether an orientation, side or bank is marked. Count the free marking choices and divide by the stabilizer order only after checking the action.',
 'For n=3,N=6 obtain 2 in the relevant convention; for n=4,N=2 obtain 8. Identify which extra binary marking doubles a count.',
 'Orbit arithmetic does not classify all arrangements. The current NumPSLA software paper is a peripheral excluded lead, with no imported enumeration count.',
 '80 scans 003–008; READING/80.md.',
 field='V2-F07',pages='80:003–008')
unit('V2-A02','sec:pseudolines','A nine-curve drawing and an impossible face sum','V2-80-COUNT','',
 'Audit the written face numbers independently of any redrawing: seven triangles, twenty-four quadrilaterals and six pentagons have odd total face degree 147 and cannot be a closed cellular arrangement.',
 'Compute total faces and the edge-incidence sum. Compare Hua’s amended 10,21,6 counts, which give 144, with V=36,E=72,F=37. Keep authentication of the amended picture separate from arithmetical consistency.',
 'Perform both sums explicitly and verify Euler characteristic 1 for the corrected count. State what combinatorial incidence data would be needed to certify the drawing itself.',
 'The odd-degree contradiction is conclusive for the written counts. The later redrawing is not independently authenticated merely by passing Euler arithmetic.',
 '80 scans 010,012–015; Hua Part18 relevant discussion; READING/80.md and v2_hua_field.md.',
 field='V2-F01',pages='80:010,012–015',bib='V2Hua2026')
unit('V2-A03','sec:pseudolines','The direction of the Stein-factorization map','V2-80-STEIN','',
 'Explain the source’s factorization through connected fibres and correct the direction of the universal comparison map.',
 'Define the quotient by connected components of fibres, write f as the two successive maps, and test a competing factorization against the quotient universal property.',
 'Use a map from two intervals to an interval that identifies selected values; write the factorization diagram with every arrow typed.',
 'This local note is retained because it clarifies a proposed construction; no general compactness-free Stein factorization theorem is inferred.',
 '80 scan 011; READING/80.md and flags.',pages='80:011')
unit('V2-A04','sec:pseudolines','Sign vectors, face closure and unrealizable sign extensions','V2-80-SIGNS','',
 'Define the covector signs of a face and the specialization relation, then show that an arbitrary upward extension of a sign word need not be realized.',
 'Translate each sign into simultaneous linear inequalities for an actual arrangement and compare these constraints with the abstract coordinatewise order.',
 'For forms x,y,x+y,z, the word 000+ is realizable, while ++−+ is impossible because x+y cannot be negative when x,y are positive.',
 'A formal poset of sign words exceeds the realized face poset unless covector compatibility is imposed.',
 '80 scans 017–019; READING/80.md.',pages='80:017–019')
unit('V2-A05','sec:pseudolines','Small arrangements, the two-pencil exception and the numbering test','V2-80-CRUCIAL;V2-80-NUMBER','',
 'Reconstruct the small-arrangement classifications and the proposed crucial/numbering claim. Separate the false unrestricted claim, the corrected exclusion of two-pencil configurations, and the abstract 1D realizability problem.',
 'Check all incidences of the Fano seven-line abstract skeleton and of Hua’s six real lines. In the latter, list the triple points, bound the union of two pencils, and check every five-line subset. Identify its II₃,₂ subarrangement before assessing the corrected claim.',
 'Use Hua’s six forms y, x+y−z, x, 2x−y, 3x−y−3z, 5x−y+z. For the Fano triples verify seven triple points and no five simple lines, while explicitly declining to call it a real pseudoline arrangement.',
 'The source’s abstract 1D definition lacks the needed surface compatibility. The real witness refutes the unboxed theorem but does not refute the repaired theorem excluding II₃,₂.',
 '80 scans021,023,025,027,029; exact checks logs/80_counterexamples.json and logs/v2_hua_finite.json; Hua Part18:708–842.',
 field='V2-F01',pages='80:021–025,027,029',bib='V2Hua2026')
unit('V2-A06','sec:pseudolines','Why absence of binogons does not make the face intersections cells','V2-80-LATTICE','',
 'Give a realizable II₃,₂ arrangement with no binogons whose two closed projective facets meet in two vertices and no edge.',
 'Use five explicit line forms, count the two pencil sizes 3 and 2, verify the joining line is absent, and enumerate vertices, edges and faces under the source definition of binogon.',
 'For y−z,y,y+z,x,x−z take sign regions +++++ and +++−− with affine witnesses (2,2,1) and (−1,2,1). Their closed projective intersections are the two pencil points. Compute V=8,E=17,F=10.',
 'This is a real projective incidence check, independent of the Fano abstract test. It refutes the stated intersection-cell implication under the notebook’s binogon convention.',
 '80 scans025,027; READING/80.md; scripts/check_80_counterexamples.py and its finite output.',
 pages='80:025,027')
unit('V2-A07','sec:pseudolines','Three-line sign torsors and the missing parity condition','V2-80-TORSOR','',
 'Reconstruct the sign torsors and triangle parity which distinguish the actual three-line cell system from its unstructured incidence graph.',
 'Build the eight sign vertices, twelve edges and six square faces in the cube model, then pass to the antipodal projective quotient. Determine which graph automorphisms preserve the required parity.',
 'Compute the bare graph automorphism order 48 and the parity-preserving order 24; identify the selected four of the eight triangular possibilities.',
 'Forgetting torsor/parity data enlarges automorphisms and loses the face structure. A bare incidence graph is not the full arrangement object.',
 '80 scans032–039; READING/80.md.',pages='80:032–039')
unit('V2-A08','sec:pseudolines','Local rotations, orientations and the incomplete axioms','V2-80-ROTATION','',
 'Translate the local orientation, parity and cyclic-order data into a rotation system, and identify what the draft axioms A1–A5 do and do not enforce.',
 'At each vertex list the cyclic incident half-edges and the compatibility under reversing a line orientation. Follow a face walk and test whether the same local choices close globally.',
 'Work a triple crossing with two possible cyclic orders and show how the parity/torsor data distinguish their induced boundary walks.',
 'The axioms are exploratory and do not yet constitute a global realizability theorem. Retain all cancelled alternatives and late modifications in the explanatory comparison.',
 '80 scans040–050; READING/80.md and flags.',pages='80:040–050')
unit('V2-A09','sec:pseudolines','Full faithfulness among realizable arrangements versus existence','V2-80-FAITHFUL','',
 'State the reconstruction/automorphism question for already realizable arrangements separately from existence of a surface for every proposed abstract skeleton.',
 'Compare the notebook’s map data with oriented-matroid reorientations and chirotope compatibility. Read Hua’s earlier generalized-map discussion together with its later same-separation reorientation supplement, without promoting an intermediate partial argument to a complete earlier proof.',
 'Return to the Fano skeleton: its incidence conditions alone do not supply the missing compatible oriented surface. Contrast this with a three-line realized example whose automorphisms preserve signs.',
 'Hua’s formalization is source-reported; this run did not rerun Lean or authenticate every linked commit. Classical representation theorems remain external dependencies when invoked.',
 '80 scans051–055; Hua Part18 and later supplementary claims described in READING/v2_hua_field.md; Sturmfels–Ziegler extension-space framework for the later comparison.',
 literature='V2-L03',field='V2-F01',pages='80:051–055',bib='V2Hua2026;V2SturmfelsZiegler1993')
unit('V2-A10','sec:pseudolines','Euler arithmetic after the local links have been proved','V2-80-EULER','',
 'Derive the conditional vertex/edge/face arithmetic for the source’s ten-line example, while specifying the local-link and cellularity assumptions required before Euler characteristic applies.',
 'Count incidences at multiple vertices, derive E from the degrees, and independently sum polygon boundary degrees. Only then substitute the projective-plane Euler characteristic.',
 'With five quadruple and fifteen double points obtain V=20,E=50,F=31. The proposed 25 triangles, five quadrilaterals and one pentagon give total degree 100=2E.',
 'These compatible counts do not prove that the arrangement exists or that the abstract gluing is a surface.',
 '80 scans057–059; READING/80.md.',pages='80:057–059')
unit('V2-A11','sec:pseudolines','Embedded essential curves and local cyclic compatibility','V2-80-EMBED','',
 'State the topological definition of a pseudoline in the projective plane and identify the embeddedness and local cyclic-order conditions missing from weaker loop descriptions.',
 'Lift to the sphere or use the nontrivial mod-2 homotopy class, then distinguish essentiality from injectivity. Check intersections and the cyclic ordering around each vertex before deriving an arrangement cell structure.',
 'Add a small kink to an essential loop: the homotopy class remains nontrivial, but embeddedness fails. Show exactly which proposed characterization admits it.',
 'A homotopical loop condition alone is insufficient. The later gluing model must retain the full local data, not merely the one-dimensional incidence count.',
 '80 scans061–071; READING/80.md.',pages='80:061–071')
unit('V2-A12','sec:pseudolines','Five actual lines and their projective moduli','V2-80-MODULI','',
 'Explain the two parameters of five actual projective lines in general position and the rigidity of an ordered four-line projective frame.',
 'Normalize four lines by projective coordinates; write the fifth in the residual coordinates. Count dimensions and verify that an automorphism fixing the ordered frame is the identity.',
 'Choose an explicit coordinate frame and write a fifth line aX+bY+cZ=0 up to scale, excluding the finitely many forbidden incidences.',
 'This is a calculation for actual projective lines, not a moduli classification of arbitrary pseudoline arrangements.',
 '80 scan073; READING/80.md.',pages='80:073')

unit('V2-D01','sec:deployment','Five relative-position spaces and their critical weights','V2-154-VARIANTS','',
 'Introduce the five variants of the relative-position space, their ordinary and critical points, weights and ends, and the initial disk/Möbius alternatives.',
 'Make a comparison table of the retained marks, omitted boundary points and intended quotient maps. Explain how each variant changes the local neighbourhood, before any global surface claim.',
 'Work a single critical contact and list its weights and adjacent sectors in each variant.',
 'Scan001 is a nonmathematical cover recorded in READING; it supplies no exposition content. Missing scan011 is not silently reconstructed.',
 '154 scans001–010; READING/154.md and working reconstruction.',pages='154:001–010')
unit('V2-D02','sec:deployment','Specialization, generization and critical corridors','V2-154-SPEC','',
 'Define the specialization/generization graph and distinguish it from ordinary topological adjacency in a critical corridor.',
 'Track each elementary degeneration with its direction. Compare the proposed adjacency rule against the local corridor with multiple critical incidences.',
 'Draw a corridor with its two boundary choices and compute which arrows are specializations, which are generizations, and which undirected adjacencies have neither status.',
 'The graph combines different relations; an undirected cycle does not automatically give a directed closure or a principal specialization order.',
 '154 scans012–015; READING/154.md.',pages='154:012–015')
unit('V2-D03','sec:deployment','Weighted polygons and the distinction between local continuation and flatness','V2-154-POLYGONS','',
 'Define the weighted polygons, immediate versus expanded neighbours, and the local continuation rule used to assemble relative positions.',
 'Expand one weighted contact into its individual flags, compare the immediate and expanded boundary words, and follow the unique local continuation around a candidate circuit.',
 'Use a polygon with one repeated weighted contact to show how the number of named boundary flags differs from the number of geometrically distinct vertices.',
 'Uniqueness of a local continuation does not imply trivial monodromy or a globally flat assembly.',
 '154 scans016–025; READING/154.md.',pages='154:016–025')
unit('V2-D04','sec:deployment','The straight dual picture and reflected contact packets','V2-154-DUAL;V2-154-CHORDS','',
 'Build the straight-line dual-plane model, its disk/Möbius descriptions and collar/flag dictionary. Explain the reflected endpoint rule for a packet of contact chords.',
 'Translate primal contacts into dual incidence conditions, then label the two banks and both extreme old-line names. Compare the retained reflection rule with the rejected same-name continuation.',
 'For a two-contact packet, list the two endpoints before and after reflection, keeping bank and old-line labels distinct.',
 'Straight duality is a testing model; it does not represent every pseudoline extension. Rejected continuation rules stay visible as rejected proposals.',
 '154 scans026–040, especially shared scan034; READING/154.md and flags.',pages='154:026–040')
unit('V2-D05','sec:deployment','Exceptional circles, marked intervals and the K/L distinction','V2-154-EXCEPTION','',
 'Define the marked endpoint intervals and the K/L exceptional data, and describe the fold behaviour over a critical circle.',
 'Compute the inverse image of the exceptional locus and compare a folded interval with its marked endpoints. Track which labels survive the quotient.',
 'Work the smallest exceptional circle and record its two banks, interval ends and fold preimages.',
 'Topological folding, label exchange and coorientation are separate data; later axioms add conditions not yet present here.',
 '154 scans041–047; READING/154.md.',pages='154:041–047')
unit('V2-D06','sec:deployment','Colored subdivisions and conditional sign uniqueness','V2-154-SIGNS','',
 'Reconstruct the colored subdivision and prove the sign propagation is unique when a globally consistent assignment exists.',
 'Fix one sign, propagate across each coloured adjacency and compute the product around every face. Distinguish the uniqueness argument from the face-consistency existence conditions.',
 'Follow one closed face walk; an odd product forces inconsistency despite locally unique choices.',
 'No existence theorem follows from the statement that a solution, if present, is unique.',
 '154 scans048–055; READING/154.md.',pages='154:048–055')
unit('V2-D07','sec:deployment','Dihedral monodromy and what its sign character forgets','V2-154-DIHEDRAL','',
 'Compute the full permutation monodromy generated by reflections σ_ℓ(t)=ℓ−t mod 2n, and compare it with its coarser parity character.',
 'Multiply consecutive reflections explicitly to obtain the rotations ±(n−1), determine the generated rotation subgroup by a gcd calculation, and then project to the sign character.',
 'Choose even and odd n to show a nontrivial even rotation can have trivial sign character. Explain why parity alone cannot certify closure.',
 'The permutation action, its quotient character and geometric monodromy are related but distinct invariants.',
 '154 scans056–064; READING/154.md.',pages='154:056–064')
unit('V2-D08','sec:deployment','Four gluing choices and the restart on stable positions','V2-154-FOURGLUE;V2-154-RESTART','',
 'Compare A1,A2,B1,B2: immersion, fold, or failure of a map/local model. Explain why the manuscript restarts the construction on stable positions.',
 'Check the map near each gluing seam and the endpoint identification separately. Follow the exceptional circuit through the local tests and locate the failure in B2.',
 'Use one labelled two-bank neighbourhood to display all four choices and compute whether the two adjacent charts agree on the seam.',
 'This is an elimination of local candidates, not a proof that every remaining global circuit closes.',
 '154 scans065–077; READING/154.md.',pages='154:065–077')
unit('V2-D09','sec:deployment','What the straight dual-plane test can establish','V2-154-STRAIGHT','',
 'Use actual straight dual lines to test the relative-position construction and state the limit of that test for pseudoline extensions.',
 'Compute a concrete straight configuration, its contacts and boundary labels. Identify which steps use linear coordinates and therefore cannot be transported to a general topological arrangement without an argument.',
 'Compare the straight model of a small arrangement with a hypothetical extension specified only by its incidence order.',
 'Passing a realizable straight example does not settle existence or uniqueness for every pseudoline extension.',
 '154 scans078–084; READING/154.md.',pages='154:078–084')
unit('V2-D10','sec:deployment','Cut and completed monodromy','V2-154-CUTMONODROMY','',
 'Distinguish the monodromy of the cut object from the completed one and explain the role of an odd reflection.',
 'Write the boundary transport word before completion, then add the endpoint identification and recompute the action. Compare it with the sign character from V2-D07.',
 'Work a word whose completion adds a reflection, changing orientation type even though the open transport is a rotation.',
 'A computation for the cut object cannot be substituted for the completed gluing without the final identification.',
 '154 scans085–087; READING/154.md.',pages='154:085–087')
unit('V2-D11','sec:deployment','Visited facets do not determine a curve or its isotopy class','V2-154-CELLULAR','',
 'Refute the proposed classification of curves by the set of visited facets in a cellular decomposition.',
 'Give two embedded torus curves with the same visited cells but different homology. Explain which ordered crossing and winding information the facet set forgets.',
 'In T² compare (t,t+1/3) and (t,2t+1/3), with homology (1,1) and (1,2), while checking that they visit the same three specified facets.',
 'The example addresses the literal coarse invariant; it does not refute classifications using the full ordered crossing word and endpoint data.',
 '154 scans088–093; READING/154.md; corresponding finite-cell counterexample in secondary comparison.',
 field='V2-F01',pages='154:088–093',bib='V2Hua2026')
unit('V2-D12','sec:deployment','Exceptional twists and the local pentagon calculation','V2-154-TWISTS','',
 'Define the exceptional twist and derive τ_X=a^ντ_deployment with the source’s orientation convention.',
 'Separate each exceptional contribution, compose the corresponding transports, and verify how the exponent changes under reversal. Work the pentagon locally.',
 'For one and then two exceptional contacts compute the additional powers of a and compare the resulting endpoint permutation.',
 'The local pentagon computation does not establish all global relations of a deployment groupoid.',
 '154 scans094–098,100–103; READING/154.md; scan099 absent.',pages='154:094–103')
unit('V2-D13','sec:deployment','Cross, reverse and successor around an ordinary vertex','V2-154-ROTATION','',
 'Define the three operations on local flags and verify the ordinary four-cycle describing a surface corner.',
 'List the flags in order and apply each operation, then compare the composite with the boundary walk. Correct the numerical slip on scan105 while retaining the original transcription in FLAGS.',
 'Compute the full four-flag orbit at an ordinary contact and its two opposite-edge pairings.',
 'A valid ordinary corner does not automatically settle the exceptional corners or the global manifold property.',
 '154 scans104–110; READING/154.md and FLAGS/154 entries.',pages='154:104–110')
unit('V2-D14','sec:deployment','Endpoint multiplicities, lost names and a cancelled collar','V2-154-ENDPOINTS;V2-154-COLLAR','',
 'Distinguish multiplicity, geometric length, endpoint name and actual vertex in the boundary bookkeeping. Reconstruct the signed boundary and explain the cancelled collar attempt.',
 'Trace a repeated label through the quotient, count genuine vertices after identifications, and compare the signed boundary pieces. Mark the whole scan118 construction as cancelled.',
 'Use a boundary word with a repeated name to show how deleting a name can leave a geometric hole or merge two formal endpoints incorrectly.',
 'Cancelled material records an attempted route, not a surviving theorem. The eventual surface proof uses separately specified endpoint reflections.',
 '154 scans111–119, especially cancelled118; READING/154.md.',pages='154:111–119')
unit('V2-D15','sec:deployment','Conditional surface counts and the small-boundary tests','V2-154-COUNTS;V2-154-TESTS','',
 'Derive E=2V and χ=F−V under the stated four-valent cellular assumptions, then reconstruct the small-boundary and local-interval experiments.',
 'Count incidences with multiplicities and check each tested local boundary. Separate the notebook symbol g=1−χ from ordinary orientable genus and from nonorientable crosscap number.',
 'For a hypothetical four-valent cellulation compute V,E,F,χ and both possible genus conventions; use a small boundary case to test the incidence assumptions before substitution.',
 'The experiments are not an exhaustive classification. The recovered IV_B result proves its local manifold assumptions before using these counts.',
 '154 scans120–132; IV_B surface comparison V2-D24; READING/154.md.',pages='154:120–132')
unit('V2-D16','sec:deployment','Spindles, four involutions and permutation frames','V2-154-SPINDLE;V2-154-INVOLUTIONS;V2-154-FRAMES','',
 'Define the spindle sign Ω=a∧σ, its transformed sign, and the four involutions used in the frame calculus. Explain the distinction between a permutation orbit and a geometric cell.',
 'Reverse both orientations and track the signs. Check the stated adjacent commutations of involutions, then iterate the frame permutations and identify what additional realization data would be needed.',
 'Compute one full frame orbit under the four involutions and compare it with the proposed stable-position labels.',
 'The frame-to-stable correspondence is unfinished. No cell decomposition follows from orbit enumeration alone.',
 '154 scans133–140; READING/154.md.',pages='154:133–140')
unit('V2-D17','sec:deployment','Sweeping words and blocking tests','V2-154-SWEEP;V2-154-BLOCKING','',
 'Reconstruct the partial wiring/sweep procedures, the count 3·C(n,4) of disjoint edge pairs, and the direct-blocking tests that decide which next moves are allowed.',
 'Derive the disjoint-pair count by subtracting pairs sharing a vertex. Replay the displayed adjacent-transposition words exactly, compute endpoints and inversion numbers, and locate repeated crossings.',
 'The archive142 word (supplied scan143) sends ABCDEFG to GAEDCFB with thirteen inversions. In the archive145 reading (scan146), the ninth move repeats CF; a shorter seven-move word has the same endpoint. Keep the ink uncertainty explicit.',
 'A partial reduced word is not a complete reversal or a global sweep proof. The 2026 flip-distance paper is excluded because minimum distance answers a different question.',
 '154 scans141–150; scripts/check_v2_hua_finite.py; Hua Part21 relevant154 passage.',
 field='V2-F01;V2-F08',pages='154:141–150',bib='V2Hua2026')
unit('V2-D18','sec:deployment','The unresolved endpoint choice and local sweep conditions','V2-154-OBSTRUCTION;V2-154-SPINDLEISOTOPY;V2-154-SWEEPCOND','',
 'State the manuscript’s explicit unresolved endpoint-choice obstruction, its asserted spindle-isotopy/semistability relation, and the later local critical tests I1–I3.',
 'Locate the precise point where local moves no longer decide a global continuation. Compare the two proposed formulations and test I1–I3 on the previously computed wiring examples.',
 'Give a partially swept configuration with two admissible local endpoint choices and explain what a closure proof would have to choose and preserve.',
 'The asserted equivalence and local tests are not promoted to a global existence theorem. A faithful exposition keeps the explicit unknown from scan151.',
 '154 scans151–153,155–156; Hua Part21 comparison; READING/154.md.',
 field='V2-F01',pages='154:151–153,155–156',bib='V2Hua2026')
unit('V2-D19','sec:deployment','The contact cube and its face counts','V2-154-CUBE','',
 'For ν independent contacts identify the local cubical face poset and compute 3^ν faces, 2^ν vertices and ν2^(ν−1) edges.',
 'Give each contact the three states negative, zero and positive; count all words and those with zero or one zero coordinate. Explain the remaining question about principal specializations.',
 'For ν=3 list the 27 faces by dimension and compute eight vertices and twelve edges. Compare these with the 2ν boundary ports of the surface polygon, which are different objects.',
 'Independence is a hypothesis. The cube face count does not itself settle the global specialization order or the eventual selected-square surface.',
 '154 scan154; recovered IV_B cube comparison V2-D25.',pages='154:154')
unit('V2-D20','sec:deployment','Dual signs and the retracted boundary formula','V2-154-DUALSIGNS;V2-154-RETRACTED','',
 'Compute the sign changes under bank and direction reversal in the dual triangle picture, then explain the boundary correspondence whose proposed L∪K₀ repair was cancelled.',
 'Track each orientation choice independently to derive the minus sign. Compare the surviving boundary assignments with the crossed-out union and state precisely what was retracted.',
 'Reverse a bank, then a direction, on one labelled dual triangle and compute all four sign combinations.',
 'The crossed-out formula cannot be used as a definitive repaired axiom.',
 '154 scans157–162; READING/154.md and flags.',pages='154:157–162')
unit('V2-D21','sec:deployment','Marked disks, channels and the late coorientation axiom','V2-154-CHANNELS;V2-154-AXIOMS','',
 'Define the marked-disk channels and bank correspondences, and incorporate the later K/L coorientation condition and weighted multiplicity count.',
 'Follow a channel through each marked disk and verify the bank map at its endpoints. Compare the late axiom with the earlier exceptional data to identify the genuinely added condition.',
 'Draw a two-channel disk and compute its bank permutation and weighted face contribution.',
 'The late axiom supplies extra data; it is not proved redundant. Local channel correspondences still do not supply a global closure proof.',
 '154 scans163–171; READING/154.md.',pages='154:163–171')
unit('V2-D22','sec:deployment','The final numbered assemblies and the mixed four-step return','V2-154-CLOSURE','',
 'Reconstruct the final numbered assemblies and explain why the four-step return, displayed with its initial state repeated, mixes specialization and generization rather than proving directed closure.',
 'Assign a direction and relation type to every edge in the displayed sequence, then check whether the composite is a valid directed path in either relation.',
 'Write 1→2→3→4→5=1 with spec,gen,gen,spec labels; reverse the middle two arrows to express all edges as specializations.',
 'A mixed cycle is a recorded configuration, not a proof of the sought closure, principal specialization or sweep theorem.',
 '154 scans172–176; READING/154.md.',pages='154:172–176')
unit('V2-D23','sec:deployment','The contact polynomial and its boundary identities','V2-154-RESOLVEDMODEL',B+'thm-relpos-boundary',
 'For a simple nonpencil rank-three arrangement define ordinary unoriented extension contact counts c_j, F(t)=Σc_jt^j and b=Σ_v μ(v). Prove F(−1)=1−n and F′(−1)=b, including the signed vertex identity.',
 'Use the precise Sturmfels–Ziegler contraction of extension posets and its full inverse-image slices. Separate ordinary cubical intervals from parallel polygons, quotient by extension reorientation, and take Euler characteristics of the global and contact-circle models.',
 'At one old vertex v calculate the alternating local sum Σ_{D∋v}(−1)^(ν(D)−1)=μ(v), then sum over vertices to obtain the derivative identity.',
 'Ordinary extensions may meet several old vertices; nonloop and nonparallel exclusions matter. The recovered manuscript is in preparation; its A–C enumeration proofs were not read in this run.',
 'Recovered IV_B relative_position main definitions and relpos_boundary.tex, Theorem D; Sturmfels–Ziegler Lemma3.2, Proposition3.9/Corollary3.12, §4 and Corollary4.5.',
 literature='V2-L03',field='V2-F05',pages='154:007,120',bib='V2RelPos2026;V2SturmfelsZiegler1993')
unit('V2-D24','sec:deployment','A specified gluing that really is a regular nonorientable surface','V2-154-RESOLVEDMODEL',B+'prop-surface-surface-counts',
 'For the stated reflection and exceptional-endpoint rules prove that the relative-position complex is a regular closed connected nonorientable surface. Then compute E=2F′(1)+2b, V=F′(1)+b and h=n+1+4Σ_{k≥1}k c_{2k+1}.',
 'Check the ordinary four-face contact diamond and the exceptional Möbius band, with distinct corners and named banks. Establish connectedness and nonorientability before counting. Apply V2-D23 to transform χ=F(1)−F′(1)−b into the crosscap formula.',
 'Conditionally on the supplied six-line polynomial F=74+132t+57t²+4t³, compute F(1)=267,F′(1)=258,b=30,V=288,E=576,χ=−21,h=23.',
 'This proves the specified model, not every gluing proposed in cote154. The polynomial is an illustrative supplied input, not an independently checked enumeration theorem. Old anchor789.13 is replaced by Theorem E.',
 'Recovered IV_B relpos_surface.tex, Theorem E (thm-relpos-surface), main concordance and referee; old prop-surface-surface-counts; READING/154_volume_anchor.md.',
 literature='V2-L03',field='V2-F05',pages='154:007,120',bib='V2RelPos2026;V2SturmfelsZiegler1993')
unit('V2-D25','sec:deployment','The selected-square surface and the full extension topology','V2-154-RESOLVEDMODEL',B+'thm-relpos-comparison',
 'Replace the parallel disks by Möbius bands to obtain B≃#^{n+1}RP². Identify the surface as the selected-square subcomplex containing the full one-skeleton; prove π₁-surjectivity, its stated normal kernel and the homotopy-equivalence criterion of no three-contact extension.',
 'Carry marked meridians through the contraction sectors, prove the punctured-projective-plane model, and compare the selected squares with the full midpoint-cube two-skeleton. Count omitted square boundaries and explain the higher cubical cells.',
 'Compute the number 2F″(1)−F′(1)+b of omitted-square generators in the stated presentation and N_k=(2^k/k!)F^(k)(1) for higher cube faces; contrast the n+1 crosscaps of B with h=23 in the six-line example.',
 'The kernel is normally generated by specified loops, not asserted free on those generators. The marked-puncture argument is essential; abstract homotopy equivalence without meridians would not suffice.',
 'Recovered IV_B relpos_comparison.tex, Theorem F; full D–F referee chain; Sturmfels–Ziegler extension-space contractions.',
 literature='V2-L03',field='V2-F05',pages='154:007,120',bib='V2RelPos2026;V2SturmfelsZiegler1993')

# Authored follow-up links after the bounded classical readings; no prose extraction.
for u in units:
    if u['unit']=='V2-M02':
        u['bibliography_keys']='V2Metric2026'
        u['source_locators']='IV_A metric Theorem 3.1 and §3; the finite-variation construction is reconstructed directly in the volume proof, not attributed to the different KCPV coordinate-change proof.'
    if u['unit']=='V2-M03':
        u['literature_ids']='V2-L12;V2-L13'
        u['field_ids']+=';V2-F20;V2-F21'
        u['bibliography_keys']='V2Metric2026;V2KCPV2014;V2KCPV2019'
        u['source_locators']='IV_A metric Theorem1.1 and §2; KCPV2014 Main Theorem and Proposition1 with their proof; KCPV2019 Lemma2.4,pp.102–103. Distinguish the classical bounded-source bijection from the compact closed-cube resolution and its standard constants.'
    if u['unit'] in ['V2-P03','V2-P04','V2-P05']:
        u['literature_ids']=('' if u['literature_ids']=='none' else u['literature_ids']+';')+'V2-L10'
        u['field_ids']+=';V2-F18'
        if 'V2Mnev2007' not in u['bibliography_keys'].split(';'):u['bibliography_keys']+=';V2Mnev2007'
    if u['unit'] in ['V2-M11','V2-P06']:
        u['literature_ids']+=';V2-L11'
        u['field_ids']+=';V2-F19'
    if u['unit']=='V2-C01':u['bibliography_keys']+=';V2Waldhausen1968'
    if u['unit'] in ['V2-C04','V2-C05']:u['bibliography_keys']+=';V2FreedmanQuinn1990'

out = BASE/'records_parts/v2_OUTLINE.tsv'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(units[0]),delimiter='\t');w.writeheader();w.writerows(units)

def read_table(name):
    with (BASE/'records_parts'/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
ideas=read_table('v2_IDEAS.tsv'); results=read_table('v2_RESULTS_CITED.tsv')
lit=read_table('v2_LITERATURE.tsv'); field=read_table('v2_FIELD.tsv')

intro='''# Jordan, cutting, deployment, and the metric/PL/concordance comparisons: detailed outline

This is the Part B planning map, not POST prose. It follows the completed paired French/English readings of cotes 71, 81, 80 and 154, the complete three assigned IV_A manuscripts and reports, and the specified D–F part of the recovered IV_B manuscript. The root’s first-section adequacy audit remains a gate before general drafting. There are 80 substantive units below. Each of the 32 owned result records has a distinct proof destination; all 63 owned IDEA records and all literature/field rows are mapped.

## Order and ownership

In V.1 the recommended internal order is metric normalization (M01–M11), joint PL comparison (P01–P07), and concordance obstructions (C01–C11). These modern-paper units belong beside the root/read_v3 treatment of the primary tame-topology pages. This reader does not claim to have read cotes119/121; their primary motivation must be supplied by that primary reader. The approximation and tent examples explain why parameter changes and homotopy comparisons are needed before the positive comparison theorem is stated.

V.2 proceeds through Jordan configurations (J01–J02), cutting and separator systems (K01–K06), noncrossing cores (N01–N04), polygon/surface gluing (G01–G02), pseudoline reconstruction (A01–A12), and relative positions/deployment (D01–D25). This preserves the mathematical progression of MAP’s 71→81→80→154 while moving the short gluing computations next to the hypotheses they require. Every supplied primary page has an explicit destination. Absent scan numbers are not invented. The cote154 cover is recorded but omitted from mathematical exposition.

Each unit states what the reader will learn, the proof or reconstruction to be supplied, a concrete calculation, and the hypotheses/status that prevent overstatement. A primary question, cancelled attempt, arithmetically consistent drawing, finite counterexample, and later proved theorem are different kinds of evidence. No unit obtains a surface merely from Euler arithmetic, a global sweep from local moves, or a full independent proof from a source-exposed referee report.

## Source and checking conventions

`V2-L01` onward refer to the current row order of `v2_LITERATURE.tsv`; `V2-F01` onward refer to `v2_FIELD.tsv`. Their exact crosswalk appears after the units. These aliases supplement the required schemas without altering them. The recent leads assigned only for exclusion remain in the audit records; they do not supply theorem premises or priority claims. Bibliography keys identify intended citations; entries shared with the root may be merged without changing their scope.

The current public IV_A records are Hexagon2612.00405v1,2612.00406v1,2612.00407v1, all posted4December2026. Hua2611.00125v3 was posted24November2026, with the second part internally revised23November. The recovered IV_B final dated3December2026 has no verified public identifier and stays in preparation. Source-reported later Claude checks are distinct from the supplied same-model reports and from this run’s own proof reading. No Lean certificate was rerun here.

## Mathematical units
'''
md=[intro]
for u in units:
    md += [f"### {u['unit']}. {u['title']}\n",
        f"Section: `{u['section']}`. Primary pages: {u['source_pages']}.\n",
        f"IDEAS: {u['idea_ids']}. RESULTS: {u['result_ids']}.\n",
        f"**Reader statement.** {u['reader_statement']}\n",
        f"**Proof and reconstruction plan.** {u['proof_plan']}\n",
        f"**Worked calculation.** {u['worked_example']}\n",
        f"**Hypotheses, status and limits.** {u['assumptions_and_status']}\n",
        f"**Exact source route.** {u['source_locators']}\n",
        f"Literature: {u['literature_ids']}. Field: {u['field_ids']}. Bibliography: {u['bibliography_keys']}.\n"]

def destinations(col, alias):
    return ', '.join(u['unit'] for u in units if alias in u[col].split(';'))
md += ['## Literature crosswalk\n','| Alias | Exact work/record | Outline destinations |\n|---|---|---|\n']
for i,r in enumerate(lit,1):
    alias=f'V2-L{i:02d}'; md.append(f"| {alias} | {r['work']} | {destinations('literature_ids',alias)} |\n")
md += ['\n## Field crosswalk and exclusions\n','| Alias | Exact source/record | Decision and scope | Outline destinations |\n|---|---|---|---|\n']
for i,r in enumerate(field,1):
    alias=f'V2-F{i:02d}'; md.append(f"| {alias} | {r['source']} | {r['decision']} | {destinations('field_ids',alias)} |\n")
md += ['''
## Classical dependencies and completed bounded follow-up

The personally read proof routes for Shiota, Rourke–Sanderson, Sturmfels–Ziegler, Galvin, Hamstrom, Ranicki, Barton–Commelin and Walsberg are specified in `READING/v2_classical_sources.md`. HMTW is explicitly a statement/roadmap and periodic-group paragraph reading, not a full independent reconstruction of its algebraic detection proof. The root’s checks of Edwards–Kirby, Kirby–Siebenmann, Kuiper–Lashof, Burghelea–Lashof, Lin–Xie–Zhang and Delfs–Knebusch may be cited with that ownership and exact scope. Other cited sphere and space-form inputs remain classical dependencies unless separately recorded as proof-read.

The bounded follow-up is now complete. Mnëv’s pp.21–27 give the prism cells and full product-coning extension proof; pp.67–68 give relative prism surgery; §§12–13,pp.84–90 give the Hudson systems and small-ball separation. May’s printed pp.67–69 give the complete Kan and Moore single-filler proofs; images were inspected to resolve the last-face convention and duplicated Proposition17.3 numbering. The Kocel-Cynk–Pawłucki–Valette2014 author manuscript was read in full,pp.1–10: its bounded-source Lipschitz bijection is a precise classical precursor, with a different derivative-witness coordinate-change proof. Their2019 pp.99–103 were read through the complete Lemma2.4 generic boundary-extension proof. That selected reading does not claim their entire higher-derivative parametrization theorem or every earlier Lipschitz-cell foundation was re-proved. Exact source-route and local indexing repairs are recorded in the classical reading memorandum.

## Coverage and drafting gate

`audit/v2_outline_coverage.json` checks exact IDEA/result identifiers, literature/field aliases and every supplied primary page against the authored destinations. It checks serialization and coverage, not mathematical validity. The mathematical audit remains the detailed source records, finite incidence checks, referee-scope distinctions and subsequent first-section adequacy review. Section writing should start only after that shared gate and should preserve the explicit hypotheses and open-question labels above.
''']
(BASE/'OUTLINE_v2.md').write_text('\n'.join(md))

audit={}
for typ,rows,col,idcol in [('ideas',ideas,'idea_ids','id'),('results',results,'result_ids','id')]:
    expected={r[idcol] for r in rows}
    mapped={x for u in units for x in u[col].split(';') if x!='none'}
    audit[typ]={'expected':len(expected),'mapped':len(mapped),'missing':sorted(expected-mapped),'unknown':sorted(mapped-expected)}
for typ,rows,col,prefix in [('literature',lit,'literature_ids','L'),('field',field,'field_ids','F')]:
    expected={f'V2-{prefix}{i:02d}' for i in range(1,len(rows)+1)}
    mapped={x for u in units for x in u[col].split(';') if x!='none'}
    audit[typ]={'expected':len(expected),'mapped':len(mapped),'missing':sorted(expected-mapped),'unknown':sorted(mapped-expected)}
covered=set()
for u in units:
    if u['source_pages']=='none':continue
    for group in u['source_pages'].split(';'):
        cote,nums=group.strip().split(':')
        for token in nums.split(','):
            ends=re.split('[–-]',token)
            for n in range(int(ends[0]),int(ends[-1])+1):covered.add((cote,n))
primary=set()
for cote in ['71','81','80','154']:
    with (BASE/'reading_rows'/f'{cote}.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            match=re.search(r'scan(\d+)\.tex',r['page_file'])
            primary.add((cote,int(match[1])))
audit['primary']={'supplied':len(primary),'covered':len(primary&covered),'missing':sorted(primary-covered),
    'unsupplied_numbers_inside_named_ranges':sorted(covered-primary),
    'note':'Ranges name thematic intervals; absent scan numbers are not claimed as supplied pages.'}
audit['units']=len(units)
audit['duplicate_units']=[x for x in {u['unit'] for u in units} if sum(u['unit']==x for u in units)>1]
(BASE/'audit').mkdir(exist_ok=True)
(BASE/'audit/v2_outline_coverage.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print(json.dumps(audit,ensure_ascii=False,indent=2))
