# Independent Part E audit: constructible sheaves, normal inertia and exits

Reviewer: `/root/read_forms`, GPT-6 Astra Pro. Date: 4 December 2026. **Verdict: PASS after the author’s coverage additions and exact-locator corrections were directly rechecked.** The individual ledger is `stratified-topoi_rows.tsv`: **66 rows = 45 READING, 6 IDEAS, 9 RESULTS_CITED, 3 LITERATURE and 3 FIELD**. The audited section hash is in `stratified-topoi_hash.txt`. This review is independent of the author’s source-reading reports; it includes direct readings of the primary pages and the operative mathematical sources described below.

## Primary scope and coverage

Every assigned French page and every supplied English counterpart was read completely. The original 41 section-destined reading rows are 150/059–063,077–083,095–099 and 151/002,027–044,070,072–075. The IDEA ranges were also followed through their surrounding pages: all existing 150/052–099 and 151/052–061,069–075 have been read. Missing English files are recorded in `primary_read_progress.md`; no translation was silently manufactured. Cancellations, uncertain formulas, diagram pages and the contents leaf were inspected rather than inferred from the index.

The first draft had two substantial coverage gaps. Its modern exit-category material did not itself explain the late band-interface constructions or the final fixed-index restriction and sieve calculations. The author added `subsec:topoi-band-interfaces` and `subsec:topoi-indexed-restriction`; both were reread against the raw pages. The additions give actual computations and distinguish conjectural comparison maps from proved elementary identities. A final punctured-plane subsection and a qualification of the Teichmüller application programme close 151/038–039 and044. These were coverage corrections, not changes to the modern exodromy theorems.

### Normal gluing, the plane, and the sphere

The recollement attachment is defined before any group reduction. In a genuine connected homotopy-fibre sequence, the exact sequence gives the inertia subgroup as the quotient of the transverse fundamental group by the image of the transgression. The Hopf bundle checks the point sharply: the transverse group is Z but the effective inertia vanishes. The subsequent fixed-point description is correct for that quotient and its residual base action. The disconnected punctured circle and the Cantor-space warning prevent the two distinct mistakes of discarding components or discarding topology before monodromy has been justified.

The new plane calculation gives precisely a set E, a Z-set B and a map E→B^Z. The category with closed initial object, open automorphism group Z and its unique fixed crossing arrow classifies these data covariantly. Taking its opposite recovers the presheaf convention and terminal object of the primary page. The nerve contraction and the transposition example are correct; the global section calculation is E because the complementary invariant section is already determined by the attachment. This is a useful check of variance, not a relabelling of the sphere example.

For the sphere the walking-arrow set classifier is contractible, although the sphere has nonzero second cohomology. Annular A-torsor gluing gives H²(S²;A)=A; the automorphisms of A×Z fixing kernel and quotient supply the same parameter. The text correctly retains the gerbes’ automorphism categories rather than treating the set of equivalence classes as the full answer. The later full exit category retains S1 as the crossing mapping space. Taking its components, its fundamental groupoid and its full groupoid completion are distinct operations, and the coefficient-height formula has the correct shift by one.

SA10 B2.2 was read directly in `B_levels.tex`340–395. The full faithfulness of the trivial-action inverse image proves the ordinary topos pushout is Set. The shape pushout is ΣBC2, with integral H2=Z/2. The section states exactly this arbitrary-bicolimit counterexample and does not misrepresent it as failure of descent for an actual open cover. The Teichmüller paragraph is now explicitly a programme whose overlap and coherent-gluing premises still require proof, with the separate Charney–Lee result cross-referenced.

### Bands and restriction

The germ-incidence criterion uses nonempty strata and density, in addition to the closed-family condition. This is necessary for the direction from incidence order to actual approach. Symmetric overlap uses a separate separation hypothesis; it does not identify a preferred lower projection. The punctured-line example has two components and an empty reverse directed germ, as stated.

The reduction to dominated bands and their convex hull is correctly explained. Disjoint end bands need not fill that hull: the origin–line–plane example leaves the middle punctured rays out of the selected two end bands. This prevents a false use of ordinary two-piece recollement. The mixed-flag prefix/suffix assertion is proved under disjointness and lower/upper closure; overlap retains one-label pieces. Pairwise intersections involve at most four labels, but arbitrary intersections can involve more, so the complete mixed-flag diagram remains necessary.

The proposed flag spectral sequence is kept conditional on a cohomology theory for the chosen pro-objects, actual descent and convergence. The later “à vérifier” comparison is not silently resolved by density or by a core inclusion. The cut-core boundary formula on150/085 is tested at J=I on the sphere: no external cut occurs, although an internal circular interface remains. The source’s oriented-blowup suggestion is a different marked model. Lower projection still needs chosen retraction/fibration data, whereas the upper map is inclusion.

For inverse images, all fixed-index set operations and nerve formulas are proved. The three-point containment example distinguishes them from a predicate recomputed after supports coalesce. Sieve differences preserve surviving order intervals; removing empty closed labels has the same property. Removing an empty open residual can instead change cover relations. Thus no successor-only tube invariance is inferred from a harmless closed-family reduction. The withdrawn open-locality shortcut and the unfinished three-sieve notation remain explicitly limited.

## Operative external proofs actually checked

### Tubes and Volpe

The entire supplied tubes manuscript was independently read through its bibliography. The current downloaded TeX was directly compared with it; the full difference changes provenance and AI-attribution prose only. Mathematical content and numbering are unchanged. The retained standing is a posted manuscript without human refereeing, not a journal theorem.

For the recursive exit construction, the inward collar homotopies preserve the remaining stratification. The old-face pullback condition is what retains properness; arbitrary open restriction of a proper bundle would not do so. The actual cone neighbourhood and open complement have the required overlap. Volpe’s **Lemma2.13, published p.930**, supplies the proper fibrewise-cone formula; **Corollary2.17, p.931**, supplies tubular excision with the ambient-induced stratifications. Their complete immediate proofs and definitions were reread in `dualizing.tex`470–595 and the published text. The original source boundary is detailed in `READING/FIELD_crosscheck_Volpe_cones_excision.md`. The two roles are correctly assigned after exact-page tightening.

The flag comparison proves a mapping-out universal property using the outgoing undercategories, left fibrations and parameter simplices. Equality of underlying realizations is not substituted for categorical equivalence. The fibrational pullbacks, source composition and recursive boundary identification are all explicit hypotheses. The sphere and truncated-coefficient consequences are correctly conditional on these geometric and exodromy premises.

### Lurie

The official Harvard-hosted *Higher Algebra* PDF was used directly: `https://people.math.harvard.edu/~lurie/papers/HA.pdf`, version18September2017. This reviewer read the **complete A.3.1 proof chain**, the **complete A.7.1 proof chain**, the **complete operative A.9 chain and final proof**, the complete final proof of PropositionA.5.9, and the exact conical/local singular-shape definitions. The A.7 germ, Kan-evaluation, pullback and fully faithful nerve steps match the exposition. Its assumptions do not include ACC, paracompactness or locally weakly contractible strata.

A.9.3 uses paracompactness, local singular shape, conicality and ACC. The section tracks variable-radius cones, restriction to the base, monodromy, hypercompleteness through the third attaching term, and well-founded induction through the two complementary subcategories. The second complementary category consists of base local systems, not objects supported on the closed base. The isolated cone-chart lemma is used only with the conical hypothesis available in the actual theorem. The cone topology now cites DefinitionA.5.3 explicitly.

This reviewer did **not** independently read every preliminary A.5 lemma, the entire A.6.4 horn proof, or all imported HTT straightening/reflection foundations. A.6.4 is a named input here; another independent reader’s full source check is recorded separately in `READING/v3_crosscheck_Lurie_A7.md`. No local PDF hash is asserted for the readable official web source.

### Haine–Porta–Teyssier

The actual v2 TeX operative passages were read:108–215,271–310,385–460,522–580,2340–2438,2470–2521,2580–2985,3110–3186,3770–3846,4146–4288,4560–4750,4761–4818 and4880–4991. These include the atomic-generation proposition, constructible recollement, locally closed restriction, all-map theorem, coarsening, internal descent, topological instances, subanalytic/algebraic proofs and finite-category appendix. The entire unrelated paper is not claimed read.

The text uses hyperconstructibles in the hypercomplete topos and defines the intrinsic exit category from atomic objects. Coarsening follows from local constancy on each coarse stratum and the atomic reflection argument; the appendix removes the intermediate idempotent-completion qualification. The circle localization retains two distinct routes across the free triangle. Finite category means finite categorical presentation, allowing infinite fundamental groups. Localization and locally closed restriction preserve finiteness by testing the generators; finite-cover descent requires finite intersections. The subanalytic and algebraic conclusions retain locally closedness, local finiteness and the imported classical triangulation theorem. All these points check.

The official arXiv record was independently opened on4December2026: version2 is24June2026 and says “To appear in the Journal of Topology.” No final journal pagination was verified. The excluded Barwick–Glasman–Haine record was also opened: its current listed version is7 of23August2020 and the abstract concerns the profinite étale category Gal(X) and arithmetic reconstruction. That supports the scoped exclusion; it does not constitute a reading of its proofs.

## Exposition and remaining scope

The revised section introduces the higher categorical vocabulary before its theorems, gives full explanatory mechanisms for the adopted results, and contains worked tests at each major transition. Its prose is newly organized around the mathematical distinctions, with archival locators and exact modern citations; no unmarked archival passage or cancelled assertion is presented as a theorem. The explicitly imported classical foundations remain proof boundaries, not claims of independent formal verification. Within those stated boundaries, **no mathematical or row-coverage item remains open in this section**.

## Final destination reconciliation

The four already personally read primary rows150/085–088 now have this section as their destination, where the compact-core boundary correction and both interface maps are actually developed. Each has a separate pass entry. The final ledger therefore contains45 READING rows and66 records in all. Substantive row descriptions are unchanged; tubes_collars_routing_changes.tsv records the old and new destinations.
