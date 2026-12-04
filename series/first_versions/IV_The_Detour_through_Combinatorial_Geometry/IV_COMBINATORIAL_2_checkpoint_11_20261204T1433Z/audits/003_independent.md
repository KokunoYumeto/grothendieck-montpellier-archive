# Independent audit of unit003

Auditor: root, GPT-6 Astra Pro, inherited effort, independent of writer read_rings. Activity date4December2026UTC; editorial date3December2026.

## Verdict and scope

PASS at source SHA256 `7f5fc911f7e8e4b36948edf1b6a86a73e60b3afac2d2395a204302f488f4c11a`. The22assigned record rows were each checked manually against the chapter and sources; their findings are in003_independent_rows.tsv. The entire chapter was read first for mathematical correctness and then in its freshly rendered11-page temporary PDF for a newcomer's route through the argument. All11pages, including the temporary bibliography, were personally viewed. This is a unit audit, not a claim that final-book pages have already been inspected.

## Primary and literature reading

The auditor reread the complete paired French and English of70:022,043,115–120,124and86:002–005. All source drawings on70/043,70/124and86/003were rendered and personally viewed. The source definition in86already requires connected, nonempty face contours and vertex residues. The final chapter explicitly preserves that requirement and distinguishes the weaker affine axioms. The general adjacent-rank product formula from70/043is explained by its dihedral residual orbits; it is not silently identified with the size of a disconnected geometric residue.

The posted paper E_IVB_POLYHEDRA was reread at its introduction, residue discussion and the complete proofs of TheoremsA/B, including every row of its24-orbit table. The current regular_figures manuscript was reread at the complete proofs of its corresponding TheoremsC/D. Schulte2017, complete§2 and§3through Lemma3.3with its proof, was independently read to check the relation between diamond axioms, strong connectedness, stabilizers and intersections. These are distinct from the additional lattice-like conditions in the manuscript.

The literal source70/116specifies affine dimension3. The posted paper's contrary source gloss does not change that wording. The chapter therefore states the25-vertex example in dimension3and the78-vertex example in dimension77, and does not present the second as answering every possible rank-one-reflection question in dimension3. No immutable source was modified.

## Independent reconstruction

The auditor wrote checks/audit_003_incidence.py from the displayed affine and matrix generators. It imports none of the writer's data or certificates. The exact ordinary-Python output is checks/audit_003_incidence.json; no proof-assistant status is claimed.

OverF5the program constructs all125ambient points, the full group of300affine permutations, all25selected vertices, all75complete affine lines and all25complete affine planes. It derives all300flags from actual containments. Every vertex residue consists of two6cycles; the geometric stabilizer has order12and the complementary-generator subgroup order6. All three prescribed generators are exactly the three rank changes at the base flag. The written argument for passage to every nonzeroF5-algebra was checked separately: failed equalities and containments have a nonzero field coefficient, which becomes a unit after base change; the selected affine frame forces every global permutation automorphism to have coefficients inF5.

For the universal-ring example the program generatesPSL2(F13)of order1092, its156cosets,546edges and364triangles. It independently computes the original14-cycle residues, the involution pairing every vertex with one at distance5, and the disjointness of original edges from their paired images. All24printed orbit representatives, distances and neighbor lists were regenerated and matched, not merely spot-checked. The unipotent generating word, the explicit distance-five path and the orbit16calculation foraxa-inverse were also verified.

After folding it derives78vertices and all2184flags, checks every residue is two14cycles, constructs the additional reflection and obtains the full group of2184elements. It verifies geometric/formal vertex stabilizer orders28/14and the exact base-flag switches. The final affine-simplex argument was independently checked over an arbitrary nonzero commutative ring: a coordinate section witnesses every failed support containment, and selected vertices form an affine frame. Nonzeroness and the convention of one global permutation are explicitly used.

## Expert and newcomer readings

The incidence-poset definitions distinguish the image relation from the edge-retaining fibre product. Thinness gives flag changes, while connected contours/residues are additional assumptions. Bounded joins and bounded meets are equivalent for this finite poset, and the proof gives the actual vertex-set reconstruction, including why digons are excluded. The icosahedral graph warning correctly prevents a false general recovery of faces from graph triangles.

The formal/geometric stabilizer map appears before its possible failure. The rank-three count and its component factor then explain what the examples will test. In the25-point proof, the anisotropic quadratic graph, translations, norm-one hexagon, selected planes, local incidence and ring extension occur in the necessary order. The78-point proof separates the original triangular map, the distance calculation, the folding, the full symmetry group and the affine realization. The longtable is readable and every entry is accounted for by a finite procedure with explicit input.

The concluding scope statement is accurate: disconnected residues refute the weak-axiom implication, while stronger orthogonal or reflection hypotheses require their own treatment. The positive nine-model and signed-support components of the shared anchor are assigned forward to their separate units rather than restated or claimed proved here. Cross-unit references are unresolved only in the temporary standalone wrapper and must be resolved in the final book assembly.

## Revisions required and verified

Two revisions were requested and are present in the frozen text: explicit retention of the original86connected/nonempty local conditions, and the arbitrary consecutive-rank dihedral-orbit explanation for70/043. The final PDF was rerendered in full by the auditor, avoiding reliance on older page images whose pagination shifted after the additions. The current build reports no overfull box and no missing character; the unchanged word-normalization check reports zero matches.

## Final citation-only correction

The writer corrected two current-manuscript proof locators to regular_figures§§12/13; the posted-paper§§4/5 locators were already correct. The mathematical text is unchanged from the fully audited version. A fresh11-page build succeeded after this edit, with zero overfull boxes and missing characters; the writer personally reviewed changed pages4and6. The final ten-word check remains zero. The frozen hash above is the corrected source.
