"""Publish four independent status fields from explicit editorial decisions.

Origin is reviewed below, never inferred from source-access tiers. Unknown
printed labels stop the script until an individual origin decision is supplied.
This registry is not a proof review and does not change inventory decisions.
"""
from pathlib import Path
import csv
import datetime
import json

B = Path(__file__).resolve().parents[1]
# k: known human statement; r: refinement of a known result; o: our assembly.
# 'ours' credits authored assembly, including inherited AI constructions. It
# makes no assertion of priority. The human inputs remain in PROVENANCE.tsv.
DECISIONS = r"""
lem:sieve-cover-nerve|o|The explicit nerve-cover identification is assembled for the manuscript's sieve convention.
prop:forward-sieve-gluing|o|The printed gluing implication applies the cited topological comparison to these covers.
lem:finite-acyclic-noncontractible-nerve|o|The finite category realizes Hatcher's known acyclic noncontractible complex.
prop:finite-failure-reverse-excision|r|The finite counterexample corrects the manuscript's reverse-excision assertion.
cor:sieve-equivalence-nonaspherical-comma|o|The particular comma-category obstruction is extracted from the checked finite construction.
prop:homological-reverse-excision|o|The homological replacement is proved with its actual coefficient hypothesis.
prop:corrected-axiom-dependencies|r|Grothendieck's two degenerate-cover implications are reproduced; the compound statement adds the verified failure of the reverse clauses for \(W_\infty\). No implication in the human Proposition 3.1 is being corrected.
prop:reverse-excision-dwyer|r|The counterexample retains Dwyer's hypotheses and separates the valid forward comparison.
prop:four-object-sphere|k|Grothendieck's stated four-object sphere is credited at its manuscript locus.
cor:four-object-integral-chains|o|The integral chain calculation verifies the particular four-object realization.
prop:six-object-pushout|r|Grothendieck supplies the fork, corner square, terminal extension and their pushout. The present proof identifies the six-object pushout as a double cone of type \(S^3\), counts its arrows and replaces the invalid reverse-slice argument.
prop:grid-boundary-noncofibration|r|Grothendieck already asserts noncofibration of the grid boundary. The present fixed-grid statement repairs his proof using Thomason's valid Dwyer-map comparison and a direct sphere calculation.
cor:corner-comma-categories|k|Grothendieck already lists the two arrow categories and three singleton comma categories in this corner. The displayed coordinates and initial objects verify that known calculation for the specified grid.
lem:total-asphericity-final-targets|o|The component formula makes the manuscript's final-target test explicit.
prop:terminal-total-asphericity|k|Grothendieck's representable and terminal-object cases are the human statements reproduced.
prop:fork-final-presheaf|k|Grothendieck gives the terminal representable-span pushout and the circle comma category in the four-object example; the present proof expands the objectwise calculation and its ordinary-finality interpretation.
prop:fork-total-asphericity-failure|r|The counterexample checks and refutes the manuscript's retraction repair as stated.
prop:kan-monomorphism-failure|r|The exact failed monomorphism step is isolated in the manuscript's argument.
lem:derivator-mates-pasting|k|Groth's conjugate-comparison and pasting results are reproduced with expanded verification.
prop:derivator-adjoint-cofinality|k|The cofinality of adjoints is Groth's theorem at the cited locus.
cor:derivator-endpoint-variance|o|The two endpoint formulas and the presheaf translation are assembled from adjoint cofinality.
prop:derivator-fully-faithful-kan|k|The full-faithfulness statement is Groth's homotopy Kan-extension proposition.
prop:derivator-comma-exactness|k|The comma-square exactness statement is Groth's result with its original orientations.
prop:derivator-fibration-base-change|k|The fibration and opfibration base-change cases are Groth's source theorem.
thm:derivator-three-base-change-forms|r|The equivalent formulations keep the weakening and each mate orientation explicit.
prop:derivator-mate-orientation-control|o|The finite control and corrected implication show precisely where the two mates differ.
thm:interval-factorization|o|The explicit interval-horn construction instantiates the human small-object method.
prop:interval-recognition|k|Grothendieck's recognition criterion is used at its exact inspected statement.
prop:interval-empty-obstruction|o|The empty-object obstruction is checked for the stated lifting class.
prop:interval-wedge|o|The wedge construction encodes the specified small set of intervals.
prop:all-intervals-preserve-support|o|The support invariant is proved for the whole prescribed interval class.
thm:delta-arrow-support-obstruction|o|The strict-test example combines the cited presentation with the explicit support obstruction.
thm:equivariant-all-intervals-fail|o|The equivariant counterexample checks all intervals through the stated invariant.
thm:total-simplicial-intervals|o|The complete calculation concerns the total simplicial localizer and its emptiness boundary.
lem:perfect-group-interval-lifting|o|The lifting lemma applies the perfect-group method to the specified interval maps.
lem:baumslag-solitar-homology|o|The selected group map and its kernel are calculated using the cited human group methods.
prop:all-acyclic-intervals-insufficient|o|The maximal interval obstruction combines the perfect-group and homology calculations.
prop:accessible-complete-generators|r|Cisinski's Theorem 1.4.3 and Remark 1.4.4 give the complete generating set. The present compound statement adds the weak-saturation formulation, adjoining an arbitrary class of already trivial arrows, and the interval-generation qualification.
prop:two-endpoint-simplicial-interval|r|The endpoint comparison distinguishes the two actual formulations in Cisinski's texts.
rem:cisinski-book-thesis|r|The editorial comparison records the differing hypotheses of the book and thesis.
thm:all-intervals-aspherical-core|o|The full interval class is identified with the aspherical core under the stated non-totality hypothesis.
lem:uniform-aspherical-set|o|The uniform choice is proved for the exact family and size assumptions used subsequently.
lem:sections-over-selected-base|o|The selected-base section calculation is supplied with its explicit pullback maps.
lem:pullback-localizer-completeness|o|The pullback construction is checked against the complete localizer axioms.
lem:mapping-localizer-kan|o|The Kan-complex detector gives the precise mapping localizer used in the separation proof.
cor:single-core-interval|o|The single separating interval retains the corrected simultaneous selection argument.
lem:b7-interval-anodyne-class|o|The stated interval class is verified to satisfy the particular anodyne closure conditions.
thm:b7-two-recognition-conditions|o|The equivalence concerns the two exact recognition conditions and their slice hypotheses.
prop:path-degree-zero|r|The explicit length-zero counterexample isolates a boundary defect in the literal inspected Shoikhet construction; it does not contradict the existence of a repaired homotopy-fibration replacement.
prop:path-cartesian-lifts|r|Shoikhet's last-arrow replacement is verified to be cartesian, with its complete universal property and strict composition, for the repaired positive-length convention.
prop:path-total-contractible|r|Shoikhet's fixed-length contraction is adapted to positive lengths; the present finite-truncation argument and filtered-nerve comparison prove contractibility of the actual total category used here.
lem:path-sliding|r|Shoikhet's insertion-and-shift homotopy is made natural for the positive-length left-padding category; the right-counted functors, cross-length checks and realization continuity are verified here.
prop:path-transport-equivalence|r|Shoikhet's appended-cospan and shift comparisons establish transport equivalence after their naturality and positive-length hypotheses are verified for the category used here.
cor:path-fibre-type|o|The fibre identification applies Quillen's theorem with its hypotheses checked.
prop:path-column-obstruction|o|The rectangular-band equation excludes the claimed outgoing lift in the actual category.
prop:path-ind-adjoint-obstruction|o|The same obstruction is checked after each specified completion.
prop:path-ind-comparison|o|The fibre comparison after completion is proved independently of the failed adjoint.
thm:levy-connective-primary|k|The connective primary equality is Levy's human theorem at its inspected locus.
lem:connected-primary-spectral-closure|o|The connective-shift consequence is derived with the connectivity assumption retained.
lem:nullity-contained-reversible-closure|o|The cellular nullification construction is related to the reversible closure defined here.
prop:primary-infinite-loop-reversible|o|The infinite-loop consequence combines Levy's theorem with Bousfield's precise comparison.
cor:revloc-eilenberg-maclane-and-sphere|o|The named elementary examples follow from the checked connective and homological tests.
prop:projective-generator-stable-class|o|The stable generator comparison is calculated for this projective-space generator.
prop:existence-recognition-scope|r|The scope audit separates known existence theorems from the manuscript's additional recognition claim.
lem:localizer-hocolimits-and-spans|o|The homotopy-colimit comparison is assembled for the manuscript's actual categorical spans.
prop:reversible-cofiber-detection|o|The cofiber detection argument checks all three cofiber implications.
thm:reversible-cofiber-recognition|o|The recognition proof retains the full axioms without silently adding accessibility.
cor:reversible-full-cube|o|The full cube condition is deduced from the proved cofiber recognition.
cor:minimal-reversible-cofiber-closure|o|The two least classes are identified through their respective universal properties.
lem:finite-primary-extraction|o|The finite extraction uses exactly the finite homology and primary assumptions in the statement.
prop:finite-primary-addition|o|The finite-addition endpoint combines the cited periodicity and comparison theorems.
cor:steenrod-finite-primary-endpoints|o|The endpoint consequences are stated only for the proved finite primary cases.
prop:bounded-reversible-nullification|o|The bounded-suspension formula preserves its explicit GEM-killing hypothesis.
cor:primary-classifying-nullification-test|o|The classifying-space assumption implies the preceding GEM-killing hypothesis as proved.
prop:free-bifibration-localization|o|The localization comparison reduces the candidate question to the stated integral homology test.
prop:raw-comma-alternation|o|The raw alternating colimit is distinguished from the generator-and-relation bifibration.
prop:free-bifibration-faithful-base-change|r|The counterexample refutes the unrestricted faithful-base-change assertion in the inspected version.
lem:sphere-null-two-desuspension|o|The two-local EHP argument proves desuspension for exactly the selected sphere tests.
prop:sphere-null-two-closure|o|Each closure operation is verified through the full pointed mapping-space tests.
thm:sphere-null-two-localizer|o|The reversible localizer follows from the verified closure and cofiber recognition.
lem:seven-object-projective-plane|o|The finite seven-object category is checked to realize the specified projective plane.
cor:unstable-moore-separation|o|The stated Moore spaces are excluded by the proved sphere-target test.
prop:sphere-null-two-stable-defect|o|The unstable exclusion and stable inclusion are proved separately before comparison.
prop:reversible-class-operations|o|The finite-loop converse retains the exact connectedness and suspension arguments.
prop:specified-span-totalizations|o|Thomason's natural homotopy-colimit comparison and opposite-category realization give the two displayed span totalizations; the sieve-cover augmentation and its explicit adjoint are verified here.
prop:four-reverse-axioms|r|The four named reverse-excision axioms are compared using their original full definitions.
cor:integral-minimum-reversible|o|The minimum follows from the acyclic-suspension argument and reversible desuspension.
cor:general-reversible-finite-loops|o|The loop replacement applies to every reversible class with the checked finite construction.
cor:remaining-primary-space-tests|o|The stunted-space and fibre tests keep their separate homology and sphere-null conclusions.
prop:bounded-enlargement-closure|o|The enlargement argument verifies all cofiber directions and the required size closure.
prop:bounded-enlargement-accessible|o|The accessibility proof uses every small arrow with the required cofiber property.
cor:accessible-reversible-closure-and-separator|o|The small-generator minimum and countable separator are derived at their stated scopes.
prop:class-detected-lifting-closure|o|The detector proof uses a class of Kan targets and makes no smallness assumption.
cor:class-detected-interval-inclusion|o|The class-valued interval inclusion is proved only for the stated homotopical detectors.
prop:localizer-solution-set-boundary|o|The Smith and Cisinski criteria are combined with the fixed generating monomorphisms explicit.
thm:class-interval-no-set-generators|r|The Casacuberta–Scevenels–Smith example is strengthened to exclude any set of lifting generators under its stated set-theoretic hypothesis.
prop:free-bifibration-cone|o|The explicit contraction uses an actual natural cone or cocone on the base.
thm:countable-primary-sphere-null|o|The countable enlargement theorem concerns the primary sphere-null intersection and retains the initial suspension in the equality test.
thm:open-closed-derivator-recollement|r|Groth's known recollement is expanded to distinguish coherent pointed constructions from the strength needed for triangulated values.
prop:eilenberg-maclane-suspension-tests|o|The three suspension-bound families retain the divisible-group condition, the degree-one cone argument and the stable bottom-group check.
thm:smooth-proper-universal-base-change|r|Both strict comparison maps, both sufficient hypotheses for each, and both universal converses with space-valued coefficients are proved with the exact presheaf variance and whole-adjunction conjugacy.
prop:smooth-left-projection-formula|o|The smooth internal formula follows on strict fibers, the locally constant formula uses the actual coherent comma map, and the unrestricted external formula is separate cocontinuity.
prop:internal-projection-counterexample|o|The terminal endpoint gives an empty-to-point comparison for spaces and a zero-to-nonzero comparison for complexes, proving the inherited negative assertion.
prop:right-projection-formula-restrictions|r|Global dualizability gives the exact Yoneda comparison; proper base change reduces to the specified fiber limits; stable homotopy-finite shapes suffice; explicit infinite matrices and a finite space diagonal disprove the unrestricted formula.
prop:internal-hom-and-exchange-mates|r|All three internal-Hom formulas and the whole-adjoint exchange are proved by natural Hom bijections, with the smoothness hypothesis exactly where used and coherence from fixed units and counits.
prop:opposition-and-kan-directions|r|Both Kan-opposition identities, the smooth/proper exchange, the distinction between index and coefficient opposition, and the failure of opposite-tensor cocontinuity are established explicitly.
prop:primary-spectral-nullification-truncation|o|The primary nullification tower has the stated Eilenberg–Mac Lane fibers. Orthogonality against the next stage avoids any compactness assumption and identifies the unit as the Postnikov truncation on the generated stable localizing class.
prop:primary-infinite-loop-chain|o|The unit–counit retract, proper Moore bar construction, spectral truncation and nullification-unit cofiber prove the common stable class, descending chain and recurrence. Lee’s theorem in Yuan’s reproof proves the zero finite part. The suspended reversible test is retained.
cor:zero-stable-class-and-finite-free-example|o|The integral minimum gives the zero-stable-part assertion. The proved primary chain gives an accessible nonzero stable class with zero finite part; no conclusion about being fixed by the stable closure operation is inferred.
thm:ordinal-adjoint-strings|r|All finite-chain criteria and face/degeneracy adjunctions are proved. The unqualified constant-map sentence is corrected for singleton ordinals. The coherent mesh Serre symmetry and exceptional end adjunction yield the full stable continuation at every index and shift, without strength.
lem:connective-spectrum-from-zero-space|o|Finite products and proper Moore-loop bars build the successive spaces in the generated stable class. Freudenthal in its exact growing range and compatible counits identify the desuspended telescope with the connective spectrum.
prop:no-primary-infinite-loop-null-witness|o|The primary spectral bound and the explicit divisible-bottom cofiber argument give the exact connectivity threshold. Reconstruction excludes every possible infinite-loop structure on a nonzero null witness in the required stable class. This is a necessary restriction, not an existence or strictness result.
thm:unpointed-fracture|r|Two parameter-compatible Kan cylinders construct the four specified unit maps coherently. Pointwise cartesian detection gives the unpointed fracture square; empty-inclusion Hom calculations prove the exact exceptional-adjoint boundary and opposition gives the presheaf convention.
prop:equivalence-transport-obstruction|o|Cartesian sections give a strict diagram and an equivalence of total categories over the base. Factoring through the small two-category of categorical equivalences and using Cegarra’s fibre comparison makes all higher connecting maps vanish.
cor:rectangular-equivalence-transport-obstruction|o|Fiedorowicz’s exact five-element monoid has sphere classifying space. Its nonzero third homotopy group excludes a contractible total if all cartesian transports are categorical equivalences.
prop:free-rectangle-nonequivalent-transports|o|The constant-zero self-adjoint functor on finite pointed sets interprets every nonidentity free unit as a nonisomorphism. Thus each corresponding free transport fails to be a categorical equivalence; the free candidate is not excluded by the preceding obstruction.
lem:comma-precomposition-adjunction|o|The explicit unit and counit give the correctly oriented comma precomposition adjunction. Every generated base change is a nerve equivalence, so Cegarra’s theorem identifies the homotopy fibre.
prop:free-adjoint-homotopy-fibre|o|The canonical double comparison is proved locally equivalent under the specified strict base embedding. The cocartesian mate calculation gives the ordinary equivalence over the base, then Cegarra gives the homotopy-fibre sequence. The rectangular-band comparison fails in degree three by Corollary 4.32.
prop:hspace-desuspends-nullification-test|o|The ordinary nullification retains connectivity, primary homology and the H-space structure. Bousfield’s full-component Key Lemma descends the mapping-space vanishing one suspension at a time until the identity is null.
lem:countable-nullification-continuum-bound|o|The explicit transfinite cone construction has at most the continuum many cells. Compact-cell containment and regularity of the first uncountable ordinal force every map from a suspended countable generator to vanish; no countable-output or continuum-hypothesis assertion is made.
prop:finite-loop-primary-chain-tests|o|Minimal reversible classes and the chain recurrence give the exact vanishing equivalences. The localization-loop comparison gives actual finite deloopings; the stable class, continuum bound and non-polyGEM and non-infinite-loop exclusions are proved. No test value is proved nonzero.
prop:editorial-ordered-categories|r|The poset criterion and the nonthin ordinal-injection example are checked. The inherited claim about every category of embeddings of rigid structures is false: two distinct singleton sets are rigid but have nonidentity isomorphisms. A chosen small skeleton gives the corrected example. No global claim about all later manuscript arguments is admitted.
prop:editorial-opposite-indices|r|The complete source and target and the natural-transformation action give the opposite component at the pair of opposite index categories. The original manuscript square was directly inspected.
prop:editorial-restriction-exactness|k|Groth’s known exact restriction theorem is verified by both product-comma calculations and the canonical mates, in every shift. The manuscript’s first square uses right Kan extensions and hence its own definition of left exactness.
prop:primary-loop-h-finite-postnikov|r|The actual nullification is a simply connected primary loop of an H-space with finite total mod-\(p\) cohomology. Hemmi and the Tor term of universal coefficients make it contractible before completion. The CCS actual-fiber theorem then gives the finite Postnikov description, and the independent free-unstable-module calculation gives the explicit bound \(D+1\).
cor:finite-generation-excludes-primary-null-witness|r|The finite primary Postnikov tower has only the stipulated \(A\)-acyclic GEM stages. Fiber-extension closure gives ordinary acyclicity, which together with nullity forces contractibility. Applied to finite loop tests with \(m\geq2\), this excludes finite unstable-algebra generation but supplies no nonzero value.
prop:free-adjoint-cocycle-extension|o|The labelled-square double category satisfies all strict laws and binding identities. Its companion compositor has the required positive cocycle label. The reviewed comparison under the base extends the normal pseudofunctor; Cegarra’s normal lax nerve extends the cohomology class.
cor:rectangular-free-adjoint-pi-two|o|The displayed normalized integral cocycle evaluates to one on the explicit closed bar cycle. Fiedorowicz’s exact sphere model and the extension give injectivity on second homology. Hurewicz and the already proved surjection give the isomorphism on \(\pi_2\). The displayed cokernel is zero by the subsequently proved Proposition 4.22; the total is not contractible by Theorem 4.26 and the kernel in degree three is infinite cyclic by Corollary 4.32.
thm:arithmetic-reversible-decomposition|o|The complete arithmetic decomposition is proved with the supremum in the ordered class of reversible fundamental localizers. The unqualified original join has no verified ambient convention. The total localizer refutes the unrestricted fundamental join, since all its arithmetic components preserve \(\pi_0\). The membership tests, stable-part equalities, rational dichotomy and primary fixedness reduction are all retained.
thm:single-accessible-primary-normal-form|o|The full original existence equivalence, the exact bottom-homology threshold, the single accessible reversible generator, the actual separating functor and each finite-loop witness are proved. The witness may depend on the finite loop number; no infinite-loop witness, countable model, uniform rank or nonconditional example is asserted. The existence question remains undecided.
prop:editorial-presheaf-cofinality|r|Known named human inputs and inherited/current AI assembly, with no priority claim. Necessary and sufficient presheaf cofinality tests by adjunction, Yoneda and pointwise Kan formulas; asphericity is relative to fixed coefficients, weak asphericity requires space or universal coefficients; both additional comma and element-category typing repairs are included.
prop:editorial-reference-indices|k|Both reference corrections and the costrict-branch qualification are explicit in the official human edition, printed pp.25–29. The present proof expands their verification without a priority claim.
lem:vertical-coefficient-coreflection|o|Known named human inputs and inherited/current AI assembly, with no priority claim. Cisinski localization and duality give the vertical coreflection for every \(\mathrm{Der}\,1\text{--}4\) derivator; the canonical fibre mate and its counit compatibility are proved with coherent parameters.
thm:locally-constant-relative-theorem-a|o|Known named human inputs and inherited/current AI assembly, with no priority claim. Relative Theorem A holds on the ordinary categories of locally constant coefficients for every \(\mathrm{Der}\,1\text{--}4\) derivator on all small categories, with full faithfulness and equivalence clauses, cocartesian-preserving opfibration maps, fundamental-localizer axioms, failed two-out-of-three for full faithfulness, and the arbitrary-coefficient counterexample. No strongness or infinity-presentation assumption is used.
prop:editorial-product-square|r|Known named human inputs and inherited/current AI assembly, with no priority claim. The corrected product has one initial and one final factor; it is contractible but can have neither endpoint. The typed comma factorization proves the canonical right base-change map for all \(\mathrm{Der}\,1\text{--}4\) derivators.
lem:homotopy-category-two-connected|k|The map from the groupoid completion of a small infinity-category to the classifying space of its homotopy category is 2-connected. This known connectivity statement is supplied with an explicit bar-filtration proof.
prop:ordinary-free-total-two-connected|o|The ordinary free total \(BE_b\) is two-connected. The homotopy-fibre identification gives a three-connected comparison on the component of \(b\). Theorem 4.26 excludes weak contractibility over the rectangular band. Corollary 4.33 gives its product description.
lem:stable-section-through-loop-cover|o|The general unit-factorization argument passes through any finite loop iteration and connected cover at the stated connectivity. This is an authored formal adjunction assembly, with no priority claim.
prop:odd-primary-moore-loop-covers-finite-part|r|The exact odd-primary stabilization sections of Amelotte, Cohen and Luo are extended through arbitrary finite loop iterations \(m\geq2\) and covers \(k\geq1\). The explicit finite retract has exponent \(p^{r+1}\) and shift \(a_dp^j-m-1\). This refines their human theorem without a priority claim.
prop:all-primary-moore-loop-covers-finite-part|r|Wu and Chen–Wu provide the actual loop-space retractions. The explicit parity calculation, all finite loop iterations and connected covers, pointed retract of \(P^{d_j}(p^r)\) from \(\Sigma^mH\) for \(d_j\geq m+k+2\), and equality with the full primary stable class refine those results. The general zero-finite-part existence question is unchanged.
prop:total-comprehensive-factorization|k|The component description gives the final and discrete-fibration factors and their unique comparison, in the dual of the corrected Street–Walters theorem.
lem:total-filtered-final-image|k|The image of a filtered domain under an ordinary final functor is filtered, by the finite zigzag criterion for equality.
prop:total-action-collage|o|The cone attached by the action projection gives the actual homotopy pushout, including the empty action and the variance of the new arrows.
cor:total-action-suspension|o|The mapping cone reduces to an unreduced suspension under the stated hypotheses; this tests every connected action component with integral or nonzero ring coefficients.
lem:total-action-inheritance|o|Disjoint unions over fibres turn actions on an action component back into actions on the base, with an isomorphism of the element categories.
lem:total-action-cyclic-covers|o|A cyclic subgroup of the fundamental group gives another connected action; first homology detects the subgroup even when the original abelianization vanishes.
lem:total-homological-final-comparison|r|The homological variant of Quillen's comparison gives an isomorphism below \(d\) and surjectivity in degree \(d\), by both a cone filtration and the edge map.
thm:total-homology-action-criterion|o|The nonzero commutative coefficient criterion requires both a nonempty connected base and acyclicity of every covariant action component.
thm:total-integral-action-criterion|o|Integral and weak totality coincide with the two connected action tests. Inheritance gives totality of each individual action component.
cor:total-simplicial-colimits|o|For a nonempty connected base the simplicial replacement comparison is tested degreewise on discrete actions. Objectwise weak equivalences are also preserved under the stated hypothesis.
cor:total-module-exact-sufficient|o|Exact module colimits kill positive derived colimits of the free action module; the bar resolution gives the same conclusion by dimension shifting.
prop:total-integral-exact-sufficient|o|The component criterion gives weak totality from exact integral colimits on a nonempty connected base; extension along the action projection also proves inherited exactness.
ex:total-disconnected-exact|r|Two discrete points and the empty category have exact abelian colimits. Their degree-zero augmentations disprove unrestricted totality. Michel Hua, Counterexample 73.4, gives the related presheaf example.
thm:total-affine-exactness|r|For the affine criterion of Isbell and Mitchell over a nonzero commutative ring we give two explicit constructions of the equalizing arrow.
prop:total-parallel-pair-homology|o|For the action quotient of a representable by a parallel pair, the first group is the quotient by the augmentation ideal of equalizers. The second group is the kernel on the colimit of relations.
lem:total-directed-affine|r|Vanishing of first homology alone gives successors, commutative squares and individual integral affine equalizers. Compare the common-target obstruction of Michel Hua, Theorem 73.5(1), with opposite variance.
lem:total-coordinate-interpolation|k|Coordinate interpolation is the graded coordinate-ideal specialization of the distributive-lattice congruence theorem. The two explicit constructions preserve homogeneous degree.
lem:total-ordinal-affine-cones|r|Two integral recurrences recover Isbell’s simultaneous cones for increasing injections with his target size of \(2^{n+1}-1\) elements.
thm:total-ordered-injections|r|For the ordered injections of Isbell and Mitchell we deduce totality and compute the three components of a marked-point cospan category, excluding siftedness.
lem:seven-element-sphere|k|Sweeney computes the three-sphere by a projective resolution. The indexing and sign conversion give exactly this seven-element monoid.
thm:seven-bifibration-section|o|Eight simplices forced by cartesian and cocartesian division give a section up to homotopy on each component over \(C_3\).
lem:rectangular-secondary|o|The explicit primitive for \(\omega\smile\omega\) gives a natural secondary class independent of the chosen primitive for the pullback of \(\omega\).
thm:rectangular-no-bifibration|o|Over the five-element band with identity the two lifting properties force either a nonzero class of degree two or an integral period of one in degree three. No total is weakly contractible.
lem:strict-total-invariant|k|Grothendieck gives the equivalence tests and base change for \(W_\infty\); the homotopy colimit formula follows from the theorem of Thomason. We include the comma calculation for arbitrary maps.
thm:strict-local-system-negative|o|The path systems on both finite bases answer Grothendieck negatively: essential surjectivity fails after fibrewise localization, even with \(W(4\mathrm a)\). The obstruction persists for coherent diagrams.
lem:strict-central-hopf|o|The central projection realizes the Hopf map. Inserting a central arrow into a bounding chain fixes the integral orientation.
thm:strict-rectangular-hopf|o|Every component over the five-element base carries a sphere projecting by a Hopf generator. It is a homotopy retract if the degree-two class dies on that component.
prop:strict-free-finite-homs|o|Counting unary derivations bounds each free hom set by \(5\cdot10^{|A|+|B|}\); every vertical endomorphism has zero central coordinate.
cor:strict-free-comparison|o|For both sphere monoids the free-adjoint comparison kills every homotopy group from degree three on. Its target has zero third homotopy group.
cor:strict-free-products|o|Each ordinary free total splits up to homotopy as a three-sphere times a loop space. Only the sphere factor is needed to describe the projection to the base.
lem:bounded-patches-type|o|The category of nonempty contractible patches recovers the value even before Kan replacement.
prop:bounded-patches-representation|r|A category of at most \(2^\lambda\) arrows represents maps to a Kan complex of size at most \(\lambda\) on tests with at most \(\lambda\) arrows.
prop:raptis-bounded-representation|k|Raptis supplies the enlarged class of cofibrant categories. The five-object cylinder identifies the induced comparison with zigzags of transformations.
cor:bounded-patches-filtration|o|The inclusions at all cardinal bounds present the global functor as a filtered colimit in a larger universe.
prop:patch-integration|o|Integrating patches gives cocartesian transport. A trivial Kan fibration on each edge gives the other lifts by pullback.
ex:patch-no-adjoint|o|A missed vertex in an equivalence of contractible Kan complexes prevents both adjoints to patch transport.
lem:patch-reversal|o|Two strict reversals of transport admit natural comparisons by factoring the legs of spans or by subdividing all spans.
thm:patch-mono-epi|o|Every locally constant system admits an ordinary bifibration on a base of monomorphisms or of epimorphisms, in particular on any poset.
prop:patch-one-type-values|r|Truncation of the values at degree one allows groupoid fibres, with functorial comparison on strict models.
prop:patch-one-type-base|k|Over a base of homotopy type truncated at degree one, strict isomorphisms of categories suffice for all transports.
prop:finite-test-filtered|o|On finite tests all targets admit filtered presentations by finite categories, by a finite integral of a diagram with four vertices or by two cylinders.
thm:finite-test-sequential|o|A sequential presentation exists exactly for countable values on finite tests, equivalently for a countable locally finite representative there.
lem:patch-torus|o|For each nonzero higher homotopy group, torus restrictions distinguish the images of an arbitrarily large family of parallel arrows.
thm:patch-size|o|A small colimit of representables suffices globally precisely for \(1\)-types. Higher homotopy also prevents a finite representative on finite tests.
cor:patch-two-examples|o|On finite tests \(K(\mathbb Z/2,2)\) admits a countable locally finite representative, although no finite one works.
prop:small-base-types|r|The first monoid base with higher homotopy is unique in order five. We compare the two counting conventions and certify all proper corner reductions.
lem:word-table|r|Assigning the extra letters row and column zero gives a common multiplication law with trivial universal group.
lem:word-monoid-ring|o|Two complementary idempotents separate the integral monoid ring into a split quotient and a cube-zero ideal.
prop:word-monoid-resolution|r|A word-indexed resolution gives free integral homology of rank \(r^{n-2}\) in degree \(n\geq2\).
prop:word-sweeney-periodic|r|The integral kernels in Sweeney’s six-element resolution persist over arbitrary commutative coefficient rings.
prop:word-branching|r|Before cancellation each parent receives \(r\) successor blocks and the tensor differential has exactly \(r\) unit invariant factors per parent.
lem:word-monoid-duals|o|Chronological bar cycles and their dual indicator functions give primitive integral bases.
thm:word-monoid-wedge|r|Every word gives an explicit sphere, and the wedge of the maps is an equivalence.
prop:word-monoid-auxiliary|o|The band retract splits, phantom maps vanish, and the first rational syzygy for one letter is the other simple module.
prop:word-monoid-karoubi|o|Splitting the band idempotent gives a two-object category with the same homotopy type.
prop:word-monoid-cohomology|o|The word classes have zero positive products and zero triple Massey products, with integral primitives.
prop:word-domination|r|Finite domination controls mapping classes, and an \(n\)-type sees only the \((n+1)\)-skeleton.
prop:words-return-degree|o|Nonvanishing return degrees in infinitely many dimensions detect continuum many free classes into the three-sphere.
prop:words-orbits|r|The support of a family of higher homotopy classes survives every free change of basepoint.
thm:word-target-groups|o|For targets with countable fundamental groups, a single test detects countability on every finite category.
cor:word-target-list|o|Spheres above dimension one and the complex projective plane give continuum many values on the same test.
lem:words-five-arrows|o|Through five arrows only the rectangular band with adjoined unit has more than one class into the two-sphere.
thm:word-least-counterexample|o|Six arrows are necessary and sufficient for uncountably many maps to the two-sphere, precluding sequential presentation.
thm:word-finite-envelope|r|One finite simply connected source suffices for all free classes acting trivially on fundamental groups when integral homology is finite in extent and finitely generated.
thm:word-countable-model|o|Countability on all finite categories is equivalent to a countable model on finite CW tests with separately truncated components.
lem:word-anchor|r|Finite generation on either side of each matched pair of components suffices for free tests to detect weak equivalences.
prop:free-compact|r|A two-arrow category already violates compactness, although the fundamental groups of finite-category nerves are finitely presented.
prop:free-permutation|r|Finite supports and parity correction identify all finitely generated source tests for two infinite finitary alternating groups.
thm:free-permutation-failure|r|The two set-valued restrictions fail conservativity, faithfulness and fullness.
thm:free-no-set|k|Arlin and Christensen prove that no small set of unpointed tests jointly reflects isomorphisms.
thm:split-finite-representative|o|Finite representatives correspond precisely to finite unions of classifying spaces of finite groups.
thm:compact-flat|o|Products and one lifting condition on parallel pairs characterize invariant restrictions on bounded categories.
thm:compact-invariant-ind|o|Localization identifies the bounded restrictions above the finite domain and gives the enlarged-universe equivalence.
prop:compact-uniform|r|A common finite bound on all stages forces a constant finite presentation with the same bound.
prop:split-bounded-tests|o|For stage bound \(\mu\), invariance below \(\kappa\) forces global ind-groupoid completion exactly when \(\mu^+<\kappa\).
thm:height-freyd|k|No small family of set-valued tests is faithful even on simply connected CW types of dimension at most four.
prop:height-telescope|r|The degree-two telescope has a class of infinite order invisible on finite-category nerves. Its finite stages are not jointly epic.
prop:height-dense|r|Both families are dense for space-valued tests. Only finite CW types among these two families give the indicated Ind-completion.
thm:height-reflect|k|Spheres already reflect equivalences with fundamental groupoid values.
prop:height-top|o|The missing class can be in the highest retained homotopy group, not only above it.
thm:height-cardinal|o|Each successor cardinal of cells costs one further degree in the guaranteed finite CW comparison range.
thm:height-sharp|o|Twisted rational classes give sharp source cardinalities for failure of injectivity and surjectivity in every retained degree on finite CW tests.
prop:height-composition|o|At every finite height coherent tests can miss the failure of associativity and of the involution identity.
lem:rigid-back|r|A transformation pointing back to the initial restriction extends along a sieve by keeping the complement fixed.
prop:rigid-stage|r|Finite object sets suffice for full unions, but the restricted functor of components does not determine even whether its value comes from a point up to categorical homotopy.
prop:rigid-filtered|r|Taking filtered colimits preserves Thomason fibrancy and objectwise weak equivalences, and sequences admit strict fibrant replacements.
thm:rigid-ind|o|A shift on a union of finite full local fibrant categories acts as the ind-identity but fails to induce a weak equivalence on the fibrant union.
prop:rigid-ind-strict|r|Bounded functors on unions describe strict ind-morphisms, and representability detects constant ind-objects.
prop:rigid-space|r|For a fibrant target a retraction can be made strict in its ordinary homotopy class, and also in its categorical class if the target is local.
prop:rigid-finite-local|o|A finite local poset can fail to retract even along a trivial Thomason cofibration.
lem:rigid-relative|o|An \(n\)-simplex comparison relative to its boundary takes \(4(n+1)\) alternating transformations.
cor:rigid-path|o|Four-edge paths with fixed endpoints represent fundamental paths, with eight comparisons for equal classes.
thm:rigid-pad|o|For one stage of attachments up to dimension \(N\), prescribed fences extend by a factor at most \(4N+5\); the bounds multiply over finitely many stages.
cor:rigid-finite-presentation|r|Every cofibration finitely presented under its source admits prescribed extension into every fibrant category.
prop:rigid-collage|o|Universal strict retraction in the given categorical class is equivalent to forward endpoint extension.
prop:rigid-extra|o|One extra edge suffices with a terminal object along a sieve or an initial object along a pseudo-Dwyer inclusion.
prop:rigid-corner|o|A square corner already distinguishes extension with and without padding in a fibrant three-point order.
thm:rigid-uniform|o|Along all Thomason cofibrations, filtered targets and pushout targets need no padding; pullback targets require at most twice the length.
prop:rigid-finite|o|A connected finite fibrant poset without an up beat point has a least element, and every finite fibrant component has a one-point core.
prop:rigid-tree|r|In countable orders with finite principal ideals, one family of well-foundedness tests and the absence of down beat points characterize isolation of the identity.
lem:rigid-horn|r|Simultaneous horn attachments preserve old ideals, old upper-bound tests, finite principal ideals and absence of down beat points.
thm:rigid-countable|o|A countable bifibrant poset can have contractible realization and isolated identity.
cor:rigid-cylinder|o|Prescribed arrows can fail to extend along a trivial cofibration of fibrant posets, and a product with a cofibrant poset can destroy the endpoint cofibration.
thm:rigid-retract|o|For a trivial cofibration of contractible fibrant posets, strict retractions can all lie outside the prescribed categorical homotopy class.
prop:rigid-two|o|A single forward step on the ends of a four-edge path can require more than two steps in a contractible fibrant target.
prop:rigid-six|o|A six-object category with twenty-two arrows detects failure of injectivity into ordinary homotopy classes with a fibrant poset target.
thm:rigid-length|o|Trees of comparable labels force unbounded homotopy lengths into one fixed countable fibrant target.
thm:rigid-lengths|o|Full suborders of this target realize every finite length as the exact minimum for the restrictions of two fixed endofunctors.
prop:relations-unit|k|The unit of a reflection is invertible at an object as soon as it has a retraction.
prop:relations-ind|k|For an ind-object one can test ordinary units by taking a limit over its source index.
prop:relations-descend|r|The image of every representing diagram represents the descended presheaf; no right adjoint is required.
prop:relations-local|r|The local categories are the groupoids up to categorical homotopy, and the reflector is fundamental groupoid completion.
cor:relations-converses|o|The inclusion of local categories has no right adjoint, and even a contractible fibrant category can fail locality.
cor:relations-original|o|Every small invariant ind-object has a presentation by groupoids on its original index.
thm:arbitrary-bound|o|With \(\mu\) bounding the stages, tests through \(\mu^+\) detect the canonical groupoid comparison for colimits of arbitrary shape, and the bound is sharp.
cor:relations-larger|r|For a larger localizer the remaining conditions are extension and eventual equality of conjugacy classes of group maps.
prop:relations-union|o|An ind-isomorphism coming from a functor on full unions gives an isomorphism modulo natural transformations if both unions are local.
lem:lg-eval|r|If all actions are trivial, evaluation on the group category is an isomorphism of ordinary functor categories.
prop:lg-acyclic|r|A group embeds in a simple acyclic group of any prescribed infinite size at least its own.
thm:lg-sphere|o|A perfect group of prescribed infinite size can model the integral homology of a specified higher sphere while admitting no nontrivial map to a smaller group.
lem:lg-map|k|A simply connected space is local for integral homology equivalences; taking homotopy fibres of evaluation gives the pointed version.
thm:lg-essential|o|Each prescribed nonzero higher class is detected by a group of arbitrary infinite size invisible to smaller groups.
prop:lg-alt|r|A fixed four-letter cycle controls the integral second homology of finitary alternating groups of all infinite sizes.
cor:lg-k2|r|The two classes on a finitary alternating group already rule out the proposed envelope for \(K(\mathbb Z/2,2)\).
lem:lg-epi|r|The fold of the two legs joined along an acyclic map is a weak equivalence, giving epimorphy on free homotopy classes.
thm:lg-kt|o|The kernel of a Kan--Thurston map can be made invisible to all groups up to a prescribed cardinal, either by one amalgam or by replacing the simplices.
prop:cofinal-bound-one-factorization|r|A cofinal bound on the homotopy types over the base detects whether one factorization works against the entire interval class.
cor:two-absolute-stage-tests|o|A bound for the two terminal factorizations suffices to put a given left map in the localizer.
lem:filtered-minimum-test-set|r|A set of tests depending only on the presheaf category forces closure under all small filtered colimits.
prop:least-five-hypotheses-localizer|r|The least class satisfying the five axioms is the union of the small-stage localizers after adjoining the fixed tests.
thm:small-interval-presentation|o|A uniformly bounded range in one variable of a natural binary operation gives a set of interval generators.
cor:linear-sieves-intervals|o|Linearly ordered sieves or complemented sections give a bound of two.
prop:two-values-converse|o|A component test on pairs characterizes two values; for all intervals this is equivalent to linear order of sieves.
prop:hexagon-binary-obstruction|o|Wedges of pointed hexagons admit a single generator for the lifting problem but no uniform bound on those operations.
lem:fixedpoint-orthogonal|r|Every left map splits after evaluation with the automorphism action, even on a base without degrees.
thm:ordinal-fixedpoint|o|On a base with ordinal degrees the two minimum classes use all subgroups and finitely generated subgroups respectively.
thm:relative-ordinal-sieve|o|Outside a sieve one can adjoin all new orbits of a left map by weak monomorphisms if the complement has ordinal degrees.
prop:diagram-localizer|k|Nerve equivalences form the minimal fundamental localizer. Relative slices suffice to identify naturally transformed functors.
prop:diagram-cylinder|k|The subdivision cylinder realizes the precise equivalence relation on functors with replaced source and target.
prop:diagram-escape|o|A single finite source and countable fibrant target can fail both the component comparison and fibrancy of the functor category.
cor:diagram-interval|r|For a single arrow evaluation gives the correct total space; an endpoint fibre can still be wrong.
prop:diagram-actual|r|A genuine filtered colimit has the type of the total category. Isomorphic diagrams of homotopy types can give colimits with fundamental groups of different sizes.
thm:diagram-maps|r|With rectification on the shapes in use, the external hom between constants is represented by the derived mapping space.
prop:tiny-shapes-independent|o|One group of successor cardinality makes the set of coherent classes strictly larger than the set of strict classes whenever a mapping space has a nonzero higher group.
thm:two-letters|o|A fixed group on two generators detects higher homotopy by at least continuum many classes and tests every presentation of size less than the continuum.
prop:diagram-forward|r|Finite products and the ordinary component category pass through the indicated functors, but restricted sets of tests do not reflect equality or invertibility.
prop:diagram-discrete|r|The initial finite segments of the natural numbers have a colimit in the homotopy category without defining a constant ind-object.
prop:diagram-pointed|r|Five arrows suffice for the pointed representability and external hom tests before finite products are imposed.
prop:diagram-loops|r|The two derived mapping formulas agree on loop multiplication; a cofibration alone cannot replace the first weak equivalence.
prop:diagram-hammocks|k|Kan replacement of the hammock complexes gives coherent composition and presents the relative localization without a comparison to a prescribed path colimit.
prop:diagram-preorder|r|The components of the total category of fibrewise functors are the indicated colimit on the reachability preorder.
prop:diagram-leg|r|The restricted sequence gives the specified localization at cartesian arrows; preorder cofinality alone cannot compare it to the whole base.
prop:diagram-represented-law|k|The representing isomorphisms give the adjunction and transfer the group and cogroup laws whenever the relevant products exist.
lem:all-type-order|r|Whenever a map of types exists, the ordered set of choices contracts by a finite zigzag.
lem:all-type-action|r|Substitution is a strict action with arbitrary internal arrows. Marked internal arrows alone can obstruct it.
thm:all-type-integral|r|Every sequence cofinal for reachability computes the actual category of all paths up to weak equivalence, also with free ends.
cor:all-type-choice|r|Strictly commuting maps and projections from concatenations give the same transitive comparison through all types.
prop:all-type-descent|r|The homotopy coherent descent to reachability can be represented by an explicit bar diagram.
thm:all-type-operation|r|Padding on either side is a weak equivalence for every mixed block. The actual gluing gives an associative unital operation independent of that block.
prop:all-type-fibres|r|For alternating paths with all arrows allowed, the strict two-end fibres are the homotopy fibres.
cor:all-type-path-operation|r|Evaluation on the compactified fence carries actual gluing to ordinary path composition.
cor:all-type-components|r|Signed words compute the ordinary localization on components. The two endpoint actions extend over that localization.
cor:all-type-loops|r|The two pointed categorical loop constructions compare naturally to ordinary loops and admit iteration.
cor:all-type-marked-interval|r|The contraction works without numerical monotonicity and with a marking generated by negative edges.
prop:external-replacement|o|A replacement built outside the working universe detects small weak monomorphisms by sections under the source.
thm:small-image-external|o|One endomorphism with small image suffices for the lifting inclusion at a given left map.
lem:transport-external|o|A homotopy of boundary values transports relative extension classes bijectively.
thm:relative-extension-dichotomy|o|Failure forces a full universe of extensions of one bounded boundary up to relative homotopy.
prop:internal-relative-morphism|o|Words between two small factorizations recover the extension classes of the external replacement.
thm:absolute-morphism|o|Local smallness at one target is equivalent to the existence of a small fibrant replacement for the least class.
cor:absolute-idempotents|o|A counterexample forces a proper class of retractions of one coproduct inclusion.
thm:ordinal-replacements|o|Failure is equivalent to a cofinal ordinal of strictly ordered replacements up to relative homotopy.
thm:one-arrow-upper-bound|o|For one arrow a small weakly terminal family of weak enlargements is equivalent to a small factorization.
prop:one-square-stage|o|One failed square at each chosen stage suffices, with one fixed value in the target on a cofinal subfamily.
prop:delayed-intervals|o|An initial one-step receiver can coexist with any hypothetical failure after changing the base.
prop:delayed-finite|o|For each prescribed finite number of rounds a separate change of base gives a single receiver through that depth.
prop:single-parameter-reflection|o|One bounded parameter witnesses the failure of all small bounds on decompositions into weak projections.
thm:definable-intermediate-classes|o|Intermediate classes definable by $\Sigma_1$ formulas suffice; the $\Sigma_2$ version uses a supercompact cardinal above the parameters and signature.
thm:cofinal-words|r|For every small test category the effects of words of diagrams compute the morphisms between constants, with the exact marking condition.
thm:cofinal-run-classification|r|A sequence works for all diagrams precisely when the run counts are unbounded; a bounded tail reduces to one alternating word.
prop:cofinal-filtered|r|The opposite type category fails total asphericity by an integral obstruction, whereas every actual sequence gives a filtered colimit.
prop:cofinal-uniform|r|Contractible comma categories are necessary and sufficient for the comparison uniformly in all fibres.
counter:cofinal-reach|r|Reachability alone fails for the one-object base. The path comparison holds although the projection to the reachability preorder is neither smooth nor proper.
counter:half-interval|r|For the four-object crown the half-interval inclusion is a weak equivalence without a right inverse modulo natural transformations.
prop:single-sign-uniform|r|One-sign padding is invertible even modulo natural transformations. Its gluing is ordinary composition with the corresponding variance.
counter:single-sign-crown|r|One-sign paths on the marked crown lose all nonzero windings.
prop:signed-finite-check|o|Finite calculations check vertex and letter substitutions, run contractions, both padding squares and the separated-pair certificate.
prop:paths-exact-colimits|r|The categorical colimit over increasing injections misses a copy of the integers in every degree at least two. The comparison is correct over a disjoint union of filtered categories.
prop:paths-triangle|r|In the triangle example of Chapter XVI all 456 reverse maps have degree zero.
prop:paths-finite-pointed|r|The finite pointed category has rectification at every shape and a represented enhanced family, despite failing to have finite products.
prop:paths-lifting|r|For the walking arrow neither endpoint functor is a fibration or an opfibration. Only the eventual model passes both homotopy lift tests.
prop:paths-map-factor|r|The mapping path construction using the eventual fence gives a natural factorization with strict fibres computing the homotopy fibres.
ex:paths-rational|r|The two nerve lift tests do not ensure preservation of rational homology equivalences by pullback.
ex:paths-exit|r|A single stratum loses the noninvertible idempotent retained by both relative path categories.
cor:paths-fence-cofibration|r|For every positive alternating block the grid comparison takes a weak equivalence by pushout to a map from a contractible space to a three-sphere up to homotopy.
prop:paths-origin-final|r|The endpoint map from a fixed origin is final over a simply connected category. An initial origin contracts the category of paths.
ex:paths-origin-fork|r|Starting at the initial object of the fork gives a contractible path category which is neither filtered nor totally aspherical.
prop:kan-pointwise-ordinary|r|Ordinary base change for the two lift tests with connected lift categories holds with the indicated pointwise extensions. The finite coefficient poset witnesses failure of a diagramwise existence condition.
cex:kan-global-coverings|o|All four base-change maps can fail for one square of countable covering groupoids with finite-set coefficients, although every restriction has both adjoints, also with arbitrary external parameters.
lem:cc-set-monos|r|Set colimits preserve monomorphisms exactly when every span has a commuting completion. Vanishing of first homology of every action implies this condition.
thm:cat-colimit-class|o|In any fixed degree at least two, injectivity with any fixed nonzero coefficient group for free commutative monoid diagrams detects componentwise filteredness. Failure gives a split copy of the coefficient group in a kernel.
cor:cc-sifted|r|Siftedness and total asphericity together characterize filteredness among nonempty connected categories.
prop:cc-one-colour|o|After the action test one family of representable coordinates suffices, with coefficients modulo two.
prop:cc-unbounded|o|On any unbounded set of injection levels the coordinate example has integral homology of rank one in every degree, despite its circle target.
thm:cc-three|o|The vanishing implication in degree two alone suffices for diagrams on three fixed objects, with each long arrow having one or two factorizations.
thm:cc-earlier-tests|r|The groupoid test and either colimit convention on posets characterize componentwise filteredness. The two poset conventions give different obstructions.
prop:finite-type-nerve|r|Finiteness in each simplicial degree does not suffice for finite categorical realization. A simply connected wedge has Betti numbers growing faster than any exponential.
prop:countable-monoid|r|A connected countable CW type admits a countable monoid model by adjoining witnesses to kill countably many kernels.
lem:finite-cyclic-obstruction|k|Miller gives the cyclic obstruction. We include the finite lens test needed for the stronger bounded case.
thm:finite-acyclic-collapse|r|Collapsing strongly connected components preserves the fundamental group of a finite category of finite-dimensional type without increasing size.
cor:finite-monoid-CW|r|Among finite connected CW types exactly the simply connected types admit finite monoid models. The projective plane disproves sufficiency of a finite fundamental group.
thm:finite-projective-category|r|The projective plane needs three objects and nine arrows even when arbitrary finite categories are allowed.
lem:finite-small-bar|o|Two coefficient fields exclude the small categories below the sphere bounds.
thm:finite-sphere-minima|r|The first three spheres need respectively four, five and seven arrows in finite categories. The minimal ideal supplies the remaining one-object obstruction.
prop:finite-sphere-posets|r|The sharp poset counts for the sphere of dimension $n$ are $2n+2$ objects and $2(n+1)^2$ arrows, including identities.
lem:finite-torsion-support|o|A nonzero integral Bockstein can be supported on a connected complex with at least $3v-3$ edges on $v$ vertices.
thm:finite-projective-poset|r|Any finite poset with torsion in first homology needs 49 arrows. The antipodal cube attains equality.
cor:finite-model-table|o|The four size comparisons distinguish finite categories, posets and monoids and give the unrestricted counts.
lem:bounded-KU-filtration|o|Eventual vanishing of ordinary cohomology stabilizes the skeletal filtration of complex $K$-theory at its intersection, also locally at a prime.
prop:bounded-representation|r|For a target with bounded integral cohomology all complex representations kill the image of a finite group. The local form excludes the corresponding prime from the image for finite fundamental groups.
lem:bounded-groupoid-image|o|The arrow image in the fundamental groupoid has a classifying space given by a proper action with finitely many cell orbits.
thm:bounded-finite-categories|o|When a finite category has bounded integral homology every endomorphism dies in its fundamental groupoid. Modulo a prime, bounded homology excludes that prime from each endomorphism image.
cor:bounded-quotient|o|An acyclic quotient preserves the whole fundamental groupoid under the integral bound. There is no restriction to a subclass of finitely presented groups.
cor:bounded-monoid|o|For a finite monoid, bounded integral homology, finite dimension up to homotopy and finite CW type are equivalent.
prop:bounded-exponent-antithesis|r|Bounded torsion exponents allow every finite universal group. Every group also embeds in the fundamental group of an integrally acyclic space.
prop:small-group-corner|r|A monoid with at most eight elements and nontrivial universal group has the classifying space of that group.
thm:seven-table-count|o|The seven-element monoids with nontrivial universal group form 1,846 classes up to isomorphism and reversal. We determine the first nonzero positive homology degree at each relevant prime.
prop:six-cup-tests|o|A regular monoid of order six with trivial universal group has a mod-two class of degree two with every power nonzero. Only one of the six test tables has nonzero square.
cor:projective-category-unique|r|There is only one three-object nine-arrow category of real projective plane type, up to isomorphism.
thm:local-group-detection|o|The ideal killed by restriction to all local groups of a finite category is nilpotent over every field, with an exponent bounded by the size and the number of principal idempotent ideals.
thm:finite-cup-bound|o|Rational cup length is bounded for a finite category. This excludes both complex projective space of infinite dimension and the loop space of the three-sphere.
cor:local-groups-mod-two|r|The number of independent homogeneous polynomial generators modulo two is at most the largest two-adic valuation of a local group order. This excludes the space $K(\mathbb Z/2,2)$.
prop:strict-nerve-loc|r|The two Gray cylinders give the localization of strict categories modulo transformations by the directed simplex diagonal.
prop:strict-groupoid-unit|r|Reflection into groupoids computes the first truncation for every strict dimension and all three transformation conventions.
cex:strict-two-cocycle|r|There is one strict functor to the indicated strict two-groupoid but two homotopy classes of maps to its nerve.
lem:strict-quotient|o|For bounded targets a quotient invisible to small groups preserves the full category of transformations by its action on squares.
lem:strict-acyclic-extension|r|Unpointed classes extend uniquely along a connected acyclic map exactly when they kill its fundamental group kernel.
thm:strict-ind|o|In every strict dimension the invariant small colimits of representables reduce to groupoids on the given index. The acyclic and bounded-category proofs use different tests.
cor:strict-representables|r|The representable spaces are precisely the one-types, and the local representing objects are isomorphic in the quotient to groupoids.
lem:strict-hz-realize|r|The integral group criterion is realized by a relative presentation in dimensions one through three with the given source.
prop:strict-hz-reflect|r|Countable restrictions and their folds construct the integral group reflection in the same universe.
thm:strict-hz|r|Integral homology invariance reflects the isotropy groups in this description without changing the index, including for disconnected sources.
prop:final-truncations|r|Ordinary finality preserves components and surjects on fundamental groups. Totality up to degree one is detected on the original category of elements.
thm:higher-truncations|o|From degree two on, truncated totality requires connectivity in the chosen degree and one lower degree of connectivity on every action component.
prop:total-subgroups|r|For groups the action criterion for homological totality is acyclicity of all subgroups. For finite groups it is invertibility of the order.
cex:total-right-zeros|r|The three-element monoid with two right zeros is cofiltered but fails the homological test for every nonzero ring. A fork also shows why degree one cannot imply filteredness.
lem:integer-mass-equalizer|o|A signed mass-one equalizer for every pair of the form \(x,xa\) forces a monoid to be filtered.
thm:weak-terminal-filtered|r|A weak terminal object reduces the integral first-homology test on actions to a monoid test. It also identifies filteredness with totality at every truncation from degree two on.
prop:total-preserved-completion|r|Total asphericity passes to quotients and ordinary localizations and is invariant under splitting idempotents.
prop:total-iterated-collages|o|Each step of a transfinite sequence of final collages leaves the full set of connected action tests available at the next stage and at limits.
prop:sieve-weights-actions|r|Crossing presheaves describe the functor categories of a sieve decomposition and separate the two generalized tests from classical representability.
prop:subterminal-total|r|For a subterminal presheaf every test on its category of elements can be realized by changing the base of the presheaf.
cex:total-idempotent-branches|o|Three labels over the walking idempotent suffice to separate totality of a presheaf from totality of its elements. With fewer labels this cannot happen on that base.
prop:actions-flat-extension|k|Filtered presentations supply a sufficient condition; the counterexample is the preceding one.
prop:actions-restrict-strict|r|The restriction formula for crossing arrows proves composition for strict and total functors without a condition on the localizer.
prop:actions-integrals-stable|r|Integration preserves totality. In the weak and homological cases it also passes to nonempty cosieves and components of discrete opfibrations.
prop:actions-sieve-compose|r|The total condition on sieves composes for weak and homological equivalences. Neither generalized sieve condition composes in degrees zero and one.
prop:weight-cobase-excision|r|Two comparisons with generated cosieves suffice for the pushout comparison. There are simultaneous failures of the two reverse implications, and of the two forward ones without the hypotheses.
prop:weight-intrinsic-couniversal|k|The cylinder proof uses a Dwyer endpoint. Model factorization needs only a retract of a Dwyer map.
lem:weight-cylinder-input|r|In the mapping cylinder the free endpoint uses the second coproduct injection; cofibrancy of the target suffices for this input.
prop:weight-pasted-span|k|The two comparison transformations, the inclusion of the punctured integral and forward invariance give the pasting implication.
prop:weight-cofibre-cube|r|The cube proof isolates the detection axiom. It uses only the retract property of aspherical objects for the wedge argument.
lem:cartesian-two-section|k|Total and fibre inclusions have adjoints in opposite directions.
prop:reflect-component-diagrams|k|The localization over a category tests components on every comma, not only in the total category.
prop:reflect-local-adjunctions|r|The reflected adjunction treats the locally constant inclusion with arbitrary coherent parameters.
prop:components-thin-detection|o|Local systems detect components for every nontrivial derivator. Constants do so precisely in the presence of unequal parallel morphisms at the point.
prop:weight21-actions|r|For a presheaf, the relevant actions on its elements must come from the base. Integral acyclicity on those actions and weak contractibility of the elements suffice for weak totality.
lem:weight21-support|o|On the simplex category and its truncations every covariant element outside the constant part has a unique smallest face support.
lem:weight21-attachment|o|The union of noninjective maps remains embedded after tensoring with any simplicial presheaf, including truncated ones.
thm:weight21-ordinals|r|For every simplex truncation, acyclicity of the elements alone detects homological totality. The weak analogue holds too.
ex:weight21-finite|r|An acyclic presentation complex gives a counterexample to the implication from integral to weak totality already on three objects.
thm:tiny-sieve|r|A presheaf with twenty-two labels on the ten endomorphisms of the ordered triangle is integrally total but has nonsimply connected elements.
prop:triangle-regular-rank|o|For a finite acyclic two-dimensional complex the minimum number of regular modules in a splitting is determined by its vertices and triangles. It is seven and fifteen in the two examples.
lem:weight21-cosieve|r|Nonempty cosieve restrictions preserve homological totality by extending actions by the empty set and doubling.
lem:weight21-cone|o|Adjoining an initial object with a singleton label turns an integrally total weight into a weakly total one.
prop:weight21-couniversal|r|One-target extension by a presheaf is a couniversal weak equivalence exactly for integrally total weights. Cyclic covers detect the image of the attaching homomorphism.
lem:weight21-composition|r|The cosieve test proves composition of strict sieves in the homological case.
prop:weight21-flatness|r|For a sieve the exact discrete flatness test is weak contractibility of every component of every restricted action on each crossing weight.
cor:weight21-cofibration|r|All discretely flat sieves are intrinsic for every fundamental localizer; even for weak equivalences the converse fails for a single new point.
thm:weight21-five|r|The five general presheaf and sieve assertions are equivalent and false. A single pair of finite inclusions refutes strict composition in every positive truncation.
lem:weight21-spheres|r|Two last-vertex replacements represent each sphere in the classifying space of a category by a functor on a finite face poset.
prop:weight21-finite-test|o|To test actions it suffices to kill the universal lifts from triangulated spheres, with the same variance for the restricted version.
thm:least-ordered-triangle|o|Sixteen is the least size of a right set on the ten monotone self-maps of the ordered triangle separating integral from weak totality. Its five-triangle example needs exactly five regular summands.
thm:tc20-example|o|A countable total category without a weak terminal object has nonexact colimits over every nonzero unital ring. Its three vertex maps have no simultaneous affine equalizer.
lem:tc22-closure|o|Submodularity gives restriction of strong embeddings. The free union formula gives strong amalgamation, functorially in a variable factor.
thm:tc22-actions|o|A determining set for a label reduces its orbit to a nonempty cosieve of embeddings under a fixed base. This gives totality in every arity.
lem:tc22-bridge|o|Agreement on the intersection of two strong subobjects extends to a finite chain alternating agreement on the two subobjects.
prop:tc22-stabilizers|o|Alternating agreement gives algebraic generation of the intersection stabilizer. The order forces each open subgroup to be a pointwise stabilizer.
prop:tc22-orbit|o|Passing to fixed subsets of a discrete group action recovers all components up to weak equivalence, including those of noninjective actions.
prop:tc22-pair|o|A walk with zero signed length yields affine equalization of any two ordinary arrows with common source and target.
prop:tc22-column|o|At a vertex incident to just one support edge the column has a unit pivot. Its cokernel is objectwise free but has first derived colimit equal to the coefficient ring.
prop:tc22-sharp|o|For every pair of vertex inclusions the minimum integral affine support is five arrows and the minimum target has ten vertices. Both bounds are attained together.
prop:tc22-row|o|The row made from the same two differences has cokernel with zero first derived colimit. A cycle on four vertices supplies both generators of the relations after colimit.
lem:tc22-quotient|r|Using the true length of each path gives the set quotient and the complete list of coincidence subsets of distinct copies.
prop:tc22-order|o|Comparison of finitely many forward orbits orders the two chains compatibly for every sufficiently large length.
lem:tc22-growth|o|The interval of occurrences of a nonfixed vertex bounds the predimension loss on closing a chain. The two chains give a second affine equalizer construction.
lem:tn21-nerve|o|The barycentre comparison identifies the nerve of all labelled injections, including degenerate simplices, with the given homotopy type.
lem:tn21-slice|o|Compatible extensions on faces through a nonempty base give a natural amalgam and contract each nonempty cosieve under a labelled simplex.
lem:tn21-separate|o|Two under-comma comparisons allow us to identify labels that become equal after extension without changing the weak homotopy type.
lem:tn21-position|o|Equality of transported labels forces equality of their ordered supports. Simple connectivity covers the case of a one-vertex input.
lem:tn21-interpolate|o|Two intermediate copies suffice to vary all positions outside a support, including the case of empty support.
prop:tn21-support|o|For an injective action on labelled simplices of a simply connected Kan complex, a component is a cosieve under its support or a cosieve of the base.
thm:tn21-realization|o|Every connected homotopy type has a category of labelled simplices whose action components are weakly contractible or connected covers, and every connected cover occurs.
lem:tn21-cocycles|o|An extension of a primitive extends the given cocycle. The resulting simplicial model has just the prescribed positive homotopy group.
par:tn21-cycle|o|Signed flags give an integral generator of order two. A last-vertex cocycle detects it and a specified chain bounds its double.
prop:tn21-suspension|o|A suspension test on action components characterizes totality for any fundamental localizer, without an accessibility assumption.
cor:tn21-actions|o|For ordered cocycles in degree at least two, a component of any action is weakly contractible or projects by a weak equivalence to the base.
lem:tn21-inherit|o|Inheritance under passage to action components and an initial cone relate totality through degree n to the action test one degree lower.
prop:tn21-cosieves|o|For a fixed fundamental localizer, composition of total sieves is equivalent to stability of totality under nonempty full cosieves.
prop:tn21-criterion|o|At a fixed finite degree at least two, the composition question is equivalent to equality of adjacent action tests.
thm:tn21-main|o|Two total sieves can fail to compose at every prescribed finite level above one, on countable categories with finite hom-sets.
cor:tn21-tower|o|The alternating inclusions between totality and connectivity of action components are all strict, and their intersection is weak totality.
par:tn21-quasi|o|Simple connectivity of all action components is equivalent to the quasi-filtered condition. The signed length of a circulation controls each loop.
prop:tn21-localizers|o|Connected covers and suspension determine the exact intermediate tests, without a cardinality restriction on the witnessing abelian groups.
cor:tn22-rational|o|Intersecting a truncated homotopy test with truncated rational homology gives a strict intermediate suspension test at each adjacent pair.
prop:tn21-stabilizers|o|In the countable ordered cocycle limit, finite pointwise stabilizers generate the stabilizer of the intersection and exhaust all open subgroups.
lem:ks22-route|o|Two points that do not lie together in any generating copy force a factorization if their images lie in the image of another arrow.
prop:ks22-span|o|Image intersections and nonempty equalizers in the repaired construction are actual arrow images. Two common components give a common span under the stated component hypotheses.
thm:ks22-components|o|For every admissible continuation arrows are injective on components and a component path has at most one more vertex than the longest point path.
prop:ks22-attach|o|For an attachment of a maximal object, the old colimit loses just the classes of relations among the incoming images at the new object.
prop:ks22-path|o|The attachment kernel on binary second homology is generated by the differences on paths between fixed vertices.
cor:ks22-safe|o|Injectivity on components of all arrows into a source, tested when it first appears, suffices for all later attachments at that source.
thm:ks22-survival|o|The difference of the two first circle classes has augmentation zero and survives in second homology for every admissible continuation. Thus the repaired category is never totally aspherical for weak equivalences.
prop:ks22-overlap|o|A protected circle meeting an arrow image in two nonadjacent vertices factors through that arrow.
thm:ks22-protected|o|Weighted counting gives a private boundary edge, even relative to an old image. Protected circles form a free subfunctor of the cycle functor with objectwise free quotient and split injective structure maps on the quotient.
prop:ks22-two|o|A combination of protected cycles supported on two arrow images is a sum of combinations from the two images, over any abelian coefficient group.
prop:ks22-local|o|The relative point count bounds from below the length of every excursion from an arrow image.
lem:ks22-interval|o|In the absence of transition cycles, fixed points contain the whole shortest-path interval under the stated convexity or distance bound.
cor:ks22-short|o|Small component diameter, restricted overlaps and a first-stage source give three direct criteria for a vanishing kernel.
lem:ks22-cut|o|A bound in terms of component diameter and path length ensures convexity by cutting the necklace away from a shortest path.
thm:ks22-selected|o|One can arrange both orders and convexity simultaneously. A least admissible search with specified tie rules gives one such category.
cor:ks22-cone|o|For the deterministic category the initial cone on the binary action category is total through degree two, while its full cosieve is not.
ex:ks22-distance|o|With two convex half paths the distance between endpoints can fall from 46 to 45.
ex:ks22-merge|o|Two components can merge for general joining maps even when each preserves components injectively and has convex component images.
ex:ks22-order|o|Two-vertex transition paths alone allow a strict cycle of order comparisons at the numerical path bound.
prop:ks22-triples|o|Injectivity over every abelian coefficient group obstructs a common affine equalizer of three arrows. A split injective diagram of free abelian groups can have first derived colimit infinite cyclic.
ex:ks22-free|o|The ordinary colimit of the nerves of free groups along free-factor inclusions can have infinite cyclic second homology even when the group colimit is free.
prop:ks22-link|o|Componentwise contractibility of comma categories compares the old links at a maximal object with an element category and gives homology injectivity above the nerve dimension.
prop:ks22-circle|o|An equalizing precomposition gives a polygon in a comma graph. Monomorphisms make it a whole component, whereas two lifts can give first Betti number six.
cor:ks22-threshold|o|For finite ordered inputs, rational interpolation computes a threshold beyond which every length admits a compatible order.
prop:natural-number-sieve|o|Adjoining a greatest element to the ordered natural numbers gives a couniversal and totally generalized Dwyer sieve for every fundamental localizer. It is not a classical Dwyer sieve.
ex:parallel-boundary-couniversal|o|A point in a three-object category gives a discretely flat couniversal weak equivalence with a disconnected exterior slice.
ex:parallel-boundary-changes|r|A point in the parallel pair remains a cofibration under all changes of the complement for every fundamental localizer, despite the disconnected boundary.
ex:four-object-flatness|o|A four-object couniversal weak equivalence of full sieves can fail discrete flatness: the doubled cone detects the failure.
prop:localizer-sphere-test|k|Cisinski identifies containment of a truncation localizer by the asphericity of the sphere of the next dimension.
lem:span-pushout-groupoids|o|A comparison from the Grothendieck span to its ordinary pushout is an equivalence on fundamental groupoids if a leg is injective on objects.
thm:sphere-sieve-cofibrations|o|If the two-sphere is aspherical for a fundamental localizer, every functor injective on objects is a cofibration for it.
thm:endpoint-sieve-obstruction|r|The endpoint product of the initial vertex of the walking arrow fails the classical Dwyer test even for the shortest interval. A surviving two-sphere rules out the cofibration condition.
thm:endpoint-sieve-dichotomy|r|For any fixed interval length, all full sieves or only isomorphisms give the largest class of cofibrations stable under the endpoint product, according as the two-sphere is aspherical or not.
thm:fx22-ramsey|r|A finite Ramsey target with the indicated palette yields an integral affine equalizer in that same target. For two arrows three colors suffice and two need not.
thm:fx22-high|r|When the cost of an edge is at least the cost of all but one of its vertices, strong images consist of whole components. The ordered category is Ramsey and has exact colimits, and its limit group is extremely amenable.
lem:fx22-atom|o|Below this threshold an explicit finite hypergraph has only singletons as proper nonempty strong subsets and predimension at most half its vertex cost.
thm:fx22-nonexact|o|The corresponding column is split injective at every object and zero after passing to colimits. The failure of exactness holds over every nonzero unital ring.
thm:fx22-amenability|r|The same threshold characterizes amenability of the ordered limit group. Below it the unordered limit group is also nonamenable.
prop:fx22-shadow|r|The shadow of a positive hypergraph has a uniform linear edge bound precisely above the cost of all but two vertices. A sparse ternary relation can have a complete shadow on an arbitrarily large subset.
thm:fx22-no-precompact|r|Below the exactness threshold neither ordered nor unordered limits admit a co-precompact amenable subgroup.
cor:fx22-table|o|The family is always totally aspherical and never filtered. No filtered category can map to it by a final functor.
prop:fx22-five|o|Five triples can simultaneously equalize three point maps over the integers for the indicated costs even when exactness fails.
thm:fx22-unordered|o|For unordered ternary structures averaging solves the one-edge problem over the rationals. A rigid twelve-vertex witness obstructs exactness over every nonzero unital ring.
prop:fx22-expansion|o|A Ramsey source with finite hom-sets and common successors cannot be final in the ordered ternary example. The first derived colimit of every ordinary left Kan extension from that source vanishes.
lem:boundary-cylinder-cover|o|A mapping cylinder covered by two full sieves computes a one-point extension as a homotopy pushout. In the comma over the added point only the diagonal triples map to the last object.
prop:reached-point-asphericity|r|Under the full square axiom, asphericity in the generated cosieve is equivalent to membership in the localizer after every change of complement. Testing the reached points suffices.
par:truncation-relative|r|The relative localizer axiom for truncations follows by comparing the two realizations of a bisimplicial category of strings.
prop:aspherical-final-transfer|r|When the two-sphere is aspherical, final functors preserve asphericity, so totality and asphericity agree on all small categories.
cor:aspherical-presheaf-range|r|For all presheaves the converse from totality to totality of the elements holds exactly when the two-sphere is aspherical.
thm:aspherical-sieve-composition|r|In this range either class of generalized Dwyer sieves composes precisely when every nonempty category is aspherical.
prop:boundary-ind-adjoint|r|The restricted Yoneda functor on the generated cosieve takes values in the ind-category exactly for filtered reached slices. Even the total weak sieve condition does not imply this test.
cex:split-weight-flat-sieve|o|The three-label idempotent example gives a discretely flat strict sieve that is neither total nor equipped with an ind-right adjoint.
prop:total-rectangular-bands|o|A unitized nonempty rectangular band is filtered or totally aspherical for weak equivalences or nonzero homology coefficients exactly when it has one column.
prop:total-action-fixed-point|r|A natural endomorphism of a connected nonempty action of a weakly total category fixes a label somewhere. Invariant signed mass needs an additional transport argument.
par:fixed-point-exactness|k|On a connected index the fixed-point property for connected representations is strictly weaker than exactness of abelian colimits.
prop:convex-marginals|o|The sum of the two marginal distances is at least one plus three times the largest probability weight, for the ordered triples and the repaired categories of stages.
cex:convex-limits|o|Nonempty compact convex polytopes with affine transition maps can have empty inverse limit, even on a countable totally aspherical index.
lem:cf23-row|o|For a row of differences the kernel augmentations measure the first two derived colimits of its action quotient.
prop:cf23-column|o|For the transposed column, the quotient by all augmentations of simultaneous annihilators measures the obstruction in degree one.
prop:cf23-linear|r|With common successors in each component, testing a single relation of augmentation zero detects exactness over a nonzero commutative ring.
lem:cf23-normal|o|A zero class in an abelian colimit with common successors admits a finite presentation by differences at a single target.
prop:cf23-equality|r|On a quasi-filtered index, equality in the set colimit admits an affine equalizer. For equality in the abelian colimit the analogous test is equivalent to exactness.
ex:cf23-set|o|Even on an exact total category the surjection from a set colimit of underlying sets to the underlying abelian colimit can fail to be injective.
ex:cf23-pin|o|Marking a generator of a Boolean algebra can destroy an equality upon passage to the additive colimit over the marked component.
prop:cf23-sum|o|The quotient by the sum of the two separate kernels has the same first obstruction as the simultaneous column on a total category.
prop:cf23-mixed|o|For three arrows the obstruction measures the kernel on passing from cycles involving two colours to all cycles in the colimit.
cor:cf23-necessary|o|An obstructing triple requires mixed cycles and at least two differences in every presentation of the indicated zero class.
cor:cf23-three|o|Among total categories, three arrows are necessary and sufficient to obstruct simultaneous affine equalization over each nonzero unital ring.
prop:cf23-fields|o|The rationals and all prime fields together detect exactness of abelian colimits on every small category.
lem:cf23-restrict|r|Acyclicity of the overlying comma categories through degree one suffices for the derived comparison through degree one.
thm:cf23-bounded|o|Uniformly bounded finite values force vanishing in degree one on a quasi-filtered category and in every positive degree on a total category.
prop:cf23-replacement|o|Even agreement in degree one with an obstructing column can be impossible for diagrams built by the specified operations on permutation modules.
ex:cf23-torsion|o|A finite filtered example has torsion of order three in a column, ruling out membership in the permutation class over the integers.
ex:cf23-eigen|o|An automorphism obstructs membership even for a torsion-free integral column and its rationalization on a filtered category.
lem:cf23-path|o|A loose path of length three can be attached strongly without assuming its pair of endpoints strong.
lem:cf23-cycle|o|In every loose cycle of length at least four, each point and each edge is strong.
prop:cf23-functor|o|Attaching loose paths to a common centre defines an endofunctor with natural maps from the identity and a constant.
thm:cf23-contract|o|The category of elements contracts for every quotient of the binary action in the full predimension examples.
prop:cf23-binary|o|The binary kernel has only the augmentation in its colimit, in contrast to the protected cycles of the stage construction.
prop:cf23-ramsey|r|A finite number of colours depending on the pattern suffices for integral affine equalization even with infinite hom-sets.
prop:cf23-cyclic|r|Independent linear and cyclic orders give a simply connected category with infinite cyclic second homology. Five arrows obstruct simultaneous equalization over all nonzero unital rings.
thm:fb23-saturation|r|Saturation replaces an action by smooth orbits without changing the weak homotopy type of its elements under the stated assumptions.
prop:fb23-model|r|Parametrized embeddings give a contractible space with quotient the classifying space of the open subgroup category.
prop:fb23-fundamental|r|The fundamental group of that quotient is the open subgroup modulo the subgroup generated by its admissible pointwise stabilizers.
prop:fb23-no-quotients|o|Quasi-filteredness excludes nontrivial discrete quotients of every open subgroup.
thm:fb23-dictionary|r|The constant left orbit module detects exactness. Recognizing a classifying space also requires the fixed spaces.
ex:fb23-topology|o|An action continuous in every simplicial degree need not be continuous for the ordinary product with the CW realization.
thm:fb23-op-total|o|For pointwise supports and functorial amalgams over nonempty bases, each action component contracts or projects by a weak equivalence to the base.
prop:fb23-extensions|r|Under strong amalgamation over nonempty bases a finite extension of a nonempty pointwise support gives the classifying space of its finite quotient. Empty support behaves differently.
cor:fb23-wei|r|With functorial empty-base amalgamation as well, weak elimination of imaginaries identifies the pointwise condition with both quasi-filteredness and totality.
prop:fb23-intersection|r|Rigidity and generation of intersection stabilizers give pointwise supports when intersections remain admissible. Omitting singleton orders destroys the conclusion.
prop:fb23-incidence|o|A connected bipartite graph of translates gives the precise finite chain condition for generating the intersection stabilizer.
prop:fb23-bridge|r|Two orders can be controlled simultaneously in the alternating extension of induced poset embeddings by adding finitely many points.
cor:fb23-poset-op|o|Independent linear orders on finite posets give pointwise supports and totality.
prop:fb23-relational|o|Finite relational free amalgams with an independent order admit alternating chains of induced embeddings.
lem:fb23-weights|r|Alternating signs on blocks of a linear extension give consistent integer weights of mass one for induced subposets.
thm:fb23-poset-exact|r|For independently ordered posets exactness over every unital ring coexists with failure of amenability. Compact abelian torsors and convex sets give distinct limit tests.
lem:fb23-markers|o|Adding markers for the equivalence classes yields least closed supports in both orders and describes their finite symmetries.
thm:fb23-equivalence|r|Convexly ordered equivalence structures have contractible components. An independent order realizes classifying spaces of arbitrary subgroups of the finite permutation groups.
prop:fb23-cyclic|o|For independent linear and cyclic orders the empty support carries nonzero second homology and the other point supports give contractible spaces.
prop:fb23-projection|r|Projecting labels from the universal simplicial cover distinguishes finite point stabilizers from preimages of deck subgroups.
cor:fb23-gaps|o|Every positive connectivity gap in the stated range occurs at a proper open subgroup of prescribed finite index greater than one or countably infinite index.
cor:cf23-quasi|o|For the two orders, signed loops equalize every pair though no simultaneous affine equalizer exists for the specified five arrows.
thm:compact-patterns|o|On an index with common successors the compact inverse limit property is equivalent to a Ramsey test on finite patterns, even for infinite hom-sets.
cor:compact-exactness|o|The compact property alone gives exactness over every unital ring, with no directedness assumption.
prop:compact-bounded-fibres|o|Uniformly bounded nonempty finite presheaves on a quasi-filtered category have a compatible point.
cex:compact-colours|o|Two colours on the vertices of each ordered hypergraph give a finite-valued diagram with empty limit over a countable total category. The fibre sizes are unbounded.
prop:compact-minimal-family|o|A smallest obstructing family on a total category stays pairwise distinct under every postcomposition and has no return arrow.
cor:compact-ordered-graphs|o|Finite ordered graphs and ordered directed relations have exact colimits over every unital ring.
prop:compact-path-vertices|o|The three point maps into an ordered path admit a signed equalizer on six vertices.
prop:compact-path-edges|o|Two paths of distinct lengths between the same edges give an integral equalizer of the edge maps on seven vertices.
par:compact-graph-minimum|o|Six vertices for the point maps and seven for the edge maps are necessary for integral affine equalization of the ordered path.
par:limits-typing|o|The two comma tests use the source of the functor and the source of the presheaf, respectively.
prop:limits-inclusions|o|Among connected nonempty categories the implications from filteredness to exactness, totality and quasi-filteredness are all strict.
prop:limits-truncation-test|o|On a connected nonempty total category either siftedness or preservation of a single positive level on abelian Eilenberg–Mac Lane diagrams detects filteredness.
thm:limits-positive-truncations|o|Preservation of one fixed positive truncation level is equivalent to filteredness of every universal covering category.
prop:ov23-structure|o|In independently ordered vector spaces over a finite field every open subgroup fixes a least finite subspace pointwise and is its stabilizer. The index category is total.
thm:ov23-amenability|o|Over every finite field the homogeneous group is amenable, and compact convex inverse systems on these spaces have compatible points.
prop:ov23-parity|o|Five particular binary planes force the mass of any simultaneous equalizer into the ideal generated by two.
cor:ov23-counter|o|The binary example satisfies the compact convex property and fails the compact torsor property, even for finite vector groups.
prop:ov23-torsion|o|A diagram of free abelian groups of finite rank at each object has a class of order two in its ordinary colimit.
prop:ov23-fiber|o|Two factorizations of a line inclusion prevent the pullback on natural orders from lifting in the specified bases to maps of free monoids.
lem:ov23-basis|o|Adding an independently ordered basis gives Ramsey classes and exact colimits over every unital ring.
lem:ov23-cover|o|A common mass in the kernel after taking an exact colimit lifts to an actual equalizing combination with that mass.
lem:ov23-words|o|Identical margins of complete words yield actual ordered embeddings with the same equalizing mass.
thm:ov23-rational|o|For target dimension \(d\) over a field of size \(q\), a mass of \((q^d-1)!\) suffices, giving rational exactness.
thm:ov23-full|o|After inverting the field size, signed distributions on complete words can be chosen compatibly through each fixed dimension.
rem:ov23-bounds|o|The binary construction bounds the word lengths and powers of two needed to clear denominators explicitly.
prop:ov23-padding|o|A common finite length can be imposed even before deleting zero coordinates, with equality of all restricted distributions.
thm:ov23-criterion|o|In characteristic two, exactness on independently ordered spaces is equivalent to invertibility of two in the coefficient ring.
prop:ov23-fano|o|For the plane margins on natural orders, eight ordered binary three-spaces up to isomorphism have least positive integral mass one and twenty-two have mass two.
prop:ov23-three|o|A code with each nonzero functional appearing once can force divisibility of the mass by three.
thm:ov23-small|o|Mass sixteen suffices for actual embeddings in binary dimension at most three, mass four suffices for the natural three-space, and order 1247635 has minimum two for its seven plane maps.
thm:ov23-mass-two|o|Integer weights on permutations of the seven functionals, combined with mass sixteen, give actual mass two through dimension three and mass one in two specified cases.
thm:ov24-natural-lift|o|For every binary family the possible integral masses of equalizing sums of embeddings are exactly those of compatible measures on natural orders. For the seven planes the minimum is one on eight types and two on twenty-two.
thm:uniform24|r|A small category of monomorphisms embeds fully into a quasi-filtered category of monomorphisms exactly when each closed zigzag has a walk bound uniform over the sources.
thm:avg23-coinvariants|o|Earlier project material, with comparisons as recorded. No priority determination. The colimit over embeddings is the quotient of the directed colimit over inclusions by the smooth action, over any unital coefficient ring.
prop:avg23-averaging|o|Earlier project material, with comparisons as recorded. No priority determination. Dense subgroups give the same coinvariants. Dense directed unions of compact subgroups give exact coinvariants when the orders of their finite continuous quotients are units.
prop:avg23-finite-index|o|Earlier project material, with comparisons as recorded. No priority determination. Exactness over every prime field precludes a proper finite-index inclusion between open subgroups. Integral exactness or quasi-filteredness forces rigidity of all finite strong stages.
prop:avg23-discrete|r|Refines Villamayor by allowing noncommutative coefficients. For a discrete group and a nonzero unital ring the criterion is local finiteness with invertible finite subgroup orders, also for noncommutative coefficients.
thm:avg23-convex|r|Refines the Moore–Tsankov comparison by treating the strong category directly. For strong embeddings, amenability is equivalent both to simultaneous approximation of finitely many marginals by probabilities and to existence of compatible points in compact convex diagrams.
thm:avg23-compact-ramsey|k|Known Ramsey correspondence and compact pattern test, stated with their checked scope. The compact Hausdorff test for rigid ages combines the known Ramsey correspondence with the compact pattern criterion.
thm:avg23-signed-averaging|o|Earlier project material, with comparisons as recorded. No priority determination. A normalized invariant weight on clopen sets gives a natural section on smooth coinvariants for a co-precompact subgroup. Over a field exactness for the ambient group supplies the weight.
cor:avg23-metrizable-umf-exact|o|Earlier project material, with comparisons as recorded. No priority determination. For an amenable group in the presentation, metrizability of the universal minimal flow suffices for rational exactness.
prop:avg23-distortion-gate|o|Earlier project material, with comparisons as recorded. No priority determination. If amenability holds and rational exactness fails, the image of one difference map has a sequence of quotient norm one tending to zero in the ambient norm.
thm:avg23-duality|k|Known tensor–Hom duality specialized to constant coefficients. Djament and Touzé, §2.1.2, p. 7. Character duality identifies the derived limits of the dual diagram with the duals of derived colimits.
thm:avg23-profinite|o|Earlier project material, with comparisons as recorded. No priority determination. Vanishing of the first derived limit on profinite abelian diagrams is equivalent to exactness over every prime field and to vanishing in all positive degrees on the same inverse diagrams.
prop:avg23-arithmetic-pairs|o|Earlier project material, with comparisons as recorded. No priority determination. With common successors a modular mass-one equalizer of two arrows lifts rationally at that target. Solutions at all primes together imply an integral solution.
lem:avg23-perfect-marginals|o|Earlier project material, with comparisons as recorded. No priority determination. Given finitely many quotients of an abelian group, if multiplication by \(p\) is bijective on the group and each quotient, pairwise compatible residues in their \(\mathbb F_p\)-algebras lift simultaneously.
lem:avg23-primitive-weights|o|Earlier project material, with comparisons as recorded. No priority determination. Unique divisibility by \(p\) in the group of labels gives compatible primitive weights over \(\mathbb F_p\).
prop:avg23-triangle|o|Earlier project material, with comparisons as recorded. No priority determination. On a rational triangle of value one, \(2p-1\) primitives suffice for integral weights whose three marginals reduce to the unit mass at zero modulo \(p\).
prop:s25-triangle-bounds|o|Quantitative extension of the triangle construction. No priority determination. The least support of a signed integral witness on a triangle grows logarithmically with the prime \(p\). It lies between \(1+\lceil3\log_3 p\rceil\) and \(5\lfloor\log_2 p\rfloor\).
prop:avg23-rational-primitive-criterion|o|Earlier project material, with comparisons as recorded. No priority determination. For labels in \(\mathbb Q\), a mass-one equalizer for a fixed family exists over the integers precisely when it exists over the rationals, or equivalently when one target primitive restricts equally.
thm:avg23-finite-cocycles|o|Earlier project material, with comparisons as recorded. No priority determination. For a finite nonzero group of cocycle labels, exactness is equivalent to invertibility of its order, although the limit group has no proper finite indices between open subgroups.
cor:avg23-field-profile|o|Earlier project material, with comparisons as recorded. No priority determination. For ordered cocycles with countable abelian labels, exactness over \(\mathbb F_p\) is equivalent to unique divisibility by \(p\). Over \(\mathbb Q\) the criterion is torsion and over \(\mathbb Z\) it is triviality of the label group.
prop:avg23-prime-profile|o|Modern project results compared with the manuscript on filtered indices. No historical attribution of the modern claims. Exactness over a commutative ring is detected at the prime fields in the image of its spectrum. Every subset of \(\operatorname{Spec}\mathbb Z\) occurs as the exactness locus of a countable connected category with finite hom-sets.
thm:avg23-counterexample|o|Earlier project material, with comparisons as recorded. No priority determination. Nonzero countable rational vector labels give quasi-filtered categories satisfying every profinite test of Theorem~\ref{thm:avg23-profinite} while failing rational exactness and totality.
thm:avg23-cocycle-amenability|o|Earlier project material, with comparisons as recorded. No priority determination. All countable abelian groups of cocycle labels give amenable limit groups. For nonzero rational vector labels these groups have no extremely amenable co-precompact subgroup.
ex:avg23-translation|o|Earlier project material, with comparisons as recorded. No priority determination. The integer translation example is amenable and fails exactness over every nonzero ring as well as quasi-filteredness and both stabilizer conditions.
ex:avg23-fibred-translation|o|Earlier project material, with comparisons as recorded. No priority determination. Replacing each integer by an ordered dense fibre restores functorial disjoint amalgamation over nonempty bases while preserving the translation obstruction.
prop:avg23-equivalence-primes|o|Earlier project material, with comparisons as recorded. No priority determination. A rotation of \(m\) distinct classes in an ordered equivalence relation obstructs exactness whenever \(m\) is a nonunit.
prop:avg23-equivalence-rational|o|Earlier project material, with comparisons as recorded. No priority determination. Equivalence relations with an independent linear order give rational exactness and amenability and fail quasi-filteredness and totality.
prop:avg23-graphs|o|Earlier project material, with comparisons as recorded. No priority determination. Finite graphs with induced embeddings give rational exactness and intersection generation. Exactness fails integrally and in every positive prime characteristic.
cor:avg23-example-table|o|Earlier project material, with comparisons as recorded. No priority determination. Ten strong presentations distinguish the tests by stabilizers, averaging, exactness and totality. None is filtered.
prop:avg23-moduleinjectivization|o|Earlier project material, with comparisons as recorded. No priority determination. On a total category, quotienting a module diagram by the elements eventually killed makes all transitions injective and preserves all derived colimits.
thm:avg23-cofinal-totality|o|Earlier project material, with comparisons as recorded. No priority determination. In a nonempty connected category with span completion, totality passes in both directions between the category and any full subcategory receiving a map from each object.
thm:avg23-totality-finite-closure|o|Earlier project material, with comparisons as recorded. No priority determination. A continuous dense homomorphism transfers totality when the target presentation has least finite strong closures.
cor:avg23-totality-group-invariant|o|Earlier project material, with comparisons as recorded. No priority determination. Totality is an invariant of the topological group, even without closure of the finite strong stages under intersections.
cor:avg23-totality-dense-image|o|Earlier project material, with comparisons as recorded. No priority determination. Totality passes to continuous dense images admitting a presentation and excludes nonzero cocycle labels.
prop:avg23-open-subgroups|o|Earlier project material, with comparisons as recorded. No priority determination. Totality and exactness over any fixed ring pass to open subgroups and their continuous dense images with a presentation.
prop:reach23-yoneda|r|Every natural operation on paths of a fixed shape is induced by a unique functor between the shapes. The two endpoints are preserved exactly when that functor preserves them.
lem:reach23-stratum|o|For an alternating subword the category of its stratum over any word containing it is contractible.
thm:reach23-interval|o|Every nonempty bounded interval of path types is weakly contractible. One may also remove the upper bound.
lem:reach23-ball|r|The two alternating simplices cut the sphere of sign functions into closed balls with common boundary, as seen by projecting the moments of these functions.
lem:reach23-complement|o|The simplex category outside a simplicial subset models the complement of its realization.
prop:reach23-audits|o|No cofinal sequence of types works for all diagrams. The opposite category of types fails exactness over every nonzero unital ring.
thm:reach23-coherence|o|Coherent descent to the reachability order is equivalent both to a local weak equivalence on each principal ideal and to a strict action up to objectwise weak equivalences.
thm:reach23-strata|o|For path types the local test holds precisely when parallel arrows induce homotopic maps of classifying spaces, or equivalently when arrows preserving the run count induce weak equivalences.
prop:reach23-infinity|o|For a cofinal sequence the comparison with all types is the sequential homotopy colimit of the comparisons on principal ideals.
thm:reach23-classification|o|A diagram works on every cofinal sequence of types exactly when its extension to countable signed orders sends both inclusions of each specified sum to weak equivalences.
counter:reach23-local|o|A set diagram can work on every cofinal sequence without satisfying the local criterion.
counter:reach23-sequence|o|A finitely presented set diagram with contractible total can work on one cofinal sequence and fail on another.
cor:reach23-table|o|The three tests by local descent, every cofinal sequence and one cofinal sequence form a strict chain of implications even for sets.
thm:reach23-two|o|For the path action the strict comparison through the fibred sequence, the all-type category and the total \(2\)-category consists of Thomason weak equivalences.
prop:reach23-ind|r|Categorically homotopic parallel restrictions determine an ind-object over the filtered opposite reachability order, with a sequential presentation when a countable left-cofinal family exists.
counter:reach23-slice|r|Forming the reachability order need not commute with slicing, even up to equivalence.
prop:reach23-base|r|Under the parallel homotopy and filtering hypotheses, smoothness with coasphericity or properness with asphericity suffices for the comparison in the homotopy category of spaces.
cor:reach23-manuscript|r|For types the parallel homotopy assumption suffices in the homotopy category of spaces. In particular all the path diagrams satisfy the comparison.
counter:reach23-fence|o|Independence of the sequence in categorical homotopy can fail even when all parallel restrictions are categorically homotopic.
prop:reach23-padding|r|The endpoint maps for all types and for the symmetric fibred sequence are smooth, and neither need be proper.
prop:reach23-transport|r|On the eventual path fibres the map induced by postcomposing comma objects adjoins a backward edge at the left and a forward edge at the right. It is invertible in the homotopy category of spaces.
prop:reach23-groupoid|r|A smooth proper map gives a transport functor on the fundamental groupoid. For the mapping-path projection the two transports are inverse already on the associated ind-objects of categorical homotopy.
prop:reach23-factor|r|Fibrewise weak equivalences compare smooth categories over a fixed base. In the induced path factorization the second map is a weak equivalence precisely when the original map is.
counter:reach23-thomason|o|The eventual path factorization may fail both the Thomason cofibration test for its first arrow and the Thomason fibration test for its second.
thm:tw25-lift|r|For the earlier nonextension formulation, the zero map is natural. The stronger failure of any extension in one diagram follows from the integrated C4 construction. A parallel pair and a countable tower give other countertests. Translation also gives vanishing of the source derived limit in the dense case.
ex:tw25-closure|o|In the constant irrational example the gap is the quotient by a dense cyclic subgroup. The first derived limit of the kernel is zero.
ex:tw25-tails|o|Tail spans are dense and the intersection is zero by finite support and transcendence. This is a counterexample to removing completeness.
thm:tw25-compact|r|Closed images reduce lifting to surjectivity for the image diagram. All degrees also admit a direct finite-equation proof over filtered categories.
thm:tw25-uncountable|r|Bergman gives both the countable free version and the support lemma. The explicit injections and augmentation specify a compatible right side which fails to lift.
prop:tw25-models|r|Schochet gives the 2-adic case. The earlier sparse triple diagram computes all of the first-derived kernel group by representability, while the ordinal example computes its distinguished subgroup only.
thm:tw25-gray|r|Gray is credited via Schochet. The integration has the sharper cardinality, which follows by a quotient by a countable diagonal image. The example after the proof shows the role of countability.
thm:ka24-torsors|o|Earlier project result with the indicated antecedents. No priority determination. Exactness of abelian colimits is equivalent to existence of compatible origins in every compact abelian torsor diagram. Character duality gives the corresponding field tests.
prop:ka24-finite-tests|o|Earlier project result with the indicated antecedents. No priority determination. Finite vector torsors detect exactness over the prime field when all hom-sets are finite.
ex:ka24-bounded-tests|o|Earlier project result with the indicated antecedents. No priority determination. With infinite hom-sets even all the nonempty finite-set tests and completion of spans can miss a failure of the integral pair condition.
prop:ka24-rational-gate|r|Earlier project argument also in DyadicFx22 Proposition 6.4. No priority determination. Under exactness at every prime, the augmentation ideal of attainable masses is zero or the whole of \(\mathbb Z\). Failure of rational exactness produces a torsion colimit \(\mathbb Q/\mathbb Z\).
prop:ka24-noetherian|r|The bounded-exponent test also occurs in DyadicFx22 Proposition 6.3 and following discussion. No priority determination. A bound on the exponent of the saturation quotient permits rational lifting at primes not dividing that bound.
prop:ka24-exception|o|Earlier project result with the indicated antecedents. No priority determination. Three objects suffice for a triple with a mod-two affine equalizer and no rational one.
cor:ka24-compact-obstruction|o|Earlier project result with the indicated antecedents. No priority determination. A diagram of finitely generated groups can give a full circle of obstructions to compact lifting when every profinite test passes.
prop:ka24-explicit-torsor|r|The sparse column is the one used in ExactTotal2026 Theorem 4.11. No priority determination. On the sparse hypergraphs two potentials give a torsor of any prescribed class in any abelian coefficient group.
thm:ka24-dimensions|o|Earlier project result with the indicated antecedents. No priority determination. Two diagrams with identical objectwise dimensions can have first derived limits of different dimensions.
prop:ka24-sparse-local-global|o|Earlier project result with the indicated antecedents. No priority determination. In a single strong target on 24 vertices a triple admits a mod-two witness and no rational one. A larger strong target has an integral witness.
prop:ka24-voltage-cover|o|Earlier project result with the indicated antecedents. No priority determination. Finite compositions of permutation covers preserve a fixed obstruction, giving total filtered colimits without exactness over any nonzero ring.
thm:ka24-exit|o|Earlier project result with the indicated antecedents. No priority determination. The ordinary exit category of a sphere with three specified point strata has three peripheral coset actions and classifying space of the homotopy type of the sphere.
prop:ka24-exit-cocycle|o|Earlier project result with the indicated antecedents. No priority determination. The integer displacement of a peripheral section gives the second derived limit of a constant diagram by an explicit cocycle.
prop:ka24-exit-nonconstant|o|Earlier project result with the indicated antecedents. No priority determination. A coinduced coefficient at the open stratum, extended by zero, gives a circle in the first derived limit.
thm:ka24-kan-ramsey|o|Earlier project result with the indicated antecedents. No priority determination. A weakly contractible nonempty Kan complex gives the morphism Ramsey property and exactness over every unital ring.
lem:ka24-transfer|o|Auxiliary transfer argument extracted for the filtered Kan construction. The duplicate-vertex argument is an independent proof in this run. Nullhomotopy of a finite family of labels gives an integral affine equalizer, with a transfer criterion for arbitrary functors.
thm:ka24-filtered-kan|o|Earlier project result with the indicated antecedents. No priority determination. For filtered colimits of the categories attached to connected Kan complexes, weak contractibility, totality and integral exactness are equivalent.
thm:ka24-exact-base|o|Earlier project result with the indicated antecedents. No priority determination. Over an exact base the construction with Kan labels is exact precisely when all positive fibre homology classes and all based loops die after transport.
thm:ka24-grothendieck|o|Earlier project result with the indicated antecedents. No priority determination. For cocycles of degree at least two, local vanishing of the coefficient diagram detects totality. Unique divisibility by \(p\) gives exactness over \(\mathbb F_p\).
thm:ka24-degree|o|Earlier project result with the indicated antecedents. No priority determination. For rational labels a degree change gives a finite vanishing range. In equal degrees the induced linear map transports the obstruction.
thm:ka24-acyclic|o|Earlier project result with the indicated antecedents. No priority determination. For filtered systems of rational vector labels in degrees at least two, rational acyclicity suffices for integral exactness.
thm:ka24-three|r|Earlier project result with the indicated antecedents. No priority determination. In every degree at least two, three arrows can carry a nonzero rational obstruction.
thm:ka24-ultraproduct|r|The odd-cycle precursor is credited to Foniok and Tardif. The signed comparison and exact affine support bound are proved here. No priority determination. The minimum support for two successive windows of length \(n\) is \(2n+1\) over every nonzero unital ring. The resulting ultraproducts fail exactness and totality.
prop:cuts24-homology|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. For free monoids or groups over a total index, higher homology of the Grothendieck construction is the shifted derived colimit of abelianizations.
prop:cuts24-group|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Over an integrally exact index the universal group detects the homotopy type of the construction.
thm:cuts24-comma|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. The translation comma for arbitrary substitutions in free monoids is weakly contractible over a connected nonempty exact index.
ex:cuts24-words|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. The categories of ordered words give nonfiltered examples passing all free-monoid and free-group comparisons.
prop:cuts24-stabilizers|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Bounded cut stabilizers inject into the abelianization and are locally cyclic. Their smooth permutation diagrams have zero positive derived colimits.
prop:cuts24-tree|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. The finite meet and join construction gives a median pretree with weakly contractible nonempty fixed-point posets.
prop:cuts24-roots|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. A nontrivial translation stabilizer is root-closed and equals both its normalizer and the centralizer of each of its nonidentity elements.
lem:cuts24-powers|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Bounded powers have a nonprincipal supremum given by one binary meet. Single meets or joins detect all nontrivial stabilizers up to translation.
lem:cuts24-quotient|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Smooth simplicial orbits under a group with a total strong presentation preserve connected acyclicity and weak contractibility.
prop:cuts24-central|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Central extensions of open subgroups by discrete kernels split uniquely and continuously. This identifies the full cut stabilizer.
prop:cuts24-double|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. A double complex for positive increments and cuts gives a two-row spectral sequence.
cor:cuts24-row|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. The kernel of the transgression to the sum of cut stabilizers computes the first derived colimit of abelianizations.
prop:cuts24-smooth|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Passing to all smooth bounded cuts preserves the orbit homotopy type and the transgression.
ex:cuts24-invariants|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. Group completion and taking fixed points can fail to commute in both directions even with acyclic abelianizations.
ex:cuts24-affine|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. A continuous affine action can fix a binary join without fixing any group vertex.
ex:cuts24-periodic|o|Earlier project material, with statement comparisons in COMPARISON.md. No priority determination. A periodic example with injective transitions gives a nonzero injective transgression.
prop:cf26-interval|r|The interval monoid on increasing injections has three generators, a free universal group of rank two and an aspherical nerve. Its low-dimensional homology can also be read off from four overlapping reductions.
cor:cf26-strict|k|Filteredness, integral exactness, totality and quasi-filteredness form a strictly descending list of conditions on a connected nonempty index.
cor:cf26-table|o|The morphism Ramsey property and the pair test distinguish the examples in the exactness and amenability tables.
lem:hu26-quiver|r|A finite quiver without a mass-one linear cocone witnesses failure of exactness over a specified unital ring.
prop:hu26-centre|r|For any associative unital coefficient ring, exactness on either side is equivalent to exactness over its centre. A cocone can even retain its targets and allowed supports.
ex:hu26-half|o|In a ring of order 32 a central element can have a half in the ring without having one in the centre.
lem:hu26-certificates|r|A finite filling over a presented action needs only finitely many additional arrows and identifications.
thm:hu26-hull|r|Every countable subcategory has a countable enlargement retaining the complete coefficient profile and the test of totality on selected components.
thm:hu26-slices|r|A faithful replacement with finite incoming slices preserves and reflects all coefficient tests and gives weak equivalences on element categories by left extension.
cor:hu26-shape|r|Any total example separating the prime characteristics from the rationals can be taken countable, with finite incoming slices and degrees raised by nonidentity arrows.
lem:ord25-horns|r|For an arbitrary change of object set the map from the simplicial pushout to the new nerve is built by explicitly counted inner horns.
thm:ord25-chain|r|Over a total category a natural change of the object sets preserves and reflects the homotopy colimit comparison for category diagrams.
cor:ord25-erasing|r|Coherent initial or terminal objects yield the universal monoid comparison, including subdivisions which erase gaps.
thm:ord25-raw|o|For intervals between raw vertices, one more than the number of point orbits gives the rank of the free fundamental group.
thm:ord25-embeddings|o|Lexicographically ordered embeddings give a gap comparison with free fundamental group of rank two.
lem:ord25-singleton|o|There are just three invariant partial orders on strong singletons.
thm:ord25-flags|o|On each component of an invariant tree order, a flag of strong closures and a list of signs give the order.
lem:ord25-smooth|o|Invariant cuts with finite support are unions of cells of a finite convex partition.
lem:ord25-monotone|o|Monotone families of cuts respect the signed coordinate flags.
prop:ord25-comparison|o|Comparisons between the orbits of a tree order use only the order and equalities of coordinates.
prop:ord25-hulls|o|On each order pattern a rooted meet comes from one input, giving finite unions of orbits closed under meets.
cor:ord25-finite|o|The simultaneous hulls exist over finite categories, including categories with cycles.
thm:ord25-extension|o|A smooth rooted tree with finitely many orbits extends to ordered sets by coordinate comparisons and restrictions, even on patterns absent among the original embeddings.
prop:ord25-functor|o|For a fixed open subgroup these extensions transport equivariant median embeddings, including those moving the root.
prop:wd25-actions|o|Earlier project material. Source and scope comparisons in COMPARISON.md. The free-monoid comparison passes to components of action categories and to targets of final functors. Its homological versions pass to the components without a totality assumption.
prop:wd25-coefficients|o|Earlier project material. Source and scope comparisons in COMPARISON.md. On a componentwise total index, uniformly bounded vector-space diagrams have no positive derived colimits. Bounded free abelian diagrams also have torsion-free colimit.
prop:wd25-target|o|Earlier project material. Source and scope comparisons in COMPARISON.md. For free monoids of bounded rank the colimit has a pointed cone of counts, and the rank bound applies on each component.
prop:wd25-comparison|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Over a connected nonempty total index, injectivity into the colimit suffices for comparison, as does free rank at most one even with erasures.
lem:wd25-hull|r|Earlier project material. Source and scope comparisons in COMPARISON.md. Every finite subset of a locally free monoid has a least free hull of rank at most the size of the subset, functorial even under erasing maps.
prop:wd25-saturation|o|Earlier project proof DER_FOLLOWUP D.8–D.9, shared with G.2. Passing to the fixed monoids of the smooth limit preserves the comparison. A free limit suffices, including for neutral words.
cor:wd25-replace|o|Earlier project material. Source and scope comparisons in COMPARISON.md. One can reduce the universal comparison to injective substitutions of finite rank by taking free hulls of the images of the bases.
thm:wd25-group|o|Earlier project material. Source and scope comparisons in COMPARISON.md. For a total strong presentation it suffices to compare the orbit nerve with the nerve of the monoid of coinvariants for every smooth locally free monoid.
prop:wd25-prefix|r|Earlier project material. Source and scope comparisons in COMPARISON.md. If no word in the smooth limit properly prefixes a translate of itself, comparison holds and the positive derived colimits of counts vanish.
cor:wd26-local|o|TOME_VI_B supplementary result, 10 December 2026. No separate results number. Under the same prefix condition the monoid of coinvariants is locally free.
prop:wd25-idempotent|o|Earlier project material. Source and scope comparisons in COMPARISON.md. A proper prefix in one orbit forces a nonidentity idempotent absorbing the residual word on the left.
prop:wd25-rank|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Finite rational dimension of each orbit span suffices for comparison and acyclicity of counts.
prop:wd25-incidence|o|Earlier project material. Source and scope comparisons in COMPARISON.md. On the ordered sparse category a diagram of free groups with free-factor inclusions fails the comparison in degree two.
cor:wd25-scope|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Totality alone does not suffice for the free-group comparison, even with injective structure maps.
prop:wd25-positive|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Two positive versions of the incidence equation force equality of the indicated factors, and a nonzero count difference has both signs.
prop:wd25-separate|o|Earlier project material. Source and scope comparisons in COMPARISON.md. A nonconstant solution of the group incidence equation would force incomparability of the point words at distinct points at both ends.
prop:wd25-rectangle|o|Earlier project material. Source and scope comparisons in COMPARISON.md. At a single edge one can realize the incidence group diagram by injective substitutions with bifix point words.
thm:wd25-global|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Over the whole ordered sparse category the group incidence equation forces both positive point families to be constant.
prop:wd25-synchronize|o|Earlier project material. Source and scope comparisons in COMPARISON.md. For the twisted factorization the two signed flags of cuts must coincide, leaving only \(24\) out of \(576\) pairs.
prop:wd25-finite|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Six simultaneous rectangles give a finite diagram of injective word substitutions with precisely the six integral incidence relations on counts.
prop:wd25-positive-matrix|o|Earlier project material. Source and scope comparisons in COMPARISON.md. For a graded category with finite incoming sets, one constant rational summand permits a strictly positive integral realization.
prop:wd25-integral|r|DER_FOLLOWUP supplementary note, 17 November 2026, GPT-6 Astra (OpenAI), ChatGPT Pro mode. Two constant integral summands suffice for strictly positive matrices by unimodular basis changes, preserving primitive injections.
ex:wd25-bifix|o|Earlier project material. Source and scope comparisons in COMPARISON.md. Identical counts and group isomorphisms do not ensure an injective amalgam of bifix codes in a locally free monoid.
prop:wd25-compress|r|TOME_VI_B supplementary result, 10 December 2026. No original index or results number. A primitive lattice of rank \(r\geq2\) admits a saturated bifix substitution onto \(r\) count coordinates. Rational injectivity alone can be obtained with lengths at most \(2\lceil\log_r n\rceil+1\) for \(n\) input letters.
prop:wd26-short|r|TOME_VI_B supplementary result, 10 December 2026. No separate results number. The six rectangles admit target rank sixteen and common point length seven. Both bounds are sharp.
prop:wd25-sharp|r|TOME_VI_B supplementary result, 10 December 2026. No original index or results number. The same bounds permit saturated substitutions inducing group free factors. Letting one point length vary realizes every positive lattice index.
ex:wd25-saturated|o|TOME_VI_B supplementary result, 10 December 2026. No original index or results number. Even saturated bifix charts inducing group free factors with identical counts can force two distinct letters to commute in every locally free amalgam.
prop:weight26-degrees|r|For total \(W_n\)-asphericity, the restricted actions test homology in positive degrees strictly below \(n\), in addition to the connectivity of the elements.
lem:weight26-cosieve|r|Connectedness of the elements and the first homology test on actions with at most two labels force a nonempty inverse image of a cosieve to be connected with vanishing first homology.
thm:weight26-poset|r|On a poset the two-label test characterizes subterminal weights with nonempty directed lower support.
thm:weight26-height|r|If the support has no infinite chain of composable nonidentity arrows, the two-label test characterizes representable weights.
prop:weight26-projective|r|Over the simplex category, homological totality is equivalent to connectedness of the simplicial set and projectivity of its free simplicial module.
prop:ep27-out|o|An outgoing arrow gives a quotient action whose first integral homology vanishes precisely for an isomorphism.
prop:ep27-in|o|For an incoming arrow the corresponding homology group vanishes precisely when the arrow has a left inverse.
prop:ep27-spheres|o|Each component of the quotient action has the type of a circle or of a wedge of two-spheres, determined by the number of factorizations of an endomorphism.
ex:ep27-retract|r|The walking retraction has contractible ordinary endpoint slices, yet each of the two quotient actions retains a circle.
thm:ep27-strict|o|In degrees at least two, for integral homology and for weak homotopy, strict and total asphericity of the full endpoint are each equivalent to the target being a connected thin groupoid.
prop:ep27-slice|k|The ordinary slice at an object computes the space of paths to it, by appending a coefficient and by a direct comma comparison.
thm:ep27-table|o|The ordinary endpoint test for degree \(n\) requires \((n+1)\)-connectivity of the base. Strictness agrees with it in degrees zero and one.
cor:ep27-glue|k|For a cover by two full sieves, equivalence on locally constant objects for the intersection into one member implies equivalence for the other member into the union at the same derivator.
prop:act27-acts|r|A simplicial set of dimension at most \(n\) is recovered from the action of all monotone endomorphisms on its set of \(n\)-simplices.
prop:act27-comparison|r|The elements of this action recover the realization by a natural comparison allowing degenerate faces and arbitrary cardinalities.
cex:act27-faces|o|Discarding degenerate faces can turn a two-sphere into a graph with first homology of rank two. The reduction works when nondegenerate faces stay nondegenerate.
thm:act27-total|o|Over a nonzero commutative ring, homological totality of the weight amounts to acyclicity of the realization, or to connectedness with nonemptiness and projectivity of the linearized action.
thm:act27-groups|o|The fundamental groups under integral totality are trivial in degree one, have the exponent-map criterion in degree two and are exactly the superperfect groups from degree three on, with separate finiteness criteria.
lem:act27-bases|k|The changed base in the one-point extension is the target of the left Kan extension. The component category of a functor projects to its target.
prop:act27-quotient|r|For a two-point torsor the change of target imposes the normal closure of the square of the switch image. Even a final functor can destroy the required discrete lifting property.
cex:act27-path|o|A weight with five labels on a three-element monoid is totally aspherical although its category of elements fails the totality test in all degrees at least two.
prop:act27-variance|r|For a nonempty index, totality and homotopy siftedness together characterize filteredness with common successors. Using common predecessors changes the conclusion.
prop:wk27-minimum|r|The absolute and relative axioms give the same minimum, although the corresponding classes of localizers differ. The minimum is Cisinski's.
prop:wk27-split|k|Free split replacement recovers the absolute or relative comparison according to whether one tests a single fibration or a map of fibrations.
ce:wk27-pi|o|Requiring ordinary equivalences only on connected sources prevents both retract closure and accessibility.
lem:wk27-ideal|r|Killing maps factoring through one object retains the ordinary isomorphism test away from the retracts of that object.
ce:wk27-circle|o|Admitting all nonzero degrees between circles preserves strong saturation but loses relative Theorem A and binary products.
thm:wk27-tor|o|The rational and torsion tests on second homology miss an index which becomes visible in the pushout and after crossing with a circle.
thm:wk27-adjoint|o|A span with two terminal ends has no representing homotopy colimit for the four-invariant class.
prop:wk27-sums|r|Preservation and reflection of sums are independent. Finite preservation passes to arbitrary sums under filtered closure.
ce:wk27-adjoin|o|The two directions of the sieve-cover test with moderation alone do not control adjoining a point.
cor:wk27-decompose|k|Detection on summands is equivalent to detection on components of an arbitrary base.
prop:wk27-discrete|r|Component preservation gives both adjunctions with discrete sets, also for families requiring paths of unbounded length.
thm:wk27-perfect|r|The aspherical fibre test for ordinary smooth proper projections forces either ordinary weak equivalences or all maps.
prop:wk27-chain|r|Separation of some ordinary parallel arrows detects whether the localization of nonempty objects has collapsed.
ce:wk27-merge|o|Two disjoint circles can map weakly to their wedge in a class testing sums in both directions.
ce:wk27-near|o|A finite error on infinite component sets permits missed and merged components while retaining finite sums.
thm:wk27-retract|o|Arrow retracts extract the fold of two points from a component failure and force collapse on all nonempty categories.
cor:wk27-connected|r|Under retract closure, connectedness of all aspherical objects forces preservation of components.
lem:wk27-span|o|The comparison changing the shared object of a span is a homotopy cobase change of a fold.
prop:wk27-brown|r|Forward gluing implies strong saturation, and the reverse cube conditions are related by the interchange of homotopy cofibres.
cor:wk27-old|r|The forward half of the older square condition suffices for finite sum preservation under the weak axioms.
thm:wk27-relative|o|Among weak localizers with forward gluing, preservation of arbitrary coproducts is equivalent to relative Theorem A.
prop:wk27-support|o|Finite and countable bounds on exceptional components separate sequential closure from accessibility and forward gluing.
ce:wk27-518|o|A section into a category with 518 arrows is detected by the second homology of its double cover.
lem:wk27-access|o|Countable subarrows give directed presentations for the circle, four-invariant and finite-exception classes. Countable exceptions use the next regular bound.
prop:wk27-left|k|The relative axiom gives finite products and the left extension computed by the Grothendieck construction.
prop:wk27-criteria|k|Localization preserves product cones under the stated comparison hypotheses, including a calculus of fractions.
ce:wk27-diamond|r|Removing identity markings invalidates padding by identity arrows in the comparison for finite products.
ce:wk27-fence|r|Families of paths of unbounded length obstruct the comparison for infinite products. The obstruction persists for the specified meet test.
ce:wk28-four-groups|o|Four finite alternating groups give an accessible weak localizer closed under all filtered colimits that fails strong saturation. The two overlapping composites of three inclusions pass while their common factor fails.
ce:wk28-diagonal|o|The same failure occurs between simply connected spaces. The parity of a divisibility test on the reduced diagonal separates successive attaching maps.
ce:wk28-cyclic-moore|o|Testing the order-two subgroup gives the failure on cyclic groups of orders two, four, eight and sixteen, and on simply connected Moore spaces.
prop:wk28-two-legs|o|Intrinsic factorization forces all weak maps to have aspherical homotopy cofibre. It reduces forward gluing to spans with two weak legs.
cor:wk28-sequence|o|Under intrinsic factorization simultaneous cone attachments preserve weak comparisons. Sequential closure then gives forward gluing.
rem:wk27-scope|r|Under intrinsic factorization a single intrinsic leg suffices for the comparison with an ordinary homotopy pushout. The unrestricted implication is left open.
prop:coeff28-products|o|Products of derivators realize intersections of locally constant localizers, including the empty intersection.
thm:coeff28-ordinary|o|An ordinary complete and cocomplete category detects precisely one of three conditions on spaces. Two parallel arrows with the same endpoints and different values suffice to detect the entire fundamental groupoid.
prop:coeff28-vp|r|For locally constant systems we apply the generating-set theorem under the form of Vop\v{e}nka's principle for the indexing universe.
thm:coeff28-reduced|r|In the absence of a measurable cardinal in the indexing universe we obtain a locally constant class with no small family of generators. It detects a quotient of the second homotopy group.
thm:coeff28-literal|o|For the same example, constant systems, full faithfulness and equivalence of restriction all fail the accessibility condition for arrows. All three satisfy it under the indicated form of Vop\v{e}nka's principle.
prop:coeff28-tests|k|The restriction test on homomorphisms identifies equivalence on representation groupoids, including the stabilizers.
ce:coeff28-six|o|Six group tests all fail reverse excision. Exactly four contain every integral homology equivalence.
ce:coeff28-components|o|Three different localizers above the fundamental groupoid test have only the trivial local group.
thm:coeff28-reflectors|r|Between the fundamental groupoid and component tests we identify the accessible localizers by small orthogonality classes of groups and describe the generators in both directions.
prop:coeff28-laws|o|For each of the abelian, metabelian and bounded nilpotent tests, one word on a bouquet and the collapse of the two-sphere suffice.
lem:coeff28-compact|o|A compact group target gives a uniform bound on the sizes of the test arrows by finite obstructions to extension and uniqueness.
thm:coeff28-countable|o|For finite groups of prime power order at a fixed prime, and for all virtually abelian groups, countable groups suffice as sources and targets of the generating homomorphisms.
ce:coeff28-arrows|r|A pointed interval exhibits distinct derived squares with the same square in the homotopy category. This corrects the comparison after Definition~10 in Prze\'zdziecki's paper.
cor:coeff28-stable|o|The stable closure of each of the six group tests consists of all arrows.
thm:coeff28-fibrations|o|For all six tests the intrinsic fibrations are characterized by simplex fibres, a boundary from the second homotopy group, and double cosets with their stabilizers.
thm:coeff28-unipotent|o|Finite dimensional rational unipotent groups give a localizer without small generators if there are no measurable cardinals in the indexing universe. The stated form of Vop\v{e}nka's principle gives small generators.
ex:chains29-fullness|o|A saturated marking can still give an inclusion of path categories that is not full and changes components at a fixed word.
lem:chains29-square|o|One padded square replaces either mixed traversal by the other through a ladder with marked verticals.
lem:chains29-reduction|r|The marked path category maps to the hammock complex by reduction. We identify the precise simplicial map for all wide markings and both choices of total category.
prop:chains29-local|o|Every word gives a local equivalence from the representable after freeing the starting point. The two signs give opposite adjunctions, and all words together give a local presheaf.
thm:chains29-effect|o|Evaluation of the unrestricted paths computes the localized mapping space, with the specified maps on both endpoints and coherent composition.
thm:chains29-inclusion|r|The observation of Rezk on vertical arrows holds for every wide marking. We identify the actual inclusion with the comparison under the given category and prove compatibility with the two maps from a projective sequence.
prop:chains29-invertible|o|With invertible denominators the full category of paths contracts to the ordinary hom-set by a finite zigzag of transformations.
cor:chains29-sign|o|For a nonempty word of one sign we identify the contraction under every substitution and after testing by every diagram category.
cor:chains29-fractions|r|The short fraction comparisons of Dwyer and Kan pass to unrestricted paths. Under two out of three the verticals of the indicated short words can already be unrestricted.
thm:chains29-poset|o|Inverting one strict arrow in a poset gives at most two classes at each pair and homotopy discrete mapping spaces. The marking is saturated.
prop:chains29-fixed|o|For a poset with one marked strict arrow each admissible component is contractible at every alternating length of at least two pairs.
cor:chains29-chain|o|For the three-object chain the two classes at the middle object survive every padding and give the identity and the nonidentity idempotent of the walking retraction.
prop:chains29-finite|o|For five finite shapes and the indicated endpoint pairs, the two truncated path constructions agree on homology in degrees zero and one over the field of two elements at both tested lengths.
prop:coeff29-pairs|r|Restriction on pairs of systems gives five tests. In the two mixed tests the constant occupies opposite positions.
cor:coeff29-projection|o|For a map to the point the three intermediate tests and the test on constants agree.
prop:coeff29-cancellation|o|The intermediate tests allow cancellation of the first map from a composite. All five tests are preserved by retracts.
ce:coeff29-action|o|The action of the group of order two on itself disproves the missing cancellation for each intermediate test.
thm:coeff29-operations|o|All five tests are preserved by finite products and can fail on countable products. A two-element lattice separates the converse for sums.
prop:coeff29-absolute|r|The comma condition for locally constant systems extends the absolute comparison for model coefficients to arbitrary derivators.
prop:coeff29-covers|o|The direct cover test and the component test distinguish nonterminal coefficients from coefficients with distinct parallel arrows.
prop:coeff29-enhancement|r|For restriction of local systems in complete and cocomplete coefficients the ordinary homotopy category detects full faithfulness and equivalence.
cor:coeff29-enhanced-descent|r|The comma criterion gives relative descent for restriction before passing to homotopy categories.
thm:coeff29-tensors|r|Tensors with the source, fibres and loop spaces distinguish the three levels for general complete and cocomplete coefficients. The connected field case of the fibre test is due to Chuang and Lazarev.
thm:coeff29-types|r|For truncated spaces the intermediate test requires surjectivity in one more degree. Equivalence of local systems requires an isomorphism there.
ce:coeff29-types|o|An Eilenberg--Mac Lane space and its basepoint separate the three tests in each finite degree.
thm:coeff29-presentable|o|With presentable coefficients all five tests give accessible subcategories of arrows, including the test of full faithfulness. The two fundamental localizers admit small generating sets.
prop:coeff30-monodromy|k|Monodromy on a connected space is evaluation with an action of its based loop algebra, natural for pointed maps.
cor:coeff30-epi|r|For a map of connected pointed spaces the multiplication of the derived tensor square tests full faithfulness even over an associative base.
thm:coeff30-covers|r|Equivalence on derived modules tests the fundamental groupoid and homology of the universal covers with coefficients in the ground ring.
rem:coeff30-components|o|One must translate the identity component to every component of a loop space. The graded multiplication also records the conjugation action.
prop:coeff30-primes|r|The residue characteristics and the rational part of a ring determine its homology equivalences.
cor:coeff30-spectra|r|For spectra, the three coefficient tests agree with the integral ones by connective detection and also by suspension.
thm:coeff30-local|o|For localized spectra the fibre and loop tests use the original generalized homology theory, even without a connectivity bound.
ce:coeff30-strict|o|An integral acyclic complex with nontrivial fundamental group separates the comparisons uniformly over nonzero rings.
prop:coeff30-rational|k|Rational derived local systems test the rational homology of the covers together with the fundamental groupoid.
thm:coeff30-schematic|r|The rational comparison implies the schematic one in characteristic zero. Acyclic groups with no nontrivial finite-dimensional representations separate them.
rem:coeff30-toen|o|The map from the classifying space of a group of order two to the point passes ordinary rational cohomology but fails the schematic test.
cor:coeff30-table|o|The simultaneous table distinguishes the three levels of tests for truncated spaces, modules and spectra, with empty shapes included.
lem:fib30-comma|r|Both pointwise Kan formulas for a Thomason fibration compute the actual base change comparisons of local systems on its strict fibres.
thm:fib30-bare|o|Either comparison with all local coefficients detects full faithfulness. This requires exactly constant acyclicity of all homotopy fibres for every Der 1–4 derivator.
thm:fib30-loop|o|For nontrivial bare coefficients, equivalence is detected by components and the constant comparison for the loop maps.
cor:fib30-thin|r|Nonthin coefficients detect surjectivity on fundamental groups in the full-faithfulness test. For nontrivial thin coefficients this test detects surjectivity on components.
thm:fib30-reverse|o|Both reverse implications fail for equivalence on systems with nontrivial coefficients. For full faithfulness only (6c) with thin coefficients survives. Stable constant homology satisfies both.
thm:fib30-literal|o|For full faithfulness, clauses (7a), (7c) and the factorization assertion hold for all Der 1–4 coefficients, with a Grothendieck fibration as second factor.
thm:fib30-section|o|For nontrivial coefficients clause (7b) for full faithfulness holds precisely for ordinary weak equivalences, equivalently precisely when the class satisfies two out of three.
thm:fib30-strong|r|Each of (7a,b,c) characterizes the minimum among component-preserving fundamental localizers, without accessibility.
thm:fib30-proper|r|Intrinsic factorization implies generation by aspherical projections without accessibility and is equivalent to properness under accessibility.
cor:fib30-unit|r|An accessible fundamental localizer is proper exactly when its unit fibres are aspherical. It suffices to test sources below any uncountable regular size whose filtered colimits the reflector preserves.
thm:fib30-ring|o|For a nonzero ring the local-system class has (7F) precisely when no prime is a unit. Constant homology has none of the four properties.
cor:fib30-sphere|r|Cisinski’s sphere test passes at n at least r+1 for r-types and at no finite n for nonzero derived rings or ordinary spectra.
thm:spec30-countable|o|One fixed simply connected space tests properness for every nonzero spectrum. Finite extensions over a fixed simplicial diagram give a countable bound independent of the coefficients.
prop:spec30-arithmetic|o|Properness requires nonzero rationalization and nonzero cofiber of multiplication by each prime. The unit of one integral two-type detects both obstructions.
lem:spec30-divisible|r|At finite positive transitional dimension, detection of the Pr\"ufer target implies locality in the presence of rational detection.
thm:spec30-prime|o|At each prime of finite transitional dimension a single ordinary cohomology group on the specified fibre suffices, with coefficients determined by the divisible target.
prop:spec30-fracture|o|With rational detection the primary part of the actual unit fibre can be computed after localizing the coefficient spectrum and the source at that prime.
ce:spec30-morava|r|The completion of the circle supplies an explicit two-type unit showing failure of properness at every finite positive Morava height.
ce:spec30-ku|r|At height one the second homotopy group of a unit fibre is the Pr\"ufer group, including at the prime two. Equality of the homology equivalence tests at one prime suffices for the obstruction.
prop:hot30-tests|r|Universal preservation is closed under base change and composition for isomorphism-invariant classes. The restricted test is strictly weaker for components.
thm:hot30-images|o|Restricted preservation for full faithfulness is equivalent to universal preservation and to either direct-image condition on local systems.
ce:hot30-zero|o|The regular two-sheeted cover satisfies both weak conditions for sets yet fails preservation of constant equivalences.
thm:hot30-unit|o|The restricted constant test gives fibre formulas on every inverse image. A universal constant equivalence gives full faithfulness on all diagrams.
prop:hot30-sharp|k|The space tests agree with sharpness. Between such fibrations full faithfulness for any derivator is inherited by strict fibre maps.
prop:hot30-model|k|Fibrations in the localized Thomason model structure detect equivalences on strict fibres of maps between fibrant objects in the slice.
prop:hot30-fork|r|Doubling a category along a cosieve preserves the three inclusion tests. Full faithfulness on the overlap already gives equivalence for either copy.
ce:hot30-rational|o|A regular covering followed by a universal rational equivalence can fail the weak rational conditions.
ce:hot30-twist|o|A single twisted triangle kills the fibre involution. This obstructs composition of the restricted equivalence tests for sets and detection on fibres.
ce:hot30-section|o|A total weak equivalence between universal preservers of full faithfulness can fail full faithfulness at a point of the base.
par:hot30-mark|r|Even a specified fibre of the reflected circle bundle admits distinct bundle automorphisms fixing that fibre pointwise.
ce:hot30-invariants|o|Disconnected lifts can invalidate the restriction argument. The connected antipodal sphere example retains a mixed invariant in degree three.
par:hot30-sign|r|In the six-object sphere quotient the signs of arrow orbits multiply under composition.
par:hot30-proper|o|The inclusion of the terminal point in the interval satisfies the proper fibre formula but has a nonconstant comma diagram.
par:hot30-internal|r|The internal Hom argument uses cohomological equivalence, exactly as stated in the manuscript. Constants alone fail even with rational coefficients.
prop:tower31-changes|r|All morphisms preserve local systems. Equivalence preserves the five classes and products give intersections. Nonzero stable coefficients can have incomparable classes even in the presence of maps both ways.
thm:tower31-retract|o|A retraction of the identity through modifications, or full faithfulness at every shape in the reverse direction, gives inclusion on all five tests. Essential-image descent follows automatically for the system equivalence test.
cor:tower31-change|r|A unital map of associative rings gives inclusions on constants and local systems. Reflection of derived equivalences gives equality for both.
prop:tower31-local|r|Every accessible fundamental localizer has a realizing ordinary derivator of local spaces. The construction is functorial for inclusions.
thm:tower31-size|o|Localizing in a larger universe at every small map of a fundamental localizer introduces no additional small equivalences.
cor:tower31-hull|o|Every fundamental localizer is the constant class of a category admitting all limits and colimits of the original size. The category can be pointed when the localizer detects components.
thm:tower31-functor|o|For all Der 1–4 derivators, a pseudofunctor on all their pseudonatural morphisms and modifications realizes the local-system equivalence class by the constant test. Induced morphisms preserve both Kan extensions.
lem:tower31-cores|r|Two mapping-space tests on the object and arrow cores detect restriction equivalences. A Kan extension adjoint or small cotensors and local smallness allow passage to ordinary homotopy categories.
thm:tower31-linear|o|For a presentable symmetric monoidal coefficient whose tensor preserves colimits separately, the constant class on its presentable modules is the class of equivalence on its systems. Tests on all linear Hom categories give the same class.
thm:tower31-second|o|The actual second linear test is a component bijection and the first test on specified loop maps. Over a nonzero ordinary commutative ring this compares the first two homotopy groups and homology of 2-connected covers.
prop:tower31-torsion|o|The second rational linear test detects degree-two torsion but accepts every 2-connected rationally acyclic space, including the third Eilenberg–Mac Lane space of a finite cyclic group.
thm:tower31-rational|o|The iteration for every nonterminal derivator has intersection ordinary weak equivalence. Rational coefficients give strictly decreasing stages testing the first r homotopy groups integrally and the higher ones rationally for r positive.
thm:tower31-iterate|o|Categories of higher rational linear modules at a fixed compactness bound realize every rational stage with specified morphisms and path actions.
thm:tower31-hder4|o|Left exactness on the entire first collage in Di Vittorio’s accepted preprint together with the first and third higher derivator axioms forces every value biequivalent to terminal. The old vertices refute the represented and model claims as stated.
prop:tower31-hder5|o|The strict object condition of Di Vittorio’s Conjecture 3.2.23 in arXiv:2309.05216v2 fails for the walking arrow, independently of enriched cofibrant replacement.
prop:tb30-strict-pseudo|o|Even with essential object surjectivity, a pseudo-square can fail to lie strictly in the local image of the diagram comparison.
thm:tb30-weak-smothering|o|With both surjectivities taken up to equivalence or isomorphism, the model comparisons on the walking arrow, isomorphism and adjunction are essentially surjective, locally essentially surjective, locally full and locally conservative at every enriched shape.
lem:weight31-flat|r|The restricted action bar computes integral Tor, so flat weights with connected nonempty elements are homologically total.
prop:weight31-visible|o|For an integrally total weight, loops in its element category have trivial image on the base. Subterminal weights of this kind are weakly total.
cor:weight31-bounded|o|Bounded semisimplicial totality forces representability. In the polygon example a marking with first Betti number 28 ceases to exist after adding degeneracies.
prop:weight31-countable|o|Countably many finite presentations test arbitrary semisimplicial weights. Degreewise finiteness makes the dimension cutoffs finite.
lem:band31-tor|r|For a rectangular minimal ideal, two augmentation kernels compute homology above degree one over the quotient ring, for any commutative coefficient ring.
prop:band31-wedge|k|Steinberg gives a wedge of two-spheres indexed by the pairs of remaining rows and columns.
prop:band31-min|o|Explicit integral nerve cycles give a spherical basis. A wedge of two two-spheres needs exactly seven elements in a monoid.
prop:galf31-sets|k|All set-valued systems with point evaluations recover the fundamental groupoid. Finite sets recover the profinite vertex groups.
thm:galf31-linear|r|Coherent linear evaluation recovers the associative loop algebra and a family of evaluations recovers the linear path category.
prop:galf31-spaces|r|Shape and evaluations recover the base from enhanced systems. Ordinary systems with their constant functor suffice by ordinary Yoneda.
thm:galf31-topos|k|For a locally connected topos the one-truncation of shape classifies locally constant sets. Its classifying topos gives their filtered-colimit closure.
thm:galf31-torsors|o|The abstract category of all locally constant sets in a locally connected topos recognizes arbitrary joint covers and determines the fundamental pro-groupoid.
thm:galf31-kaledin|k|Kaledin’s small enhanced groupoids on posets of finite chain dimension represent homotopy types, with his axioms and size bounds.
prop:galf31-tower|r|The compatible enhanced truncation tower recovers the base. A single level with evaluations recovers the next type.
cor:galf31-detect|r|The two core tests characterize detection on specified maps. Integral systems and spectra detect equivalences. No fixed finite truncation level suffices.
thm:re31-ordinary|o|Ordinary space-valued systems determine the base. Ordinary linear evaluation determines the underlying object and degree-zero algebra, with a naturality obstruction for the full product.
prop:re31-point|o|The ordinary category singles out the point of each component. Its slice gives the category in which the ordinary fibre takes values.
thm:galf31-space-over|o|An equivalence of ordinary categories of space-valued systems respecting ordinary evaluation determines a connected base.
lem:galf31-action|o|An ordinary comparison of evaluation functors preserves the orbit map and the outer action on the fundamental group of a connected fibre.
thm:galf31-rigidity|o|Every autoequivalence of the ordinary unpointed homotopy category of small spaces is naturally isomorphic to the identity.
lem:galf31-groups|r|The ordinary homotopy category detects connected one-types, surjections and free groups of every rank and recognizes trivial centralizers.
lem:galf31-word|r|A group law given by words with coefficients in a free group and normalized at the identity is multiplication or opposite multiplication.
lem:galf31-fixed|o|Every autoequivalence of the ordinary homotopy category restricts naturally to the identity on connected one-types.
lem:galf31-plus|r|Restriction along an acyclic map selects precisely the components of mapping spaces killing its fundamental group kernel. The same holds over a fixed base.
thm:galf31-space-bare|o|The bare ordinary category of space-valued local systems determines an arbitrary small space up to equivalence.
prop:eval31-constant|o|Over a connected base, a lifting of the identity through ordinary evaluation is uniquely the constant system functor over the given identification.
cor:eval31-yoneda|o|A comparison preserving ordinary evaluation recovers all constant systems, so their sets of sections recover the base by Yoneda.
cor:galf31-centre|o|The centre of the ordinary homotopy category consists of the identity and component collapse. The invertible comparison of autoequivalences is unique.
thm:re31-graded|o|Over a field, an ordinary pair equivalence determines graded homology algebras of connective algebras with degree zero the field. The proof uses three weak cokernels.
cor:re31-formal|o|For such ordinary data the full algebra follows when both algebras are formal or the graded algebra on one side is a tensor algebra.
lem:dim32-minimal|r|The last-letter calculation identifies the numbers of generators in a minimal tensor presentation from scalar Ext.
thm:dim32-range|o|For connected associative algebras with positive homology from degree p and relations from degree r, a bound of r plus p plus two on scalar Ext gives recovery from the stated finite homology data.
cor:dim32-space|o|Over a field the ordinary pair recovers associative loop chains for simply connected finite complexes with positive cohomology in degrees p plus one through three p plus two, in particular through degree five.
prop:dim32-sharp|o|One extra degree of scalar Ext defeats the two truncated homology tests, even if both cutoffs are raised by one. The ordinary pairs in the examples are distinguishable.
thm:dim32-operation|o|The ordinary pair over a field determines the graded scalar Ext algebra and, when degree two is finite dimensional, a triple operation modulo a single simultaneous change of primitives.
prop:strata32-alex|k|For every small order principal opens recover Alexandrov hypersheaves, whereas even finite intervals allow ordinary descent to fail the comparison.
prop:strata32-raw|r|For every small poset the raw minimum-label exit projection on the weak realization is a trivial Kan fibration.
thm:strata32-EI|k|An ordinary category is layered over an order precisely when its endomorphisms are invertible, with each stratum given by the automorphisms of an object.
lem:strata32-star|o|On an upward union of cells in a finite regular simplicial cell complex, stars compute the constructible diagram for every presentable coefficient category.
thm:strata32-finite|o|For finite categories without nonidentity endomorphisms or isomorphisms, minimum-stratum constructible sheaves recover all presheaves with arbitrary presentable coefficients.
cor:strata32-plane|r|The signed flag quotient for the projective plane has three affine strata and retains both parallel arrows at every strict incidence in its coefficient theory.
lem:strata32-attach|r|Ordinary sheaves of spaces on any simultaneous CW attachment glue by restriction from the old part and the characteristic balls over their boundaries.
lem:strata32-simplex|r|Ordinary cellular sheaves on the weak realization of any simplicial set give diagrams on its simplex category inverting surjective operators.
thm:strata32-cw|o|On the unrestricted weak CW realization of every small EI category, ordinary space sheaves locally constant on the minimum-class strata recover its space presheaves.
prop:strata32-kan|k|Comma-category Kan extensions and the two strict-fibre cofinality tests give the intrinsic adjoints to restriction on the geometric finite models.
prop:strata32-project|k|Local reflection and coreflection are extension to groupoid completion followed by restriction, with both adjoints also available for abstract derivators.
thm:strata32-enhanced|k|Enhanced presheaf categories recover idempotent completions, and every indexing category has a poset presentation with specified arrows inverted.
prop:strata32-tests|k|The specified restriction on systems tests one higher truncation for truncated spaces, weak equivalence for integral or spectral coefficients and fibrewise rational equivalence for rational coefficients.
thm:strata32-ordinary|o|The ordinary homotopy category of space presheaves recognizes set presheaves by minimal weak coequalizers, hence determines the indexing category up to splitting idempotents.
lem:strata32-envelope|o|Every abelian group embeds functorially in an acyclic group admitting a natural retraction of sets equivariant for left translation by the given group.
thm:strata32-retracts|o|In the ordinary homotopy category of space presheaves the objects whose Hom functors preserve every existing small colimit are precisely the retracts of representables.
cor:strata32-bare|r|Bare ordinary local systems of spaces recover the groupoid completion, but bare ordinary linear local systems can lose the particular loop algebra even over the rationals.
prop:link32-bimodule|k|A specified sieve and its complementary cosieve determine the category together with the crossing bimodule and its actions.
thm:link32-holink|r|Evaluation on crossing arrows gives an endpoint-compatible homotopy equivalence to the homotopy link, with the complementary open stratum retracted at its endpoint.
thm:link32-flag|o|For nerves the evaluation of commuting ladders on every nonempty flag admits explicit homotopy inverses by straightening, cutting and forming grids.
thm:link32-pushout|r|The crossing transformation itself gives the homotopy pushout, by either the height cover or a calculation with comma categories.
ex:link32-paths|r|Unrestricted paths between the two vertices of a circle give a different homotopy pushout from the crossing category.
cor:link32-filtration|r|Successive sieve attachments recover each stage and the full flagged categories retain the intermediate compositions.
ex:link32-flag|o|Two four-object posets agree on the homotopy types of all levels and all pairwise links, while only one has a full flag.
thm:link32-lax|r|Presheaves glue by the coherent comma construction, with the right extension also computed over the crossing category.
ex:link32-comma|o|The coherent arrow homotopy category and the ordinary arrow category of homotopy types are inequivalent even as abstract categories.
cor:link32-local|r|Locally constant coefficients glue by a pullback of functor categories in the infinity-category of infinity-categories.
prop:link32-terminal|o|A terminal complementary object with representable crossing weight forces a contractible total link after every ordinary pushout.
prop:link32-seven|r|A seven-arrow attachment may have a disconnected individual boundary while all pushout inclusions induce homotopy equivalences.
prop:link32-eleven|r|An eleven-arrow attachment may yield equivalences after every pushout yet fail the discrete flatness test.
prop:de32-tests|r|On a small poset both lifting tests reduce to weak contractibility of explicit intersections with a fibre, including the empty-source convention.
prop:de32-readings|r|The incoming comparison must retain the upstairs object. For open sieves the point above another belongs to the closure of the lower point.
prop:de32-diamond|o|The four-point diamond is minimal over the interval for simultaneous properness and smoothness without opcartesian lifts. Its cone projection also fails local triviality.
thm:de32-ambient|o|The comparison for finite products agrees with proper direct image for the stated coefficients. A point of the edge already separates the two operations for a general map.
prop:de32-cisinski|k|The strongly proper and smooth factorization represents a locally constant fibration by a specified comparison on the fibres.
thm:de32-alternation|r|Alternating free replacements preserve weak equivalence on each fibre of a weak fibration, and always give both homotopy lifting tests at the limit.
prop:de32-limit|o|A fully faithful inclusion of finite bifibrations can destroy a universal lift. Preservation of the two classes of lifts suffices in a filtered diagram.
prop:de32-types|r|The horizontal map fixes the order of the fibre comparison in XI and the factorization in XVI restricts its second factor. The fork detects failure after one replacement.
prop:strata32-variance|k|Opposite diagram theories agree on local systems while their fine categories and geometric data can differ.
prop:strata32-trunc|r|For truncation equivalences the strict pullback test computes derived pullbacks of truncated types, and at degree zero it reduces to componentwise fibre and arrow tests.
thm:strata32-change|r|Universal stability under ordinary homotopy pullbacks singles out weak equivalences and the total fundamental localizer even when tested on proper and smooth functors.
cor:strata32-reflection|r|Every accessible fundamental localizer is realized by constant coefficients in a reflective category of spaces, which need not be an infinity-topos.
prop:mf33-strata|r|Normalization identifies each stratum with a product of configuration spaces and identifies the kernel of forgetting on a smooth curve with its point-pushing group.
thm:mf33-exit|k|The ordinary exit category has the transporter description of Jansen, with the quotient taken on the source side.
ex:mf33-sphere|r|On the sphere stratified by a point and its complement both strata are contractible and one exit mapping space is a circle.
cor:mf33-coeff|k|Constructible coefficients are covariant on the exit category and contravariant on its opposite, with the same comparison at every diagram shape.
prop:mf33-four|r|For four labelled points the noninvertible arrows are the three coset spaces of peripheral cyclic subgroups in a free group of rank two.
prop:mf33-five|r|For five labels the twenty-six strata have groups given by a pure braid quotient, free groups of rank two and trivial groups.
prop:mf33-incidences|r|At five labels, composition through a divisor is multiplication by a lifted stabilizer element and a chosen transporter, modulo the two source twists.
prop:mf33-forget|r|Filling the puncture gives the geometric forgetting functor on all transporters and respects the comparisons under changes of marking.
cor:mf33-fivefour|r|Forgetting the fifth label sends four divisor strata to the open stratum and sends two divisors and five points to each boundary point.
thm:mf33-fibre|r|The strict fibre is the entrance category of the stable curve, with the arrows at each special point given by peripheral cosets.
thm:mf33-proper|r|The properness test for the forgetful functor reduces to a tree with an extra leaf for each lift of a marked tail.
thm:mf33-smooth|r|Smoothing the image of the bridge carrying the forgotten mark leaves an infinite cyclic stabilizer, giving the obstruction to smoothness.
cor:mf33-many|o|For several forgotten markings the outgoing lifting space is a torus, with one independent generator per redundant lift of each smoothed seam.
prop:mf33-clutch|r|The full replete boundary inclusion is proper in entrance variance, while fixing a single representative circle can destroy properness.
thm:mf33-change|r|Direct image along clutching or forgetting is the right Kan extension, and the two base-change maps agree on the identified pullback squares.
prop:mf33-longue|k|The pointwise convention on labels is distinct from the condition on orientation in the modular tower.
prop:mf33-lego|r|The equivariant groupoid of marking moves after capping recovers the open groupoid, whereas an essential split gives a noninvertible degeneration.
prop:linear33-unit|r|Absorption requires the two-point unit for the smash product whenever the identity and zero are distinct on components.
prop:linear33-simplicial|r|The enriched zero forces absorption on the nose on the cofibrant and fibrant representatives.
prop:linear33-quillen|k|Quillen's groupoid compares with the fundamental groupoid with the two maps fixed.
prop:linear33-adjunction|k|The pullback and pushout identities give the derivator adjunction with preservation in the appropriate variance.
ex:linear33-pi|r|Representability of the groups at zero can miss a whole dimension of loops, even with only two objects.
lem:linear33-raw|r|Common lengths and ordinal cylinders descend the matrix actions and their transformations to actual path spaces.
thm:linear33-yoneda|r|Pointed Yoneda gives coherent smash composition on full paths and strict zero choices on the final padding sequence.
lem:linear33-zero|o|Collapsing the union of simplices with a common zero gives based quotients compatible with gluing paths.
lem:linear33-move|o|Factoring through the zero object corrects a homotopy that can leave the union of zero subspaces.
thm:linear33-pointed|o|The based comparison preserves the given pairing both on the system of pointed spaces and on its stabilized spaces.
ex:linear33-strict|o|The strictly based categorical stages can admit no unital smash multiplication even with all arrows marked.
prop:linear33-complexes|r|An explicit comparison by homotopy commutative squares identifies the composition on connective mapping complexes with its derived pairing.
thm:linear33-additive|r|The matrix action on actual paths gives connective linear composition, also obtained from additive presheaves on the original category.
thm:linear33-probe|r|Finite free inputs identify the linear pairing and recover the specified smash pairing on the stabilized substitution model.
lem:biloc33-intrinsic|r|Intrinsic fibrations compose and pull back under arrow-isomorphism invariance alone and inherit retract closure.
prop:biloc33-saturation|r|Testing after all preliminary base changes gives the largest pullback-stable composable class defining the same relative equivalences in all slices.
ce:biloc33-preliminary|o|On a six-element lattice preservation of the tested equivalences at one base can fail after one preliminary base change.
prop:biloc33-principal|r|For a polarity with principal singleton polars the closed join is obtained by applying the induced closure to the join of the generators.
prop:biloc33-transport|r|The kernel and transporter define an antitone correspondence on different domains and a closed transporter composes exactly when it equals the stabilizer.
ce:biloc33-transport|r|Finite chains refute unrestricted composition of transporters, union as join and antitonicity of stabilization.
thm:biloc33-comma|o|For every relative fundamental localizer the largest enlargement of the discrete fibration tests is smoothness, with properness for the dual tests.
prop:biloc33-raw|o|If weak maps preserve components bijectively the comma test at one base characterizes smoothness, while preservation of emptiness alone admits a parallel-arrow exception.
prop:biloc33-fine|r|Equivalences from the opposite classes of representatives give coherent derived restrictions on both local slice theories.
prop:biloc33-enough|r|Weak factorization into intrinsic fibrations forces weak comparisons there to be universally weak in the slice and identifies the weak intrinsic fibrations.
prop:biloc33-replacement|r|A natural weak map to a full replacement subcategory makes every full intermediate inclusion an equivalence after localization.
ce:biloc33-middle|o|In a six-element lattice the intrinsic comparison and equality of tests hold in every slice but insertion of one intermediate object destroys the equivalence.
cor:biloc33-products|r|Under slice replacement the products of intrinsic representatives compute localized products and one intrinsic leg suffices for the ordinary pullback.
prop:biloc33-cube|o|With enough intrinsic cofibrations and retract-closed aspherical objects, reverse detection for homotopy pushout squares is equivalent to detecting weak cofibrations by aspherical cofiber.
ce:biloc33-cube|r|Finite sets and even a two-element order separate the reverse cube implication from both aspherical-object tests.
prop:biloc33-brown|r|Under factorization, closure and terminal-map assumptions the three intrinsic pullback tests are equivalent.
lem:biloc33-transfer|r|Universal comparisons transfer the intrinsic and weak tests, and transfer the middle test when comparisons extend across each arrow.
prop:biloc33-contraction|r|The contraction test includes perfect and intrinsic maps, and gives a functorial universal comparison to a fibration with weak transports.
thm:biloc33-eight|o|For two nested relative fundamental localizers all eight reference conditions characterize the ordinary or total measured localizer.
cor:biloc33-list|r|Composition clauses and the factorization conclusion follow from the eight conditions, while factorization alone allows the component localizer.
cor:biloc33-sums|r|Forward excision and filtered closure preserve coproducts and the intrinsic condition gives reflection on a common indexing set.
prop:biloc33-exact|r|Closed exact weak Quillen data with both intrinsic inclusions yield a proper closed model structure with finite limits and colimits.
prop:biloc33-variance|r|Preservation under restriction is dual to preservation by left extension and holds when the prescribed comma components have initial objects and the relevant sums exist.
ce:biloc33-limit|r|A pullback of contractible categories can be empty, obstructing unrestricted homotopy invariance of ordinary limits.
thm:biloc33-uniform|r|An ordinary right adjoint to restriction is pointwise if every comma projection is an inclusion and the target has an initial object. Uniform diagram structures then give the derived formula.
ce:biloc33-pointwise|o|Finite-set actions of the additive rationals give a restriction with right adjoint but without the required pointwise comma limit.
lem:biloc33-finite|k|Every poset with noetherian sober Alexandrov space is finite, in either order.
prop:rect33-tests|r|Each loop equivalence yields one representing functor. Full faithfulness on constants implies invariance under nerve equivalences.
ce:rect33-sphere|o|Two finite categories with equivalent classifying circles give different endomorphism sets for a constant at a pole of a six-element relative sphere.
thm:rect33-zero|o|In a finite pointed relative category both loop identities and all their coherences hold while restriction along a nerve equivalence fails on maps between constants.
cor:rect33-bound|r|All small tests in the same universe force the path system to agree with its fundamental groupoid system and any representing space to be a 1-type.
thm:finite33-upgrade|o|Finite posets suffice to recognize equivalences of the indicated localization comparisons. The point, the arrow and tests on constants over subdivided spheres suffice.
thm:rect33-bounded|o|Bounded rectification is equivalent to existence of a strict fibrewise presentation under ordinary diagrams satisfying the simplicial object and arrow conditions.
ce:rect33-square|r|Ordinary diagram categories after homotopy lose coherent commutative squares.
thm:rect33-enhanced|k|On finite-dimensional or left-bounded posets enhancement is equivalent to canonical rectification in the specified variance.
thm:rect33-bk|o|Every diagram on a threefold ordinal sum of nonempty finite posets contracts in a cofibrant relative category. Fibrancy fails to ensure rectification on the six-vertex sphere.
ce:rect33-fence|o|A nine-vertex relative poset rectifies every shape but fails the subdivided horn test.
prop:rect33-translation|o|The relative category of translated nonempty finite subsets of the integers is fibrant and rectifies every finite category but misses an infinite cyclic action.
thm:rect33-shapes|k|Finite direct or inverse shapes follow from one-sided finite axioms and arbitrary small categories from the full ABC or model axioms.
prop:rect33-kappa|r|The ABC comparison holds at every uncountable regular cardinal with the corresponding coproduct axiom.
prop:rect33-intrinsic|r|Intrinsic factorization with pushouts gives stability of trivial intrinsic cofibrations. An initial object adds finite direct rectification.
ce:rect33-diamond|o|Enough intrinsic cofibrations need not make all objects cofibrant.
ce:rect33-finite|o|Finite pointed simplicial sets distinguish finite-poset invariance from both representabilities together and exhibit an infinite order obstruction to strict cyclic action.
ce:rect33-crown|o|The relative triangle boundary distinguishes cubes from finite posets and fails countable additivity.
ce:rect33-orbits|o|A relative poset presenting a group of order two misses the nontrivial strict action class.
prop:rect33-transfinite|r|The full transfinite cofibration axiom gives the ABC coproduct and countable composition axioms and left Kan extensions.
cor:rect33-weak|r|The weak Quillen factorizations and the indicated finite limits and colimits imply finite direct and inverse rectification.
prop:rect33-access|k|Accessible fundamental localizers rectify all small shapes, have the indicated strong derivators and enough intrinsic cofibrations. Enough intrinsic fibrations require right properness.
ce:rect33-homology|o|No nonzero spectrum gives a homology localizer with enough intrinsic fibrations, including nonconnective spectra.
ce:rect33-set|r|Full faithfulness on locally constant sets can fail cancellation.
thm:rect33-least|o|Finite direct shapes universally rectified by pushouts and intrinsic factorizations are exactly those whose components each have an initial object.
prop:rect33-adjoin|o|A binary sum hypothesis on weak predecessors suffices in place of an initial object for the intrinsic criterion.
prop:rect33-represent|o|Invariance of sequential paths on finite posets is equivalent to representation on those tests by a local category.
thm:rect33-finite-rep|o|On finite categories or finite posets, invariance of a sequential system is equivalent to representation by one Thomason fibrant category local on these tests.
ce:rect33-norep|o|Maps between constants can invert every nerve equivalence but fail single-category representation on the countable discrete test.
prop:rect33-small|o|Every fundamental localizer rectifies and admits left Kan extensions. For a locally small strong derivator it suffices to test local smallness at the arrow.
thm:rect33-vp|o|Vopěnka's principle is equivalent to local smallness of every ordinary localization at a fundamental localizer, and to the corresponding assertion for all strong derivators. Failure is detected between the infinite cyclic groupoid and a fixed abelian groupoid.
lem:bis34-colimits|r|Objectwise W passes to homotopy colimits of small strict diagrams and each simplicial map has a decomposition by its strict simplex pullbacks.
prop:bis34-pairing|r|The left fibrant replacement test for every W is equivalent to ordinary total W on pairing with the opposite vertex replacements or with all right fibrations.
ce:bis34-horn|r|The literal slice test on the inner two-horn rejects a left anodyne vertex inclusion.
thm:bis34-vertex|o|For any relative fundamental localizer the universally covariant-equivalence-preserving simplicial maps are tested by initial vertices over all simplices, and they recover exactly the given slice tests.
cor:bis34-nerve|r|Smoothness and properness for every relative W pass between a functor and its nerve with arbitrary simplicial changes of base. The two conventions at the minimum are distinguished.
cor:bis34-extremes|r|In simplicial sets simultaneous smoothness and properness preserve total equivalences exactly at the minimal and total localizers.
prop:bis34-inverse|r|The last-vertex category of simplices over the base induces a relative inverse to the nerve on each fine slice, for every W.
cor:bis34-total|r|Intrinsic preservation of total W by a functor and by its nerve with arbitrary simplicial base changes are equivalent for every W.
thm:bis34-classifier|o|For any relative W and any small simplicial base the fine infinity-localizations classify diagrams on the presented infinity-category and its opposite with values in the larger-universe localization of small spaces.
lem:bis34-system|r|Vertex comparisons for a colimit-preserving invariant give a local system calculating all strict changes of base by colimits.
thm:bis34-spheres|o|At every finite truncation intrinsicity is tested by first and last vertices of nondegenerate simplices and point inclusions into finite posets representing spherical generators, or one connected cover per base component.
ce:bis34-loop|r|The simplex tests alone miss perfect path resolutions at every finite truncation, with finite total witnesses in degrees zero and one.
prop:bis34-bounds|r|For any fixed spectrum and base there is a set of tests of bounded cardinality. A single three-sheeted covering fails the intrinsic test for every nonzero spectrum while passing all vertex tests.
lem:bis34-realize|r|An arrow of small spaces over the classifying space of B is represented by an actual arrow of categories over B.
thm:bis34-dual|o|For every small spectrum the simplex tests and right orthogonality of one system of Brown–Comenetz dual mapping spaces characterize intrinsic fibrations for homology.
lem:bis34-telescope|r|For an intrinsic covering every sequence of differences of monodromy transports on the wedge of copies of the coefficient spectrum has zero telescope.
cor:bis34-infinite|o|Intrinsicity of a covering for any nonzero spectrum forces all monodromy orbits to be finite, without a bound on the number of sheets.
thm:bis34-field|o|An arbitrary covering preserves field homology equivalences exactly for finite orbits with trivial monodromy in characteristic zero or prime-power monodromy of the coefficient characteristic on each orbit.
thm:bis34-prime|o|Any nonzero spectrum admitting an intrinsic covering with nontrivial transport must be torsion at the single prime occurring in the monodromy groups. For bounded below spectra the finite-orbit and prime conditions suffice.
prop:bis34-coverings|r|Every covering preserves equivalences for sets and rational local systems. The based fence over the cyclic group of order two separates these from ordinary rational homology.
ce:bis34-twist|r|The finite twisted bifibration on the tetrahedral sphere is a rational local-system equivalence which fails the same test on pulling back along itself and is not intrinsic for one-types.
prop:bis34-list|r|The eight finite maps are classified by both lift tests and intrinsicity for sets and rational local systems.
ce:bis34-image|r|Universal cohomological fibrations and proper maps for the same local-system test are incomparable for any nonterminal presentable coefficient category. Dually for homological fibrations and smooth maps.
lem:rect34-cell|r|A simplicial set has a functorial presentation by a relative poset, finite for finite simplicial sets, with a natural corner comparison to every diagram in a nerve.
thm:rect34-bare|o|On finite posets, or on posets or categories below a regular uncountable bound, pseudonatural equivalence of the indexed categories with a coherent diagram theory implies canonical rectification. No structure maps from ordinary diagrams need be retained.
thm:rect34-tower|o|The same recognition holds on finite categories, including those with infinitely many nondegenerate nerve simplices, by a comparison on automorphisms in a countable tower.
cor:rect34-intrinsic|o|For every stated bound the three strict presentation tests on some pseudonaturally equivalent family suffice for rectification, without any map from ordinary diagrams.
prop:il-map|r|Restriction along a connected acyclic map identifies mapping spaces with components killing the kernel, whose graded homology for a classifying source is that of the universal cover equivariantly.
prop:il-natural|r|Infinite cell bounds persist under acyclic resolution. Larger quotient bounds and functoriality on simplexwise injections admit two replacements for arbitrary simplicial maps.
ex:il-retract|r|Retractions prevent both an extension of the fixed simplex values to arbitrary ordered maps and functorial simple kernels on all simply connected targets.
thm:il-relative|o|Every map BH to a connected target extends literally across a classifying subcomplex inclusion to an acyclic map with group injection and the same infinite cell bound. Surjectivity on fundamental groups is unnecessary.
thm:il-simple|r|An acyclic resolution can have nonabelian simple kernel of any prescribed infinite size exceeding the test bound and bounding the cells. Non-1-types admit the indicated essential maps.
thm:il-block|o|An acyclic aspherical two-complex with an infinite order loop and no nontrivial images in a target class gives dimension-preserving resolutions for that class with infinite cell bounds and finite models for finite inputs.
cor:il-finite|r|Finite group tests allow simultaneous dimension and cell control. A countable model over a countable nonaspherical finite-dimensional target is possible exactly at finite test bounds.
prop:il-wedge|r|For every infinite λ a nonabelian simple group of size λ with two conjugacy classes has a two-dimensional acyclic resolution map onto the homotopy type of the wedge of λ two-spheres.
lem:il-surface|o|The finite surface block killing second homology has an aspherical double-cylinder attachment to every aspherical CW complex and requires finitely many relative cells of dimension at most three.
prop:il-three|r|Simple acyclic groups with two conjugacy classes and three-dimensional classifying models exist at every infinite cardinal, with the same bound on cells.
thm:il-dimension|o|Every connected finite-dimensional CW complex admits an acyclic resolution with nonabelian simple kernel of any sufficiently large prescribed cardinal, exactly two kernel conjugacy classes and dimension at most the maximum of three and the original dimension.
prop:il-nonsing|r|Rationally independent exponent rows give coefficient injections under all changes and the normal closure identity. For homology-equivalent connected two-dimensional subcomplexes asphericity descends.
lem:il-adjunction|r|A single loop and cell of exponent ±1 over a torsion-free classifying group preserve asphericity, torsion-freeness, injectivity and homology.
thm:il-small|r|Each nonidentity element of a group of geometric dimension at most two survives in a quotient bounded by the countable power of the maximum of countable size and the generator number of first homology and the rank of second homology.
cor:il-threshold|r|The countable-power obstruction rules out the continuum bound for the two-sphere and gives an exact threshold for wedges of λ spheres when λ to the countable power equals λ.
prop:il-power|r|Every nontrivial image of the reduced power of a countably infinite torsion-free group with two conjugacy classes has continuum size and a nonprincipal ultrapower quotient.
prop:il-finite-systems|r|One small target extends the base embedding over all towers of finite nonsingular systems and each nonidentity element survives in a quotient of the same cardinal bound.
prop:il-sparse|r|An integral exponent isomorphism with at most two letters per word and no vanishing letter exponents gives the stated small-image result, allowing the specified countable exceptional cells.
prop:il-towers|r|Predecessor relations, unimodular one-variable towers and the specified reverse commutator towers admit the three respective countable image tests.
prop:il-frattini|r|A nontrivial locally free group with finite normal generating set has nonzero abelianization. This obstructs the indicated covers of perfect groups and singles out the valid quotient consequence for simple targets.
lem:il-prefix|r|An unsolvable countable system of the stated rooted form lifts to a two-dimensional relative homology isomorphism preserving asphericity and the old group. A recurring root requires the torsion-free hypothesis.
thm:il-reset|o|Every countable nonabelian simple group admits an unsolvable identity-matrix system with one variable per level and a repeated root, with all variables killed when coefficients vanish.
prop:il-special|r|Each of the three mixed-identity, two-class and bounded-width conditions gives an unsolvable system of the required form for a nontrivial countable target.
prop:il-norm|r|The unbounded conjugacy-length condition at each nonidentity element yields a reverse system with no solution for a countable nonabelian simple group, including the metric case.
thm:il-pass|o|A countable perfect starting group with a two-dimensional classifying model has an aspherical homology-preserving extension excluding countable simple quotients. Finite normal generation excludes all nontrivial countable images.
prop:il-topology|r|Countable nonabelian simple groups solving all unimodular one-variable equations admit nondiscrete Hausdorff metrizable group topologies. The finite avoidance condition suffices more generally.
thm:il-countable|o|Every connected finite-dimensional CW target admits a dimension-preserving acyclic resolution killing the kernel under maps to all countable groups. The two-sphere version retains the finite model and has the additional image restrictions.
lem:ilx-stable|o|For a sequence of substitutions between finite-rank free extensions fixing H the kernel on any fixed term is attained at a finite stage.
thm:ilx-one|o|Every countable torsion-free group embeds in one of size at most ℵ1 solving all reverse tuple substitutions, all unimodular single equations and the stated recursions with nonzero total signed length.
cor:ilx-image|o|There is a two-dimensional acyclic resolution over the two-sphere with least cardinality of a nontrivial image exactly ℵ1.
lem:ilx-shift|o|A torsion-free group Q admitting a split character embeds after equating its positive generator to any word over the kernel genuinely using fresh variables.
thm:ilx-tree|o|The same target solves all the indicated root-dependent systems with disjoint children.
thm:ilx-shared|o|The same target solves the stated systems with private variables or shared conjugating letters under the two freeness and independence conditions.
thm:po35-injections|o|A single intrinsic cofibration identifying distinct objects forces inclusion of W0 and makes every functor intrinsic. In the range from W1 up to the exclusion of W0 the intrinsic maps are precisely object injections.
thm:po35-products|o|All intrinsic cofibrations are closed under cartesian pushout-product exactly above W1. Below this threshold the largest class of intrinsic full sieves closed under pairwise products of this kind consists of coproduct summands, and any fixed crossing sieve leaves only isomorphisms.
cor:po35-final|r|Above W1, total asphericity is asphericity, including on the empty category. The quotient test uses the map of a kernel groupoid to the point.
lem:po35-amalgam|r|For any subgroup of an acyclic group the double models its homological suspension. The vertex group can be taken within the infinite cardinal bound.
lem:po35-access|r|A set-generated fundamental localizer is accessible and accessibly embedded in the arrow category, with a bound from small submap extensions.
thm:po35-model|o|Cofibrancy of all one-object groupoids in any model for W requires W1 to be included. Under accessibility this condition suffices for a cartesian model with the intrinsic cofibrations.
cor:po35-tori|o|For W not containing W1 all sufficiently large products of two copies of a free group give noncofibrant one-object groupoids in every model for W.
prop:po35-poles|r|A nontotal reversible localizer is component preserving and fails intrinsic fibration factorization, independently of accessibility.
cor:po35-range|r|Plus, integral homology and components give the stated strict inclusions. Reversibility excludes plus and components, and positive finite truncations are incomparable with integral homology.
cor:po35-intersection|r|The list of XVI yields the minimum fundamental localizer for forward gluing and the total one with reverse gluing. The latter is incompatible with the requested bound.
prop:po35-stability|r|For the unpointed diagram localization, stability is equivalent to totality whenever it is a derivator.
thm:po35-families|r|All ten axiom columns for spectrum homology and finite truncation with strict fibre witnesses, including nonconnective spectra and the zero spectrum.
prop:bis35-elements|r|The element construction gives two weakly saturated slice tests. Absolute test-category comparison is a separate result.
ce:bis35-direction|r|One of the two element tests sees just isomorphisms, whereas the other can recover spaces.
ce:bis35-presheaf|r|Incoming lifts are unique. Cartesian squares characterize outgoing lifts for a localizer contained in the component equivalences.
prop:bis35-exchange|r|An involution exchanging pullback tests also exchanges the corresponding universal preservation classes.
prop:bis35-duality|r|Strict slice tests imply total equivalences. Strict composition and base change preserve the specified universal classes, and total duality exchanges them.
lem:bis35-cone|o|The projection of a literal Street under-cone satisfies final-vertex restriction over every simplex. The over-cone has the initial-vertex property.
prop:bis35-pair|o|The two literal cones detect the derived covariant and contravariant equivalences of arbitrary simplicial inputs over the Street nerve.
lem:bis35-hom|o|The literal right mapping complex is the Street nerve of the strict hom and compares by a weak equivalence with the derived mapping space.
thm:bis35-segal|o|The category presented by the Street nerve is the completion of the Segal diagram of classifying spaces of strict homs.
cor:bis35-all|o|Reversing the first direction exchanges both strict slice tests and their preservation classes. All higher reversals preserve them.
lem:bis35-poset|o|The poset unit into the Street nerve of its strict categorification is a categorical equivalence for each finite or infinite strict dimension.
lem:bis35-resolution|o|A functorial poset resolution maps to each simplicial set by an equivalence in both directed senses.
thm:bis35-recognition|o|The Street nerve induces both directed enhanced equivalences over every strict base and the coarse slice equivalence independently of a strict model structure.
prop:bis35-model|r|The known absolute model theorem for strict 2-categories and its analogue as a hypothesis in general give another proof for the coarse slice.
thm:bis35-lift|o|The local strict lifting condition on parameters over individual homs is necessary and sufficient for universal directed preservation.
ce:bis35-parameters|o|For strict 2-categories finite ordinal parameters suffice, but individual object parameters together with the unparametrized totals can fail.
cor:bis35-exact|o|The higher strict slice projections recover the universal tests, and both Kan base-change maps are equivalences after every strict base change.
thm:ilc35-comparison|r|The actual comparison on constants is computed by the specified evaluations. Invariance is equivalent to eventual factorization through groupoids and to the cartesian square with one-truncated target.
cor:ilc35-finite|r|Under invariance the comparison is computed by groupoid colimits and is bijective on tests with finitely presented fundamental groupoid.
prop:ilc35-global|o|For every small test, surjectivity is detected by a section at one stage and injectivity by eventual natural isomorphism of each pair of projections from the corresponding iso-comma groupoid.
prop:ilc35-stages|r|Invariant sequential presheaves admit full filtrations by local fibrant categories. Fibrancy of the union holds, although locality and uniqueness up to weak equivalence under ind-identification can fail.
prop:ilc35-cones|r|The two-cone suspension of an arbitrary groupoid gives its classifying space as a localization mapping space, and realizes its strict functor classes at every test.
lem:ilc35-wedge|o|Loops at the constant joint vertex of an all-marked wedge of crowns give precisely the uniformly bounded reduced word functions on components of every small category.
thm:ilc35-crown|r|The four-point crown gives the finite-range ind-object and the actual symmetric union fails locality and both categorical padding inverses.
thm:ilc35-escape|o|A countable fully marked contractible poset with no chains on four distinct vertices has invariant constant classes yet a continuum-sized kernel at the discrete naturals. This chain bound is optimal. A permanent crown also forces failure of surjectivity.
prop:ilc35-rational|r|A nontrivial finite example passes the three pointed tests. Bounded finite-dimensional rational chain complexes satisfy both coherent loop formulas without global invariance.
prop:ilc35-triangle|o|For a connected nonempty index, testing all set diagrams and fixed three-object diagrams with representable short arrows and a unique long arrow detects filteredness.
lem:ily-perturb|o|Every countable system with integral exponent isomorphism can be made solvable in every image below the continuum by an aspherical homology-preserving extension of a nontrivial two-dimensional classifying model. The extension uses at most continuum many new cells and preserves normal generation when the homogeneous group is trivial.
thm:ily-realize|o|Over a nontrivial classifying complex of dimension at most two and size at most the continuum, a single extension of the same bounds makes all images below the continuum solve every specified countable pattern under every instantiation over the image.
thm:ily-compress|o|At each infinite cardinal below the continuum, the two-sphere exclusion for arbitrary resolutions is equivalent to a model of size at most the continuum and to the stated countable-pattern criterion. The largest admissible family depends only on the cardinal bound.
prop:ilz-perfect|o|The criterion and deletion process can test just perfect groups. The largest family is full exactly when no nontrivial small perfect group solves all patterns. Fullness yields the same bound in every finite dimension.
prop:ilz-width|o|For any nonabelian simple group of cardinality below the continuum, one infinite pointwise normal width gives an unsolvable reverse commutator chain. All simple nonabelian quotients of subnormal subgroups of small solution groups have finite pointwise widths.
thm:ilk-kernels|o|An affirmative two-dimensional exclusion at any uncountable bound for the two-sphere forces a Cantor family of systems with pairwise distinct kernels on a finite tuple over one countable coefficient group. No kernel in the chosen family is attained at a finite subsystem. The countability hypothesis would give a first-uncountable detecting bound in geometric dimension two.
prop:flc35-suspension|r|Two right cones over a group give every group as the fundamental group of the localized mapping space with all constant-test presheaves invariant. Three methods compare the actual functor classes.
thm:flc35-fence|r|The constant component on every source for the marked parallel pair has contractible cover with group the finite-image integer functions. The actual symmetric union fails locality.
prop:flc35-sequence|r|An arbitrary invariant sequential ind-object admits a local full fibrant presentation, computes the derived comparison on finitely presented groupoids, and can fail to be represented by the union. For targets with only identity automorphisms, invariance forces dependence on components alone and discrete mapping types.
lem:flc35-sphere|r|For finite posets the strict localized Hom between rational complexes constant in degrees zero and d computes cohomology in degree d for all nonnegative d.
prop:bis36-open|r|Inverse images of opens define the cosheaf comparison and every cosheaf of spaces satisfies hyperdescent.
thm:bis36-alex|o|All small Alexandrov orders admit realization, including bases with infinite principal opens.
ce:bis36-fork|r|A three-element poset has inequivalent covariant and contravariant space-valued diagram categories.
ce:bis36-end|r|Strict pullback by a proper point inclusion need not preserve equivalences detected on opens.
prop:bis36-local|r|Local product projections preserve open equivalences under strict pullback.
ce:bis36-lex|o|The connected-component cosheaf on the lexicographic square cannot be realized by the open inverse-image comparison, already on a compact Hausdorff first countable base.
lem:bis36-bar|o|The topological bar computes the colimit pairing also on inverse images of opens for the unrestricted topological inputs here.
prop:bis36-singular|o|The comparison is an equivalence if every cosheaf is recovered by its maps from continuous singular simplices, using all continuous operators.
lem:bis36-polyhedron|o|Finite homotopy tests in the evaluation domain are represented by continuous maps with cosheaf labels on finite polyhedra.
lem:bis36-approx|o|Over a metrizable open the simplex labels can be refined coherently with prescribed boundary data.
lem:bis36-disk|o|Over a completely metrizable open a relative extension of the evaluated map on a finite polyhedron lifts to a continuous labelled map.
thm:bis36-metric|o|Open inverse-image localization is equivalent to all cosheaves of spaces on any locally completely metrizable base, including the line.
ce:bis36-atoms|o|No class preserving nonemptiness over proper points on the real line can present the category of sheaves of spaces, even abstractly.
thm:bis36-sections|o|Section-stalk localization of all total spaces over any locally compact Hausdorff base presents hypercomplete sheaves.
thm:bis36-ordinary|o|Testing sections on relatively compact cozero opens presents ordinary sheaves over arbitrary locally compact Hausdorff bases.
prop:bis36-smooth|r|The proper and shape-submersion hypotheses for the geometric mate are stated with their respective coefficient classes.
prop:bis36-verdier|r|Stable sheaf and cosheaf duality transports the compact-support operation and distinguishes it from the shape left adjoint.
thm:bis36-fibre|o|For maps of finite posets, properness is equivalent to preservation of all minimum-constructible sheaves of spaces by geometric direct image. The proper comparison works for compactly generated presentable coefficients.
cor:bis36-max|r|For smooth maps of finite posets, Verdier transport of perfect duals on the maximum model realizes the left extension by cosheaf pushforward.
lem:s36-poly|r|An invariant functor represented by a finite category agrees on finite posets with maps between the corresponding classifying spaces.
lem:s36-count|r|For elementary abelian tests the cell count bounds maps into truncated finite types, and integral degree-one tensor classes give the cohomology lower bound in the top degree.
lem:s36-spread|r|Every finite category admits approximations by finite categories with a dimension bound at every stage and an equivalent increasing union.
thm:s36-failure|r|Every finite category with unbounded integral homology gives a sequence of finite targets with colimit of type S² for which two persistent map classes coincide in the limit.
prop:s36-surj|r|Filtered diagrams with finite CW colimit type give surjective comparisons from every source. Finite CW type at each stage suffices for bijectivity.
thm:s36-domain|r|The finite-domain statements in Montpellier 157-2 require different results for functor classes and maps of classifying spaces. In particular neither unrestricted filtered commutation nor conservativity follows from finite tests.
prop:s36-ranges|r|A simply connected two-dimensional target of positive second Betti number admits a two-dimensional acyclic resolution excluding countable images or all images smaller than that Betti number. At the countable power of the larger of that rank and aleph-null exclusion is impossible.
prop:s36-cyclic|r|Second rational homology of the kernel of an infinite cyclic quotient in geometric dimension at most two is free over the Laurent polynomial ring, with the indicated rank bound.
thm:s36-normal|r|Positive second Betti number bounds the index of a normal subgroup in geometric dimension two. For a perfect such subgroup the action is faithful and in finite positive rank the index divides one more than the rank.
cor:s36-closure|r|The normal closure of a perfect group carried by an actual aspherical subcomplex has one independent copy of its second homology per coset.
prop:s36-retract|r|Sparse presentations satisfying deletion admit small retracts. For aspherical power-conjugation presentations the first two homology ranks bound their size for prescribed small subsets.
prop:s36-pairs|r|A continuous tower adjoining one unimodular pair per step between aspherical two-complexes cannot give a new simple group.
ex:s36-matrix|r|Even an identity exponent matrix need not give an aspherical presentation complex, as the binary icosahedral example shows.
ex:s36-onestep|r|The single-step group of Dror Farjoun, Orr and Shelah can fail solvability already for one equation. The stable quotient still has unique solutions and the localization property.
thm:s36-jonsson|r|The specific cyclic-factor Jónsson presentation of Corson and Obraztsov has second homology free of rank equal to the number of factors.
prop:s36-line|r|Any Higman action on the line by increasing piecewise linear bi-Lipschitz homeomorphisms with locally finite breakpoints is trivial.
prop:s36-tree|r|Every Higman action by automorphisms of a locally finite simplicial tree is trivial.
prop:s36-compact|r|In a countably infinite group with the given pointwise normal generation bounds, finite solvability does not imply solvability of a countable system.
prop:s36-factors|r|Three tests for nonabelian simple groups separate bounded centralizers, finite avoidance by commutators and bounded elements of an ultrapower under the stated individual hypotheses.
prop:s36-ball|r|A transport bound on one ball of a countable simple group suffices in a direct construction of an aspherical homology extension excluding a prescribed quotient.
thm:s36-hnn|r|An aspherical extension adding one generator to second homology obstructs a prescribed nontrivial countable quotient of a perfect group in geometric dimension two.
cor:s36-growth|r|One such extension at every countable ordinal gives a normally singly generated perfect group of size and second Betti number aleph-one with no nontrivial countable image.
thm:s36-criterion|o|In every positive rank the quotient condition below the countable-power bound is equivalent to a bounded model and to a small starting group test against simultaneous solvers. At and above the continuum the admissible patterns are exactly those with trivial homogeneous group.
lem:sa37-label|r|Clopen decompositions are exactly the partitions of the category of connected generators into unions of components.
prop:sa37-generator|r|The diagonal supplies the missing equalizers in the test for exact components. The regular group action disproves the generator-only converse.
cor:sa37-constant|r|Exact components give a second proof of the acyclicity of constant abelian coefficients. The local hypothesis is used on the connected components of every term in the covering nerve.
thm:sa37-bounds|r|At every allowed size the simultaneous lifting condition needs only equalization of parallel families with identical images. This replaces faithfulness in the criterion of Chapter XVIII.
prop:sa37-base|r|Universal bijectivity on components can be tested on single edges. Splitting over source components gives the test for preservation of all component bijections.
prop:sa37-lax|r|The two-element set distinguishes the right unit on representables from the left counit. Only the latter tests all factorizations.
prop:sa37-fixed|o|A two-element chain of coefficients gives fully faithful restriction without cofinality on slices. Distinct parallel arrows and all powers or all copowers restore the equivalence.
ex:sa37-long|r|Over a three-element chain all six factorization categories can be connected while the inverse category on the long edge is discrete with two objects.
prop:sa37-der|o|A represented derivator separates full faithfulness of restriction from the test on all factorization categories. Both one-sided asphericity conditions still follow.
cor:sa37-conservative|r|Detection of isomorphisms by binary sums suffices for the conservative comparison along discrete fibrations.
ex:sa37-fork|o|A nonsplit extension on a fork splits after summation. This corrects the faithfulness clause of Corollary 4.7 in Chapter II.
prop:sa37-higher|r|The comparison of cohomology through a fixed degree on every slice detects the corresponding truncation of the derived unit.
prop:dl36-shifts|r|All square and cube tests pass to shifts and reflect from nonempty shifts. The unrestricted preliminary axioms are the two separate implications between pushouts and pullbacks.
prop:dl36-envelope|r|Equality of pushout and pullback squares is equivalent to stability of the pointed envelope and conservation of isomorphisms and preservation of pullbacks by free pointing. The envelope gives the same constant localizer and its stable formula.
thm:dl36-slice|r|A complete and cocomplete infinity category has the same pushouts and pullbacks precisely when it is a slice of a complete and cocomplete stable infinity category. One can take the slice of its own pointing over the free pointing of the terminal object.
cor:dl36-nonpointed|r|A slice of spectra over a nonzero spectrum satisfies the final square axiom in all shifts with the integral homology localizer and lacks a zero object.
prop:dl36-cube|r|The two direct comparisons are automatic. For bicartesian squares invertibility at opposite ends forces invertibility of the middle vertices under the final square axiom. This extra test alone forces neither the square axiom nor reverse excision.
prop:dl36-tree|r|Constant pushout excision makes every pushout a pullback in the pointed envelope. In a pointed strong derivator this identifies the constant, locally constant and unrestricted tests.
thm:dl36-locally|r|For a strong derivator, locally constant and arbitrary coefficients impose exactly the same preliminary square axiom, in either direction. One five-object test in addition to the constant tests suffices.
ce:dl36-five|r|A locally constant coefficient on a category of five objects and seven arrows separates the locally constant and constant tests. Two presentable examples also show that free pointing can fail to detect isomorphisms.
prop:dl36-half|r|Either implication between unrestricted pushouts and pullbacks makes the constant-coefficient localizer recoverable from its stable closure.
prop:dl36-retractive|r|For a complete and cocomplete infinity category satisfying constant pushout excision, the constant localizer is the intersection of the stable tests from retractive objects over its individual objects.
lem:dl36-gluing|o|Sieve and cosieve gluing with its attaching map, and cospan gluing with specified identification at the joint, are full and essentially surjective in a strong derivator.
thm:dl36-cores|o|The groupoid of locally constant coherent diagrams with values in an essentially small collection of objects of a strong derivator is the fundamental groupoid of maps to a classifying space, naturally with transport.
prop:dl36-mapping|o|Maps between constants in any shift of a strong derivator are represented on homotopy types by a small space. With fixed source, a coherent pullback gives a homotopy pullback of representing spaces.
thm:dl36-constant|o|For a strong derivator on all small shapes, either preliminary square axiom on constant coefficients alone makes its constant localizer recoverable from its stable closure. Both proofs work without an enhancement.
ce:dl36-cyclic|r|Testing cohomology only on finite-dimensional local systems of the target violates two-out-of-three over every field, already on finite connected pointed categories.
thm:dl36-perfect|r|The finite-dimensional cohomology comparison detects full faithfulness on coherent perfect systems. Equivalence additionally requires descent of the ordinary representations, tested by affine fundamental groups and components.
prop:dl36-schematic|r|Equivalence of coherent perfect local systems over a field gives a fundamental localizer on all small categories. On each pointed connected component the criterion is precisely equivalence on schematizations.
prop:dl36-higman|r|The Higman presentation gives a single finite acyclic complex with nontrivial fundamental group and trivial finite-dimensional representations over every field.
cor:dl36-strict|r|Between equivalence on all derived local systems and ordinary homology, equivalence on perfect systems and full faithfulness on all derived systems are incomparable over every field.
ce:dl36-cones|r|The schematic localizer fails all four reverse span and cube tests on a three-object category of six or seven arrows according to characteristic.
ce:dl36-sections|r|Derived global sections after schematization fail to give a reflective localization over every proper field extension of the rationals, already on the integral second Eilenberg–Mac Lane space.
ce:dl36-join|r|For connected nonempty CW complexes the cartesian square ending at a point is cocartesian exactly when the reduced integral derived tensor is acyclic. Both middle vertices can have nontrivial fundamental group.
prop:bis37-slice|r|The universal tests in a pullback-stable class descend with their slice adjunction.
ce:bis37-strict|r|Arbitrary strict pullback can fail, and mere commutation is insufficient for smooth or proper exchange.
prop:bis37-recognition|r|A coherent supply of completely compact generators and their postcompositions gives the presheaf Kan calculus.
cor:bis37-coeff|r|Presentable coefficients admit the triples, with comma exchange and objectwise accessible reflection.
prop:bis37-coarse|r|Total weak homotopy equivalences give groupoid-completion coefficients. Components alone need not.
prop:bis37-groupoid|r|Total equivalence of groupoids detects either comma test over a groupoid.
prop:bis37-brown|r|Enough intrinsic fibrations yield a presenting category of fibrant objects.
thm:bis37-null|r|Accessible proper localizers yield exactly the nullifications, with the equivalent closure and slice tests on spaces.
prop:bis37-path|r|The weak section of a functorial path factorization requires the universal weak condition.
lem:bis37-relative|r|Weak nerve equivalences on under-cones suffice for relative colimits for ordinary left derivators.
thm:bis37-extension|o|The presheaf formula extends ordinary left derivators to higher shapes with descent for marked localizations.
thm:bis37-higher|o|For the specified extension of a two-sided derivator the strict cone mates and higher pullback exchanges are invertible with the indicated variances.
prop:bis37-weight|o|Grothendieck fibrations of simplex categories give the ordinary weight formula for the extension.
ce:bis37-arrow|r|Passage to arrows of an ordinary homotopy category may lose morphisms.
prop:bis37-calibration|r|Presheaf smoothness and properness calibrate by universal mates. The fibred diagram-correspondence theorem works with its specified base.
thm:bis37-span|r|Smooth forward spans give a coherent six-functor formalism for the stated monoidal coefficients.
prop:bis37-diagonal|r|Extraordinary and ordinary restriction agree on the allowed maps. Discrete fibrations meet the additional diagonal condition.
thm:bis37-norm|r|For spectra or derived modules over a nonzero commutative ring the proper discrete fibrations are exactly finite-fibre discrete bifibrations.
thm:bis37-kernel|r|The finite right Kan extension has a spectral kernel acting on every stable derivator.
cor:bis37-compose|r|The spectral kernels and the limit weights compose by coends.
ce:bis37-twist|r|A pointwise twist or an arbitrary pullback of the limit weight fails already on an arrow.
prop:bis37-duals|r|Pointwise duality reverses variance on finite spectra and perfect complexes, including opposite coefficients.
prop:bis37-group|r|Two-torsion obstructs a fixed weight for a cyclic group of order two. Invertible group order gives a norm equivalence.
ce:bis37-product|r|The binary product of spaces is not a fixed weighted colimit.
thm:bis37-verdier|r|Finite-poset covariant duality converts limits to colimits and is an equivalence exactly under the integral interval criterion for spectra.
thm:bis37-geometric|o|Every finite poset admits the geometric identification by minimum pullback, Verdier duality and cosheaf pushforward.
ce:bis37-interval|r|Contravariant Verdier duality can destroy minimum constructibility even with perfect stalks.
prop:bis37-tree|r|All orientations of a finite tree are strongly stably equivalent.
prop:rv-core|r|In finite orders, including the empty case, categorical homotopy equivalence and adjunction zigzags both amount to isomorphism of beat cores.
lem:rv-closed|r|The core after subdivision is the poset of nonempty intersections of maximal chains of the original finite core.
thm:rv-core-sd|r|Adjunctions and last-element maps generate exactly agreement of cores after possibly different numbers of barycentric subdivisions. This is finer than simple equivalence.
ex:rv-octa|r|Beat-free orders with collapsible nerves occur at size ten and at every size from thirteen, including the prescribed 22-point order.
prop:rv-ray|r|Finite adjunction paths to retracts with isolated identity yield a conditional core theorem. Even a ray with three-element principal ideals can fail to admit such a retract.
thm:rv-one|r|Simple type is generated by all one-point weak equivalences, detected by the link homology and fundamental group image. Maximal down beat points give the Dwyer sieves.
lem:rv-cylinder|r|The order cylinder and its coned version give simple models relative to the target.
thm:rv-torsion|r|Every Whitehead class of a finitely presented group is realized by a finite-poset Thomason trivial cofibration. Adjunction and subdivision zigzags have zero torsion.
ex:rv-five|r|An explicit inclusion of orders of sizes 253 and 2585 gives nonzero torsion after double subdivision.
prop:rv-marked|r|Torsion of marked arrows survives equality in the nerve localization, while membership in a fundamental localizer cannot distinguish simple equivalences within nerve equivalences.
ex:rv-dwyer|r|Thomason cofibrations of orders are Dwyer. The empty inclusion of the ordinal sum of three two-element antichains disproves the converse.
ex:rv-strict|r|Strict globular face attachments preserve the reduced Hasse graph after reflection and cannot connect the diamond with the point.
prop:rv-globe|r|We check the expansion argument of the OpenAI preprint against Henry's comparison theorem, including the hypotheses on cellular sources
thm:stem37-thick|r|All thick finite parts occur, with accessible nonfixed realizations for nonzero torsion and for the full part.
prop:stem37-fixed|r|Each nonzero finite primary space generates a reversible class recovered from spectra.
thm:stem37-miller|r|Vanishing sphere dual of a reduced suspension spectrum implies Miller nullity for all finite simply connected targets, integrally and prime locally.
lem:stem37-sparse|o|A finite type primary CW complex has nonzero bottom homology, locally finite Steenrod action and zero sphere dual.
thm:stem37-zero|o|An accessible reversible localizer fails stable recovery even with no nonzero finite object in its nonzero stable part.
lem:stem37-square|o|Ordinary acyclicity of the smash square and free infinite loop space implies acyclicity of the suspension.
thm:stem37-radical|o|Within the stable ideal of any reversible localizer, asphericity is detected on any positive smash power.
thm:stem37-smash|o|For a connected classifying-space acyclic C, smashing C with the classifying space generates the suspension of the Moore smash and the third suspension of C under ordinary acyclicity.
thm:stem37-projective|r|Reduced infinite complex projective space generates spectra, and each Prüfer group classifying spectrum generates its full primary ideal.
thm:stem37-lie|r|A countable family of trivial Lie algebras generates at positive finite height, with a single ordinary infinite loop test for the specified height-two targets.
ce:rv-fence|r|Strict pullback along the long edge of an ordinal defeats the fibre and comma conditions, even with contractible fibres, over-commas and under-commas.
thm:rv-central|r|Exactly hypercentral monodromy systems preserve all integral homology equivalences of bases. A countable relative cell pair tests failure, and finite generation permits elementwise finite exponents.
thm:rv-simplex|r|The vertex comparisons over all simplices suffice for a natural absolute and relative homology spectral sequence for strict pullbacks, with the homotopy fibre and comma systems.
thm:rv-intrinsic|r|Integral homology fibrations are exactly the strict simplex maps with hypercentral fibre homology.
thm:rv-trefoil|r|No basepoint over a circle factors for integral or field homology. The trefoil comparison works in every characteristic.
thm:rv-units|r|A bounded list of Kan fibrations and coherent unit-fibre sections detects factorability, including strict factorizations of arbitrary functors.
cor:rv-boundaries|r|For connected targets a vanishing integral first homology characterizes universal factorability. Surjectivity on first homology is insufficient for a single map.
thm:rv-single|r|One reverse square plus absolute Loc (1)–(3) forces every integral homology equivalence, without assuming gluing in the other direction or closure under sums.
thm:rv-higher|r|We check the proof of the all-dimensional Thomason model structure in the OpenAI preprint, including the labelled attachment comparison
thm:rv-restrict|r|In all strict dimensions, accessible fundamental localizers correspond in order to weak classes of combinatorial left localizations, equivalently localizations at small sets.
cor:rv-transport|r|The strict higher correspondence preserves and reflects gluing axioms and spectral tests.
prop:rv-proper|r|Right properness gives the Brown intrinsic fibration structure in all dimensions. The stronger ordinary axioms use a separate simplex argument.
thm:rv-join|r|Any subgroup- and product-closed class of groups gives an actual model localization testing the reflected fundamental groupoid by a largest subgroupoid and strict lifting.
cor:rv-all-reflectors|r|The unrestricted interval of left model localizations between fundamental groupoid equivalences and component bijections corresponds in reverse order to all full replete reflective subcategories of groups, with no size condition on generators.
thm:rv-size|r|In a universe without measurable cardinals two left models restrict to nonaccessible fundamental localizers. Under the stated class form of Vopěnka the unrestricted correspondence holds.
lem:dlc37-disks|r|Projectives in nonnegative chain objects split as a projective sphere in degree zero and a locally finite sum of projective disks.
lem:dlc37-derive|r|An exact chain-valued realization acyclic in positive degrees on projectives computes the left derived functor of its zeroth homology.
prop:dlc37-counit|r|An exact adjunction descends to inverse equivalences precisely under the canonical counit test on projective chain objects.
prop:dlc37-resolution|r|For presheaves with scalar-projective Hom modules a projective resolution gives an exact adjunction. With normalization the ordinary comparison reduces to disk products.
ce:dlc37-weaken|r|Omitting the degree-zero unit test, degree-zero interval vanishing or interval monicity separately can destroy the comparison.
prop:dlc37-hubert|k|Derived colimit is the comparison for test categories with the strong Whitehead property, including Joyal's Theta.
thm:dlc37-realization|r|Canonical equivalence under the normalized interval hypotheses follows with exact filtered colimits, enough injectives or an exact cocontinuous realization. For the normalized presheaf case every resolving adjunction gives a Quillen equivalence.
ce:dlc37-sums|r|A complete and cocomplete comparison with exact products and separately cocontinuous tensor may fail exactness of countable coproducts.
lem:dlc37-necessary|k|Canonical equivalence forces normalization on all scalar coefficients by mapping into the scalar copowers.
prop:dlc37-two|r|Two scalar adjoints and normalization on the unit need not propagate to free coefficients. A compatible tensor is impossible in the two-position example.
thm:dlc37-three|r|The unrestricted theorem fails even with a separately cocontinuous symmetric tensor, exact products and all small colimits. Degree-three homology obstructs fullness.
prop:dlc37-extension|r|Degreewise split interval images, or finite ordinary or suitably pure-injective coresolution bounds, suffice for descent of the chosen adjunction.
thm:dlc37-auxiliary|r|Under purity of the interval images a finite auxiliary realization or coproduct preservation on coefficient families suffices.
thm:dlc37-choice|o|The ordinary adjunction of a chosen projective resolution can fail under all normalized presheaf assumptions. Adding one contractible disk summand can change the answer.
cor:dlc37-cardinal|o|The least cardinal of a scalar ring permitting failure for a separately cocontinuous tensor is aleph omega, attained by a Boolean ring.
prop:dlc37-products|k|Descent for all resolutions amounts to vanishing on products of coinductions. A single enlarged disk test suffices.
thm:dlc37-finite-matrices|o|Pure embeddings of finitely presented sources and scalar pure-projectivity of evaluations of cokernels of finite matrices ensure descent for every resolution.
thm:dlc37-scalars|r|Countable pure scalar descent with a projection formula suffices for every resolution, including ordinary small diagram categories.
prop:dlc37-stages|r|Split interval stages suffice, in particular under the specified pointwise and finite presentation assumptions.
ce:dlc37-koszul|r|Vanishing on injectives need not force an exact connective functor to vanish on projectives.
ce:dlc37-telescope|r|Even projective representability of terms up to sums and vanishing on pure-injectives can leave nonzero homology on projectives.
ce:dlc37-stars|r|Flat interval approximation and a countable scalar form can both fail with finite Hom modules and a successful ordinary comparison.
thm:rv-spheres|r|Sphere and James targets at every prime give reversible localizers outside stable recovery. The unpointed mapping test and cofiber test agree.
thm:rv-completed|r|The 2-local sphere class is the intersection of rational equivalences and completed-sphere equivalences, both generated at countable size.
thm:rv-all-spectra|r|Two countable generators give an accessible nontotal class whose stable part is all spectra. No largest nontotal class exists.
prop:rv-suspension|r|Constant coefficients for strong stable derivators give stably recovered classes. Suspension in the two pointed sphere examples is conservative, neither faithful nor full.
lem:rv-cube|r|Punctured cone cubes recover a simply connected target from loop tests on wedges. Pinch fibres supply the required loop factors.
thm:rv-finite|r|Countable arrows test locality for the least reversible class killing infinite real projective space. All simply connected finite complexes give local targets after 2-localization or completion. Connected finite H-spaces do so after completion.
ce:rv-acyclic|r|A 35-object category refutes the finite-group bounded-cohomology sufficiency test. Ordinary acyclic nullification has desuspension-closed null class and fails reversibility.
lem:rv-factorial|r|A factorial telescope yields a nonzero component invisible to every positive suspension at the top rational degree under the stated finite generation hypotheses.
thm:rv-single-target|r|The desuspension condition fails for individual integral and localized spheres, nontrivial group targets and noncontractible finite H-spaces. It holds for BU.
lem:rv-bottom|r|The lowest simply connected Moore loop spaces retract to loops on higher Moore spaces, including the nonsuspension input at two.
thm:rv-pair|r|Loops on two equal larger Moore summands retract off a single looped Moore space. At two the larger top dimension may be taken as 11d−15 for d at least four.
thm:rv-moore|r|Among prime-order two-cell Moore targets in top dimensions at least two only the real projective plane fails the single-target desuspension test.
thm:rv-tower|r|For all pointed sources, nullity into one simply connected prime Moore target is equivalent to nullity into all simply connected completed spheres, and to nullity into all completed simply connected finite complexes.
cor:rv-odd|r|James-stage tests can be replaced by all simply connected localized spheres at odd primes. Rational decomposition and accessibility work at every prime.
thm:rv-wedges|r|Nonempty wedges of any cardinality give the same Moore test at every prime. The bounded finite-dimensional families agree on the primary interval.
thm:rv-middle|r|There is a strict intermediate reversible class in the specified projective-space interval. The general set-size question for arbitrary stable part is left open.
thm:rv-abelian|r|One countable list suffices for classes generated by connected polyGEMs, including arbitrary mixed abelian groups and nilpotent finite Postnikov pieces.
thm:rv-infinite|r|At fixed prime and stable part, primary torsion infinite loop presentations depend only on the least degree and its divisibility flag. Small stable generation ensures accessibility.
ce:dla39-span|r|A 37-object category refutes the reverse sieve and cube assertions for weak homotopy equivalences. The homological-only conclusion also fails.
prop:dla39-thick|r|Accessible torsion-finite realization using infinite loops at one prime and finite generators elsewhere.
thm:dla39-explicit|r|One countable infinite loop generator, nonzero stable part without nonzero finite objects and countable null witnesses at every prescribed finite looping level.
thm:dla39-countable|r|Unsuspended test and proper James subdomain, including the explicit countable counterexample.
cor:dla39-interval|r|Strict middle class and all-prime bounded-homology and unstable finite-generation exclusions.
prop:dla39-powers|r|A set of allowed factors gives a uniform bound on multiplicity, sharpened when homotopy is uniformly finite degree by degree.
thm:dla39-product|r|Postnikov products detect the upper endpoint and recover ordinary nullity relative to the classifying space.
thm:dla39-preserve|r|Finite suspension nullity survives classifying-space nullification on simply connected primary loop spaces. Reverse preservation fails.
prop:dla39-types|r|A finite lower bound on stable type makes no change to the family of finite primary target tests.
lem:dla39-smash|r|Stabilization cofibers imply the ordinary suspended collapse for the field smash generator.
thm:dla39-cyclotomic|r|Cyclotomic completion separates divisible from field generators in all degrees at least two. Height separates successive degrees.
thm:dla39-gem|r|Counting reversible classes presented by connected polyGEMs at fixed stable part. Infinite full coordinates with rational part give exactly continuum.
thm:stem38-unit|r|Suspending the unit of the free infinite loop space on any positive suspension of the degree-two binary Eilenberg–MacLane space once does not give a retraction. The first three homology groups inject into any common first cone.
thm:stem38-hopf|r|The homology-zero Hopf map admits canonical counit extensions and extends through relative dimension eleven after double suspension, but on the fourth loop space even an arbitrary map has zero exchange coefficient on the relevant letter.
thm:stem38-homotopy|r|The double-loop fibre has groups of orders 2, 4, 4, 2, 4 and 16 in degrees four through nine. The last is elementary and its integral Hurewicz kernel has order two.
thm:stem38-skeleton|r|A map with the nonzero commutator pattern exists through the ninth skeleton.
thm:stem38-square|r|The canonical extension through relative dimension ten is governed by divisibility of one Browder square by four. This square vanishes.
thm:stem38-primary|r|A primary relation excludes all choices of extension of the combined pattern over the unit ten-skeleton. The corresponding functional also vanishes at suspension exponents three and at least five.
thm:stem38-cone|r|Old commutator survival is an exact diagonal test. A single primitive suffices for a simultaneous family and gives an equivalent test for the indicated suspended sources.
thm:stem38-normal|r|One normalization gives zero for exponents zero, two, three and at least five and leaves just the bottom mixed product at exponent one.
thm:stem38-fourth|r|The fourth-suspension unit can realize a pure commutator but has zero linear image. Its canonical fourth-loop extension fails already at five loops.
thm:stem38-once|r|The remaining coefficient occurs on the ten-skeleton but fails at the next attachment by a Toda bracket computation. The old commutator survives every simultaneous first family omitting exponent four.
prop:stem38-barrier|r|Finite Postnikov sections of the target are nullified, preventing a universal invariant of each fixed finite type under the required cone and limit operations.
thm:rvd38-order|r|Every spherical lift of the top Browder bracket in the weight-two fourth-stage source has order four, in a tenth group of type (4,4,2).
prop:rvd38-adjoint|r|The actual fourfold adjoint is the Stiefel attachment up to sign, with only the quadratic stable component on the relative source.
thm:rvd38-quadratic|r|The quadratic obstruction is the boundary of twice an order-eight generator and has order four on the low model through the eleven-stage.
thm:rvd38-pairing|r|The transfer gives the exact spherical pairing criterion. The obstruction still has order two or four through the fourteen-skeleton.
thm:rvd38-universal|r|The universal Stiefel composite in the Moore space has a bottom-sphere lift in a specified cyclic subgroup.
prop:rvd38-epsilon|r|The epsilon-prime term vanishes after the target map by coherent choice in the two Toda brackets.
cor:rvd38-loop|r|The loop Hurewicz image vanishes integrally and twice the chain commutator is zero for all allowed representatives.
prop:rvd38-mixed|r|The fifth Serre differential of the integral order-four half-class is nonzero. Twice the connecting class has mixed filtration four.
cor:rvd38-squarezero|r|The reduction of the bottom integral square vanishes by relative products over the two cones.
thm:rvd38-integral|r|The integral bottom square has order two. An integral cycle of order at least four detects the half-product outside the primary images.
prop:rvd38-page|r|The detecting cycle reaches the eighth cellular differential with value twice the unknown coefficient on the bottom and explicit source ambiguity.
prop:rvd38-fifth|r|The bottom stable sigma subgroup injects after arbitrary twelve-cell attachments to the specified eleven-stage. The doubled free lift has zero ordinary nu composite.
prop:rvd38-auxiliary|r|The auxiliary second James–Hopf representative survives the specified twelve-stage with exact order two.
thm:rvd38-cover|r|The degree-four base injects in the double-loop fibre in every degree. Two actual bar filtrations compute the three suspension kernels and dimensions 17, 25 and 33.
thm:rvd38-primary|r|The seven primary cycles lift integrally. The six-dimensional half-product kernel is the primary subspace represented by integral double suspensions.
prop:rvd38-ell|r|A length-two ordinary Lie coordinate gives a degree-fourteen class whose Bockstein is the second square of the last bottom Steenrod coordinate.
thm:rvd38-bottom|r|The bottom Adams product remains nonzero in full Ext and is permanent on the fourteen-skeleton. The sixth and seventh cellular differentials into that subgroup vanish.
thm:rvd38-moore|r|The bottom stable double survives in the full target. The eighth cellular differential vanishes everywhere and the Moore composite is zero, with the residual sphere composite of exact order two.
prop:rvd38-constraint|r|An actual relative difference vanishes on the specified sphere but has paired value one on the top class. The finite cofiber and its order-two attachment give the remaining necessary test.
thm:rvd38-type|r|The fourth-loop five-type splits as the stated fibre times a fifth Eilenberg–Mac Lane space. The paired class does not descend.
thm:rvd38-failure|r|The actual normalized relative square transgresses to a nonzero square on the nine-type. Its fourfold suspension lies outside all the proposed odd operations.
thm:pof-size|r|Stable detection is an adjunction, with small generation going to small generation in either direction
prop:pof-fibre|o|Suspension spectra determine the entire fibre of the inverse assignment, including its least member
ce:pof-loss|r|A positive-height telescope generates a nonzero localizing subcategory giving exactly the integral equivalences
prop:pof-action|o|Restriction along an integral equivalence of free-group categories can split a three-letter orbit and fail the plus test
thm:pof-null|r|All connected acyclic nullifiers give zero stable part and fail reverse excision, even for the plus class with the integral aspherical objects
prop:pof-retract|r|The test on retracts of aspherical objects suffices under cone detection, but it cannot recover arbitrary spectral retract data
thm:pof-chain|o|The least homological kernel containing mod-\(p\) homology is tested by a wedge of dual telescopes of sequences of finite spectra
cor:pof-count|o|Every member of that kernel is a filtered homotopy colimit of countable members
prop:pof-uniform|o|A uniform finite bound on the length of surviving composites gives membership in the localizing subcategory generated by mod-\(p\) homology
thm:pof-dual|o|Pro-zero towers on finite stages of mod-\(p\) homology imply orthogonality to the entire least homological kernel
thm:pof-card|o|If the two subcategories differ, the least possible size of the graded homotopy of a nonzero orthogonal witness is exactly the continuum
ce:pof-fixed|r|The accessible reversible fixed-point assertion fails both on a projective plane test and with no nonzero compact spectrum in the stable part
thm:ext40-finite|o|For every spherical lift of the degree-ten test class, an ordinary map on the suspended cofiber realizes the relative value one for all choices of the null. Its adjoint satisfies all three quadratic restriction tests.
cor:ext40-integral|o|The class dividing the negative square by two has order four and has nonzero restriction of order two to the nine-connected cover. The relative class does not lift integrally.
thm:ext40-eight|o|A compatible null gives an integral quarter of the negative square of order eight. The Stiefel class has order divisible by eight and its quadruple is spherical. Every realizing map has top image of order divisible by four with nonzero spherical double.
prop:prop39-comparison|o|For the geometric sphere a stable extension across the infinite quadratic source requires a stable comparison sphere detecting the half-product and having nonzero James–Hopf value. The required stable extension is necessary for an ordinary global correction.
prop:be41-cylinder|o|A two-arrow cylinder suffices for the free Dwyer end after gluing, even though the simultaneous endpoint inclusion fails.
prop:be41-cone|r|A one-object extension has a literal simplicial cone description in both variances, including the case of no crossing arrows.
prop:be41-simple|r|In the presence of all cellular maps, inverting the simple equivalences of finite complexes already inverts all homotopy equivalences.
lem:be41-attachment|r|The comparison for a simplicial attachment has aspherical overcommas even when boundary faces are identified.
prop:be41-roof|o|A common path resolution of a nerve equivalence has aspherical overcommas after every strict change of base on either side.
thm:be41-modality|r|Intrinsic factorization for an accessible fundamental localizer is equivalent to local cartesian closedness of the reflected spaces. Unit fibres on both ends of generators suffice.
prop:be41-lex|r|The full pullback clauses force one of two extreme reflections. Truncations separate them from the intrinsic factorization clause.
thm:be41-twisted|o|Twisted cohomology through degree \(n\) detects equivalence of the fundamental groupoids and integral homology through that degree on universal covers. A missed kernel lies precisely in the source Hurewicz kernel, and degree two is exceptional.
thm:be41-kernels|o|For a fixed source every submodule of the Hurewicz kernel occurs. For a fixed target the possible kernels are the equivariant quotients on which the nonspherical homology surjects, with an explicit test by superfluity.
cor:be41-odd|o|Into the product of the real projective plane and a Moore space with cyclic homology of order \(d\) in degree \(n-1\), the invisible kernels for \(n\geq3\) are exactly the odd cyclic quotients with sign action.
lem:pog41-leg|r|A pointwise weak comparison of spans with one corresponding intrinsic cofibration on both sides is weak on their pushouts.
thm:pog41-finite|r|Factorization and pushouts alone suffice for finite diagrams with a least vertex, and under a fixed object for every finite poset. Replacements have actual common receivers and preserve weak comparisons of colimits.
prop:pog41-cofibres|r|For a cube of homotopy pushouts with vertically cofibrant arrows, the square of actual pointed cofibres is homotopy cocartesian. Two comparisons keep all four points.
thm:pog41-cube|r|Conservativity, detection by cofibres and cancellation at the initial vertex agree. With aspherical retracts they also agree with the two-branch map condition. The object assertion alone only needs retracts.
ce:pog41-cart|r|Literal Cartesian Cons 2 fails for integral homology on the pullback of the two endpoints of an interval even though pushout detection holds.
lem:pog41-roof|o|Relative factorizations into a full subcategory and a class of projections there give equivalences through every full intermediate category, with a common refinement of roofs.
thm:pog41-pull|o|Enough intrinsic fibrations and a terminal object suffice for localization in the slice, coherent cospans, and coherent squares using only pullbacks along those fibrations. The fully faithful right adjoint needs no global fibrancy.
prop:pog41-integrals|r|The fibred and opfibred integrals and the intrinsic pushout compute the same comparison to the given vertex. Forward invariance requires no reverse test.
cor:pog41-scope|r|Universal reverse edge cancellation is equivalent to each reverse cube clause for modern fundamental localizers. The forward object comparison follows without it.
ce:pog41-covers|r|A strict map of finite sieve covers weak on the intersection and union fails the two-branch test for nerve equivalences. The same covers obstruct reverse cancellation in both integral models.
prop:pog41-point|o|For a sieve with complementary point, even weakness after every complementary change need not force an aspherical incoming comma. Reverse excision suffices for detection.
prop:pog41-suspension|r|A terminal cone pushed out along a final functor followed by a discrete fibration gives a suspension. The four-object category has trivial fundamental group. The grid obstruction persists at every pair of lengths at least two.
prop:pog41-lifts|r|Lifts at the centre of a fibred integral form the fibred integral of the component lift categories. This gives forward smoothness and a conditional converse.
ce:pog41-lift|r|An integral over the interval has all required aspherical lift categories even though its central term fails the test. Both a collapsed and an inclusion example work.
prop:pog41-presheaf|r|A presheaf pushout along one monomorphism gives a homotopy pushout of categories of elements. Two converse implications fail already on subterminals.
prop:pog41-lists|r|The forward cofibration axioms in XVI follow from relative Theorem A. The strong lists agree precisely under the reverse condition. Factorization by intrinsic fibrations does not imply that condition.
thm:pog41-count|r|Each nerve weak equivalence admits weak subfunctors of any prescribed infinite size bound through all data within the bound. The accessibility conclusion in XVI survives removal of the false reverse clause.
prop:pog41-minimum|r|The full stability list in XVI forces totality, whereas the forward list has the nerve minimum. A section-space construction also gives the homotopy fibre test.
prop:pog41-der|k|The actual localized presheaf categories of an accessible fundamental localizer give a strong derivator, with the pointwise comma formulas and a comparison also for free graphs.
rem:pog41-register|r|The register aligns the forward constructions and conditional or false converse statements in XII, the appendix and XVI with their manuscript pages and scans.
prop:sa42-four|r|The two twisted-arrow projections commute with augmentation when the free arrows are retained. Conjugating by reversal then respects the prescribed transitive comparison.
thm:sa42-strict|r|A strict cocone gives a weak comparison missed by the ordinary pushout exactly at the two-sphere threshold. The two cones realize the obstruction and retraction of the cylinder gives the converse.
prop:sa44-fixed|r|For the specified span, the map to the ordinary pushout needs a left inverse after localization. A common target in the fraction calculus makes the two composites equal.
thm:sa42-points|r|Point changes suffice for intrinsic cofibrancy after every change of complement. The homotopy colimit of the attachments retains the copies of the source until the final identification.
prop:sa42-collage|r|The last crossing gives a coend normal form and computes the outside commas. Under a further cobase change the two comparison maps compose.
prop:sa42-final|r|Connectedness of lifts makes transport independent of choices. Applying it to the arrows into each target gives the second direct-image formula.
prop:sa42-edge|r|The edge is restriction to the fibre with its transport. Evaluation on spheres detects the indicated quotient under the stated connectivity assumption.
prop:sa42-product|r|The product comparison contracts the two competing choices in the fundamental groupoid. Weak terminality alone does not equalize them.
prop:sa42-periodic|r|The alternating difference and norm continue past the two visible terms. The integral resolution requires all higher columns.
thm:sa42-quadratic|r|The first nonconstant group of the connected unary example is Whitehead’s quadratic group in degree three. Doubling the bar lift fixes the extension.
thm:sa42-bary|o|All selections, including folds, model formal barycenters by passage to supports and realization of the face diagram.
prop:sa42-exterior|o|The normalized top cycles on the support simplex give exterior powers of the augmentation kernel with the indicated degree shift.
cor:sa42-field|r|For two-point selections the orbit calculation detects contractibility over the specified fields. The prime two needs its own test.
thm:sa42-weight|r|Weights of the surviving classes over each prime field give the criterion at arbitrary arity. The degree telescope excludes unrestricted integral necessity.
thm:sa42-smash|r|All weights lost in the filtration must vanish for stabilization. Odd lines in degree one and odd lines above it contribute different sets of weights.
ce:fb42-chords|o|A rational telescope and a group presentation with divisible torsion give countable counterexamples with contractible chord spaces.
thm:sa42-characters|o|The normalized comparison on the abelian cover gives the character tests under the stated hypotheses. The local Koszul argument handles singular local rings.
prop:sa42-invisible|o|A Bass direct system in a group ring with a divisible direction survives although its specializations vanish. The realization obstructs every stabilization.
thm:fb42-height|o|Finite primary denominators at each prime allow descent to a finite lattice stage of the required height, even without a single uniform bound over the primes.
prop:sa42-rank|o|Induction from a pure rank-one subgroup with a divisible direction preserves the obstruction in higher rank.
thm:sa42-free|o|The criterion for all bounded-below free complexes separates unbounded primary denominators from infinite rank. Both failures have distinct witnesses.
thm:sa42-split|o|Placing lattice equations in different labelled factors retains a nonzero class in the telescope in the specified residue range.
prop:sa45-circle|r|The new-source attachment tests each component of the base change. Lifting the cones to the universal cover detects the fundamental group condition.
thm:sa45-realize|o|A simplicial splitting on a fixed monoid realizes every connected integrally acyclic CW type as the indicated slice.
ce:sa45-two|o|The two-object category has a couniversal inclusion and a nonsimply connected slice. An integral projective splitting and two distinct group labels verify both assertions.
prop:sa45-ei|r|Doubling a subfunctor tests component injectivity. Directed support in the ordered case and the cyclic stabilizer test in the bounded case explain the restrictions.
thm:sa45-local|o|For the stated small residues, generic and height-one characters detect the relative complex of a locally free comparison group.
prop:sa45-divisors|o|A fraction in every height-one localization belongs to the full group ring. Its possible divisors descend to finite Laurent rings.
prop:sa45-descent|o|Finite free pieces and the height-one comparison descend vanishing to the relative complex over the abelian quotient.
prop:sa45-rank|o|Independent abelianized group elements give the generic rank bound via finite free subgroups, in arbitrary characteristic.
cor:sa45-local|o|Combining the prime-by-prime comparison with the integral cover test yields the stated integral criterion for locally free groups.
thm:sa46-obstruction|o|At residue two the relative groups are constrained to even degrees. Their pairwise tensor products carry the remaining obstruction.
thm:sa46-square|o|Under the presentation hypothesis a square relation matrix controls the tensor obstruction after passage to the limit.
prop:sa46-local|o|The local factorization argument bounds the ranks below the augmentation by using determinants at height one.
prop:sa46-powers|o|A uniform containment for Frobenius powers descends from one Laurent lattice. It kills the claimed symmetric-power classes with flat coefficients.
thm:sa46-union|o|First Tor classes are detected at finitely generated submodules. This removes the extra presentation hypothesis in the residue-two argument.
cor:sa46-third|o|At the third prime the low-residue and residue-two arguments cover every endpoint pair in the stated range.
thm:sa46-yoneda|o|A representing kernel gives the least submodule supporting a first Tor class. Finite coordinates furnish another construction of that submodule.
thm:sa46-tower|o|The two-relation tower retains a symmetric class while the residue-field tests vanish. The recurrence controls all exceptional stages.
thm:sa46-anti|o|An anti-triangular relation matrix adapts the construction to a subgroup of the specified rank. Parity determines which entries survive the recursion.
thm:sa46-necessity|o|The first defective rank bounds the endpoint test. With only nontrivial characters the relative argument remains necessary even for infinite defect threshold.
lem:sa46-necessity-parameters|o|Below the defective rank a single lattice supplies local parameters. Stabilization here concerns the prime in question.
lem:sa46-necessity-detection|o|The minimal-height support prime forces a nonzero highest class through each parameter cone, contradicting the assumed tensor bound.
lem:sa46-necessity-relations|o|Finite free relations bound the amplitude of the signed symmetric summand in weights below the characteristic. Countability supplies the length-two telescope.
cor:sa46-criterion|o|Matching the tower construction with the support bound gives both directions of the criterion for locally free fundamental groups.
ce:sa46-boolean|r|A saturated Boolean example separates the third condition from the first two. All slices and all replacement candidates can be enumerated.
prop:sa47-kernel|o|The five-term sequence constrains the commutator quotient of a proposed space. The cohomological dimension calculation restricts the possible covering group. The first homology of the abelian cover over the complex numbers is flat of rank one with zero dual. The obstruction to a functional uses finite divisor orbits. The norm tower leaves the existence question open.
prop:sa47-extension|o|An example for the specified rank-two group would propagate to higher ambient ranks. This implication does not produce the initial space.
thm:sa47-composition|r|Strict and total asphericity each compose in the stated setting. Allowing empty slices breaks the stronger conclusion in the cylinder example.
prop:sa47-fold|r|After the point test, the suspension of each attaching space controls the fold. Coend evaluation identifies the comma for composition.
lem:sa47-labels|o|The labelled realization fixes the selected faces and controls set coefficients, with passage from countable stages by finite support.
thm:sa47-criteria|r|The suspension and cyclic-cover conditions are necessary and sufficient for the two composition assertions. A connected cover must retain the prescribed labels.
thm:f14-cross|o|Finite ghosts of any prescribed length have images of cardinal at least continuum on every nonzero object under the stated orthogonality and acyclicity assumptions.
cor:f14-cross-rank|o|Every finite mod-p visible factor preserves nonvanishing and forces p-torsion of dimension at least continuum in arbitrarily high degrees.
lem:f14-cross-towers|o|For an inverse tower with both derived limits zero, persistent transitions force the cardinal lower bound at every sufficiently late stage.
lem:f14-cross-amplify|o|An element surviving precomposition supplies a large image on the corresponding cofibres by applying the tower argument to image groups.
cor:f14-cross-phantom|o|The prescribed source bound and finite augmentation length exclude a nonzero phantom inducing all the indicated isomorphisms.
prop:f14-persistent|o|A persistent nonzero image is incompatible with separation by countable tests in the analytic tower under the stated hypotheses.
thm:f14-analytic|o|Analytic codes and countably many separating tests on the finite probes or a fixed ghost length force the orthogonal spectrum to vanish.
prop:f14-high|o|Smashing with a Moore factor and using finite duality puts the large images on probes of arbitrarily high connectivity.
prop:f14-intermediate|o|Countably many selected classes admit an intermediate countable factorization with two cellular cofibres and injection on all finite probes.
prop:f14-fibers|o|Analytic equality of images forces continuum many distinct images with the same pattern of answers to the specified countable tests.
thm:rc42-fibre|r|The relative fibre axioms and both localization comparisons follow from weak followed by intrinsic factorization with only intrinsic pullbacks. No terminal object of the ambient category is required.
cor:rc42-projections|r|For a cospan with one intrinsic leg, both strict pullback projections compute the relative homotopy fibres over their own bases.
prop:rc42-perfect|r|Every full intermediate category containing the perfect maps for the given localizer or for its minimum computes the localized slice, including the enhanced localization.
prop:rc42-meet|o|Full faithfulness in (a) implies (b) in any slice of a category of monomorphisms with pullbacks, by the meet congruence or by fractions.
thm:rc42-minimum|o|Four isomorphism types force intrinsic factorization from (a) alone in a finite category with pullbacks. The five-object example is optimal.
cor:rc42-ei|o|The same result holds with infinite hom-sets for small categories of monomorphisms whose endomorphisms are all invertible.
thm:rc42-arrows|o|Any finite counterexample needs at least sixteen arrows, with equality attained on five objects.
cor:rc42-unique|o|At sixteen arrows the five-object counterexample is unique up to isomorphism of marked categories.
prop:rc42-trunc|r|After the simplex tests, injectivity from strict fibres into the total in degree n characterizes preservation of n-truncation equivalences. This includes components.
ce:rc42-fence|r|For any fundamental localizer preserving components, intrinsic fibrations are not the right lifting class of any family of maps. The obstruction occurs in products of finite categories.
thm:rc42-boundary|o|For derived local systems over any nonzero commutative ring, intrinsicity is equivalent to the endpoint tests and a support or exponent condition on the strict fibre fundamental group kernel.
cor:rc42-prufer|o|For local systems over a prime field, testing only comparisons with finite target category can miss the requirement of bounded exponent.
cor:rc42-countable|o|After the simplex tests, countable posets of height two suffice for all derived coefficient rings. Finite posets suffice in characteristic zero and can fail in each positive characteristic.
thm:rc42-family|o|One pointed family for a fixed spectrum and base tests all functors after simplex comparisons. Its restrictions test covering orbits independently.
prop:rc42-transport|o|Every homotopy group of the generalized fibre homology system of an intrinsic functor is hypercentral, also for unbounded theories.
thm:rc42-hyper|o|If every prime acting noninvertibly on a spectrum is detected by its residue field, hypercentrality of supported field homology systems and the endpoint tests suffice. This covers all bounded below spectra.
thm:rc42-circle|o|A natural Thom isomorphism for complex lines makes finite orbits and the prime condition sufficient for intrinsicity of coverings, including unbounded homology theories.
prop:rc42-cycle|r|A single cell with differential 2P−1 detects every nonidentity permutation integrally. A nonzero circle degree suffices over the rationals.
thm:rc42-power|o|For a p-primary spectrum it suffices to trivialize some positive multiple of the rotation character sphere after smashing with the spectrum.
thm:rc42-finite|o|For arbitrary p-primary spectra the prime-group covering condition suffices on any equivalence with finite total relative homology over the prime field, in particular on finite CW maps.
cor:rc42-dimension|o|For any p-primary theory, finite p-group orbit covers over a finite-dimensional base are intrinsic. Finite dimension of the comparison target also suffices, with no restriction on the source.
prop:rc42-table|r|Among the listed truncations and rational tests, ordinary weak equivalence alone satisfies all the strong fibration axioms. Both rational classes also fail intrinsic factorization.
prop:choice-contract|r|The coaugmentation determines the comparison. The two product homotopies contract the entire choice category.
ce:choice-vertical|o|Identifying the vertical evaluations would kill the unit on the fundamental group of a constant one-object group.
ce:choice-parity|o|The parity marking preserves two out of three but retracting one fibre changes the parity of the pullback of the empty test.
prop:choice-proper|r|On proper objects, over-comma and universal tests both reduce to testing strict fibres. The dual handles smooth objects.
lem:san-lifts|r|Grothendieck’s argument works for any precomposing map having the required lifting property. Weakness of that map is unnecessary.
prop:san-coarse|k|Grothendieck gives both cases. The proof checks the comparisons for changes of choices and retains closure of fibrations in the lifting case.
thm:san-reflection|r|SA32 and the present check establish the extension to functorial replacement alone by using faithfulness after coarse localization. No new priority is claimed.
cor:san-universal|r|The SA32 answer to Grothendieck’s universal test question combines the slice model structure with Ken Brown’s lemma. The proof before comparison gave the same graph factorization.
prop:san-path|k|Grothendieck’s construction needs both unit laws and no associativity in this calculation. The strict distinction is realized here in groupoids.
prop:san-restriction|r|The proof spells out why arbitrary maps of fibrations are permitted after localization and states the explicit contractible-base test for Hot-fibrations.
ce:san-reflection|r|The SA32 counterexample separates fine restriction from restriction of the reflection. The later manuscript calculation states the corrected scope. The derivator reference puts the adjunction in context.
prop:mc-change|r|Testing on split fibrations suffices because the comparison units are total equivalences. For necessity, invertibility must detect weakness.
ce:mc-change|o|The initial vertex commutes with reflection but fails the contractible test. A vertical contraction of the fork persists after pullback, while the outgoing comma at its other source becomes empty.
prop:mc-adj|r|Transpose the replacement unit over the original base. Invert it there in the counit. Verify the second triangle on a fibred representative by naturality.
ce:mc-detection|o|Coordinates have inverses but every reverse word lowers an integer height by at most one per letter. The odd and even constructions both have forward words of length three.
prop:fin-rose|o|Connected n≥2k−1, equality contractible, 15-arrow plane ≤7 objects. Least arrow count of the two-petal rose is five.
lem:fin-rank|o|Connected poset R≤6 gives zero H₂ and R≤8 gives zero H₄ over Q. R≤6 excludes H₄. R≤3 plus mod-two H₁=0 gives chordal block description and actual clique-nerve decomposition. The count gives 2d²−1 in degree d.
lem:fin-corners|o|Ordered support height d and rationally semisimple corners imply rational H^q=0 for q>d. Connected ordered support, at least two objects. Singleton cross sets give actual support pullback isomorphism H² over Q.
prop:fin-excess|o|Connected finite category, n≤2k+1. Rational H²=0. Two connected objects through five arrows give zero rational H². Three connected objects ≤7 arrows. Disconnected allowed through six.
lem:fin-cut|o|No arrows back across two full blocks, both rational H² groups zero, all pairwise products zero.
cor:fin-flags|o|Sufficient component tests only. Each passing ordered cut excludes any rational degree-two product. No composable cross arrows. Zero corner H² over Q implies zero pairwise products of rational degree-two classes. Ordered support rank≤6, corner H² rationally zero. No ordered pair of parallel hom-sets.
prop:fin-stars|o|Singleton extreme cross row or column on three objects gives a categorical join and zero integral positive products. Oriented star, two singleton legs integral or one singleton with trivial leaf and rationally acyclic opposite leaf rational. Same star with arbitrary monoid at singleton leaf. Connected singleton tree, at least two objects, at most one nontrivial monoid, rational products.
lem:fin-line|o|Ordered three-object category, trivial endpoints, constant short composition. Actual retraction to long arrows. Three forward hom-sets, trivial middle, one long arrow, rationally acyclic endpoints.
lem:fin-trivial|o|Finite monoids acting on a nonempty finite biset, one side trivially, rational degree-two collapse. Collage of type CP² and one trivial action retracts to a cone of the same type. For unrestricted corners the missing summand is reduced degree-zero cohomology of the action space tensored with degree one of the other corner.
prop:fin-two|o|Both orientations. Singleton integral vanishing, two-point 2-annihilation for contractible opposite corner, rational vanishing with rationally acyclic opposite corner, arbitrary biset if both acyclic, and bidirectional clauses.
lem:fin-wedge|o|Simply connected CW map with split free H₂ complement and higher integral isomorphism.
ce:rc48-mathew|r|Ind-unipotent modules need not be extension closed. The necessary conclusion for arbitrary groups is hypercentrality. Finite generation recovers the filtered union.
thm:rc48-orbits|o|For any coherent action of a finite p-group on a spectrum Z, zero homotopy orbits imply that p acts invertibly on Z. Detection on spectra killed by inverting p characterizes finite p-groups.
cor:rc48-covers|o|For E nonzero the finite-orbit and prime condition on monodromy is necessary and sufficient for intrinsicity of a covering for W_E, without bounds. For E zero all maps qualify.
cor:rc48-unit|r|For G finite nontrivial and R a nonzero commutative ring spectrum, the unit generates the local systems of R-modules on BG exactly for p-groups with p nilpotent in the coefficient ring in degree zero.
prop:d40-raw|r|A single factor satisfying the contractible pullback test suffices to compute the raw product in the fine localization, even with an arbitrary other factor.
prop:f14-delayed|o|At every depth a nonzero obstruction has a finite probe on which no finite stage detects all strings.
cor:f14-nonclosed|o|A nonzero obstruction induces a nonclosed image on complete finite-probe quotients with a Moore factor.
ce:xiii-min|o|The three-term chain isolates the missing factorization at 1 to 2.
prop:xiii-small-tests|r|The nested small sets and the Smith step use different hypotheses. The second adjustment shrinks the fibrations.
prop:xiii-maximal|r|The unbarred intersection tests compatibility. Its right closure is necessary, and the two explicit pairs suffice with the indicated factorizations.
ce:xiii-discrete|r|Grothendieck gives the example. The collage proof forces whole summands and the alternative fence proof suffices for extension.
prop:xiii-complete|r|A retract transports lifting even without membership in the designated class. This completes both sides without changing the ordinary classes.
ce:xiii-fibres|o|Infinite or singleton fibres omit a required retract. Restricting complements too gives exactness on neither side while the composite is still all maps.
prop:xiii-hom|r|Quillen applies after completion. The two replacement comparisons and the mixed homotopy argument give the weaker-hypothesis version.
ce:xiii-paths|r|The directed graph of Kurz and Rosický is used oppositely in two different weak structures, with a prescribed-edge test.
ce:xiii-section|o|The right factor of the functorial coproduct construction fails on an arrow. A free action excludes a fixed lift.
lem:xiii-sieve|r|The relative sieve restriction needs only the two displayed limits and a closed right class.
thm:xiii-matching|r|The inverse Reedy construction needs finite limits and colimits here. The matching tests identify the historical fork criterion.
prop:xiii-glue|r|One corresponding intrinsic leg suffices on each side. The comparison passes through their common base.
prop:xiii-diagrams|r|Strictification of arrows and saturation give the stated finite-product and conservativity tests.
cor:xiii-right|r|Admissibility on all existing shapes follows from the two model structures. The finite slice comparison uses the matching sieve.
cor:xiii-tower|r|Towers and actions require the diagram test. The two-object truncation of the simplex category needs only evaluation.
prop:xiii-complex|r|The common degree bound is essential. For unbounded complexes the two derived adjoints use the same pointwise marking.
prop:xiii-projective|r|The two known transfers give opposite Kan adjoints and require distinct smallness hypotheses.
ce:xiii-cofree|o|Regular and trivial actions disprove the two literal tests. The needed inclusions remain valid.
ce:xiii-bounded|o|The cyclic resolution obstructs both bounded adjoints to the same restriction.
prop:size13-ranks|r|The SGA rank comparison is combined with König’s obstruction to the asserted general GCH rule.
prop:size13-adapt|r|Adjoining a single greatest element suffices without the exponent bound in the presentation argument.
prop:size13-ambient|r|Ambient quantification is essential for the direct implication. The same-rank converse fails on the ordinal interval.
prop:size13-slices|r|The triple category and fresh apex yield closure under the stated presentation and accessibility assumptions.
prop:size13-shift|r|A cofinal family of small subsets gives a uniform change of rank. The power set of the poset of small subsets proves necessity, and the successor always works.
lem:f14-bp-multiply|o|A successive product survives the action and also the relative bar construction.
prop:f14-bp-path|o|The filtration must follow coefficient vectors until the first exponent below the top, allowing transfinite stages.
cor:f14-bp-reorder|o|Moving marked monomial factors between stages preserves the scalar telescope.
cor:f14-bp-pending|o|Delaying each truncation until last occurrence gives eventual factorization through the label evaluation.
thm:xiii-countable|r|The shift is weak by a path and in C by one pushout. Its pushout across an extension recovers the original map. No tower stability is assumed.
prop:xiv-fibres|r|The common zero conditions also give the base-change formulas for the induced maps and a counterexample to invertibility of the comparison on the third sheet.
prop:xiv-cube|r|Separate the cube and fourth-component implications from existence. The weak pullback test recovers the extension property.
thm:xiv-products|o|Monicity forces uniqueness via a kernel pair. Graphs use only specified products.
prop:xiv-quotient|o|Transport adjustments through the rectangle by naturality. This proves both directions of the pasting rule in the quotient.
ce:xiv-quotient|o|Tull’s examples give two structures with nonunique comparisons. The additional tests concern the marked squares of XIV.
prop:xiv-paste|o|Two successive arrow comparisons realize adjacent ordinary images in one coherent rectangle.
ce:xiv-loop|k|Künzer, Malgoire and Maltsiniotis already give the loop obstruction. The finite, circle and scalar comparisons are worked out in separate paragraphs.
thm:xiv-discrete|o|The split idempotent on the self-pullback of the diagonal detects all based loops, with no zero object. The converse uses the Yoneda test on components.
ce:xiv-additive|r|With the literal axioms coincidence forces triviality, even though in a stable enhancement coherent squares do coincide.
prop:xv-size-diagrams|o|Use an initial-level presentation of each chosen stage. Lifting just its generators gives the reduced rank and the number of indices simultaneously.
ex:xv-support|o|A new point appears on reaching full support. All objects are accessible individually, but strict generation and the arrow filtration at the starting rank fail.
ce:xv-orbit|o|Countable systems have compatible origins. Full systems can have arbitrarily many types because a translation between distinct labels would be a global representative.
thm:xv-iteration|r|The universal map is determined on all cells and on the old source. Respect for the point gives the cocone at limits.
prop:xv-monic|r|At each object the free complements occupy different summands by cancellation on both components. Equality at limits is witnessed at one stage.
ce:xv-ordinal|o|A later cone must have a vertex born strictly later than every listed vertex. A tuple of cofinally many ages precludes any such cone.
ce:xv-field|o|Ordinary arrow classes depend only on three dimensions. Distinct lines are still distinct in a fixed slice and each scalar contributes a separate cell.
prop:xv-hom|r|Accessibility bounds the maps out of each source term. The product over the presentation gives the stated exponent. Simultaneous arrows are counted before imposing compatibility.
thm:xv-bound|r|Retain the actual number of chosen generators. The indicated power is a fixed point and all the predecessor posets fit inside it.
prop:xv-retracts|k|Grothendieck proves the five equivalent conditions under the restricted cancellation assumption. The two condition letters in the last substitution must be interchanged.
ce:xv-three|o|Finite parity distinguishes cancellation, exact factorization and closure. The product and duplicated-level tests give further separations.
prop:xv-second|k|Grothendieck’s Proposition 4.4.6 is valid. The assumed inclusion rI in W restores the factorization needed in his proof.
thm:xv-selection|o|Factor through a solution target first, or push out the generator first. Conversely close a presentation under witnesses for all squares into a replacement.
prop:xv-least-images|r|An invertible comparison on maps from a presenting family supplies an inverse. Test subobjects after pullback, and epicity by equalizers.
prop:xv-bounded-union|k|Bound images of coproducts and presentation terms. Filtered exactness gives continuity, while accessibility gives domination.
lem:xv-monic-stages|k|Lift the image inclusion, then impose the missing triangle by accessibility of the original stage. The final chains identify the supremum with a monic colimit.
ex:xv-image-bounds|r|The first-order quotient of the variable ideal has an independent basis indexed by all the variables. The square-zero specialization also fails presentability at the initial rank.
ex:xv-kernel-bounds|r|Assemble finite kernel bases coordinatewise. The ideal of finite supports has no generating set at the given bound, and the two coordinate copies in the quotient have no common bounded upper bound.
ex:xv-undirected|r|The empty set and the two singletons have a two-element colimit, yet every term and every directed supremum inside the family has at most one element.
lem:xv-small-cat|o|The generated image closes under composites. Lifting functors requires the equations on composable pairs as well as the images of arrows.
ex:xv-retract|r|The monic endomorphisms are invertible. In the adapted system constant transitions split the idempotent at each nonzero limit.
ex:xv-nonclosed|o|A marker witnesses the simultaneous presence of two ordinals. The supremum of all the positive finite ordinals without the marker has no representative.
prop:xv-membership|r|The alternating chain sees a stage and a good subobject at the same supremum. The opposite implication applies the monic-stage lemma a second time.
prop:xv-filtered-total|r|Identify cocones by restriction to fibres and the change of base. The bounded filtered pieces give a continuous presentation of the resulting single colimit.
thm:xv-envelope|r|Regroup filtered colimits and compare a presentation in the bounded family with an arbitrary adapted one. The alternating chains have isomorphic terms at their suprema. This proof uses no image or exactness property.
cor:xv-bounded-correspondence|r|The greatest subobject recovers the bounded family. Closure under all filtered colimits and minimality then identify its envelope.
ex:xv-asymmetric|r|An arrow may have a target bound larger than its source bound. The empty-domain inclusion of that entire target cannot lie in a bounded surjection.
ex:xv-last-constant|o|A fresh last name preserves the inequality at every missed bounded supremum. There is no corresponding name at the top, where the colimit is a singleton. Both directions of the subobject classification can fail.
ex:xv-support59|r|Take objects with nonempty complement of the distinguished point. The bounded tests only see terms without a point, while an endomorphism in the full category can collapse its entire complement.
prop:xv-operations|k|The family of good indices need not itself be directed. The finite union is directed once cofinal. At limits start after the individual requirement to use closedness.
ex:xv-operations|o|The power-set intersection failure is realized by classes defined by a single element. A union of classes with bounded exponent misses the group of all roots of a fixed prime-power order taken together.
ce:xvmono-graph|o|An incoming-edge test yields a retract-closed lifting class. Higher ordinal blocks solve all bounded squares. Opposite directed edges force a section to stay in one small block.
ce:xvmono-length|o|The incoming-edge class is coherent and continuous. Every effective-square presentation of the empty inclusion into a large complete graph contains an isomorphic copy. This excludes a generating set.
ce:xvmono-amalgams|o|Forbid both incoming new edges to old vertices and edges between new vertices. An isolated vertex followed by a new outgoing edge violates the composite test.
ce:xvmono-loopless|o|Disjoint extension by a loopless graph passes the required closure tests. Repeated copies of each vertex force a section of any right map, including a preimage for every loop.
prop:xvmono-pure|r|Solve all finite tests together at each stage, then take a continuous countable supremum. Finite split presentations explain closure under pushouts.
lem:xvmono-extension|r|The remaining arrow to the fixed target stays in the class at a limit by filtered stability. A strict successor must acquire a previously absent map.
ce:xvmono-large|o|Add a terminal object and one object carrying two labels over each ordinal. Every proper mono admits the specified successor, but the map to the terminal object detects a failure of lifting against an unbounded target.
thm:xvmono-generation|r|A detecting image and its intersection realize every needed successor step. Arbitrary pushouts, separately, control the reverse inclusion.
cor:xvmono-topos|r|Sheafify the presheaf image and its pushout over the intersection. Bound the chosen domains and the matching family equations simultaneously.
ce:xvmono-beke|r|A reflective subcategory of pairs admits pointwise filtered colimits and effective unions. Reflecting a particular pushout collapses two points of the second component.
ce:xvmono-cat|r|Finite categories and one-object categories independently witness each failure. In the latter union the group on three letters distinguishes the two products.
thm:xvmono-weak|r|Cofinal recognition supplies a weak intersection. Its pushout and the residual inclusion are both weak by distinct hypotheses.
prop:xvmono-interleave|r|The two interleaved systems have the same colimit. The uniform set of possible endpoints is built recursively from the solution sets. No intermediate limit needs to be a weak arrow.
cor:xvmono-model|r|Factor a weak fibration via a mono and a right map. Cancel in the weak class and retract. The compatibility TF contained in W is essential.
ce:xvmono-catintersection|o|The pointed test on automorphisms fails after duplicating an object with nontrivial automorphisms. In the second test the maximal subgroupoid changes upon forcing a one-sided inverse to be two-sided.
thm:xv-intrinsic-access|o|Extending an arbitrary outgoing test before factoring it preserves split approximations. The right factor restores weakness. This proves accessibility of all four full arrow classes.
cor:xv-intrinsic-ordinary|r|The ordinal criterion for a sharp nerve map is finite at the base. It yields ordinary filtered closure for intrinsic fibrations at \(W_\infty\).
thm:xv-intrinsic-capture|r|Thomason trivial fibrations suffice uniformly for all localizers. The set of outputs on bounded relative diagrams generates a common sublocalizer.
thm:xv-intrinsic-small|o|For \(P_W\), small lifting generation is equivalent to \(W_1\subseteq W\). For equality with \(W\) itself the threshold is \(W_0\subseteq W\).
thm:xv-intrinsic-recovery|o|The cylinder recovers \(W\) from \(L_W\). Right lifting against the ordinary couniversal maps forces a \(1\)-type. Completion gives the converse for replacement, and the single sphere detects \(W_1\subseteq W\).
lem:xv-intrinsic-cones|o|An old cone makes the attaching map nullhomotopic after every change of source. A second vertex thus detects exactly the vanishing of the indicated groups of homomorphisms.
thm:xv-intrinsic-vp|o|One finitely presentable arrow detects failure of a solution set for each of \(P,L,W\), even after the two stated restrictions. Universal accessibility is equivalent to Vopěnka’s principle.
cor:xv-intrinsic-vp-right|o|One finitely presentable cone projection suffices for \(Q,U\). Existing colimits of \(Q\) are ambient, which is enough and does not assert that all filtered colimits exist there.
cor:xv-intrinsic-inclusion|o|One finite weak functor suffices for the inclusion of \(W_\infty\) in a left class. The equality assertion fails since the induced functor of groupoids need only be full and essentially surjective.
cor:xv-proper|k|The first factorization and the intrinsic test give couniversality of the weak monomorphisms. The right properness condition uses the map with original base.
ce:xv-proper-vertical|r|An empty pullback is a Kan fibration over a point. The map of this empty fibre to the opposite vertex fails the printed reverse test even in a proper model structure.
lem:xv-inverse-class|k|Preserving the colimit and all required suprema transports an adapted system. The cardinal estimate for the functor must be combined with a matching rank for the class.
cor:xv-elements-rank|r|An arrow in the category of elements is determined by a base arrow and an element at its target. Thus the given rank works as soon as it bounds the base.
prop:xv-pushout|r|Stringwise coproducts preserve pushouts and monomorphisms. Reverse edge detection is a separate excision statement and fails for the ordinary localizer.
cor:xv-presheaf-model|r|The two generated systems exist before the slice test is imposed. Weakness of the injectives gives the model axioms and left properness.
cor:xv-presheaf-properness|k|The empty category has terminal presheaf category. In the nonempty case the comparison passes to a slice over a representable and generation by aspherical projections gives the precise condition.
thm:xv-reverse-right|o|Reverse excision excludes a circle retract of a weak cofiber, which gives the lifting property of the universal cyclic covering. A mapping torus has a weak height map but its cyclic cover retracts onto a circle up to homotopy. The right adjoint carries this failure to every nonempty local test category.
prop:xv-weak-test|k|The counit comma category is the category of elements of the right adjoint on a terminal-ended slice. Apply absolute Theorem A, then use the triangles.
lem:xv-test-cylinder|k|Extend a classifier along a mono by composition. A section of each lifting map and a relative homotopy give weakness by the split rule.
thm:xv-local-test|r|On slices the weak test criterion applies to terminal projections. Pulling back the inclusion of the endpoints of a three-element chain at its middle object forces totality for the unrestricted assertion on a nonempty base.
prop:xv-four-tests|r|Adjoin a vertex or coordinate and extend the sieve along the old face. The other face restricts to the empty sieve. The ordinary squares require nine maps where the candidates have ten and eight.
lem:xv-weak-retract|k|A lift makes \(f\) a retract of \(p\), giving the asserted test without closure of the pre-couple. A split epimorphism disproves the erroneous last membership.
prop:xv-cylinder-test|r|The projection retracts the pushout of the attaching endpoint. Two out of three gives equivalence of their weakness. The second coproduct injection and the pushout of the boundary control the incoming map separately.
ce:xv-cylinder-fail|r|The pointed injection test gives a map of size seven to one. The pair product test gives a case with no factorization at all. Both tests pull back isomorphisms and satisfy the opposite composites clause. The earlier group and monoid examples are retained.
prop:xv-synthesis|r|The forward half and filtered closure give relative localization. Small generation supplies the model. Its two diagram structures compute the adjoints and its pointed models give the long sequences.
prop:xv-constants|r|The comparison between the two left extensions of constant objects is product with the opposite functor. The choice of one object of the shift recovers the unshifted Hom comparison.
ce:xv-constants|o|The degree-two sphere map passes the additional first homology test. The ordinary image of a particular map from a constant circle makes a degree-one homology isomorphism, which cannot be divisible by two.
thm:xv-constant-labels|o|A retract on morphisms between constants. The tests by cardinality of homology and by component count work independently. The conclusion is necessary and is not claimed sufficient for an arbitrary marking.
thm:xv-shift|r|The old test forces ordinary homotopy fibres to be aspherical for the class. The empty and loop fibres give the dichotomy. The diagram model in the shift supplies the locally constant equivalence.
ce:xv-shift|r|The rational bar complex contracts by averaging. The regular group action survives on components, and evaluation at a shift object excludes every constant extension.
ce:xv-constant-posets|o|A finite extension of the marking can obstruct fullness even on an ordinary nerve equivalence. The proof transfers the project torus obstruction of Chapter 13 to categories by a grading on integral first homology modulo two.
ce:xvi-base-change|o|Test integral cohomology only in the presence of two components, retaining a rational test everywhere. The proof checks the comma axiom by primitives.
cor:xvi-absolute-eight|r|Use the earlier dichotomy, with restriction of each test at the minimum before any relative comparison.
ce:xvi-transfer|o|Earlier records left objectwise transfer open. The pentagon was found on two current passes. The finite fork, extra copies and identity tests are in FIRST.md.
prop:xvi-perfect-colimits|r|A chosen point makes the fibre diagram live on its undercategory. Incoming and outgoing lift categories also use finite data. The path projection commutes with filtered colimits.
lem:xvi-bounded|r|Cocones and equality witnesses produce a filtered bounded subdiagram whose colimit embeds. The two alternating subsequences have the same colimit.
thm:xvi-fibre-size|o|At each stage choose one successful later fibre per point and then a common cocone. The separate sequence of intermediate fibres for any point computes its colimit fibre.
cor:xvi-perfect-size|r|The indices passing the test are unchanged by the perfect projection. Terminal maps are fixed up to isomorphism. The total class refutes the connected restriction without a further premise.
ce:xvi-graphs|o|All subdivided graph orders are cores. Vertex degrees distinguish them. The additional triangle leaves one extra element of the core.
thm:xvi-simple-localization|r|Ordered prisms identify contiguous maps after inversion. Subdivision and two split epimorphisms suffice. A lower copy of the marked ideal permits both auxiliary inclusions to use the same point.
thm:xvi-intersection|o|The C3 finite reflection construction replaces the dyadic proof in the text. Two statement-only same-model derivations, explicit finite comma categories, a rational homology detector and strict untwisting verify the obstruction. The inherited dyadic proof remains in the recovery records. No priority claim.
prop:xvi-span-exact|r|Use the Dwyer replacement pointwise, a common denominator for the coproduct and the double mapping cylinder. The earlier records already exclude a contrary example. This proof specifies the unshifted and shifted surjections and the integral under forward gluing.
prop:xvi-special|r|Cisinski gives the model-theoretic adjoints. A test on constants, followed by opposition, gives the relative axiom. The finite Brown variant uses the cylinder proof. The two size regimes agree with XIX when retaining the special hypotheses for the stronger case.
prop:xvi-presentations|r|Free cells in diagrams give small supports for representatives and their homotopies. Keep both directions of chosen equivalences at the vertices to present a whole coherent diagram.
lem:xvi-unbased|o|Unbased tests detect equivalences with presented source. A wedge retaining the source forces the basepoint action to fix the tested class.
thm:xvi-one-extension|o|An individual right extension exists precisely when the larger pointwise formula gives presented values, even if its proposed universal property concerns only ordinary Hom sets.
thm:xvi-cospan|o|For each relative localizer the point replaces the arrow in the size test. Representability on pointed cospans with equal legs alone gives the full strong derivator and small Hom sets in every shift.
cor:xvi-fixed|o|One fixed cospan of small groupoids tests the principle as the fundamental localizer varies. Only its middle group uses the bound in the graph argument of 13.30.
prop:xvi-reverse-sums|r|Derive identity addition and removal from the reverse condition alone. The shift operators require coproducts of objects only.
prop:xvi-span-double|r|The exact two-case calculation specializes the existing doubled action argument and reconstructs the component functor.
prop:c3-finite-group-intersection|o|The independently derived regular-pole construction extends the finite reflection obstruction to every nontrivial finite group; source inputs and blind-check scope remain separate. No priority claim.
thm:net-mixed|o|The initial and final vertex tests give the two mixed transporters. The simplex-boundary maximum functors defeat every fixed string-length bound. Earlier containments remain credited.
lem:net-epi|r|The diagonal and fold test for epimorphisms is used with the exact class of local targets; the comma comparison is a homotopy-colimit calculation. No arbitrary pullback stability is asserted.
thm:net-suspension|o|The strict factorization-lift suspension criterion answers the indexed stabilizer question. A complete C3 statement-only reproof supplies a comma and retract route; earlier incomplete checks remain accurately distinguished. No priority claim.
prop:net-empty|o|At the nonemptiness localizer the free retract detects exactly lifting prescribed splittings of identities. The criterion is not the vacuous suspension condition.
prop:viii-integration|r|Grothendieck gives the relative comma construction and adjunction data. The full Hom-groupoid proof supplies the omitted verification; its inherited project completion is credited.
thm:viii-change|r|Canonical strict base change is covered by Maltsiniotis after opposition. The combined statement retains the actual defining comparison and adds the verified iso-comma passage.
ce:viii-cell|o|The regular two-sheeted covering refutes only an independently specified cell on an underlying strict pullback. No unqualified source refutation is claimed.
thm:viii-degrees|o|The combined three-level factorization criterion is already in the supplied project commentary. The direct arbitrary-coefficient counit proof and its cofree necessity test are checked here.
cor:viii-hypotheses|k|Grothendieck states the two lift/asphericity sufficient conditions; the proof keeps their correct orientations and connectivity degrees.
ce:viii-sections|r|The unchanged-base sections test in the margin fails on the final-endpoint inclusion. Allowing changed bases restores the all-Hom test.
thm:viii-descent|k|The coherent strict-fibre constancy condition is Grothendieck's essential-image assertion. The proof uses left extension for smooth maps and right extension for proper maps.
prop:viii-pointed|o|The componentwise section and universal second-homotopy criteria are categorical reconstructions with Hurewicz and universal coefficients. A close topological analogue is credited to Polesello and Waschkies; no priority claim.
ce:viii-triangle|r|The inherited finite central-cocycle example refutes transport-only constancy and descent. A fresh statement-only derivation and independent finite controls confirm the exact witness.
prop:vii-raw-paths|r|The diagonal comparison is separated from strict endpoint fibres. Kan replacement repairs the path object. The source asks for this comparison and does not assert raw endpoint fibrancy.
prop:vii-sphere-degrees|r|The fixed four-object circle realizes every degree by longer words on the six-object sphere. The source bound is a conjectural proposal, not a purported established theorem.
ce:vii-restricted-sphere|o|The inherited finite sphere and face-order comparison separate strict test invariance from homotopy invariance. The union construction and prior AI contributions are explicitly credited.
thm:vii-subdivision|r|Kan subdivision and extension give finite factorization; the relative graph-switch proof supplies the whole-subposet natural-transformation comparison for arbitrary small targets. May proves the finite-poset-target surjectivity case.
thm:vii-cubes|r|Grothendieck proposes the actual categorical quotient grids with the lower bound. The full-boundary cone and actual canonical-map factorization repair the inherited AI comma error; relative carriers detect every homotopy class.
prop:bracket158-free|k|Grothendieck gives the pair presentation. A basis and splitting prove the finite, infinite and empty cases.
thm:bracket158-endpoints|k|Grothendieck proposes the exact square presentation; the two explicitly inverse maps prove it using Quillen groupoid completion.
thm:bracket158-kernel|k|The source triangle presentation is proved with arbitrary chosen common multiples, and the return condition kills its entire normal kernel.
prop:orbit158-ore|k|The source right-act conventions, endpoint condition and local common-source property are proved in their actual arrow directions.
thm:orbit158-pi1|r|The exact period quotient works for every monoid; cancellation and an Ore hypothesis are not used in the groupoid calculation.
lem:orbit158-filtered|o|The direct stage calculation proves filteredness of this particular telescope category before any periodicity assumption.
lem:orbit158-free-bar|k|The degreewise action-groupoid argument is the standard homotopy-quotient comparison, with the exact Dugger criteria cited.
thm:orbit158-circle|r|The source integer-quotient construction is strengthened to the full circle homotopy type under global or weakly initial aperiodicity.
prop:orbit158-uniform|r|The inherited period extension is proved with actual eventual stabilizers and separately checked after the first orbit seal.
cor:orbit158-endpoints|r|A return to the weakly initial orbit makes every pair mutually reachable and gives the full cyclic classifying-space type.
prop:orbit158-degree|r|The degree and nonzero group quotient are valid; the stronger cyclic universal-group identification separates monoid image from group image.
prop:orbit158-counterexample|r|The free cyclic monoid refutes only the retained preliminary inference from degree one to monoid surjectivity.
prop:orbit158-minimality|r|Minimality supplies both signs, while a return exists exactly when some power is minimal; its label may itself be chosen minimal.
thm:pl158-kernel|o|The inherited rational embedding construction is fully reconstructed and its incoming comma computes the entire two-slope kernel.
prop:ep158-minimal|k|The classical Baer--Levi and dual descriptions are proved with the required opposite composition and arbitrary infinite cardinality.
prop:ep158-auxiliary|k|The source auxiliary-factor assertion follows from full-sized fibre partitions and a reserved full-sized image complement.
rem:ep158-baerlevi|k|The checked human minimal-ideal classifications are identified with their original multiplication conventions.
cor:ep158-nonleft|r|The source non-left-cancellation example extends to both preferred variances, and right cancellation excludes cofilteredness.
lem:ep158-contraction|r|Strickland natural-transformation contraction is written in an abstract form that also contracts every ideal containing the designated map.
thm:ep158-contractible|r|The countable contraction recorded by Schwede extends to arbitrary infinite cardinality and all nonempty right ideals in the specified variances.
rem:ep158-strickland|k|Schwede Lemma 5.2 explicitly credits the countable injection-monoid proof to Neil Strickland.
prop:ep158-permutations|k|The source permutation argument is completed with two absorbed factors for surjections and at most four for opposite injections.
lem:ep158-cover|k|The standard nerve-cover comparison is proved directly by Quillen commas without a finite-cover restriction.
thm:ep158-realization|o|The inherited universal-realization result receives a simpler direct kernel-poset proof using a common point in the collapsed complements.
rem:ep158-realization-scope|r|The empty-realization boundary is explicit and the exact right PP comparison of Margolis, Saliola and Steinberg is distinguished from the construction.
cor:ep158-circle|r|Minimal noninvertible maps have aperiodic powers by right cancellation, so the separate orbit theorem gives the full circle type.
thm:component158-flat|r|The tuple-index proof answers the manuscript left-exactness question without its extra connectivity hypothesis and gives the exact finite-value criterion for all small limits.
thm:component158-transfer|r|The explicit triple category supplies the missing passage from representable components to arbitrary presheaves, with the precise connectedness, fundamental-group and weak-homotopy conclusions.
ce:component158-terminal|o|The ordered-injection input and explicit preorder retraction refute the questioned terminality lemma and its conditional cofilteredness consequences.
prop:subset158-fibration|k|The source construction is proved with the full-powerset and nonempty-powerset conventions distinguished, including the exact surjectivity condition.
prop:subset158-limits|k|The source inverse-image intersection and direct-image union formulas are proved, with the empty-intersection obstruction retained.
cor:subset158-subterminal|r|Two singleton labels give the exact obstruction and identify the nonempty construction with its support in the subterminal case.
prop:subset158-representables|r|The explicit representable-sum calculation proves faithfulness, gives the precise fullness criterion, and separates actual image arrows from ambient arrows.
ce:subset158-image|o|The two-label equalizer witnesses failure of closure of the full essential image; the mixed ambient arrow is not falsely represented as an image arrow.
prop:subset158-topos|r|The selected-summand limit comparison answers the preliminary topos question under local connectedness, without assuming that the component functor preserves products.
thm:subset158-fibre-limits|k|The fixed-shape form of the classical reindexing criterion is proved in both directions, including empty shape; the finite-limit precedent is credited to Bénabou as recorded by Streicher.
ce:subset158-fibre-limits|r|The five-object product counterexample and three-object terminal-object control identify exactly the hypothesis omitted from the general source lemma.
lem:finite158-core|k|The finite minimal-image permutation mechanism in the manuscript is expressed as the least right ideal, with its factorization through the universal group.
prop:finite158-zero|k|The finite right-Ore and trivial-universal-group theorem is proved with a right zero, without the uniqueness and two-sidedness already deleted by the author.
prop:finite158-rational|r|The torsion calculation and the stabilizers of every connected act of the group of order two refute the actual all-act rational weakening.
prop:finite158-endomorphism|r|The finite endomorphism argument replaces the author-rejected one-object equivalence by the checked bracket comparison and yields a natural contraction under simple connectivity of the weak-initial subcategory.
prop:finite158-category|k|The retained finite-category assertion follows at its exact weak-initial-open scope; the cancelled weak-terminal argument is not revived.
prop:min158-least|k|The manuscript least-orbit assertion follows from DCC and the common-right-suborbit argument; the equivariant image is proved onto at every target.
prop:min158-local|k|The source postcomposition local system is proved with finite fibres and mutual reachability retained. Quillen groupoid completion gives equal parallel transports and a coherent cone.
rem:min158-finiteness|r|A finite principal orbit suffices for leastness; finite minimal fibres suffice for bijective transport. These are the exact weakened assumptions used by the proof.
prop:min158-infinite-control|o|The identity adjoined to the opposite coinfinite-injection semigroup gives a simply connected DCC example with noninjective onto transport and no equalizers. The complete factorization proof is included.
lem:min158-double|r|The representable doubling fills the source passage from all connected-presheaf simple connectivity to commuting cospan squares, with a precise integral first-homology obstruction.
lem:min158-sieve|k|Finite connectedness and cospan squares give weak initial objects; their full sieve is tested by its characteristic presheaf.
thm:min158-finite|r|The finite-category criterion is proved from every required premise, and the missing nonempty connectedness hypothesis is explicit.
cor:min158-components|r|The correct componentwise equivalence includes empty and disconnected bases and restricts contractibility to connected nonempty presheaves.
thm:cofinal-principal-opens|k|Grothendieck's principal-support assertion with its common-predecessor hypothesis made explicit; a complete path proof preserves the full-subcategory convention.
prop:cofinal-canonical-cone|k|The explicit initial-cone pushout and the classical initial/discrete-opfibration factorization; the actual attaching category is the component action category.
thm:cofinal-two-copies|r|The specified two-copy model gives a suspension and retains the old classifying-space summand in a one-cone attachment, including the empty-overlap case.
thm:cofinal-two-cones|o|An explicit second source removes the old summand and proves the manuscript's constant-coefficient second-cohomology equality for every failed commuting span, with finiteness preserved.
cor:cofinal-two-cones-dual|o|The opposite construction proves the ordinary-initial version with its precise cospan variance.
prop:cofinal-terminal-cover|k|Grothendieck's tagged terminal-cone quotient and first-link argument give the actual support and nerve unions; formal diagram slots may coincide in the base.
prop:cofinal-presheaf-ancestors|k|Grothendieck's represented-element criterion is the pointwise fibre-product characterization of nonempty common predecessors, with noninitiality explicit.
prop:cofinal-double-square|k|Grothendieck's two-square test is equivalent to componentwise cofilteredness; equal target objects suffice, including all degeneracies and the empty category.
cor:cofinal-parallel-cone|k|Grothendieck's parallel-pair source calculation is the canonical covariant coequalizer collage and is ordinary final; its walking-pair control is not homotopy final.
prop:fg-computation|o|The standard homology and presentation algorithms and Adian undecidability input are assembled with an explicit effective triangulated mapping-cylinder and face-poset reduction. Inherited and current AI assembly, with no novelty claim; human theorem inputs retain exact credits.
thm:seven-morphism-spheres|o|Inherited FINMON classification independently proved with a full minimal-ideal and quotient-ring argument and a covered finite multiobject exclusion. Exact separate code audit and primary inputs are recorded; no historical novelty claim.
lem:finmoncat-cylinder|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
prop:finmoncat-cofiber|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
lem:finmoncat-collapse|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
prop:finmoncat-actual-pushout|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
prop:finmoncat-elements|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
prop:finmoncat-retract|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
thm:finmoncat-collage|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
thm:finmoncat-truncation|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
thm:finmoncat-framed|o|Inherited or newly articulated proof component and authored assembly; standard human inputs retain their limited exact credits. This is not a historical novelty claim.
thm:finmoncat-monoid|k|Known human-source assertion; the independently derived proof is credited separately, without a priority claim.
lem:finmon-rat-collapse|o|Inherited or newly articulated proof component and authored assembly; standard human inputs retain their limited exact credits. This is not a historical novelty claim.
lem:finmon-rat-normal-form|o|Inherited or newly articulated proof component and authored assembly; standard human inputs retain their limited exact credits. This is not a historical novelty claim.
lem:finmon-rat-common-quotient|o|Inherited or newly articulated proof component and authored assembly; standard human inputs retain their limited exact credits. This is not a historical novelty claim.
cor:finmon-rat-two-row|o|Inherited or newly articulated proof component and authored assembly; standard human inputs retain their limited exact credits. This is not a historical novelty claim.
lem:finmon-rat-projective-bases|o|Inherited or newly articulated proof component and authored assembly; standard human inputs retain their limited exact credits. This is not a historical novelty claim.
thm:finmon-eleven-projective|o|Inherited AI composite original; fresh statement-only derivation followed by source-exposed comparison; no historical novelty claim.
thm:finmon-product25|o|Inherited AI composite original; fresh statement-only derivation followed by source-exposed comparison; no historical novelty claim.
lem:finmon-cofiber-adjunction|o|Inherited AI composite original or explicit refinement; independent first then exposed comparison; no historical priority claim.
thm:finmon-common-cofiber|k|Exact human Theorem A/B; no AI authorship of the assertion claimed.
thm:finmon-finite-cofiber|k|Exact human Theorem A/B; no AI authorship of the assertion claimed.
lem:finmon-explicit-reduced-fillings|o|Inherited AI composite original or explicit refinement; independent first then exposed comparison; no historical priority claim.
lem:finmon-discrete-rectifier|o|Inherited AI composite original or explicit refinement; independent first then exposed comparison; no historical priority claim.
thm:finmon-strict-zigzag|o|Inherited AI composite original or explicit refinement; independent first then exposed comparison; no historical priority claim.
lem:finmonint-completed-coefficients|k|Composite of classical completed-spectrum and coefficient facts, with a fully printed application bridge; no historical novelty claim.
lem:finmonint-nilpotence|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
lem:finmonint-cyclic-detection|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
lem:finmonint-character-pullback|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
thm:finmonint-band22|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
lem:finmonint-normal-form|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
lem:finmonint-common-quotient|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
lem:finmonint-parity|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
lem:finmonint-quotient-restriction|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
thm:finmonint-mixed-products|o|Authored proof component or inherited AI composite assertion; classical factors are separately credited. This code asserts provenance, not historical novelty.
"""

def read(path):
    return list(csv.DictReader(path.open(), delimiter='\t'))

def main():
    decisions = {}
    for line in DECISIONS.strip().split('\n'):
        label, origin, scope = line.split('|', 2)
        assert label not in decisions
        decisions[label] = (dict(k='known', r='refining a known result', o='ours')[origin], scope)
    inventory = read(B / 'INVENTORY.tsv')
    printed = [r for r in inventory if r['source'] not in ('index', 'idea')
               and r['printed_label'] != 'not printed' and r['status']]
    labels = {r['printed_label'] for r in printed}
    assert labels == set(decisions), {'unreviewed': sorted(labels-set(decisions)),
                                     'obsolete': sorted(set(decisions)-labels)}
    events = read(B / 'CHECK_EVENTS.tsv')
    rows = []
    for result in printed:
        label = result['printed_label']
        ev = [e for e in events if e['statement_id'] == label]
        assert ev, label
        kinds = []
        for event in ev:
            kind = event['type'].replace('computation or formal certificate',
                'exact finite computation; no proof-assistant certificate')
            item = event['who'] + ': ' + kind + ' (' + event['date'] + ')'
            if item not in kinds:
                kinds.append(item)
        origin, scope = decisions[label]
        rows.append(dict(printed_label=label, printed_name=result['source_title'],
            origin=origin, origin_scope=scope,
            statement_faithfulness='Checked at the literal printed scope. ' + scope,
            formal_or_ai_check='; '.join(kinds) + '; no formal proof certificate recorded',
            human_expert_review='none recorded',
            review_records='CHECK_EVENTS.tsv and PROVENANCE.tsv, keyed by this printed label; ' + result['checks']))
    # The following questions have separate unnumbered treatments.
    open_row = next(r for r in inventory if r['source_id']=='E:DER_LOCALIZERS:B1')
    assert open_row['status'].startswith('open in this run')
    rows.append(dict(printed_label='par:proper-class-open-gate',
        printed_name='The proper-class interval inclusion beyond the proved detector and accessible cases',
        origin='ours',
        origin_scope='Inherited AI question, retained at its complete indexed five-hypothesis scope; no new-priority claim.',
        statement_faithfulness='Open at exactly the inclusion displayed in the paragraph. The set-sized factorization, detector case and non-generation example do not prove the unrestricted inclusion.',
        formal_or_ai_check='GPT-6 Astra (OpenAI), ChatGPT Pro mode: root and derivator_primary_sources checked the full indexed claim, available source comparisons and exact residual obstruction; no formal proof certificate.',
        human_expert_review='none recorded',
        review_records='records/proper_class_boundary/ROOT_REVIEW.md; INVENTORY.tsv original E:DER_LOCALIZERS:B1'))
    rows.append(dict(printed_label='par:unrestricted-finite-models',
        printed_name='Intrinsic classification of unbounded types admitting finite categorical or monoid models',
        origin='ours',origin_scope='G.17: inherited AI question; both numerical and Eilenberg–Mac Lane subquestions answered in subsequent supplied work.',
        statement_faithfulness='Open classification beyond proved criteria. Unbounded homology, not countability, is the unresolved monoid case.',
        formal_or_ai_check='GPT-6 Astra (OpenAI), ChatGPT Pro mode: root and separation, checked the exact remaining scope. No formal proof certificate.',
        human_expert_review='none recorded',review_records='records/finite20/COMPARISON.md; INVENTORY.tsv original E:CATHOT:G.17'))
    rows.append(dict(printed_label='sec:xvi-weak-open',
        printed_name='The remaining absolute adjoint tests and the model problem of XVI',
        origin='known', origin_scope='Grothendieck, XVI 7.1, Montpellier 157-4, pp. 97–98, scans 373–374. The question is his. The new reductions are separately keyed.',
        statement_faithfulness='The criterion for relative localizers is proved. Left open here are the bare weak adjoint and pointwise tests and the model question for a relative localizer passing the size test without an accessibility assumption.',
        formal_or_ai_check='GPT-6 Astra (OpenAI), ChatGPT Pro mode, coordinator, coherent37 and blind37. Source and proof comparisons, including the cospan and the fixed example. No formal certificate.',
        human_expert_review='none recorded',review_records='records/C2_XVI_SIZE/COMPARISON.md, records/C2_XVI_INTER/COMPARISON.md, B-03909 and B-04130'))
    p = B / 'STATEMENT_STATUS.tsv' 
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        w.writeheader(); w.writerows(rows)
    note = '''# Four independent status fields

STATEMENT_STATUS.tsv records origin, statement faithfulness, formal or AI
check, and human expert review separately for every numbered statement,
including the numbered editorial remark, and for the explicitly printed
proper-class, realization and XVI 7.1 questions. SOURCE_TIERS.tsv records access to human sources;
it is not used to infer origin. In particular a compound source tier can
accompany a refinement, and a known source theorem can have an AI check.

The origin decisions are individually written in code/build_statement_status.py.
“Ours” means the authored compound formulation, construction or application
consolidated in this run, including inherited AI work. It does not claim
priority or erase the human theorems used. PROVENANCE.tsv preserves those
credits and the earlier/current AI contributions separately. “Refining a known
result” includes a corrected scope or explicit obstruction to a manuscript
claim, as specified in the individual row.

The faithfulness field reports the scope checked in the actual mathematical
review. It is not certified by the origin or source-access field. The check
field names the model, workers, kinds and actual dates from CHECK_EVENTS.tsv.
Finite exact calculations are identified as computations, not proof-assistant
certificates. Every human expert-review field says “none recorded”. This
registry adds no mathematical admission and counts as no progress movement.
'''
    (B / 'records/STATEMENT_STATUS_METHOD.md').write_text(note)
    print(json.dumps({'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'numbered_statements': len(printed), 'open_paragraphs': 3,
        'origins': {x: sum(r['origin']==x for r in rows) for x in ('known','refining a known result','ours')},
        'human_reviews_recorded': 0, 'inventory_mutated': False}, indent=2))

if __name__ == '__main__':
    main()
