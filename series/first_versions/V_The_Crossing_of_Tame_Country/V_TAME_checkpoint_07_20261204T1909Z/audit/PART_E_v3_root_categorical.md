# Independent Part E audit: categorical strata and placement

Auditor: GPT-6 Astra Pro, `/root/read_v3`, who did not write the six sections audited here. Date: 4 December 2026. This is a mathematical and editorial audit of the actual section files and their associated five records, not an automated coverage assertion. The accompanying TSV identifies each checked row. Shared literature and field rows are checked only for their use in these sections.

## Scope and sources actually inspected

The six complete drafts read are `root_recollement.tex`, `root_resolved-strata.tex`, `root_foliation-topoi.tex`, `root_topos-coordinates.tex`, `root_charney-lee.tex`, and `root_crystals-placement.tex`. All their associated READING, IDEAS, RESULTS_CITED, LITERATURE and FIELD rows were read. The primary comparison reread the French and English of 121/039,041–047,054–060 and 119/144–146,152. The nonmathematical 119/144 was used only to correct the scan locator; none of its personal content belongs in the book. The auditor had already read all French and English pages of cote 151 in Part A and reread the French of 052–061,069 for the incidence and placement comparison.

For recollement, the retrieved primary Stacks text was read at Lemmas 6.31.1 and 6.31.4, the statement of 6.31.6 (whose proof is explicitly omitted by that source), and all of 6.32.1–6.32.5. The abelian extension-by-zero argument is the same explicit adjunction and stalk argument, and was independently checked. HPT's exact constructible-recollement input is Proposition 3.1.14 and Corollary 3.1.18, already read in full by this auditor during the source check for `sec:stratified-topoi`.

For the resolution comparison, the auditor's original ALMP/Albin reading remains the source check: ALMP printed pp.248–258, including all printed proofs of Propositions 2.2–2.7, and all of Albin §6, pp.38–49. ALMP Proposition 2.5 gives a proof sketch and leaves an axiom check to the reader; neither this audit nor the book upgrades it to a fully supplied proof. The actual three-stratum model and its plane example were independently calculated.

For quotient topoi, all of the recovered SA20 `parts/foliation.tex` was read. The Kock–Moerdijk primary text was independently read at Propositions 1.1–1.3, the local relation/transport definitions and Remarks 2.1–2.2, Example 2.3, Lemma 3.5, Lemmas 5.1–5.2 and Theorem 5.3, Lemma 6.4 and Remark 6.5, and the complete printed proof of Theorem 7.1 through Lemmas 7.2–7.3. The necessary Joyal–Moerdijk internal-locale theorem is explicitly imported by the source; it is not independently reproved here. Hua's actual part26 lines209–213 were compared, including its unverified status and its weaker displayed hypothesis.

For logical coordinates, the primary revised-preprint text was independently read at Remark 1.10, Propositions 1.11 and 1.15 with Lemmas 1.12–1.14 and Corollary 1.16, Example 2.3, Definitions 2.5–2.7, Proposition 2.8 and Theorem 2.9 with the full proof, and Theorem 2.14, Proposition 2.15 and Corollaries 2.16–2.17 with their proofs. The published numbering is the author's verified source comparison, not a claim that the auditor obtained another publisher PDF. The single-sorted qualification in the book is retained.

For Charney–Lee, the complete supplied 483-line v2 source, including provenance, was independently read. Jansen Construction 3.18 and the complete Theorem 6.5–Corollary 6.6–Theorem 6.7 proof passage were read from the retrieved primary PDF text. The stable-range typo in the particular displayed consequence of Jansen 6.7 is not imported: the book uses 2g−2+n>0, consistent with the paper's stable-surface setup. Kent–Leininger–Schleimer §7.1–7.2, through the proof of Theorem 7.1, and Maltsiniotis Propositions 3.3 and 3.5 plus Example 3.17 were independently read. The primary tree source itself calls Lemma 7.5 a proof sketch; the book presents its output as a classical input.

For the crystals placement, the definition, Theorems A–D, comparison discussion, proof overview and closing provenance of the supplied 598-line paper were compared, as were the named manuscript ranges. This independent audit checks the placement and elementary nilpotent calculation; it does not claim another complete check of Jiang or of every proof of the paper. Root's prior full paper reading is separately recorded. No crystal-comparison theorem is an operative premise of these six sections.

## Mathematical checks

### Open–closed sheaves

The triple direction is correct: G→i⁻¹j_*F. The reconstructed sheaf is the pullback of j_*F and i_*G over i_*i⁻¹j_*F. At a closed point the first map becomes the identity of the boundary stalk, while away from the closed subset the two supported terms have terminal stalk. This proves reconstruction for sets without confusing the terminal singleton and the initial empty set. The abelian half-interval example has one-dimensional stalks in both cases, but global-to-open restriction is identity for α=id and zero for α=0. Thus the claimed nonisomorphism follows from the actual attachment map, not from an uncomputed invariant.

The more general span uses a different comma category, with comparison p⁻¹F→i⁻¹G. Both displayed right adjoints have the correct directions; the open-piece left adjoint uses initial data on the other component. The one-point span counterexample is decisive: its arrow category has three subobjects of the terminal arrow and Set has two subobjects of its terminal object. The source's four operations and dualizing complex remain questions requiring coefficients and geometric hypotheses; the book does not treat the incomplete displayed q^! formula as a proved construction.

### Resolution

The seven pieces and their dimensions match 121/044. The corner map must commute over U, not merely identify manifolds of equal dimensions. The fiber dimension of U''→U is s+t−1 and the common corner has dimension r+s+t−2. The last filling is explicitly assumed. The local plane model has two resolved rays, four flags, two interval link pieces and two polar rectangles. Its boundary collapse does reconstruct the marked plane. In that example, the fiber over the lowest stratum is precisely the interval pair U''; the V°′ boundary is already its identified boundary, rather than a second independent contribution.

The long-flag discussion correctly distinguishes base boundary from fiber boundary and requires agreement on higher corners. The finite-set/orientation/groupoid proposal is retained as a proposal; the loop graph computes π₁=Z and explains why endpoint occurrences cannot be replaced by their singleton image. No low-dimensional classification is asserted.

### Quotient topoi

The circle counterexample is valid with the full connected and locally connected hypothesis. The inverse images of B(Z/n) consist of local systems whose monodromy T satisfies T^n=1; they agree locally as indiscrete relations but differ globally. The regular two-element action distinguishes B(Z/2) from Set. The universal cover gives every Z-action and therefore the complete local-system category BZ. The discrete-group covering classification uses transitivity of the regular fiber exactly where surjectivity of Z→G is needed.

The marked two-cell argument is correct: full faithfulness of p* forces uniqueness and reflects invertibility; it yields an essentially discrete groupoid, not a literally discrete presentation. The unmarked central automorphism of BG is a valid counterexample to dropping the triangle.

Recognition is accurately conditional. Equality of essential images is the exact criterion. The simple-connectivity condition is stated categorically; it is not inferred from connected point fibers. The atlas square proof uses connected inverse image to descend its overlap isomorphism and surjective inverse image to check the cocycle, as in Kock–Moerdijk 3.5/7.2. The right adjoint for a sheaf-detected map is π_s* f_* π_r*, with the correct variance. Effectivity is separately required to recover a relation from its quotient. The relative statement imposes internal and base-change-stable hypotheses rather than asserting them automatically.

### Logical coordinates

The functional formulas are allowed to be partial individually; collectively their graphs cover Ψ×P. This distinction is essential and appears correctly. Finite powers of the single-sorted pre-bound, their subobjects and quotients generate all objects; the graph of an arbitrary slice object then transfers the subterminal-cover property. This proves the localic-slice criterion. Inhabitedness means an epimorphism, not a globally selected tuple.

The type-realization argument has correct variance: subobject-frame maps give types, order inclusions come from model homomorphisms, and postcomposition with the localic reflection is essentially surjective/full/faithful exactly under the three stated semantic conditions. The quantifier over all Grothendieck topoi is retained. The coherent and classical simplifications are separated from the general geometric theorem. The two-element unary algebra proves the stated distinction without falsely claiming a uniform coordinate theorem for all models of its ambient theory. The F₂² count is six bases, and the torsor example gives the expected regular-object slice.

### Charney–Lee

The right source-twist quotient, composition and normalizations are correct. For s⊇t, Hom(s,t)=H/Δ_s; Δ_t⊆Δ_s is exactly what makes composition of representatives well defined. The tail and unsmoothed-bridge cases have an initial object. In the smoothed-bridge case the only object retains ker(Z²→Z)=Z(1,−1). The plumbing calculation xy=uv yields the same meridian map and identifies the global and local groups, while additional identity factors do not alter lifting categories.

The incoming normalization removes all automorphisms and leaves the stated reverse-inclusion refinement poset. Its nonperipheral part is the barycentric tree from the classical curve-fiber theorem. A disappearing curve surrounds the new point and one old mark; it cannot coexist with a repeated-image annulus and contributes a leaf. The fixed-σ reduction retains only the component containing the new point. Thus incoming contractibility for Q gives properness for Q^op, while outgoing BZ obstructs smoothness for Q^op. The exceptional (0,3) case is terminal downstairs.

The right-Kan comparison uses initiality; the left representable comparison is a homotopy colimit of the category of elements. Its bridge component is a circle, not a point. The two graphs H₀,H₁ are stable of type (2,1), and their distinct leg-bearing genera separate them. Their one-edge contractions prove maximality among common lower bounds, hence absence of an infimum. This is independent of Jansen's existence theorem.

### Infinitesimal placement

The ordinary tensor-pullback definition matches the source; the small/big test distinction is not used to claim a theorem. The first diagonal neighborhood has coordinate ring k[x,ε]/(ε²), and Taylor's formula modulo ε² works in every characteristic. The first-order multiplier 1+a(x)ε is explicitly not claimed to give a full stratification without higher compatibility. No topological incidence poset detects the nilpotent term. Book II placement is mathematically justified, and the incomplete independent verification of external derived inputs is accurately disclosed.

## Corrections requested and recheck state

1. The recollement pullback had a stray comma in its subscript. Root removed it.
2. The Wrigley result row lacked the central revised-preprint Theorem 2.9 locator. Root added it and retained the specialized theorem numbers separately.
3. 119/152's marginal regular-complement presumption was not treated. Root added the axes-in-the-plane counterexample, explicitly without an equisingularity hypothesis, and stated why a dimension equation alone cannot prove uniqueness. The added argument is valid.
4. Hua's FIELD row named `sec:foliation-topoi`, but that section omitted the actual comparison. Root added the supplied part26 unverified status and its omission of the connected-fiber condition. The earlier reading memo's unsupported Zaragoza-lecture wording was corrected against the actual supplied passage.
5. Three IDEA locators included the nonmathematical 119/144 cover. Root changed them to actual mathematical scans145–146.
6. HPT's vague section citation was requested to become Proposition3.1.14/Corollary3.1.18. The owned HPT LITERATURE row now includes `sec:recollement`; the two ALMP/Albin rows include `sec:resolved-strata`, so consolidation preserves those uses.
7. Jansen's short proof sentence was requested to show the closed-cover induction and the twisted-arrow colimit explicitly. Root agreed; the final added paragraph remains to be reread before this editorial item is closed.
8. The Charney FIELD date was requested to distinguish initial deposit30November from the supplied v2 revision1December. The mathematical status is unchanged.

No substantive counterexample to the six sections' main mathematical claims was found. The remaining items above are tracked as requested/recheck items, not silently counted as passed. The row table records where corrections have already been verified and where the final small edits still need verification.

## Final correction closure

The added Jansen paragraph, exact HPT Proposition 3.1.14 / Corollary 3.1.18 locator, axes counterexample, and Hua foliation-scope paragraph were reread against the checked sources. They pass. The final Charney–Lee FIELD date now distinguishes the 30 November initial deposit from the supplied v2 TeX and correction note of 1 December. All 42 authored row checks in the companion table are closed; shared-source checks retain their expressly bounded sectional scope.
