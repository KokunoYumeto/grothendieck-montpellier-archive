# Independent audit of the early chapters and records

Reviewer: GPT-6 Astra Pro, `/root/read_middle`. Review completed 4 December 2026. The actual reasoning-effort setting is not separately exposed. The detailed, manually authored outcomes are in `middle_on_early.tsv`.

## Scope and verdict

The audit read the complete current text of sections 03 (moduli), 04 (tower), 05 (dessins) and 06 (Grothendieck–Teichmüller theory), checked their source anchors, and compared the five required records with both the sources and the exposition. It also checked the early-authored manuscript and idea records assigned to the root's chapters, and four additional arithmetic dependency statements used in section 24. This does not replace the other agent's independent audit of the root's full exposition.

The detailed file contains **141 review rows**: 36 READING, 9 IDEAS, 29 RESULTS_CITED, 30 LITERATURE and 37 FIELD. Every early-authored row in these assigned fragments has a review entry, including the later additions in `early_audit_FIELD.tsv` and `early_audit_LITERATURE.tsv`. Rows use the fragment keys or the assembly tool's canonical `hexagon:` identifiers; explicit work aliases are handled by the coverage tool. The final coverage run passed for all five assembled records: 116 READING, 29 IDEAS, 121 RESULTS_CITED, 93 LITERATURE and 111 FIELD rows, with none missing a review. A subsequently added, introduction-only Lochak–Schneps exclusion has also been independently checked and annotated; it adds one FIELD row when the final records are reassembled.

**Verdict: pass after the corrections and additions recorded below.** No outstanding mathematical correction was found in the four assigned sections within the stated audit scope. The audit checks mathematical statements, their hypotheses, their role in the explanation, and the honesty of reading and standing records. It does not certify every imported theorem independently or substitute for refereeing or formal verification.

## Substantive gaps repaired during review

Section 04 initially omitted two manuscript units. Its new real-locus discussion now works out the compactified four-pointed line: three boundary vertices, three open real arcs and two hemispheres. The calculation is explicit, and the higher-dimensional cell proposal remains a proposal. Its new boundary-neighbourhood discussion distinguishes a punctured neighbourhood and its inverse system of fundamental groups from a single chosen tubular model. Normal loops, node tori and van Kampen comparisons explain the reconstruction mechanism. The manuscript's route using a cover by at most dimension minus two affine opens remains programmatic. The affine-space example explains a limited case without promoting it to the general result.

Section 05 now states the algebraic genus-zero normalization precisely: choose three distinct algebraic source points, one from each special fibre, transport them to 0, 1 and infinity, and write a coprime rational function with monic denominator. This supports the algebraicity and Galois discussion without claiming that the original unmarked dessin supplies a canonical choice. The corresponding READING row was corrected to require algebraic points in the special fibres.

These additions were independently reread against scans 010–012/086–088 and 016/092. They satisfy the promised manuscript coverage and preserve the distinction between an established calculation and a proposed general reconstruction.

## Direct corrections

- The finite-automorphism/deformation sentence in section 03 now explicitly assumes the stable range `2g−2+n>0`.
- Two literal TeX defects in section 06 were repaired: a malformed `\quad` and an extraneous comma in the exponent of the depth ideal.
- The Hoshi–Minamide–Mochizuki literature locator now identifies Corollaries 2.6 and 2.8, with Definition 2.7; 2.7 is not a corollary.
- The Boggi v6 field-record date now matches its primary front page, 22 April 2026.
- The source and result records for the shadow dependency now say three named literature assertions. The cited Dasgupta–Kakde–Silliman–Wang version is a preprint. Section 24 correctly distinguishes its units theorem, which the formal adapter imports, from the Fitting formulation used in the prose.
- Audit row keys were aligned with the actual additional FIELD fragments; this is a key normalization, not a change to the statements or their status.

## Independent source checks

The manuscript review read the French and English text of scans 003–020 and compared the paired second witness, including the substantive corrections in 086, 088 and 096. The second-witness review is recorded as a paired comparison, not as a claim to have newly performed a second complete word-for-word reading of every duplicated page. The early reader's initial full readings remain separately recorded.

For stable curves, the review checked the exact primary stability, automorphism, deformation, smoothness and properness statements and the proof passages used in the exposition. It checked the local-to-global deformation sequence and its dimension count, rather than relying only on a summary of the moduli theorem. For the tower, it checked the pants-complex faces and stated scope, the modern presentation's main theorem and proof passages, the arithmetic cocycle correction, and the required marking-complex input. For dessins, it checked the primary descent and cleaning arguments, the explicit polynomial example, and the recent geometry, finite-inertia, cocycle and normalization arguments used in the chapter.

For the recent Grothendieck–Teichmüller results, the audit independently read the main proof chains actually used: the co-Hopfian monoid argument and finite counterexamples; the pro-2 reconstruction and Soulé-character comparison; the relevant relation-normalization and swap arguments; the finite central-refinement lifting criterion, compactness step, prosolvable corollary, sign and beta arguments, quadratic normalization, deep witnesses and the finite obstruction; and the Ihara-bracket operator model, rational cohomology argument and characteristic-2 specialization. Detailed rows identify targeted passages where the reviewer did not repeat the original reader's complete-paper reading. In particular, they do not imply a second full reading of every auxiliary proof in the longer relation and quadratic sources.

The classical inputs were checked at the statements and proof passages used. Generic surface hypotheses, omitted exceptional types, prime-set restrictions, inertia conditions, the distinction between a monoid and a group, and the different operad versions remain explicit. Ihara's original Part I beta-factorization proof was not retrieved. The account treats that theorem as an imported dependency, checked against primary restatements in Part II and Furusho, and does not claim an independently read original proof.

## Arithmetic dependency additions

The four new LITERATURE rows and the corresponding FIELD rows were checked against the primary statements and the complete short external-declarations file. The Yuan–Zhang comparison includes the metric convention and finite L-function normalization. The published erratum's primary abstract says that the weakened replacement for Theorem 2.7 still suffices for the main results; this review reads that notice and abstract, not its full proof. The Dasgupta–Kakde comparison retains the contragredient dual, sharp involution, smoothing assumptions and the ring in which 2 is inverted. The Dasgupta–Kakde–Silliman–Wang comparison retains the units statement, inverse-prime translation and smoothing conditions, and distinguishes Theorems 1.1 and 1.2.

These are **imported-statement comparisons**. Neither the original 106-page averaged Colmez proof nor the complete Brumer–Stark proofs were independently audited here. No Lean project was rebuilt, and the whole totally real adapter was not certified by this review. Section 24's current account states these boundaries and retains the unrefereed standing of the broader totally real claim.

## Exclusions and coverage interpretation

Metadata-only search hits remain explicit exclusions and contribute no theorem to the account. A record saying that a work was encountered or excluded is not treated as evidence that its proof was read. The coverage script checks only that every record has a corresponding authored review row; the mathematical content and the reading boundary are supplied by the row itself and this report.

The three subsequently added FIELD rows belonging to the middle chapters—Lubotzky, Dolgushev–Guynee, and Bortnovskyi–Dolgushev–Holikov–Pashkovskyi—were sent to the independent reviewer `/root/read_late`. That reviewer has confirmed their inclusion in the completed audit of the middle chapters.
