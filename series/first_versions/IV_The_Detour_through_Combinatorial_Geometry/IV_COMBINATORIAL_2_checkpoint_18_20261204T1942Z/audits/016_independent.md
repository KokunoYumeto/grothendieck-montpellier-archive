# Independent audit of016: typed flags and quotient gluing

Auditor: root, GPT-6 Astra Pro, inherited effort, independent of writer read_maps. Completed4 December2026UTC; editorial date3 December2026.

## Decision and frozen artifact

**PASS: primary-source coverage, mathematical proof, expert reading and newcomer reading.**

Final chapter: chapters/016_flag_geometries.tex.

SHA256:25dc06400d1c5b8336e95c3907844da347427cb3fab5a196efea3bf860fd6a46.

The audit records45 individually written decisions:33 primary pages,4 ideas,FLAGS-R,5 literature items and2 passage hooks. The43 core identifiers were compared with the writer's actual unit allocation; no row is closed merely because its file exists. The independent certificate is checks/audit_016_flags.py with its JSON result. It imports no writer check module.

This is a unit-level decision. The assembled bibliography, whole-book cross references, both text layers and final whole-book page review remain separate obligations. The temporary standalone bibliography and external-reference question marks are not certified as final output.

## Source reading and drawings

All assigned French and English primary text was reopened in full:76/012,014,016–019,021–034;70/006–007,039–042,044–048,056;87/036. Context76/013,020 was also read. A failed tool output for76/023–030 was not counted; these pages were subsequently reopened successfully in smaller batches. The earlier truncated016–017 portion was likewise explicitly reopened before being counted.

All17 assigned drawing pages were personally viewed:76/012,014,018,019,022,024,029,033,034 and70/006,007,044,045,046,047,048,056. The contextual70/043 diagram was also viewed. The large012 collection was inspected as its full set of eleven diagrams, including the type-subset lattice and the terminal-segment arrows. The immutable source was not changed.

Relevant derivative notes were compared after the primary reading: the flag sections of K76-01 and K76-02, the opening type-chain account of K76-03, the local quotient and realization account of K70-03, the stabilizer square in K70-04, and the order-theoretic interlude in K87-03. A combined derivative output was truncated; the missing K76-02 ending and K70-03 text were reopened. No claim of a full rereading of unrelated portions of K76-03 or K87-03 is made by this audit.

The actual current cartographic_flags manuscript was read through its definitions, main statements, Remark1.4 and coordinate quotient proof. For this unit the relied-on result is the quotient reformulation in Remark1.4, not the later recognition or isotopy proofs assigned to017.

The five literature scopes were checked directly:

- Jones, Operations on maps and hypermaps, Sections2–3, printed45–48; all figures on those four pages were personally viewed. The source supplies the omitted-generator convention, with its particular map setting kept separate from general recognition.
- SGA4, ExposeIV2.6, actual primary text, including the one-object category and opposite-action convention. Its presheaf example is exactly the claim used.
- Stacks00VZ and03NP, both current primary pages, with the complete00VZ equivalence proof: evaluation on the regular G-set, representable sheaves, orbit coverings and stabilizer invariants. The book points to the proof in015 and only constructs the specific orbit-diagram functor here.
- Guillot2014, the occurrence-indexed triangle construction in Section1.3, in particular PDF12 with the six-sector diagram. Its symbols distinguish repeated occurrences even when a boundary dart repeats. The later broad morphism assertion is not used here.
- Cardoze–Miller–Phillips2006, PDF6–11: Definitions1–3, the simplex-chain definition, Theorems1–3 and Lemmas1–8 with their proofs. Figure6 on PDF7 was personally viewed. Existence, uniqueness and inherited free closures are separate parts of this source's argument.

## Mathematical review

### Boolean faces, colours and orders

The Boolean condition concerns each principal lower ideal. It does not identify two different faces globally merely because their vertex sets agree. The presheaf over actual vertex subsets has singleton singleton-fibres, and the tagged-elements construction returns the original face identities. Strictness is equivalent to the join-of-vertices condition under this Boolean assumption. The parallel-edge example has a circular realization, whereas identifying the edges gives an interval; its boundary matrices independently confirm the distinction.

After replacing actual vertices by colours, singleton fibres may have many members. The colour map is injective on each individual face. Type-preserving order maps then correspond to natural transformations because the lower face of each specified type is unique within that face. Arbitrary order maps do not supply that equivalence. Nonemptiness of a fibre gives a support complex by restriction; its simplex dimension is cardinality minus one, while the source's dimension label is the supremum of the occurring numerical labels.

The three extension conditions are now stated as actual equations. Full extension implies extension to the initial segment ending at a flag's maximum, which implies terminal-segment extension. Factoring through the relevant initial or full flag proves each implication. The two-point deletion condition is written only at its stated initial-segment scope. The question whether it propagates to123-to13 and the reconstruction question are not silently answered.

The semisimplicial inverse requires that distinct increasing injections restrict a fixed simplex to distinct faces. This makes its category of elements a poset. The morphisms must preserve the ordered vertex set of each face by an isomorphism. Realization uses actual face identities, and the cellwise barycentric subdivision gives the claimed homeomorphism. A compatible global vertex order is a further issue: triangle filling implies transitivity, but recovering a full order complex also requires every finite nonempty chain to occur. The ordered triangle boundary explains the missing condition.

The bounded-join/meet calculation is valid for arbitrary posets at its stated scope, including the empty-set conventions. The independent finite enumeration covers706 subsets in50 transitive relations compatible with a fixed linear extension on at most four elements. It agrees with the general argument, but is not substituted for it.

### Ordered overlap and residual compatibility

In the gluing proof, the largest common type separates omitted generators into two commuting groups. The lower group is contained in the second omitted-type subgroup and the upper group in the first. This proves the product factorization in the required order. For right actions, if y=xab, then z=xa gives the common representative. No involutivity is needed. The separate intrinsic question for an arbitrary ordered flag geometry is retained after this proved family.

The independent implementation forms orbit partitions directly by union-find. It verifies1944 ordered-overlap instances in108 permutation systems on three elements, allowing noninvolutive generators. The tetrahedral partitions give4,6,4,12,12,12,24 partial flags and the four lifts above one edge. The written factorization proof establishes the general statement.

For lower residual quotients only the lower operators commute with the forgotten upper ones. The precise fixed-class test is membership of fs_k in the upper orbit of f. Classical orthogonality makes the relevant intersection a singleton. It is equivalent to the full residual orbit-bijection condition: the forward direction is injectivity plus equivariance; the reverse direction applies adjacent tests successively until the higher subgroup becomes trivial. The j=0 and top-level cases are treated separately where necessary.

The independent residual test compares the actual fibres of quotient partitions, rather than reusing the proof's stabilizer calculation. All7502 commuting-involution systems on up to five flags agree on orthogonality, all residual tests and adjacent tests;3848 satisfy these conditions. Under original switch freeness the predicted quotient freeness also holds. The two-step argument for inherited orthogonality uses the original separation at j and then at i, with the trivial higher group covering i=n.

The interval paragraph now includes the one-switch residue and the two-switch contour. The degree statement is conditional on induced freeness. A connected orbit of two free involutions has2p flags and two cycles of length p under their product, including p=1; infinity belongs to the general construction, while the finite theorem has finite p. The source's tentative cartographic assertion is not promoted to an unconditional theorem.

### Affine realizations and categorical scope

A compatible full affine flag descends to every partial-type quotient, and the full component recovers a natural family. Regularity introduces the symmetry group separately from the switching action. At a chosen flag, symmetries act on the left and switches by right multiplication. Preserving all other entries is exactly the base stabilizer condition.

The coordinate tetrahedron supplies all naturality squares and works over every commutative ring because each relevant frame determinant is a unit. All24 integral affine symmetry matrices were independently computed; their determinants equal the signs of the permutations and all576 products agree. Fibrewise spanning suffices over a finite locally free base by a finitely generated cokernel and Nakayama. Faithfulness of the representation requires the stated condition on the vertex action.

Lower residues realize inside the selected affine flat. The upper quotient has the image of that flat as a canonical origin, giving linear subspaces and then projective flats with the correct rank shift. The concrete three-point projective link of the coordinate tetrahedron checks the convention. Nothing in this construction alone proves a manifold or sphere condition.

The presheaf topos on the type category, the action topos, and the ordinary sheaf topos of a realized space are different constructions. The concrete functor from actions to orbit diagrams is established without asserting an equivalence between these entire categories. The current manuscript's FLAGS-R statement is correctly identified as a reformulation of classical orthogonality, with its actual publication/checking status stated.

## Expert, newcomer and final layout readings

The expert reading checks every hypothesis at its point of use: nonempty types, ordered overlap, right-action order, separated semisimplicial faces, the precise residual quotient, affine spanning and projective rank shifts. The newcomer reading follows the same tetrahedron through partial flags, gluing, lower residues, affine matrices and the projective link. The parallel edges and ordered triangle boundary explain the two independent losses of information.

The initial chapter compressed several obligations too far. The author added explicit extension equations, the support complex and dimension distinction, the small type-subset count, the intrinsic gluing question and the interval contour invariant. Every addition was reread against the primary pages. The writer then corrected one notation inconsistency from I to T; that final page was rendered afresh and personally viewed by the auditor.

All13 standalone pages were personally viewed:11 mathematical pages, a blank verso and the temporary bibliography. The final log has no overfull boxes or missing characters. The two passage bounds were compared directly in French and English and are structurally balanced. Their hooks occur once each. The unchanged-normalizer scan reports zero ten-word matches at the frozen hash.

No new research theorem is added by this audit. The prior run's quotient-freeness counterexample remains in the findings records, outside the clean book. The changes made here complete source coverage and explain classical or manuscript arguments. No unit-level blocker remains.
