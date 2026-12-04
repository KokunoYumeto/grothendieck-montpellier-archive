# What was read and checked

Book III closes on 4 December 2026. Its eight chapters follow the edition map, including the placement of the anabelian chapter, III.8, between III.4 and III.5. Each edition has a register of 235 findings with clickable proof folios. The full result ledger preserves earlier identifiers and source versions when two publications give the same mathematical statement.

## From the leaves to the proofs

| Material | Coverage and evidence |
| --- | --- |
| Montpellier transcriptions | All 1,297 French leaves in the 14 supplied cote directories have an individual reading in `READING.tsv`. There are 1,191 current English partners, 85 older partners and 21 French leaves alone. Each reading has a second reader’s evidence file and line in `audits/primary-audit-index.tsv`. The 14 cote essays in `READING/` explain the mathematical sequences and their comparison with the research dossiers. |
| Four Long March notebooks | The map also calls for 140-1 to 140-4. The supplied page collection omits these notebooks. The Long March chapter uses the cited leaves of the separate French and English edition pinned to commit `c108c2d9dafc621ea46450418bf107d6d94b440c`. Its links, checksums and precise portions consulted are in `EXTERNAL_SOURCES.tsv`. |
| Lines of thought | `IDEAS.tsv` identifies 87 ideas and the examples that explain them. `audits/ideas-and-searches.tsv` links every idea to dated queries, with an independent assessment of which results bear on its hypotheses. The full log contains 120 dated search records. `SOURCES.tsv` gives the archive and literature for all 63 labelled destinations, including the opening and closing matter. |
| Project results | `RESULTS_CITED.tsv` has 234 records, all with a statement, standing, source, theorem locator, proof step and section. `ANCHORS_AUDITED.tsv` preserves the 96 exported relationships for 48 result identifiers. Eight relationships affecting five identifiers originally pointed to the wrong cote. Both locators and the reason for each correction remain visible. |
| Manuscripts | `audits/manuscript-coverage.tsv` accounts for all 15 standalone manuscript directories and 20 volume manuscript directories, including their revisions. The 225 source-to-result correspondences there lead to 180 distinct result identifiers. Further anchored and dossier results appear in the main ledger. The arithmetic-quotient proof required 34 source modules recovered from an earlier project archive. |
| Later literature and field | `LITERATURE.tsv` locates the results used in 65 works. `FIELD.tsv` records the standing and disposition of 47 works, including all 14 in the supplied Hexagon catalogue. The 100 bibliography entries also include project and volume manuscripts. The external-source register identifies 137 retrieved objects with addresses, digests and the portions used. The publication check found eight of the fifteen standalone manuscripts posted by the reference date. The seven remaining titles and thirteen distinct volume titles are in `TO_POST.tsv`. |
| Editorial interventions | `READING_FLAGS.tsv` records 135 readings to check against the scans. `HIS_PASSAGES.tsv` locates 28 passages, one from each selected leaf. The independent edition review compared all 56 French and English slices with their individual witnesses, including the one older translation. A disputed genre was settled by using the mathematical worksheet 67/041. Two small observations requiring a separate provenance review are in `NEW_FINDINGS.md`. |

## Two readings of the book

Four GPT-6 Astra Pro instances worked in this session. Every section author returned to the underlying pages. The first substantive section was checked separately before it became the model for the rest. The correction there concerns two maps to a path-connected base whose images need not intersect. The revised argument chooses a connecting path when a common basepoint is unavailable. The first-section receipt and the section-specific audit files record the checks and their closure.

| Part in reading order | Expert reading | First-time reader |
| --- | --- | --- |
| Opening, findings, guide and closing matter | `whole-reading-groupoids.md` | `whole-reading-curves.md` |
| III.1, groupoids and Galois action | `whole-reading-groupoids.md` | `whole-reading-curves.md` |
| III.2, curves and Kummer theory | `whole-reading-groupoids.md` | `whole-reading-curves.md` |
| III.3, the Long March | `whole-reading-coordinator.md` and `root-iii3-groupoids.md` | `iii-3-6-7-newcomer-galois.md` |
| III.4, degenerations and the boundary | `whole-reading-coordinator.md` | `whole-reading-groupoids.md` |
| III.8, anabelian geometry | `iii-8-expert-galois.md` | `whole-reading-groupoids.md` |
| III.5, surfaces and sewing | `whole-reading-coordinator.md` | `whole-reading-groupoids.md` |
| III.6, elliptic curves and conformal surfaces | `whole-reading-curves.md` | `iii-3-6-7-newcomer-galois.md` |
| III.7, arithmetic of maps | `whole-reading-curves.md` | `iii-3-6-7-newcomer-galois.md` |

These files are under `audits/`. The detailed comparisons of primary leaves and section prose are in `root-sections-curves.md`, `curves-sections-groupoids.md`, `groupoids-galois.md`, and their associated row and range tables. Further cross-checks of the arithmetic sections are in `galois-middle-rows-coordinator.tsv`, `galois-ledgers-iii1-iii2-groupoids.tsv`, and `galois-iii67-curves-rows.tsv`. The result-by-result and field-attribution checks include conditional and open assertions. `CHECK_EVENTS.tsv` contains 564 dated events and identifies the kinds of checks actually performed.

The corrections include the order-six antiholomorphic permutation on five points, the two separate Frobenius and ground-field hypotheses for theta divisors, the Fourier-minor obstruction to freely ordered apposition flags, and the precise obstruction to recovering an equivariant splitting along the boundary. Independent calculations reproduce the seven degree-twenty dessins, the four- and six-dimensional stabilizer counts, and the ample-surface counterexample through eight affine Jacobian tests, eighteen restricted determinants and 216 branch triples. The independent scripts in `audits/` and `tools/finite_checks.py` reproduce these and other short verifications.

The account of Dirichlet GRH draws on the named Lean declarations and the independent certification recorded in the sources. Our readers examined the terminal statements, the reduction and their use in the residue-class example. They did not replay the full formal development. The 3 December class-group preprints retain their reported standing, and the text distinguishes the checked reductions from the larger estimates credited to their authors.

## Publication files

The deposit edition has 180 physical pages. The bilingual reader has 191. `audits/PDF_PAGES.tsv` is the final per-page register, including a raster hash, visual observation and the reader who made it. It combines individually displayed pages with exact pixel matches where an intervening edit affected another page. Prior visual receipts are retained to document the sequence of corrections. The final link repair changed PDF destinations while preserving the raster of every page in both books.

`audits/proof-destinations.tsv` records the actual PDF destination and physical page of all 246 labelled proofs and comparisons in each edition. Every one of the 235 entries displayed at the front was tested against an embedded link and its printed folio. The other eleven identifiers preserve duplicate source attributions. `audits/builds.tsv` identifies the two released PDFs by SHA-256 and gives the log checks. Both final logs have zero missing characters and zero reported overfull horizontal boxes. Running the supplied completion program in the compilation directory produced `complete`.

The ZIP manifest identifies the contents by SHA-256. The accompanying rebuild commands use the archive package from the original input and generate the passage files afresh. The plain edition can be deposited separately from the companion reader.
