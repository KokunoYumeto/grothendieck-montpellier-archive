# Independent Part E audit: figures and finite closed covers

Auditor: `/root/read_v2`, GPT-6 Astra Pro. Date: 4 December 2026.

## Scope and method

This is an independent mathematical audit of `forms_figures.tex` and `forms_forms-realization.tex`, not an author self-check. I read all 48 supplied French pages of cote 156-5 (002–049) in full, with all 47 supplied English counterparts. English page 026 is absent. The reading included canceled arguments, marginal qualifications, and the full source of the larger diagrams. I then read both exposition sections completely and checked every associated READING, IDEAS, RESULTS_CITED, LITERATURE, FIELD and OUTLINE entry against the applicable primary and secondary passages. The companion TSV records those checks separately, including one row for every primary page.

The secondary proof checks were performed after primary reading:

- Recovered SA21, `parts/axioms/axioms.tex`, lines 1467–1570: the whole component-classification argument, Theorem 3.1 and Corollary 3.2, including the small-cardinality counts.
- Hua, Hexagon 2611.00125v3, `part28.tex`, lines 183–270: the isolated-figure counterexample, Alexandrov extension proof, closure-preservation characterization and three-point counterexample, together with the stated exclusions.
- De Silva, *Topological realizations of finite posets*, arXiv:2610.15099v1 (10 October 2026), actual downloaded primary text, extracted lines 1–708, 769–928, 1017–1065 and 1243–1367. These ranges contain all operative proofs in Sections 2–3, the carrier extension and homotopy argument in Section 4.2, CL comparison and order-complex construction in Sections 5.1–5.3, both finite Quillen criteria in Section 6.1, and the tame-class and nerve arguments in Sections 7.1–7.3. Unused mapping-space and multicover material was not independently reread.

The de Silva source itself proves the finite-poset theorem used here. The original Quillen proof is a classical attribution, not an independently read proof in this audit. The author's new literature row states that boundary. Likewise, the standard cofibration results imported in de Silva's link and product constructions remain named classical inputs; this audit does not recursively re-prove their foundations. I did not run a Lean kernel and did not examine original handwritten scans. Transcription flags remain proposed mathematical normalizations with their stated confidence.

## Findings and repairs

The mathematical exposition passes after the following small but substantive record and hypothesis repairs have been reconciled.

1. **Closed systems with infinitely many labels.** Before the citation to de Silva Proposition 3.1.1, the section now defines a closed (P)-system by requiring every union (X^A=\bigcup_{p\in A}X_p), for arbitrary (A\subseteq P), to be closed. For finite (P), checking the individual pieces suffices. This prevents the continuity claim from silently using a stronger definition than the reader has been given. The inserted paragraph has been directly checked.
2. **The naturality locator.** De Silva's result 7.3.2 is a **Proposition**, not a theorem. The two prose citations, the result-table and placement locators, and outline R01 now correctly use “Theorem 7.3.1 and Proposition 7.3.2.” All changes were directly rechecked. Its proof and the exposition's mathematical content agree.
3. **Record destinations.** Outline R01 uses idea forms-I70 in the finite closed-cover section, and that idea now lists both `sec:figures` and `sec:forms-realization`. Quillen's classical citation occurs in the figures section, and the new Quillen literature row now includes `sec:figures` as well as the later comparison destination. These changes were directly rechecked. The new row correctly discloses metadata-only reading of the original source and complete reading of the finite proof actually used.

These are clarification and traceability repairs. They do not require changing the component classification, extension construction, carrier proof, fibre criterion or nerve computation.

## Primary reconstruction: what was checked

### Least carriers and incidence

The opening argument keeps the support quantifier, the strict proper-member boundary and nonempty residual condition. It proves minimal-to-least support by inserting a family member through a point of an intersection. The descending-chain example demonstrates why intersection coverage does not supply a least carrier in an infinite family. The extra residual-containment implication is retained rather than inferred from a partition alone.

The surjective carrier map identifies the closed carrier at (i) with the inverse image of the principal lower ideal. Its fibres are the residual pieces. This is distinguished from de Silva's arbitrary carrier map, whose labels may have empty residuals. The three-point chain calculates the four lower subfamilies and the four raw subcollections that fail incidence closure. The Boolean and order-convex statements have the correct finite versus arbitrary scope.

### Compatibility and the refuted connectedness proposal

The overlap criterion requires a common lower family and equality between its support and the intersection of the supports. The proof identifies the two least carriers on an overlap. The interval example checks actual endpoint strata, not just an equality of unions. Bounded compatible unions are not enlarged to arbitrary joins.

The attempted bridge on pages 013–015 fails because its top residual is exhausted. The literal external-union operation also need not retain its two factors; adjoining empty choices introduces a different exhaustion problem. The corrected SA21 classification is developed with its exceptional cases: the full top figure is isolated, each co-singleton gives its separate two-element component, and the remaining component uses a bridge with two unused points. The five elementary figures on a two-point set give component sizes (1,2,2). The source's original C4 assertion is correctly marked refuted; the replacement classification is proved.

### Supports, geometric conditions and refinement

In the unrestricted set model, the polar computation gives the powerset algebra, singleton atoms and principal ultrafilter points. In the clopen geometric model, the double polar is the regular-open operation. Those models are distinguished. The family of singleton figures at (1/n) shows why local finiteness of an entire family does not follow from conditions imposed on each principal carrier. The tripod separates contractibility from a regular ball.

The refinement order, incidence order and subdivision condition remain distinct. The page-026 support difference is corrected in the mathematical reconstruction, with the absent English page recorded. Restriction retains the image of the residual-label map and drops exhausted or duplicate labels. The one-endpoint and two-endpoint examples compute the loss of elementary type. The common refinement uses the joint image in the product of incidence posets; the seven rows of the two-breakpoint interval example give both carrier maps and their fibres. The relative subdivision extension separately handles points in the replaced support and points outside it.

### Closed-part extension

The replacement-poset construction has the correct lower-ideal direction and no forbidden relations from an outside label down into the replaced ideal. Its finality is relative to the specified diagram. It is not turned into uniqueness among all possible topological extensions.

For general topological spaces, the coarsest extension has closed sets (A\cup B), where (A) is old-closed and (B) is newly closed in the closed subspace (T). The exposition checks arbitrary intersections, the prescribed restriction, and least fineness. Closedness of (T) is used where a newly closed subset of (T) must be closed in the ambient extension. The closure calculation is a union of the old closure of the outside part and the new relative closure inside (T).

The complete three-point test lists four permissible orders after separating the old equivalent pair. It computes the closure of the remaining point and tests old-topology finality. The weaker restriction/finality conditions hold for more than the coarsest extension. The withdrawn uniqueness claim is therefore not revived. The final source intersection sign is treated as a proposed normalization: as a mathematical formula it fails extensivity, while the union formula is independently proved.

## Operative modern comparisons

### Carrier and fibre arguments

The carrier theorem is presented with a finite source poset, separated closed system, cofibrant lower links, contractible target pieces and a closed lower relative part. The elementary extension lemma contracts a target and uses homotopy extension. Adding a minimal missing index identifies the attaching intersection with its lower link; finite closed pasting yields continuity. The product interval gives relative carried uniqueness. These are separate uses of the hypotheses, all present in the exposition.

The order-complex example gives contractible cone pieces and cofibrant subcomplex links. In the finite lower-fibre theorem, pushforward changes the pieces to the realizations of the lower comma fibres while retaining the underlying space. CL uniqueness then gives the homotopy equivalence. The upper-fibre version comes from reversing order complexes, not from an unjustified interchange of closed and open pieces. Nonempty fibres alone are explicitly insufficient, and the two-point discrete fibre provides the counterexample. An outside principal lower ideal in the notebook's replacement construction has a greatest element, giving the relevant contraction without proving an unrestricted universal homotopy assertion.

### Finite closed covers

The cover construction uses the full membership set of a point. Reverse inclusion makes this its least carrier, and the carrier pieces are precisely the nonempty intersections. Contractibility and the cofibration hypothesis are checked separately. Lower links are finite unions of intersections, so the tame class supplies the required attaching cofibrations. Reversing chains identifies the order complexes of the nerve's face poset and its opposite.

The three-arc circle example has three contractible pairwise overlaps and no triple overlap. The six residuals and six-cycle order complex are calculated explicitly. The lower link at a vertex label is a union of two disjoint subarcs; it need not be contractible, but its inclusion is a cofibration. The computed Euler characteristic is zero. This correctly distinguishes contractible carriers from their attaching links.

Naturality retains a cover-index function. The relation between membership labels is an inclusion, not a strict equality, and carrier uniqueness supplies the comparison homotopy. The infinite singleton cover of an interval tests the finite-pasting hypothesis: its nerve is discrete and cannot recover the interval. The example does not claim that every possible infinite nerve theorem fails.

## Audit artifacts and limits

`PART_E_v2_forms_figures_rows.tsv` contains the page and record-level decisions. `PART_E_v2_forms_figures_hashes.json` identifies the two checked exposition snapshots. The finite source coverage is complete for these sections; the broader shared literature rows also mention cotes 156-8 and 156-9 and other SA21 passages, which belong to separate audits. No mathematical claim in this audit rests on an unexamined abstract, a search-result paraphrase or a claimed formal verification run.
