# Supports manuscript: theorem and proof reconstruction

## Reading, versions, and status conventions

The entire supplied manuscript `source/volumes/VOL_IV_A_STRATIFIED/papers/supports/VOL_IV_A_STRATIFIED_supports.tex` was read in six bounded batches, after all primary pages of cotes 156-5, 156-8, and 156-9 had been read in French and paired English. The supplied manuscript is dated 3 December 2026. Its posted identifier, verified on 4 December 2026, is Hexagon **2612.00411v1**, *Jenča's conjecture on interval orthogonality and Grothendieck's support lattices*. The supplied proof text remains the source of the reading below. The parent agent is responsible for matching the posted version used in the final bibliography.

All supplied reports concerning supports were also read: `REFEREE_supports.md`, `SUPPLEMENT_referee_correspondence.md`, the concordance referee and revision records, both blind correspondence/forms records, `forms_blind_supports_from_strata.md`, and the forms report, literature table, and reading-breadth statement. Duplicate report copies were identified as duplicates. An internal blind-review file explicitly says that its reader had not completed the chain-finite proof; that statement is not counted as independent verification. The separate strata report does supply an independent reading of the puncture and chain-finite arguments. These are project review records, not evidence of publication after journal refereeing.

The recovered SA21 source was read completely for `parts/supports/supports.tex` and `parts/supports/supports_transfer.tex`, together with the relevant axioms and interval-model files. The exact proofs of the two owned anchors, SA21-B-C4-false and SA21-B-M3, were read after primary reading. The 2026 Hua source was read in its entirety for the assigned 156-5/8/9 passages. Classical and current literature checks, including explicit coverage limits, are recorded in `FIELD_forms_classical_current.md`.

“Proved” below means that a proof is present and was followed in this run. It is not a journal-referee designation and does not mean every cited classical theorem was reproved from first principles. Dependence on a classical result is specified. New candidate findings made during this reading are kept in separate files; none is silently attributed to the posted paper.

## 1. The underlying operations and the two interval models

Let `E` carry a symmetric irreflexive relation `⊥`. For `A⊆E`, its polar consists of the elements orthogonal to every element of `A`; write `cl(A)=A⊥⊥`. The identities `A⊆A⊥⊥`, `A⊥⊥⊥=A⊥`, and antitonicity of polar show that the fixed sets of `cl` form a complete ortholattice. Meets are intersections, joins are closures of unions, and complement is polar. Irreflexivity makes the bottom empty. This also handles the empty orthoset, whose support lattice has one element.

Orthomodularity is an additional condition. For closed `A⊆B`, it requires `B=A∨(B∩A⊥)`. A basis of a closed set is a maximal pairwise orthogonal subset. The Dacey criterion equates orthomodularity with generation of every closed set by every one of its bases. Recovered SA21-A03 gives the proof: extend orthogonal families by Zorn's lemma; a failure of generation yields a strict closed inclusion with no new orthogonal generator, and the orthomodular identity forces a contradiction in the converse direction. Jenča (2023), arXiv v1 Theorem 3.3, is the classical locator. This criterion applies to bases in closed subsets, not merely maximal cliques of the whole graph.

There are two distinct positional orthosets. `Q(P)` consists of pairs `[a,b]` with `a<b` in a poset `P`; `[a,b]⊥[c,d]` means `b≤c` or `d≤a`. Grothendieck's `M(L)` also has a point symbol `p_x` for each `x∈L`, and an interval symbol `i_ab` for each strict pair `a<b`. Distinct point symbols are orthogonal exactly when their labels compare. A point is orthogonal to an interval when it is on or beyond one of its endpoints. Two intervals are orthogonal when their endpoint order separates them. Thus intervals sharing an endpoint can be orthogonal while an interior point is not orthogonal to its containing interval.

The complete ortholattice of supports of `M(L)` is denoted `Σ(L)`. In the primary text, incidence, full refinement, open refinement, primitive internal disjointness, and whole-figure disjointness are additional structures. They must not be reconstructed from this one relation without hypotheses. The eight-stratum example below shows that changing which disjointness defines a polar changes the support calculus.

## 2. Split orders and the MacNeille completion — Theorem 1.3

**Statement and locator.** For every poset `L`, replace each point `x` by adjacent copies `x⁻<x⁺`; both copies of `x` precede both copies of `y` when `x<y`. Denote this order by `S(L)`. Restriction to the quotients `[x⁻,x⁺]` and `[a⁺,b⁻]` gives a complete ortholattice isomorphism from the logic of `Q(S(L))` to `Σ(L)`. For every bounded poset `P`, the logic of `Q(P)` is the MacNeille completion of the Kalmbach orthoposet `K(P)`. Manuscript Theorem 1.3, label `thm-forms-completion`, proof in Section 3, lines 76–82. Split-order antecedent: SA21-A26, Theorem 1.28, `supports_transfer.tex`.

**Proof reconstruction.** Embed point symbols as the short quotients inside a doubled point and interval symbols as the quotients between the upper copy of the lower endpoint and lower copy of the upper endpoint. The positional orthogonality formulas agree exactly. Every proper quotient of `S(L)` decomposes into between one and three of these distinguished pieces: an optional first short quotient, an optional middle interval quotient, and an optional final short quotient. The pieces touch consecutively. A test quotient is orthogonal to the whole quotient if and only if it is orthogonal to every piece. A possible reversal from “to the left” to “to the right” at an internal joining point would force the proper test quotient to collapse, so no extra case appears.

For a closed set `B` of distinguished pieces, define its extension to be all quotients whose distinguished pieces belong to `B`. The preceding test equivalence shows that extension commutes with polar. Its trace is `B`, and every polar-closed set upstairs is recovered from its trace. Hence trace and extension are inverse complete ortholattice maps. This is stronger than merely embedding the displayed symbols; it proves that the omitted quotients carry no extra closed-set information.

For the completion claim, a member of `K(P)` is a finite even endpoint list, regarded as finitely many disjoint blocks `[a_j,b_j]` with strict gaps between successive blocks. Send it to all proper quotients contained in one of those blocks. Its polar is described by the complementary gaps, including the end gaps at the global bottom and top. Thus the image is closed and the map respects complement. Each block itself detects containment in another list, so the map reflects order. Every closed family of quotients is the join of the singleton-block images of its members. Taking complements gives meet density. An order embedding that is both join dense and meet dense into a complete lattice identifies that lattice with the MacNeille completion.

**Hypotheses and example.** The split comparison needs no bounds, finiteness, lattice operations, or density. The `K(P)` comparison uses global bounds to express complementary end gaps. In a three-point chain `a<b<c`, `[a⁻,c⁺]` decomposes as the initial point piece, the middle interval `i_ac`, and the final point piece. Its orthogonal tests are exactly those shared by those three pieces. A finite even chain with endpoints `a<b<c<d` represents the two blocks `[a,b]` and `[c,d]`; its complement is read off from the gaps after adjoining the two global endpoints.

**Standing.** Proved, with the classical Kalmbach construction stated explicitly. The theorem extends Jenča's finite-lattice Theorem 5.2. Jenča's Theorem 5.3 embeds the completion of `P` into the quotient logic; it is not the same assertion about completing `K(P)`.

## 3. Removing a densely approximable point — Lemma 3.1 and Theorem 1.1

**Deletion lemma.** Let `m∈V`. Assume that whenever `m<b`, the open interval `(m,b)` is nonempty and has infimum `m` in `V`, and dually every `(a,m)` is nonempty with supremum `m`. Deleting `m` induces an isomorphism of proper-quotient support lattices. Manuscript Lemma 3.1, label `lem-forms-delete`, lines 90–95.

Replace `[m,b]` by all `[z,b]` with `m<z<b`. A test `[u,v]` is orthogonal to all replacements precisely when either `b≤u`, or `v≤z` for every intervening `z`. The infimum hypothesis makes the second alternative equivalent to `v≤m`, exactly the original test. The opposite endpoint uses the supremum hypothesis. Unaffected quotients replace themselves. As in the split proof, extension by all replacement pieces commutes with polar and is inverse to trace. Density alone is insufficient: the relevant infimum and supremum must be the deleted point in the ambient order.

**Punctured-grid theorem.** Put `D={0}∪{±1/n:n≥1}` and remove `(0,0)` from the product order `D²`. The resulting `P` is countable, bounded, and not a lattice. Its proper-quotient logic is isomorphic to that of `D²`, and both are orthomodular. Its full point-and-interval logic `Σ(P)` is orthomodular as well. This is manuscript Theorem 1.1, label `thm-forms-puncture`, with proof at lines 97–103.

The two points `(-1,0)` and `(0,-1)` have common upper bounds. Any least upper bound would lie below every `(1/n,0)` and every `(0,1/n)`, forcing it to be the removed origin. The old extreme points survive. The closed ordered subset `D` of `[-1,1]` is complete, hence so is `D²`. For a point above the origin, at least one coordinate is positive; approaching zero along that coordinate gives points in the required open interval with infimum the origin. Negative coordinates give the dual argument. The deletion lemma therefore preserves the quotient logic.

To include the point symbols, use a second ambient order `B`: double every point of `D²` except the origin, whose fibre remains a singleton. This order is complete. For a supremum, first take the supremum of base points. If that base is attained by inputs, choose the largest fibre copy appearing; if it is not attained, choose the lowest copy at that base. Infima are dual. The singleton origin still meets the deletion lemma's approximation hypotheses. Deleting it leaves exactly `S(P)`. The split comparison then transfers orthomodularity to `Σ(P)`.

The remaining input is Harding's completion criterion for a complete lattice, explained next. Thus the proof does not infer that every deletion of a point preserves orthomodularity, nor that all dense suborders do. This example verifies Jenča's Conjecture 1 in arXiv v1. The finite bounded theorem makes countable cardinality minimal among infinite examples. The underlying order is not chain finite, so this does not conflict with Theorem 1.2.

## 4. Infinite bounded lattices — Corollary 1.4

For a bounded lattice `L`, apply Harding (1991), Proposition 2.1, to `P=S(L)`. Its MacNeille completion is orthomodular exactly when every proper inclusion `∅≠A⊊B` of intersections of closed intervals in `P` contains a proper quotient `[u,v]⊆B` with `u` an upper bound of `A` or `v` a lower bound of `A`. This is manuscript Corollary 1.4, label `cor-forms-harding`; proof at lines 84–88. The split order of a lattice is again a lattice, so the classical criterion applies.

If `L` is complete, so is `S(L)`: unattained base suprema use the lower copy, while attained maxima use the highest copy present. Intersections of closed intervals have their endpoint extrema, and a point of `B\A` gives the required nontrivial interval on one side of `A`. Therefore `Σ(L)` is orthomodular for every complete lattice. Completeness is sufficient, not necessary.

The countable distributive lattice `T×{0,1}`, with `T=ω+ω*`, fails the criterion. A whole horizontal row is an intersection of closed intervals in the split lattice, and is properly contained in the larger intersection using both rows. It has no upper bound within the larger intersection, while its only lower bound cannot serve as the upper endpoint of a proper quotient there. This is a geometric reason for failure, not merely a computer check of an infinite structure.

The source record distinguishes the imported Harding theorem, whose proof was read and critical pages visually checked, from the elementary verification of its hypotheses here. The exact criterion for arbitrary infinite unbounded orders remains outside this corollary.

## 5. Chain-finite classification — Lemma 4.1 and Theorem 1.2

An order is **chain finite** here when every chain is finite. It may have infinitely many elements and unbounded finite heights. A **conditional lattice** means that each pair with at least one common upper bound has a join, and each pair with at least one common lower bound has a meet. It does not impose global extrema or operations on unbounded pairs.

**Positive direction.** Lemma 4.1, label `lem-forms-trace`, proves that the proper-quotient logic of every chain-finite conditional lattice is orthomodular. Adjoin a bottom and a top to obtain a bounded lattice `H`. Closed sets downstairs are traces of closed sets upstairs: any original separating test remains available after adjoining the endpoints. Every quotient in a closed set upstairs lies in a maximal quotient, since otherwise a strictly ascending containment chain would produce an infinite chain of endpoints. Distinct maximal quotient blocks must be strictly separated. If two overlap in order or are incomparable in position, their lattice hull belongs to the closed set and contradicts maximality; touching blocks likewise merge. The list of blocks must be finite, because infinitely many strictly separated nonempty blocks yield an infinite endpoint chain.

After taking trace downstairs, a block may remain bounded, lose one endpoint and become a ray, or lose both and become all of the relevant order. A basis inside each traced block is finite: its separated proper intervals contribute an endpoint chain. Its successive members must touch, and any missing end must be an actual extremum of the traced block. Otherwise an additional proper quotient can be inserted. Hence that basis has the same polar as the entire traced block. Combining the finitely many blocks proves that every basis of every closed set generates it. The Dacey criterion gives orthomodularity.

The original recovered SA21-A27a proves the finite conditional-lattice version. The supplied volume enlarges the scope to every chain-finite order. Each use of finiteness above is finiteness of a chain or of a separated block list, not finiteness of the entire ground set. This distinction is the main point of the extension.

**Negative direction.** Suppose a chain-finite `L` has an upper-bounded pair without a join. Let `U` be its common upper bounds and let `I` be the set of lower bounds of `U`. Since `I` has no greatest element, chain finiteness gives distinct maximal elements `a,b` in `I`. Choose a minimal `m≤a`; lack of a greatest element ensures the needed distinct witness can be selected. In the split order, the quotient block between `m⁻` and `a⁺` is a maximal orthogonal family in a suitable closed set associated with `I`, but it does not generate that set. A quotient starting at `a⁺` and ending at a split upper bound is orthogonal to this basis while failing to be orthogonal to the vertical point quotient at `b`. This violates the Dacey criterion. The argument for a missing meet reverses the order. The exact cut construction and endpoint inequalities are at manuscript lines 129–135 and recovered SA21-A27, Theorem 1.30.

By the split comparison, the positive direction for `S(L)` and this negative direction prove Theorem 1.2: for chain-finite `L`, `Σ(L)` is orthomodular exactly when `L` is a conditional lattice. A bounded finite poset therefore gives an orthomodular full support logic exactly when it is a lattice. In contrast, the proper-quotient logic of a height-two order can collapse to two elements and miss an obstruction that the point symbols reveal.

**Worked obstruction.** Let `a,b` be incomparable minima and `c,d` incomparable maxima, with both minima below both maxima. The four proper intervals have no orthogonality, so their closed-set lattice has only bottom and top. Adding the four point symbols gives eight strata and twenty supports. In that support lattice, the closed set `{p_a}` is properly contained in `{p_a,p_b}`, but the orthogonal difference is empty. This is manuscript Example 4.3, label `ex-forms-square`, and recovered SA21-A07. It establishes both the importance of the point symbols and the difference between good support calculus on individual figures and global orthomodularity.

## 6. Completeness of the finite-chain Kalmbach construction — Corollary 4.2

For a bounded lattice `L`, `K(L)` is complete exactly when every chain of `L` is finite. Manuscript Corollary 4.2, label `cor-forms-kcomplete`, lines 120–127.

In the positive direction, the preceding block argument expresses every closed quotient set by finitely many strictly separated blocks, so every element of the MacNeille completion already belongs to `K(L)`. In the negative direction, an infinite chain contains a strictly monotone sequence after choosing its direction. Select alternating disjoint proper intervals from that sequence. Their support join cannot be represented by finitely many blocks: a finite list covering infinitely many selected intervals must also cover an intervening test interval that remains outside the closure. Thus the completion has an element outside the image of `K(L)`.

This corrects the overly narrow finite-size sentence on page 97 of Harding (1991). It does not create the positive chain-finite result from nothing: Harding–Kornell (2024), Proposition 3.13, identifies a larger endpoint-sequence construction `K*` with the MacNeille completion, and in the chain-finite case `K*=K`. The book should explain this attribution and use the infinite height-two lattice as the short computation distinguishing the two conditions.

## 7. Principal blocks with possibly infinite bases — Proposition 4.4

For every lattice `P`, each principal quotient block is closed, and every maximal orthogonal family in it generates it. This is manuscript Proposition 4.4, label `prop-forms-block`, lines 152–161. No global bounds, chain finiteness, or finiteness of the basis is assumed.

For the closedness claim, a quotient escaping a block `[a,b]` can be separated by a proper test formed using `r∧a` or `b∨s`, according to the failing endpoint inequality. For generation, take any basis `B` of the block. A quotient orthogonal to every member of `B` cannot leave a nonzero gap inside the block: a test in such a gap could be inserted into `B`, contradicting maximality. If all basis elements are on one side of the test, lattice endpoint operations provide the same contradiction unless the test is outside the block. Thus `B` and the block have the same polar.

The source's counterexample to dropping lattice operations is a bounded nonlattice with a chain `0<1<2<…`, incomparable upper bounds `b,c`, and a new top. The consecutive quotients `[n,n+1]` form a maximal family in the block below `b`. The quotient `[c,top]` is orthogonal to that family but not to the whole block. This demonstrates the exact missing endpoint operation. It also separates the false unrestricted poset formulation of Jenča's Lemma 4.6 from the valid arbitrary-lattice repair.

## 8. Local Boolean calculus for finite interval figures — Proposition 5.1

Let `F` be a finite positional prefigure in `M(L)`: its distinct members are pairwise orthogonal. Then `A↦cl(A)` embeds the powerset of `F` as a Boolean algebra below `cl(F)`, with relative complement given by the support of `F\A`. This is manuscript Proposition 5.1, label `prop-forms-flags`, lines 167–178; recovered SA21-A09, Theorem 1.10. Incidence closure is not necessary for this assertion, so it applies in particular to full interval figures.

Place the finitely many endpoints into their positional order and insert the corresponding alternating point/interval flag. For any test symbol, the members of that flag that are not orthogonal to it occur consecutively. If two tests have disjoint nonorthogonality traces on `F`, an endpoint separating those traces makes the two tests orthogonal. This two-neighborhood property implies that the closures of complementary subfamilies are relative complements and that intersection of supports agrees with intersection of subfamilies. The nonempty singleton supports make the map injective.

Recovered SA21-A08 and A16 give the general graph-theoretic version: the appropriate two-neighborhood condition is precisely what this finite-clique support calculus needs. Requiring it for actual figures can be weaker than requiring the same calculus for every spatial figure. SA21-A17 proves that the universal spatial version is equivalent to orthomodularity. Hence the square example can satisfy every finite interval-figure calculation while failing the global Dacey condition.

**Infinite obstruction.** Adjoin points `a,b` to the rationals, with `a<q` exactly for `q≥0`, and `q<b` exactly for `q<0`; leave `a` and `b` incomparable. The infinite family of all rational point symbols is orthogonal and has empty polar. Split it at zero. The point `p_a` is orthogonal to one half, and `p_b` to the other, while `p_a` and `p_b` are not orthogonal. This destroys the complementary-closure identity. The finiteness of the flag is therefore a real hypothesis, not a convenience of notation. This is recovered SA21-A10 and the final example in the proposition's proof.

## 9. Primitive versus whole-figure disjointness — Example 5.2

The manuscript gives a completely specified eight-stratum model, label `ex-forms-openparts`, lines 180–199; recovered SA21-A24, Counterexample 1.26. There are seven loci `a,b,p,e,w,h,g` and one object `X`. The faces of `X` are `a,b`; its proper open locus is `p`. The point disjointness edges are `ab,ap,bp,ae,bw,pw,eh,hg,gw`, and primitive disjointness from `X` holds for `a,b,w`.

The older whole-principal-figure relation tests all faces. Under that derived relation, `X` has no orthogonal object, because its face incidences obstruct the primitive disjointness pairs. All point singleton supports remain distinct, but the support of `X` becomes the whole set of eight objects. The open shadow of `X`, however, contains only `p`. These two operations must not be interchanged.

There are eighteen closed subsets for the derived relation. For the figure `F={a,b,X}`, the claimed relative-complement identity fails: `S_F∩S_a⊥={b,p,e}`, whereas `S_{b,X}={b,p}`. The meet identity fails too: `S_{a,X}∩S_{a,b}={a,w}`, whereas `S_a={a}`. Both inequalities can be checked directly from the displayed adjacency lists; the model is not a vague reference to “a nonorthomodular example.”

The general lesson is scoped. This example refutes the older theorem under its older polarity. It does not refute Proposition 5.1, which uses the positional primitive relation, or prove that every later support axiom fails. The later four-object subdivision candidate recorded separately is a different model and a different issue.

## 10. Figure configurations and the missing primality — Proposition 6.1

Suppose a figure poset has zero and all bounded joins. Each figure has finitely many nonzero completely join-irreducible subfigures that generate it, and finite pairwise compatibility of strata ensures a common upper figure. Deployment sends a figure to the lower set of its irreducible constituents. It identifies figures with finite compatible lower configurations precisely when every principal ideal is distributive. Manuscript Proposition 6.1, label `prop-forms-events`, lines 205–212; repaired antecedent SA21-B-prime-representation, Theorem 2.2.

A finite principal ideal that is distributive has join-prime irreducibles. Thus an irreducible below a bounded join belongs below one summand. Deployment consequently turns joins into unions. A finite compatible lower configuration can be joined; primality ensures that taking that join introduces no new irreducible. Conversely, if figures are exactly compatible lower sets, every principal ideal is a lattice of lower subsets of a finite poset and is distributive. The exact missing implication is “irreducible implies prime”; irreducibility defined by equality with a join does not supply it in a nondistributive lattice.

The six-element obstruction has `0<d<a,b,c<1`, with `a,b,c` incomparable and all nonzero strata declared compatible. The lower compatible set `{d,a,b}` is not the deployment of a figure: the join of `a,b` is `1`, whose deployment also contains `c`. The five-element diamond supplies the same core defect and is the direct counterexample at the primary claims in 156-8/020–021 and 156-4/054–060.

The owned anchor `E:RESEARCH_SA21:SA21-B-M3`, Counterexample 2.3, is therefore **refuted** as an assertion of the original automatic representation; its counterexample proof is valid. The final book must state the repaired theorem with local distributivity or bounded-join primality. Winskel's event-structure terminology can help explain compatibility and lower configurations, but the primary proof cannot be repaired by terminology alone.

## 11. Oriented cells require spherical lower intervals — Proposition 6.2

Let a face poset have finite principal ideals and signed cover relations. It arises from an oriented regular CW complex with positive vertex orientations exactly under the stated local sphere and sign conditions: each strict lower interval has spherical order complex of the required dimension, the two routes through each rank-two interval have opposite sign products, and an edge's endpoint signs are opposite. Manuscript Proposition 6.2, label `prop-forms-cells`, lines 214–221.

The existence of a regular CW realization comes from Björner's CW-poset criterion: cone off the already realized spherical lower interval to attach each cell. Finite principal ideals make each attaching sphere finite, while the weak topology handles an infinite collection of cells. Given an orientation on the lower cells, the prescribed signs form a boundary cycle because the two contributions through every rank-two interval cancel. On a sphere, a cycle with all coefficients of magnitude one is a fundamental cycle up to its global sign; choose the cell orientation accordingly. The one-dimensional endpoint condition starts the induction.

The original Björner proof has now been independently read by this agent: Definition 2.1 and Proposition 3.1, with its complete rank-by-rank attaching proof, in the publisher's indexed original PDF. The exact source, reading scope, and separate signed orientation argument are recorded in `FIELD_forms_realization_current.md`. Direct PDF downloads failed, so that record does not claim a downloaded-PDF checksum. The proof does not claim that signed diamonds alone give spheres.

Example 6.3, label `ex-forms-torus`, supplies the obstruction: a triangulated torus with nine vertices, twenty-seven edges, and eighteen triangles has Euler characteristic zero. Adjoin a formal three-cell above it and assign incidence signs from the torus orientation. Every diamond cancels, but the proposed boundary is not a two-sphere, whose Euler characteristic is two. Thus local incidence equations do not imply regular-cell realization.

A separate primary warning concerns orientation lifts. Defining disjointness by inequality of oriented copies would make the two orientations of one cell disjoint, contrary to the intended geometry. The corrected relation compares the underlying unoriented cells.

## 12. Powerset supports and definable subdivisions — Remark 6.4 and Proposition 6.5

If each object has a nonempty shadow in a set `T`, disjointness is disjointness of shadows, and every singleton shadow occurs, then every support corresponds to a subset `Q⊆T`: it consists exactly of objects whose shadows lie in `Q`. The resulting support lattice is the full powerset `P(T)`. Singleton tests establish both directions. This is Remark 6.4, label `rem-forms-powerset`, lines 227–229. Even when all objects are definable, the complete support lattice need not consist only of definable subsets. The example prevents a false finiteness or tameness conclusion about all abstract supports.

Proposition 6.5, label `prop-forms-cellrefine`, concerns finite definable cell partitions with the frontier condition in an o-minimal expansion of a real closed field. The cells may be definably homeomorphic to open cubes without their closures being closed balls. A prescribed subdivision of a closed union of cells extends by retaining the cells outside that union. That extension is the coarsest one satisfying the requirement. Finitely many partitions on the same closed definable support have a common refinement.

For extension, the closed-union assumption prevents a retained outside cell from acquiring a forbidden interior frontier intersection; the new cells inside the prescribed closed part satisfy the frontier condition by hypothesis. Any competing refinement must already refine the retained outside cells and the prescribed inside cells, establishing the coarsest property. For common refinement, first bound the definable sets by a coordinatewise definable homeomorphism such as `t↦t/√(1+t²)`, then apply a simultaneous definable triangulation compatible with the finitely many cells and their frontier pieces. Pull the resulting partition back. The input is Coste's definable triangulation theorem, Theorem 4.4. The root reader reports completing its original proof at `OMINquatre.tex` 264–431, including the face-compatibility repair by conic extension; this agent's own check covers the volume's application, and the original-source proof record belongs to that reader.

A compact interval with finitely many marked points is the basic worked computation: collect all breakpoints and use their complementary open intervals plus singleton points. Infinitely many prescribed cuts may require infinitely many cells, so the finite-family hypothesis cannot be omitted. This concrete proposition is not a proof of every abstract workshop subdivision equivalence. In particular it is unaffected by the candidate counterexample to 156-9/139, whose missing locus-witness axiom is documented separately.

## 13. Saturated correspondences and complete join maps

The corrected correspondence construction in 156-9/089–100 uses closed fibres and closure-compatible direct image in both directions. It is not merely an orthogonality-preserving function. Recovered SA21-A22, Theorem 1.24, gives the exact equivalence with complete join-preserving maps between support ortholattices. The supplied manuscript restates and proves the needed version at the start of Section 7, lines 239–242.

For a join map `f:A→B`, its right adjoint is `f^r(b)=∨{a:f(a)≤b}`. Orthocomplements turn this into the conjugate map `f†=C_A f^r C_B`, which again preserves arbitrary joins. For orthoset presentations, the cograph records `x R y` when the support image of `x` is orthogonal to `y`; both rows and columns are polar closed. The ordinary graph of `f` is not that relation. The order on cographs reverses the pointwise order on join maps because polar reverses inclusion.

Composition is induced by composing join maps, or by taking appropriate closure after relational image. The identity relation uses singleton closures, which may contain more than one raw object. A raw orthogonality-preserving function need not descend: two nondisjoint objects may have the same support while their images in a discrete two-point orthoset have distinct supports. The closure condition, not just preservation of an edge relation, is what makes the operation well defined.

The full source proof was checked, including the adjunction and the polar translation. The elementary computation `f(P(X))` for a powerset domain is determined by the images of singletons; arbitrary joins become unions of those images. This leads to relations, but complementing the image of each singleton is not the same as complementing the image of a whole set. The two permutations of a two-point set give the small primary counterexample to that confusion.

## 14. The correspondence lattice is not generally an ortholattice — Proposition 7.1

Write `M_n` for the height-two lattice with `n` atoms. For `n,m≥3`, the complete lattice `Sup(M_n,M_m)` has

\[
nm+\frac{\max(n,m)!}{|n-m|!}
\]

atoms and `nm` coatoms. When `n,m` are even and at least four, choose orthocomplement pairings of their atoms. The OR-product orthoset has

\[
2+n+m+2nm+2\binom n2\binom m2
\]

closed subsets. For `n=m=4`, the first lattice has 234 elements, forty atoms, and sixteen coatoms, while the product orthoset has 114 supports. This is manuscript Proposition 7.1, label `prop-forms-corresp`, lines 243–261.

**Classification of maps.** A join map is determined by the images `x_i` of the source atoms and the image `t` of top, subject to `x_i∨x_j=t` for all distinct `i,j`. If `t=0`, the map is zero. If `t` is an atom, all `x_i` equal it except possibly one zero. The minimal nonzero maps in this case have one zero, giving `nm` atoms. If `t=1` and one `x_i=0`, every other image is top; such a map dominates one of the preceding atomic maps and is not a new atom. If no image is zero, the images below top form an injection from a subset of source atoms into target atoms. The minimal maps arise from maximal such matchings, giving `max(n,m)!/|n-m|!`. The assumption of at least three source and target atoms prevents an overlooked smaller atomic map in this classification. A coatom is obtained by lowering precisely one top-valued atomic image to a target atom, giving `nm`.

An orthocomplementation would pair atoms bijectively with coatoms. The unequal counts therefore rule out any orthocomplementation of the map lattice, regardless of which involution one tries to define. This is stronger than finding one formula that fails.

**Product calculation.** In the OR-product orthoset, a point polar is the union of a specified row and a specified column, after applying the atom-complement pairings. Intersections of crosses give the full set, the empty set, crosses, rows, columns, singletons, and the two opposite-corner choices of each rectangle. Counting these disjoint types gives the displayed formula. A three-point partial permutation has closed rows and columns but is not polar closed, so closed-fibre relations and supports of the OR-product are distinct even before counting.

**Attribution and standing.** The full rectangular atom/coatom argument and finite product classification were followed in the supplied proof. The total `234` in the equal-factor case is already Pinzón et al. (2022), Theorem 1; its complete four-family proof was read. Ischi (2010), Theorem 4.9, gives the earlier qualitative obstruction under exact weak-tensor-product hypotheses, also checked. The chapter should use the finite counts to explain the distinction, while attributing the existing general theory and the earlier equal-factor enumeration.

## 15. Restricted spans — Corollary 7.2

Not every complete join map can be written `h†g` with both `g` and `h` preserving orthocomplement and arbitrary joins, even if an arbitrary complete ortholattice is allowed as middle object. Manuscript Corollary 7.2, label `cor-forms-span`, lines 264–267.

Use a map `f:M_4→M_4` whose top image is one target atom and whose four source-atom images consist of that atom three times and zero once. It preserves joins, but `f(1)≠1`. Suppose `f=h†g` with `g,h:M_4→K` of the stipulated kind. For nontrivial `K`, such an `h` cannot kill a nonzero element. If it killed one source atom, its complement would map to top; the two remaining mutually complementary atoms would also have to map to top by the joins with the killed atom, contradicting preservation of their zero meet. Hence `h^r(0)=0` and `h†(1)=1`. Also `g(1)=1`, so `(h†g)(1)=1`, a contradiction. A trivial `K` gives only the zero composite and also cannot realize `f`.

The restriction on both legs is essential. The statement does not prohibit factorizations by more general saturated correspondences, nor prove that every possible category of spans fails. The final assertion that a map and its dagger both preserving complement must be inverse isomorphisms follows from the two adjunction inequalities after converting them through complement. This matches the corrected primary result at 156-9/108 and Hua's scoped proof.

## 16. The two owned anchors beyond the volume's main theorems

### SA21-B-C4-false: components of elementary figures

The exact recovered proof is in `parts/axioms/axioms.tex`, with the component calculation immediately preceding Corollary 3.2, label `SA21-B-C4-false` (the supplied inventory gives PDF page 37). Its source claim is the connectedness assertion in 156-5/013–015. The assertion is refuted.

The singleton family `{L}` is isolated among elementary figures: a larger compatible elementary figure cannot add a stratum without making the top residual empty, and a proper nonempty elementary subfigure cannot delete the only stratum. For each point `p`, the figure `{L\{p}}` forms a two-vertex component with `{L\{p},L}`. When `|L|≥3`, all remaining elementary figures form one component. The bridging construction uses two unused points: one provides a new point stratum, and the other keeps the residual of the new top nonempty. Using only one unused point empties that residual and is the precise error in the original attempted connection. When `|L|=2`, the component sizes are one, two, and two. The full component classification was followed in the recovered proof; Hua proves the simpler isolated-vertex counterexample and explicitly does not supply the whole classification.

### SA21-B-M3: irreducibility does not give a prime atlas

This is the counterexample explained in Section 10. In the five-element diamond, the nonzero irreducibles are the three atoms; a pair has join top, so its deployment acquires the third atom. The literal earlier atlas and strong Mag axioms can hold while the desired configuration representation fails. The original general statement is refuted; bounded-join primality repairs it. The counterexample does not depend on the later weakening of Mag4. Separately, that weakening permits objects below a common upper object that are not internally disjoint, so it must also be tracked as a distinct change of hypotheses.

## 17. Further source results needed for the eventual forms exposition

The recovered supports chapter contains additional checked results not promoted to main theorems in the supplied volume. They remain relevant because the primary pages develop these ideas.

| Source result | Exact role and proof mechanism | Scope to retain |
|---|---|---|
| SA21-A04, Theorem 1.4 | Booleanity is equivalent to intersection of the supports of every nonorthogonal pair; use atoms/closures and the ortholattice distributivity criterion. | General orthosets, not only interval models. |
| SA21-A06, Theorem 1.7 | Gives the Dacey test for interval data and the active-core chain criterion for Booleanity. | An isolated point joins only the top support; it does not by itself obstruct Booleanity. |
| SA21-A11, Counterexample 1.12 | Reconstructs the primary ten-element ortholattice and a strict inclusion with zero orthogonal difference. | Distinct from the six-element hexagon and from the eight-stratum square. |
| SA21-A12, Proposition 1.13 | In the fully faithful intrinsic shadow situation, supports are regular opens of the Alexandrov topology. | Mere existence of a faithful external support does not supply full coverage. |
| SA21-A13, Theorem 1.14 | MagL2 lets loci detect all disjointness and transfers the support lattice to the locus graph. | Keep the exact locus-detection axiom; names alone are not sufficient. |
| SA21-A14 and A14a, Theorem 1.15 and Corollary 1.16 | A point closure is atomic precisely when proper containment of its orthogonality neighborhood cannot occur; interval loci are point symbols. | Distinguish an atom support from a singleton support and from injective deployment. |
| SA21-A15, Counterexample 1.17 | Nondisjoint loci may share one atom; a rational chain plus an isolated point separates Booleanity from faithfulness. | The corrected faithfulness equivalence includes distinct atom supports. |
| SA21-A18–A19, Counterexamples 1.20–1.21 | Six-element and five-cycle examples test Supp1 and the older axiom package. | State the actual relation and all checked older hypotheses; do not identify their names with later lists. |
| SA21-A20, Counterexample 1.22 | A normalized faithful external support can omit a point needed for full faithfulness. | Order embedding alone does not ensure the required separation witnesses. |
| SA21-A21, Theorem 1.23 | A spatios is a complete ortholattice; deleting the radical gives an irreflexive orthoset presentation. | The null element and universal-disjointness radical are not ordinary nonzero strata. |
| SA21-A23, Theorem 1.25 | Ordered deployment reconstructs a spatial workshop when the target category retains the typed order and residual conditions. | A weakened deployment target loses information and the converse fails. |
| SA21-A25, Proposition 1.27 | Finite cograph decompositions give orthomodular support lattices through products and horizontal sums. | Sufficiency is not necessity; the recorded Boolean comparability example contains an induced four-vertex path. |

The Boolean classification used above deserves its own explicit example. Every nonisolated point of `L` has singleton point support, by separating each different symbol with an adjacent positional test. Two incomparable nonisolated points therefore give distinct support atoms that meet in zero but are not orthogonal; this is impossible in a Boolean algebra. Conversely, when the nonisolated core is a chain, positional overlapping intervals have a common nonzero test quotient; the closed-set criterion then gives Booleanity. Isolated point symbols appear in no proper nonempty support except as forced by the top, so an antichain with at least one point has just two supports. The empty order has one.

## 18. Open questions and findings that must remain separate

The all-poset description is a complete polar construction, but the clean conditional-lattice classification currently recorded here has the chain-finite hypothesis. For arbitrary infinite bounded lattices, Harding's interval-intersection criterion applies after splitting; a comparably simple classification for all infinite unbounded orders is not supplied. Nor does an arbitrary orthoset's support lattice determine its incidence and refinement data.

The primary's flag-residual claim at 156-9/120–122 needs all adjacent Boolean splitting identities, not merely admissibility of the residual family. The ten-element example provides a zero residual while the relevant pair is not commensurable. This finding is recorded in the primary notes and is not introduced as a new theorem of the supplied supports volume.

The candidate four-object model for 156-9/138–139 is in `new_findings/1569_subdivision_countermodel.md`, with an exhaustive finite certificate. It satisfies the explicitly checked later strong Mag, locus, and common-Boolean-support conditions but separates maximal refinement and the locus test from equality of supports. It fails the earlier At13 witness condition from 156-6/084. The basic failure was already recorded as MP-SA21-123, whose older three-stratum model has not yet been recovered; our four-object proof is a new candidate presentation, not a claim of first discovery. It does not contradict the concrete definable-cell Proposition 6.5.

The separate Craig–Haviar Lemma 2.5 proof repair preserves the lemma and the later duality argument. It concerns a current published representation of general bounded ortholattices by compact topological digraphs. Those dual points and directed edges are different from the raw strata and symmetric orthogonality used here. Both constructions can be explained in the eventual workshop-morphisms section without identifying their categories.

## 19. Exposition plan and verification needed before POST

The natural conceptual order is: admissible set figures and their residuals; intrinsic workshop operations; the separate refinement and support relations; finite interval examples; polar completion and its local Boolean pieces; split orders and Kalmbach completion; classification and puncture; saturated correspondences and the finite non-ortholattice obstruction. Oriented cells and definable refinements belong where they answer the primary's realization and subdivision questions, with their classical dependencies stated.

Each theorem above has a concrete example or obstruction suitable for a worked calculation. The examples should be fully computed in the final exposition rather than mentioned by a nickname. The original Björner criterion has now been checked by this agent, and the root reader has completed the original Coste triangulation proof used for Proposition 6.5. Their precise provenance is distinguished above. A further current comparison with de Silva's finite least-carrier/cofibration framework is recorded in `FIELD_forms_realization_current.md`; it supplies an explicit modern fibre theorem for the homotopy passage without extending its hypotheses to arbitrary infinite figures.

No POST prose has been drafted here. This reconstruction and the candidate record tables are preparatory materials for the global outline and the first-section audit gate.
