# Independent audit of unit 008: affine groups and twisted coordinates

Auditor: `/root/read_rings`, GPT-6 Astra Pro, independent of writer `/root`.
Date: 2026-12-04 UTC; book edition date remains 2026-12-03.
File: `chapters/008_affine_torsors.tex`.
Initially reviewed SHA256: `a55d86615f6ae69791c281c8124e4fee933c1b39a80d1b70da0ea9d927f12262`.

## Decision

**Mathematics and record coverage: PASS. Expert reading: PASS. Newcomer reading: PASS.** The wording correction below and the writer-record locator repairs have been applied and accepted. Final frozen SHA256: `13b79a431c7695ef5818c8427288924cc3607c9edf49bb48bdc72e3004208c3c`. The freshly rendered changed page 3 was personally viewed; the final clean build and zero unchanged-normalizer matches are verified.

The sentence saying that a general morphism of extensions has the splitting conclusion “only when” its square is a pullback was corrected to say that the **pullback argument applies when** the square is a pullback. The displayed source square has the requisite isomorphism on kernels, and the chapter proves that it is Cartesian. The argument gives a sufficient mechanism for preserving a splitting; it is not a necessary condition for an independently given lower extension to be split.

## Actual reading and visual review

All 421 lines of the frozen chapter were read in full. The auditor independently reopened the complete French and English of the eight allocated primary pages, 75/009–013,021,023–024; every English status is current. The adjacent 75/022 was also read for context. Every uncertain reading, deletion, margin note and diagram command was included. The actual rendered leaves for all eight assigned pages were personally viewed, including the split-extension diagrams, the origin-conjugation calculation, the parity margin, the Cartesian square and the contracted torsor formulas.

All seven pages of the current standalone PDF were personally read visually. There are six mathematical pages and one temporary bibliography page, with no overfull box or missing character. The two references to the preceding section remain temporary standalone references, to be resolved by assembly.

The complete mathematical text of Stacks Project Tag 03AG, Section 21.4, and Tag 02FQ, Lemma 20.4.3, was read again from the retained primary HTML. Both versions give the torsor/H1 classification through the free-abelian-sheaf pushout and the fiber of an injective-sheaf quotient. They omit the final mutual-inverse verification; the chapter only cites the classification and independently explains addition and inversion through local transition elements. In particular, the Stacks source is not claimed to contain a written proof of the contracted-product compatibility beyond its stated scope.

Fourteen allocated records are checked manually in `008_independent_rows.tsv`: eight primary pages, two ideas, one literature item, and three excluded FIELD leads. The single `semidirect-torsor` passage hook follows the complete statement and precedes its full constructive proof.

## Independent mathematics

The independently authored `checks/audit_008_affine_torsors.py` imports no writer checking code. Its successful certificate is `checks/audit_008_affine_torsors.json`. The general proofs were reviewed directly; these finite checks are additional tests of conventions and examples.

### Splittings, origins and the holomorph

The unique decomposition `a s(gamma)` follows from exactness and the chosen splitting. Multiplying two such decompositions gives the stated semidirect law with the action on the second kernel element. The C4 nonsplitting example is correct because both lifts of the nonidentity quotient element have order four. The subgroup correspondence needs the subgroup to contain the full kernel, as stated.

For a compatible map from a nonempty source to a free target, evaluating at one source point determines the group homomorphism uniquely. The chapter does not infer existence of compatibility for an arbitrary set map. In a right A-torsor, a chosen frame identifies the commuting automorphisms with left multiplication; this is why the nonabelian kernel is intrinsically Aut_A(P), not a canonically identified copy of the original right-action group. The normalizer statement uses the actual right-translation subgroup and is consistent with these conventions.

For a new origin `pc`, conjugation by left multiplication by c fixes the new origin and induces the same automorphism of A. Its formula is `c beta(c)^(-1) beta(a)`, with translation part `c-beta(c)` in the additive case. The vector product and inverse formulas are correct. The concrete two-dimensional composition has translation `(-1,0)` and the coordinate-exchange linear matrix. Preservation of the quadratic difference is equivalent to the linear orthogonal condition; the text carefully reserves distance terminology for a positive definite real form.

The finite audit constructs S3 from literal permutations, enumerates all 720 permutations of its regular six-point set, and independently obtains its holomorph of order 36 and centralizer of order 6. Every affine composition and every origin-section conjugation is checked over this nonabelian group. This detects inversions and reversed factors that abelian examples could conceal.

### Reflection parity and pullbacks

The equation `2a=b` gives exactly one fixed vertex for each reflection when n is odd. For even n, half the reflections have two fixed vertices and half have none. The vertex-to-section map has fibers of size two, indexed by opposite vertices. Translation conjugacy sends b to `b+2c`, so its classes are `A/2A`. The full square table is correct, including which two sections arise from vertices. The digon qualification retains the lost distinction between the two abstract orientations.

The certificate independently enumerates every reflection, fixed point, origin-section collision and translation-conjugacy class for every 3≤n≤20. The proof itself is the uniform kernel/image computation for multiplication by two.

The group fiber product has the indicated kernels, and surjectivity survives base change. For the source morphism of extensions, the isomorphism on kernels gives a unique correction of any chosen lift, proving the Cartesian property. Pulling C4→C2 back along itself gives the eight-element group explicitly identified with C2×C4. The universal holomorph pullback uses the action supplied by the chosen splitting and does not require that action to be faithful. Only the “only when” phrase noted above needs weakening; the actual constructions are correct.

### Contracted abelian torsors

The quotient relation moves a translation from one factor to the other, so coordinates add. It produces three classes from the nine pairs for C3. The common quotient of three factors supplies the associativity isomorphism, and factor interchange gives commutativity. Extension along the addition map is well-defined precisely in the abelian setting used here.

The inverse torsor has the opposite action; the difference `p-q` is unchanged by the contracted relation and gives its canonical trivialization. Uniqueness is asserted together with compatibility with that trivialization, avoiding the false claim that an unmarked inverse torsor has no automorphisms. The explicit transition-element addition and sign change agree with the stated H1 interpretation. The finite certificate constructs the quotient classes independently for C2, C3, C5 and verifies both their sums and inverse differences.

### The semidirect-product torsor equivalence

For a right B-torsor, the quotient by normal A is a Gamma-torsor. The quotient by the chosen complement Gamma is a set of right orbits, and the chapter explicitly avoids treating it as a group quotient. If a representative p is changed to `p(1,gamma)`, the twisted-group coordinate changes to `gamma^(-1)(a)`; multiplying gives the same orbit. This proves the displayed action is well-defined. Freeness and transitivity follow from unique semidirect coordinates.

Conversely the formula on `Omega×Q` has the correct order: the second multiplication uses the new frame `omega gamma`, producing `a gamma(b)`. The quotient pair recovers the original torsor by its two orbit classes, with the unique kernel correction proving bijectivity. The construction is also inverse on arrows: a map of orientation torsors induces the specified map of twisted groups, and the corresponding map on Q is semilinear for that map. Thus the result is an equivalence of groupoids, with more information than a classification of isomorphism classes.

The independent certificate uses the nonabelian kernel A=S3 and Gamma=C2 acting by conjugation with a transposition. It computes all 12 elements of B, both quotient sets, all six twisted-group classes, every possible representative in their action, every reconstructed right-action product, and all 12 equivariant self-arrows and their semilinear quotient arrows. Every check passes. The chapter's smaller triangle example and the orientation-twisted cyclic translation group are the corresponding abelian specializations.

## Source-record corrections and disposition

The chapter itself correctly distributes the mathematics. The writer ledger initially attached three descriptions to neighboring rather than actual leaves. The exact source positions are:75/010 for the vector-affine law and quadratic subgroup;75/011 for End(Cn), units and origin sections;75/012 for parity and the fiber-product construction;75/013 for the split-extension pullback and universal holomorph;75/021 for contracted abelian torsor addition/inverses;75/023 for the orientation torsor and twisted cyclic translations;75/024 for the general semidirect torsor exercise. The independent rows use these exact positions. The permutation-classification material in the first half of009 and the small-cardinality examples in the latter part of013 are appropriately covered or explicitly carried forward in the adjacent thematic units, and the corrected writer ledger identifies those crossreferences; the first-half permutation material of009 is explicitly carried forward to the contour unit.

The three FIELD leads remain explicitly excluded. The affine-variety automorphism problem, operator-algebra quantization problem and nonassociative-algebra survey do not supply a theorem used here. Their limited retrieval status is not inflated into proof-level knowledge. The newly queued Piedade–Tranchida coset-geometry paper concerns later incidence operations, not the elementary torsor equivalence proved in this unit.

## Exposition assessment

An expert can track the action convention at every step and verify the exact hypotheses on the kernel, group action, splitting and target freeness. The chapter retains the distinction between a chosen section and the underlying extension, and between a vertex-fixed section and an arbitrary complement. Its final equivalence states the objects and maps explicitly. No appeal to a nonexistent global frame in a sheaf family is made.

A newcomer can start with an origin in an affine plane, follow the semidirect multiplication through the worked rotation example, see the obstruction to recovering all reflections from square vertices, and then compute the eight-element pullback. The nine-pair contracted sum and six-element triangle torsor make the quotient constructions concrete before the final passage to families. Each abstraction is accompanied by its defining formula and the reason it is well-defined. After the accepted sufficiency wording repair, no missing step requires additional exposition.
