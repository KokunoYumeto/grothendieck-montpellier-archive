"""Build a proposed placement table; never edits the master inventory."""
from pathlib import Path
import csv
import json
import re
import hashlib
from collections import Counter

OUT = Path(__file__).resolve().parents[1]
BASE = OUT.parent
packet = json.loads((OUT / "records/CH01_PREPARATORY_INPUTS.json").read_text())
assert packet["schema"] == "ch01-preparatory-inputs-v1"
index = {int(n): row for n, row in packet["index_entries"].items()}
locs = packet["locators"]
selected = {x["row_id"]: x for x in packet["selected_statement_records"]}
for n in (5403, 5510, 7923):
    r = index[n]
    selected[f"IDX-{n:05d}"] = {"row_id": f"IDX-{n:05d}", "eid": r["eid"],
                                "cote": None, "scans": [], "math": {"text": r["text"]}}
id_links = packet["id_only_links"]
for value, linked in id_links.items():
    n = int(value)
    r = index[n]
    selected[f"IDX-{n:05d}"] = {"row_id": f"IDX-{n:05d}", "eid": r["eid"],
                                "cote": None, "scans": [], "math": {"text": r["text"]},
                                "id_only": True, "explicit_item_links": linked}

assignments = {}
def put(nums, target, status, reason, gap="No additional mathematical gap identified in the printed scope; final inventory disposition remains the root editor's decision."):
    for n in nums:
        key = f"IDX-{n:05d}"
        assert key in selected, key
        assert key not in assignments, key
        assignments[key] = (target, status, reason, gap)

put([1, 2, 2666], "cor:graph-variance", "corrected_current",
    "The chapter explicitly writes f:X→Y, p_Y∘γ_f=f, and graph action f_*a∈H*(Y), with a proof.",
    "The mathematical type correction is established; it is not a new inspection of manuscript ink.")
put([3], "prop:stable-family-characterization; prop:coordinate-closure", "corrected_current",
    "The destination is explicitly C_m rather than ambient H*(X^m); the elementary-coordinate criterion supplies the nonvacuous closure condition.",
    "No new facsimile reading is certified.")
put([4, 2668], "prop:trace-adjoint; prop:finite-set-reconstruction", "partial_current",
    "The chapter consistently permits the degree-zero unit and normalizes the empty tensor power to R.",
    "The specific [1,d]→[0,d] source emendation is not explicitly stated under a dedicated printed correction label; no new ink adjudication was performed.")

put([462, 3308], "known:tate-injectivity; eq:abelian-exterior", "partial_current",
    "Tate injectivity and graph recovery establish the faithfulness part; the exterior description identifies the H1 component.",
    "Explicitly prove addition on H1 and failure of additivity of the full graph class. The zero homomorphism already has a nonzero graph fundamental class, so graph formation cannot be a group homomorphism.")
put([463, 3309], "eq:mixed-divisors", "covered_current_argument",
    "The normalized Poincaré argument identifies the Pic quotient and explains passage to NS using the product formula for Pic0. The unfinished mixed-H1 algebraicity request is kept separate.",
    "The printed interpretation is the image of Hom(A,B∨)⊗Q_l; no independent criterion for arbitrary mixed H1 classes, arithmetic Tate surjectivity, or missing manuscript quantifiers is supplied.")
put([464, 3310], "eq:abelian-exterior; eq:mixed-divisors", "partial_current",
    "The chapter fixes the alternating-form convention c1(L)=-e_l^{φ_L} and self-duality of φ_L.",
    "The two typed perfect pairings T_lA×T_lA∨→Z_l(1) and H1(A,Z_l)×H1(A∨,Z_l)→Z_l(-1) should be written explicitly. Their opposite twists are part of the full indexed statement.")
put([467], "known:cech-comparison", "covered_current_known_result",
    "The limit-over-covers comparison, low-degree isomorphisms/injection and the intermediate-vanishing range are explicitly attributed to SGA 4 V, Corollaries 3.3–3.4.",
    "Coverage is for the stated limit over covers/sieves, not the cohomology of every individual covering complex.")
put([468], "known:module-cohomology", "covered_current_known_result",
    "The chapter states agreement with the underlying abelian-sheaf cohomology, cites SGA 4 V, Corollary 3.5, and explicitly avoids assuming that forgetting modules preserves injectivity.")
put([469], "known:relative-acyclicity; ex:site-relative-acyclicity", "covered_current_known_result",
    "Intrinsic acyclicity over all topos objects and site-relative acyclicity are distinguished; the epimorphic-family characterization is attributed to SGA 4 V, Corollary 4.5, with a concrete counterexample to identifying the two notions.")
put([470], "known:relative-acyclicity", "partial_current",
    "The chapter supplies the published counterpart SGA 4 V, Proposition 4.3 for site-relative acyclicity.",
    "The indexed statement refers to manuscript Proposition 3.1 with its exact covering and fibre-product conditions. These conditions are not restated in full; do not identify the two theorem numbers or their scopes solely from subject words.")
put([471], "known:direct-image-acyclicity", "partial_current",
    "The chapter states the topos direct-image/relative-generator result and warns that continuity does not supply the required fibre-product comparisons.",
    "The full indexed site-functor statement uses cofinal source covers and finite fibre-product preservation. State or join its exact bridge to the published topos proposition before settling that broader formulation.")
put([542], "known:tate-injectivity; eq:abelian-exterior", "partial_current",
    "The stated injectivity gives faithfulness, and H1 is identified with the dual of the Tate module.",
    "Additive Hom sets, biproducts, covariance of Tate realization, and additivity of both realizations are not all explicitly stated. No full Hom-surjectivity assertion may be inferred.")
put([543], "eq:abelian-exterior", "covered_current_known_result",
    "The integral exterior-algebra theorem, torsion-freeness and compatibility with homomorphisms are cited with exact Milne theorem locators; the trace orientation supplies the top Tate twist.")
put([544, 548, 2343], "prop:abelian-exterior-push", "covered_current_argument",
    "The source-dependent complementary power 2g-i, Gysin degree 2(h-g), and Tate twist h-g are explicit and proved by trace duality.",
    "The isogeny degree formula is stated explicitly for multiplication maps and follows for arbitrary isogenies from the projection formula and f_*1=deg(f); a general one-line formulation would make that clause fully visible.")
put([545, 547, 2344], "prop:abelian-image-recognition", "covered_current_argument",
    "The pushed unit is zero after a positive dimension drop and otherwise deg(A→C)[C]. Wedge annihilators recover the rational subspace, whereas the two diagonal isogenies give different integral Tate images with the same top wedge. A separate [3]/[5] example isolates the prime-primary degree information.")
put([549], "eq:abelian-exterior; prop:abelian-exterior-push; eq:mixed-divisors", "partial_current",
    "The chapter fixes exterior order/trace conventions and defines Pontryagin product by addition with its distinct unit and degree shift.",
    "The full statement that cycle classes commute with pullback, intersection, pushforward, and hence Pontryagin product is an input used here; it is not separately stated/proved for all listed operations. Preserve the chosen exterior-order convention in a final join.")
put([550], "LATER: cycle equivalence chapter", "outside_ch01",
    "This is the degree classification of zero-cycles modulo algebraic equivalence, together with a warning that rational equivalence is stronger.",
    "Not settled by the Chapter 1 Tate/exterior calculation. Join to the later algebraic-equivalence endpoint proof.")

put([2183], "prop:oddseed-kernel-left-sign; eq:transpose-composition; eq:transpose-adjunction; prop:ordinary-tensor-trace", "partial_current",
    "The chapter supplies a coherent all-degree kernel-left convention for geometric even trace degrees, and separately computes tensor adjoints for arbitrary trace parity.",
    "A completely general abstract kernel category with odd pushforward shifts is not supplied. The geometric/even-trace case and the trace-adjoint tensor calculation should not be joined as if they were that unrestricted category theorem.")
put([2184, 2647, 2923], "ex:cartesian-trace-exchange", "corrected_current",
    "The weighted one-dimensional trace square is Cartesian with dimension balance but its exchange composites are id and 2 id. Product/graph exchange must be an actual axiom or geometric theorem.",
    "This refutes the proposed sufficiency in the abstract gauged category; it does not refute normalized geometric base change.")
put([2185, 2650, 2903], "eq:transpose-composition; eq:transpose-adjunction", "covered_current_argument",
    "Factor transposition is an anti-functor in the even cycle category; for homogeneous kernels the chapter gives the degree sign (-1)^{|u||v|} in its fixed kernel-left convention.",
    "The source's damaged or ambiguous sign notation is not treated as independently deciphered.")
put([2186, 2904], "cor:graph-variance; eq:transpose-composition; eq:transpose-adjunction", "covered_current_argument",
    "Graph action, transposed-graph pullback, factor transposition and the trace pairing are explicitly typed; the comparison diagram follows by substituting those identities.",
    "The original diagram is not redrawn verbatim, but both routes are identified by their actual maps.")
put([2187, 2652, 2906], "eq:transpose-adjunction", "covered_current_argument",
    "The homogeneous sign (-1)^{|u||b|} precisely records moving the test class past the kernel; it becomes unsigned for even/central kernels.",
    "No conclusion about the uncertain marginal punctuation is implied.")
put([2188, 2653, 2908, 2909], "sec:unfinished-bivariant-monoids", "pending_formulation",
    "The printed boundary retains the multiplicative-monoid extension as an unfinished formulation. The algebraic proof does not provide missing degreewise sign-involution axioms.",
    "Specify multiplication, units, push/pull maps, exchange and degreewise involutions coherently; an odd sign involution is not individually multiplicative. Additive-span arguments cannot be imported into the monoid version.")
put([2189, 2654, 2910], "thm:seed-extension; prop:coordinate-closure", "partial_current",
    "The allowed category is now explicit, closed under products/composition and containing the required coordinate maps and graph classes.",
    "This is a sufficient geometric finite-power formulation. The unrestricted selected-map bivariant theory announced with blank axioms is not completed; its separate pushforward class and all required base-change closures would need explicit definition.")
put([2190, 2648, 2921], "prop:ordinary-tensor-trace; ex:odd-tensor-trace-sign", "corrected_current",
    "The rejected unsigned tensor formula is replaced by the exact ordinary-product-trace sign (-1)^{(D_B-D_A)(D_C-|c|)} and an odd-trace counterexample with a second input as negative control.",
    "This proves the stated convention, not a reconstruction of the damaged final exponent in the original page.")
put([2191, 2658, 2919, 2924], "prop:trace-adjoint", "covered_current_argument",
    "The chapter fixes left-test adjunction and proves both projection formulas, including the factor (-1)^{δ|b|} in the right version. Even shift is stated explicitly.")
put([2192, 2659, 2928], "sec:unfinished-bivariant-monoids", "pending_formulation",
    "No diagram or universal construction is specified by the indexed source; Chapter 1 should preserve that absence rather than assign a theorem by analogy.",
    "This is not settled by tensor reconstruction. If retained as a printed gap, name the unnamed universal-construction issue separately from the monoid extension.")
put([2193, 2661, 2932], "thm:special-bivariant-equivalence; ex:partition-singleton", "mapped_new_insertion",
    "The new labeled theorem fixes specialness, perfect product traces, even trace degree and bivariant adjoint morphisms. The partition-system counterexample disproves unrestricted singleton reconstruction.",
    "The insertion was read after the revised-referee snapshot. Root's independent proof and final gate remain separate. The field/finite-dimensional/even-degree scope must not be widened to arbitrary degenerate systems.")
put([2194, 2662, 2933], "prop:coordinate-closure; prop:stable-family-characterization", "covered_current_argument",
    "The elementary-coordinate proof derives the missing repeated-coordinate pullback from d_*1 and a retraction; the converse uses structural graphs, external products and kernel actions with actual C_m targets.",
    "The current theorem assumes graded subalgebras and explicit coordinate operations. An assertion for arbitrary merely symmetric subspaces needs the converse's graph and action hypotheses retained.")
put([2195, 2663, 2934, 2935], "prop:finite-set-reconstruction; thm:special-bivariant-equivalence", "mapped_new_insertion",
    "The algebra and perfect trace determine the diagonal adjoint, and specialness determines tensor powers. The new theorem explicitly supplies full faithfulness for paired bivariant morphisms.",
    "The unspecified degenerate-gauge axiom system is still absent. The displayed δ_*a=(a⊗1)Δ and its counit/coassociativity consequences can be cited to trace adjunction; do not certify arbitrary gauged systems.")
put([2196, 2669], "prop:finite-set-reconstruction; def:special-bivariant-system", "corrected_current",
    "The new system explicitly includes the empty finite set with value R, identity trace and its unit/trace operations.",
    "This is a precise modern choice. It does not resolve whether the manuscript glyph is empty-set or gauge notation.")
put([2217, 2710, 3057], "prop:correspondence-category; thm:special-bivariant-equivalence", "partial_current",
    "Associativity and both diagonal units are known for Chow kernels and are proved in the newly specified special finite-power setting.",
    "The full manuscript generality of arbitrary bivariant coefficient systems without Künneth/perfectness is not stated as a separate theorem. Do not equate that scope with the geometric or special-system examples.")
put([2285], "eq:mixed-divisors", "partial_current",
    "The unfinished mixed-H1 request has a precise divisor-theoretic interpretation via the normalized Poincaré bundle.",
    "The indexed problem also embeds the graph-nonadditivity statement, which remains a separate missing sentence. The original missing algebraicity criterion and quantifiers are not recovered.")
put([2341], "eq:mixed-divisors", "covered_current_argument",
    "The chapter uses the normalized Poincaré universal property and rigidity to characterize normalized divisor families by Hom(A,B∨).",
    "This is the pointed divisor/Picard functor formulation; no existence theorem for a dual object from an untyped abstract Hom formula is inferred.")
put([2342], "eq:abelian-exterior; eq:abelian-exterior-homology; eq:mixed-divisors", "covered_current_argument",
    "Exterior order, trace orientation, the complementary exterior power and the c1=-e convention are fixed.",
    "The additional explicit +1 versus -1 pairing twists are separately flagged at C-SA06-202; no manuscript sign glyph was newly inspected.")

put([2641, 2898], "prop:correspondence-category; thm:special-bivariant-equivalence", "partial_current",
    "The printed chapter covers the smooth-projective rational Chow category and the special Frobenius finite-power case, with projection and actual product-square base change.",
    "The full indexed theorem is for any product category carrying compatible contravariant algebras and covariant pushforwards, without Künneth/perfectness. That abstract theorem requires an explicit statement/proof or an exact source join.")
put([2642, 2911], "prop:stable-family-characterization; thm:seed-extension", "partial_current",
    "The subtheory of actual kernel classes is closed under the relevant products, composition and structural maps; units and additive span are explicit.",
    "The indexed claim also allows unital subsets or monoids, not only coefficient-linear algebra subtheories. Retain the restricted algebraic scope and do not settle the monoid version.")
put([2644], "eq:kernel-action; prop:trace-adjoint", "partial_current",
    "The kernel degree q-D_X and the degree-zero pullback adjoint shift D_B-D_A are realized explicitly.",
    "The source also gives i+D_B-D_A for a homogeneous map of degree i. The printed proposition treats degree-zero unital algebra maps; a general homogeneous linear-map adjunction would require a separately typed extension.")
put([2645, 2914], "prop:cycle-class-generation; ex:resolution-domain", "corrected_current",
    "The chapter replaces individual pushforwards by the coefficient-linear span and proves the literal set-of-images claim false at a point.",
    "The resolution's domain and degree-one map must belong to the allowed category; existence of resolutions in the ambient world alone is insufficient.")
put([2646, 2989], "LATER: construction of motives from correspondences", "outside_ch01",
    "Adding sums, idempotent summands and Tate twists is a distinct construction from the kernel category.",
    "The Chapter 1 Corr formula is not a proof of the full (X,p,m) category statement or its full embedding. Join to the later motives construction, with the twist convention retained.")
put([2649, 2899], "prop:correspondence-category", "partial_current",
    "The diagonal identity is recorded for Chow kernels and does not assume Künneth/perfectness for Chow groups; the graph/diagonal calculation is explained.",
    "If the row is settled as an abstract non-Künneth bivariant theorem, supply that precise general statement instead of relying solely on its geometric instance.")
put([2651, 2905], "MISSING: terminal coefficient algebra A(e)", "missing_current",
    "The indexed source replaces the ground coefficient algebra by A(e)=End(e) and proves scalar linearity using structural pullback and the projection formula.",
    "The chapter fixes an external R and normalizes the empty object to R; it does not state the general scalar-change construction or the central/even restriction for graded A(e).")
put([2655], "thm:seed-extension; ex:oddseed-coordinate-counterexample", "corrected_current",
    "The chapter supplies the additive seed span with allowed-category and parity hypotheses, and proves the literal unrestricted odd-kernel/inhomogeneous-seed claim false on E^4.",
    "The positive theorem is even kernels with arbitrary seeds, or graded kernels with homogeneous seeds and graded extension. Preserve that qualification; the counterexample does not apply after silently changing the allowed maps.")
put([2656, 2925], "prop:trace-adjoint", "covered_current_argument",
    "The perfect case is proved and the injective φ_B/image-containment weakening is explicitly stated. The formula needs only the target pairing for uniqueness; perfectness of A is not logically necessary.",
    "Without injectivity a linear lift is needed, and image containment alone is not asserted sufficient for arbitrary nonprojective A. Retain the stated coefficient/module hypotheses.")
put([2657, 2926], "prop:trace-adjoint; ex:cartesian-trace-exchange", "partial_current",
    "The chapter demonstrates the freedom by twisting the trace with an invertible central σ and obtaining adjoint multiplication by σ.",
    "The full indexed classification for an arbitrary algebra-isomorphism pullback is not stated: f_!=multiplication by c composed with (f*)^{-1}, c=f_!1; paired isomorphism iff c invertible; good iff c=1.")
put([2660, 2930], "MISSING: tensor product in the larger commutative gauged category", "missing_current",
    "Ordinary tensor traces are proved perfect and tensor-power reconstruction is given, but these are weaker than the source's universal property.",
    "Must allow cones from degenerate gauged E: the unique multiplicative map A⊗B→E has a unique adjoint because A⊗B is perfect, even when E is not. Verify projection compatibility by adjunction. Noncommutative E additionally requires commuting factor images.")
put([2664, 2936], "prop:finite-set-reconstruction; thm:special-bivariant-equivalence", "mapped_new_insertion",
    "Weil Künneth, perfect traces and Koszul symmetry give the canonical system of powers. The new theorem states the geometric example.",
    "Do not add an H0=R connectedness hypothesis that is absent from the source; disconnected pure-dimensional smooth projective varieties still have Frobenius cohomology. The chapter's global pure-dimension convention should remain explicit.")
put([2667, 2927], "prop:trace-adjoint; eq:trace-adjoint", "corrected_current",
    "The adjoint is typed A→B and tested with κ_B on its value. Its output degree is q+D_B-D_A.",
    "The chapter fixes the mathematics; the particular φ_A→φ_B manuscript emendation is not separately printed as a source-reading correction.")
put([2670], "ex:dual-number-kernels", "covered_current_argument",
    "The chapter computes the matrix [[b,a],[d,c]], the diagonal identity and convolution/matrix multiplication directly from the dual-number multiplication and trace.",
    "This is an explanatory finite algebra calculation, not manuscript content or certification of the unrelated universal Φ algebra.")
put([2671], "LATER: derived kernel comparison", "outside_ch01",
    "The indexed row compares a derived Fourier–Mukai kernel with its K-class operator under relative/perfectness assumptions.",
    "A shared pull–multiply–push pattern does not prove equivalence of derived and cycle-correspondence categories. The missing cote47 endpoint remains missing.")
put([2706], "prop:trace-adjoint", "covered_current_argument",
    "Finite projectivity and perfect duality are explicitly imposed over a commutative coefficient ring R; a field is not required in the trace-adjoint theorem.",
    "This is a conditional algebraic theorem and does not claim that every integral cohomology theory has ordinary-module perfect duality.")
put([2707], "LATER: compatibility of cycle equivalences", "outside_ch01",
    "The assertion concerns which quotient relations preserve pullback/product/pushforward, and expressly withholds specialness/perfectness for those quotients.",
    "Join each relation to its later adequate-equivalence proof. The perfect-trace algebra theorem does not prove this compatibility list.")
put([2708, 3053], "MISSING: K0 example and Euler trace", "missing_current",
    "The source records K0 in degree zero with Euler characteristic; the indexed modern refinement requires the Todd factor in a cohomological trace.",
    "Chapter 1 presently gives no K0 example or Riemann–Roch trace comparison. If retained here, cite and state the smooth-projective Euler functional and ∫ch(−)Td(T_X); otherwise give an explicit later placement.")
put([2709, 3055], "prop:oddseed-kernel-left-sign; eq:kernel-action", "covered_current_argument",
    "The chapter fixes the later-kernel-left order for arbitrary homogeneous cohomological kernels and proves composition compatibility with that convention.",
    "Keep this distinct from even cycle grading, where the factors commute and both displayed conventions agree.")
put([2720, 2986], "LATER: Lefschetz operators and standard conjectures", "outside_ch01",
    "These rows concern hyperplane induction, operator projectors, Tate-twist naturality and the manuscript-to-printed standard-conjecture letter dictionary.",
    "No Chapter 1 trace or kernel formula settles the stronger operator/category assertions. Preserve the normalized-versus-classical lowering distinction for their actual chapter.")
put([2721, 3065], "LATER: numerical motives and semisimplicity", "outside_ch01",
    "Jannsen semisimplicity and the radical statement are later motives results; the latter retains the algebraic Künneth-projector hypothesis.",
    "Do not transfer semisimplicity to homological correspondences or use Chapter 1 composition as a proof of the radical theorem.")
put([2900], "prop:correspondence-category; cor:graph-variance", "partial_current",
    "Graph kernels, their degrees and their realization are explicitly specified; functorial graph composition follows from the cited classical category construction.",
    "The full abstract graph-square exchange theorem and the explicit kernel equality Γ_g∘Γ_f=Γ_gf are not separately displayed. A final join should retain allowed-map and actual graph-square hypotheses.")
put([2901], "eq:kernel-action; cor:graph-variance", "covered_current_argument",
    "The chapter specifies the kernel operator and proves graph pushforward/transposed-graph pullback with correct directions and targets.",
    "Coverage is the stated geometric even-trace setting, not an arbitrary unaxiomatized bivariant theory.")
put([2902], "prop:oddseed-kernel-left-sign; prop:ordinary-tensor-trace", "partial_current",
    "The tensor action sign and the ordinary-product-trace tensor adjoint are computed explicitly; factor symmetry is Koszul.",
    "The full interchange law for the external product of two composites as equality of arbitrary abstract kernels is not stated separately. Do not substitute equality only of realized operators when the realization may be nonfaithful.")
put([2912], "prop:stable-family-characterization", "partial_current",
    "The converse is given for actual geometric kernel-class subtheories with structural graphs, external products and target-preserving actions.",
    "The indexed arbitrary same-object subcategory formulation needs an explicit terminal object identification A'(X)=Hom(e,X), its additive/subset scope, transpose and factor-isomorphism closures; the disputed manuscript word is not resolved.")
put([2913], "thm:seed-extension", "covered_current_argument",
    "The theorem proves minimality among stable coefficient-submodule families containing the chosen data. Intersections retain the explicit unital, linear and structural closure conditions.",
    "The chapter's constructive positive formula requires the parity hypotheses. Abstract existence by intersection does not require those hypotheses and should remain distinct from that formula.")
put([2915], "prop:cycle-class-generation; ex:resolution-domain", "covered_current_argument",
    "The chapter proves cycle-class generation by pushforwards of units from degree-one resolutions whose domains/maps lie in the allowed category; the counterexample shows why that category condition matters.",
    "Resolution existence in characteristic zero is an input, not newly proved here. Additive/coefficient-linear span must not be replaced by individual pushforward values.")
put([2916], "thm:seed-extension; prop:oddseed-kernel-left-sign", "covered_current_argument",
    "Separate input slots and convolution encode substitution of multilinear kernel operations, with parity signs handled in the fixed convention.",
    "For arbitrary inhomogeneous seeds and odd kernels, only the stated qualified extension theorem is valid; the E^4 counterexample is part of the coverage.")
put([2917], "prop:trace-adjoint", "covered_current_argument",
    "The exact finite-projective coefficient-ring statement, adjoint degree and covariant composition are proved with left-test traces.")
put([2920], "prop:ordinary-tensor-trace", "covered_current_argument",
    "The proof explicitly establishes perfectness of the product trace from the two perfect pairings with invertible Koszul signs.",
    "Categorical product in the larger degenerate gauged category is a separate, presently missing assertion; see SA05-C1030.")
put([2922], "prop:ordinary-tensor-trace; thm:special-bivariant-equivalence", "mapped_new_insertion",
    "The new proof derives product-square exchange by integration in an omitted tensor factor; even trace degrees remove the tensor adjoint sign.",
    "Retain the exact product-square and graph/projection context. The Cartesian-square counterexample prevents replacing it by all Cartesian squares.")
put([2931], "def:special-bivariant-system; thm:special-bivariant-equivalence", "mapped_new_insertion",
    "The tensor-power system, multiplication along set-map fibres, unit for empty fibres, product traces and their adjoints are constructed in the new theorem.",
    "The chapter works over a characteristic-zero field with finite-dimensional, even-trace algebras; source versions over broader coefficient rings require separate consideration.")
put([2991], "LATER: de Rham/Dieudonné realizations", "outside_ch01",
    "Oda's p-kernel/Dieudonné comparison is expressly an external connection, not a theorem on the cited correspondence leaf.",
    "No l-adic exterior calculation for l≠p proves the characteristic-p de Rham statement. Keep its convention and perfect-field hypothesis for its own chapter.")
put([3052], "prop:trace-adjoint; LATER: cycle equivalence compatibility", "partial_current",
    "The perfect finite-projective trace-algebra definition is covered over R.",
    "The additional quotient-compatibility clauses require later relation-specific proofs and are not settled by the perfect-pairing definition; no perfect duality is asserted for all quotients.")
put([3054], "eq:kernel-composition; prop:correspondence-category", "partial_current",
    "The displayed formula is stated and classically justified for rational Chow kernels.",
    "The indexed statement includes every compatible adequate equivalence. Descent of all operations to such quotients is a later compatibility obligation, not a consequence of merely writing the formula.")
put([3056], "prop:correspondence-category; thm:special-bivariant-equivalence", "covered_current_argument",
    "The diagonal acts as identity by projection formula and p∘Δ=id, both for the geometric kernel category and the specified special finite-power system.")
put([5403], "thm:special-bivariant-equivalence; ex:partition-singleton", "partial_current",
    "The new theorem covers the graded-commutative even-trace special-to-special equivalence; the partition example shows why unrestricted singleton reconstruction fails.",
    "This finding also distinguishes Hua's ungraded theorem and a natural-transformation clause requiring a special target, potentially with a nonspecial source. That wider morphism scope and claimed Lean work are not newly verified here; do not settle the whole finding from the new special-to-special theorem.")
put([5510, 7923], "def:special-bivariant-system; thm:special-bivariant-equivalence", "mapped_new_insertion",
    "The full indexed theorem now has a printed target: even trace degree, paired adjoint morphisms, full faithfulness, diagonal coevaluation, geometric powers, and kernel associativity/units.",
    "The insertion was read during placement after the earlier revised-referee snapshot; no independent proof credit is assigned by this join. Its precise category definition and the root's independent-proof gate control final settlement.")

# These two expansions were inserted and then read after the first table save.
# The replacement records an exposed mathematical check, not an independent proof.
for n in (2660, 2930):
    assignments[f"IDX-{n:05d}"] = (
        "prop:gauged-tensor-product", "covered_current_argument",
        "The new graded proposition states the universal product property in the larger paired gauged category, including arbitrary degenerate source cones. Its adjoint-existence argument uses perfectness of A⊗B, not of E, and verifies both projection factorizations by target perfectness.",
        "The ambient category uses degree-zero unital pullbacks, homogeneous pushforwards, the left projection formula and trace compatibility. Noncommutative source images must graded-commute. This is an exposed local recheck, not independent proof credit.")
for n in (2657, 2926):
    assignments[f"IDX-{n:05d}"] = (
        "prop:gauge-isomorphism", "covered_current_argument",
        "The new proposition gives f!a=(f*)^{-1}(a)c, invertibility iff c is a unit, mutual inverseness iff c=1, and proves trace-preserving pullback equivalent to c=1 with the explicit perfect-target hypothesis. The inverse pair and zero-trace negative example are included.",
        "For arbitrary degenerate gauges, trace preservation alone does not force c=1. The source's good-isomorphism wording is used only with the printed Poincaré/perfect-target qualification. This is an exposed local recheck.")

for value, linked in id_links.items():
    n = int(value)
    targets = list(dict.fromkeys(t.strip() for z in linked for t in z[2].split(";")))
    route = "; ".join(z[0] + " " + z[1] for z in linked)
    assignments[f"IDX-{n:05d}"] = (
        "; ".join(targets),
        "outside_ch01" if n == 2846 else "source_statement_missing",
        "Only an ID fragment survives in this indexed item. Explicit items-array links in the fully read atomic claims connect it to: " + route + ". These are documentary links, not proof that the missing item has exactly the same scope as those claims.",
        "Recover the full item statement from its original checkpoint before a final mathematical disposition. The original exact-origin path is not supplied. Do not copy the linked atomic claim's settled status onto this ID-only record.")

assert assignments.keys() == selected.keys(), sorted(set(selected) - set(assignments))
labels = set(re.findall(r"\\label\{([^}]+)\}", (OUT / "chapters/01_correspondences.tex").read_text()))
rows = []
for key in sorted(selected):
    x = selected[key]
    n = int(key.split("-")[1])
    r = index[n]
    assert r["eid"] == x["eid"]
    target, status, rationale, gap = assignments[key]
    for label in re.findall(r"(?<![A-Za-z])(prop|eq|thm|cor|ex|known|def|sec):[A-Za-z0-9:-]+", target):
        pass
    actual_targets = [z.strip() for z in target.split(";") if z.strip().split(":")[0] in {"prop","eq","thm","cor","ex","known","def","sec"}]
    for lab in actual_targets:
        assert lab in labels, (key, lab)
    m = x["math"]
    if "statement" in m:
        assertion = m["statement"]
        if "as_he_states" in m:
            assertion += " Source problem: " + m["as_he_states"]
        if "plausible_today" in m:
            assertion += " Proposed precise scope: " + m["plausible_today"]
    elif "as_he_states" in m:
        assertion = m["as_he_states"] + " Proposed precise scope: " + m.get("plausible_today", "")
    else:
        assertion = m.get("text", str(m))
    prefix = "Complete retained ID-only fragment (no statement): " if x.get("id_only") else "Full indexed statement/problem: "
    reason = prefix + assertion + " Placement assessment: " + rationale
    loc = locs[key]
    read_scope = "retained ID-only fragment read; statement missing" if x.get("id_only") else "full indexed statement read"
    source = f"source/index/ENTRIES_TOME.tsv:{n+1} (data row {n}; {read_scope})"
    if x["cote"] is not None:
        source += f"; cote {x['cote']} scans " + ",".join(f"{z:03d}" if isinstance(z, int) else str(z) for z in x["scans"])
    if loc["statement_locator"]:
        source += "; inherited statement=" + loc["statement_locator"] + " [" + loc["statement_resolution"] + "]"
    if loc["statement_paths"]:
        source += "; supplied statement path=source/" + loc["statement_paths"]
    if loc["proof_locator"]:
        source += "; inherited proof=" + loc["proof_locator"] + " [" + loc["proof_resolution"] + "; not newly read for this placement]"
    if n == 5510:
        source += "; source/index/LIBRARY_UNITS.jsonl:3229 (full statement read; proof not read in this placement)"
    if n == 7923:
        source += "; source/index/LIBRARY_UNITS.jsonl:2463 (full statement read; proof not read in this placement)"
    values = (key, x["eid"], target, status, reason, gap, source)
    rows.append([str(v).replace("\t", " ").replace("\r", " ").replace("\n", " ") for v in values])

path = OUT / "records/CH01_INDEX_PLACEMENT_CANDIDATES.tsv"
with path.open("w", newline="") as f:
    writer = csv.writer(f, delimiter="\t", lineterminator="\n")
    writer.writerow(["row_id","eid","target","math_status","reason","remaining_gap","source_locators"])
    writer.writerows(rows)
print("wrote", path)
print("rows", len(rows))
print("status_counts", dict(Counter(r[3] for r in rows)))
print("sha256", hashlib.sha256(path.read_bytes()).hexdigest())
