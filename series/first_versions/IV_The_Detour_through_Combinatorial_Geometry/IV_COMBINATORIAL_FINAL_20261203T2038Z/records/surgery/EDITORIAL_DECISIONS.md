# Surgery: source versions, credit, and evidential limits

## Coverage and placement

The bridge chapter contains every distinct main theorem in the assigned surgery material, including all eleven A–K statements of the 3 December volume. `MAIN_THEOREM_COVERAGE.tsv` maps 36 main-theorem occurrences and notice concordances to the chapter's stable result identifiers. Overlaps are explained rather than printed repeatedly. The original full-cap theorem is retained as SURG-J06; it is not silently replaced by the stronger finite-jet statement SURG-J02. The strict coupling of support and the compact-torus Bergman obstruction are additional volume refinements and are both included.

The full geometric dossier belongs primarily in Book V. This chapter is retained as the Book IV bridge from ribbon graphs and incidence data to conformal moduli. Cote 67 is absent from both supplied archival transcriptions. Consequently `HIS_PASSAGES.tsv` and `READING_FLAGS.tsv` are intentionally header-only. The scan anchors are attributed through the surgery papers; no French passage, translation, or transcription correction is invented.

## Which version is being cited

- The current `E_IVB_CAP/src/paper.tex` is the combined version 2 dated 1 December, with eleven main statements. Its version 1 consisted of the full-cap rigidity part alone.
- `E_IVB_RADIUS`, `E_IVB_TORIC`, and `E_IVB_COLLAR` currently contain consolidation notices, not their proofs. Their concordances identify the main results in the combined CAP text; the radius v1 full manuscript is additionally present in the field collection.
- `E_IVB_CAPPING` is the unposted 30 November component incorporated as Part III of the combined text.
- The 3 December volume has a different title and genuinely stronger statements. In particular, its Theorem D gives finite cap data rather than only full-cap rigidity.
- The supplied posting register lists the combined CAP item as not yet posted, while the component notices refer to a combined `2612.00005`. The bibliography records that ambiguity instead of assigning the exact supplied version a verified public identifier. No publication or upload has been performed.

## Corrections of attribution and scope

The differential form of the large-boundary Jenkins–Strebel limit is credited to Mondello's published Theorem 5.12 (5.13 in the arXiv source). The project claim concerns the cap/radius extension, including zero weights, and the exact radius domain. The general gamma-function mapping-radius formula is credited to Fırat; its phase selection, range and use as the precise capping coordinate are then developed in the present setting.

The bibliography separates Fırat's *Bootstrapping closed string field theory* (JHEP 05 (2023), 186) from *Hyperbolic string tadpole* (SciPost Physics 15(6), 237). The former contains the WKB passage discussed critically; the latter supplies the cited radius formula. Costello and Zwiebach's final publication is JHEP 02 (2022), 002. Hubbard and Koch's final publication is JDG 98(2) (2014), 261–313. Bishop's journal year is 1990, despite a different year appearing on an author publication list. The transcendental-Thurston bibliography spells Nikolai Prochorov's name from the supplied source, not the repository's metadata typo.

## Reading is not certification

The current manuscript proofs were read, with short calculations independently reconstructed. The register keeps their unrefereed status. No prior model's claimed check is counted as a check of this run. No human check, proof-assistant theorem, or large external enumeration was performed.

The original program `code/surgery_checks.py` passed seventeen finite symbolic, rational, or illustrative numerical checks. It verifies the displayed Schwarzian coefficients, divisor coefficient, plumbing coefficient, separated collar mode, exact error-budget arithmetic and sample radius values. It does not certify uniformization, global properness, all analytic estimates in the collar comparison, or a full formal proof. The two-panel scientific plot was visually inspected after generation.

For external foundations, proof-reading scopes are explicit. Brock–Margalit's relevant main proof and Yu's Theorems A/B were read through. The Arbarello–Cornalba extremal proof, Rupflin's coercivity argument, Hubbard–Koch's local plumbing and final assembly, and Bishop's construction were read at the listed locators. Earlier inputs within those arguments were not all independently reconstructed. Farb–Margalit and Pommerenke remain established background references rather than claims of complete book rereading.

## Field-screen decisions

All nine assigned Hexagon primary pages were opened live on 3 December. Sun's rank theorem and the transcendental Thurston preprint receive bounded contextual discussions; the latter's intermediate foliation estimates were not fully audited. Yu's nearby arXiv preprint supplies the direct recent sewing comparison. The iso-Delaunay and hyperbolic-polytope results, and the two packing versions, are retained in the field screen without forcing them into the surgery argument.

The focused and expanded packing papers share the p=7 theorem. The expanded version has additional p=6 structural and near-lattice claims, while the unrestricted p=6 conjecture remains open. The primary papers link a Palomar entry, but its immutable JSON claim record was inaccessible (HTTP 403); no Lean scope verification or replay is claimed. The Coxeter dimension paper's selected LP formal certificates are conditional on geometric/configuration inputs from companions. Neither those companions nor the matrices were independently replayed here.
