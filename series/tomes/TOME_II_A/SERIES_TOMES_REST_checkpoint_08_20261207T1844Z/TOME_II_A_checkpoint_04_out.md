# TOME_II_A checkpoint 04 — outgoing telegram

5 December 2026. Scheduled checkpoint and first three-hour movement review: 14:17:47 UTC. The tome remains **INCOMPLETE**. Work continues after this checkpoint.

## Messages received

The accessible TELEGRAMS parent was listed again during checkpoint preparation. It still has nine children and no TOME_II_A child. No incoming numbered message has been received; last accepted number remains 0. The exact final checkpoint read is recorded in records/CHECKPOINT_04_TELEGRAM_READ.json. No approval or review window was opened.

## Accepted book state

The accepted Chapter 1 and Cartier chapter remain at their checkpoint-03 source and PDF hashes. The CC0 edition has 65 pages; the reader edition has 71. Their exact log, visual-review, link and referee records remain in the package. No unreviewed Chapter 2 pages have been added to these PDFs. The current inventory has 9,222 rows, preserves all 6,897 assigned eids and all 36,756 historical event objects, and retains 131 proved, 109 known/cited, seven corrected-false and 32 documentary placements. There has been no premature promotion of the Chapter 2 proof packets to printed inventory settlements.

Four legacy Cartier rows had two valid labels joined in their primary printed_label field. Each now has one primary label and retains the second component in the row record: C-TR:BOUNDARY-SIGN-RANK, C-TR:FV, C-TR:Q-COHOMOLOGY and C-TR:PBASE-GEOMETRY. The repair changes no mathematical scope or status. After it, the unmodified supplied tome_done.py prints `complete`. This confirms that the structural checker can pass a mathematically partial book; it is not used as a completeness certificate. REPORT still starts INCOMPLETE.

## Frozen Chapter 2 scope and derivations

The main statement-only packet is frozen: records/BLIND_STATEMENTS_CHAPTER_02.md, SHA256 3ba0b2cacddf6cc6a2a70882a32ce364938186e4ca2e2cfa7d6ddb0187394520. It has 78 named entries, including definitions and explicit questions; that is not a theorem count. The map accounts for all 189 physical intake rows and all 34 mandatory Chapter 1 handoffs. Proposed primary placement is 161 in Chapter 2, 20 in Chapter 11 and two each in Chapters 1, 3, 4 and 13. The full row map retains every component of composite entries and all source variants.

The following are new current-run proof results or precise reductions. These are packet identifiers; the map records their original source IDs. Their book labels and final acceptance are still subject to chapter writing, source comparison and referee review.

| Target | Current mathematical result and decisive check |
| --- | --- |
| CI-1a | Actual completed formalization has the stated total comparison, using the explicit completed row contraction and bounded-below total diagonals. No general exactness of inverse limit is assumed. Root and a separate fresh same-model worker wrote reconstructions. |
| CI-1b | The vertical-cohomology hypercohomology spectral sequence is established. Its stratified coefficient form is conditional on explicitly typed completed pullback comparisons. The fresh criterion uses the actual kernels of completed-to-finite quotient maps. |
| CI-1Q | Flatness-only sufficiency for every historical coefficient/completion scope remains a question. The sufficient criterion does not settle it by restatement. |
| CI-2 | Continuous formal Poincare over a rational base and its characteristic-p/integral obstructions are explicitly derived. Euler contraction and the coefficient of d(u^p) provide adverse controls. |
| CI-3 | The ordered wedge map is continuous, kills the required diagonal power, and is a chain map without factorials. It is a quasi-isomorphism at the stated smooth rational scope. A direct total retraction supplies the preferred proof. |
| CI-4 | Smooth ordinary crystals/stratifications comparison is independently reconstructed using local lifts and their transport; exact classical credit is being matched. |
| CI-5 | The classical cohomology comparison remains a cited theorem with its exact source scope, not an assertion that the worker re-proved it. |
| CI-6 | The field/length-one consequence and ordinary-versus-supersingular elliptic dimensions are derived using the explicitly named Ogus and Artin–Schreier inputs. The integral Witt version is separate. |
| OC-1 | Fresh coherent formal-graph descent is written at its stated flat finite-presentation and locally Noetherian scope. Source comparison remains before chapter acceptance. |
| OC-2 | Flat stratified data construction is written. Automatic flatness of an arbitrary pre-existing crystal flat only on X is the exact remaining gate; a further fresh worker is attacking OC-2/3. |
| OC-3 | Coherent-target faithfulness and horizontal Hom are reconstructed. The target-flat-on-X branch retains the same explicit gate as OC-2. |
| OC-4 | Coherent local freeness is reconstructed via rational-point specialization after field extension and faithful flatness of local completion. The finite-presentation scope is retained. |
| OC-5 | Completed augmented Cech exactness for every coefficient module is proved by filtration by the nilpotent test ideal, flatness of the completed graph algebras and an actual contraction after reduction. This closes the root's previously open proof step. |
| OC-6 | The completed graph Tor-vanishing statement is reconstructed with its two different actions and faithful flatness; no cocycle is used for this lemma. |
| OC-7 | The coherent and flat derived-completion constructions are kept distinct. An infinite ordinary tensor product is not silently identified with its completion. |
| OC-8 | The characteristic-p crystal/F-divided description is reconstructed with polynomial Frobenius thickenings and arbitrary coefficients. Purity is module purity. |
| OC-9 | The geometric descent argument is reconstructed; the unrestricted pure-map module descent is a named classical input, now matched to opened Stacks 08XA. The split case alone is not claimed to prove the general theorem. |
| OC-10, OC-11 | Frobenius factorization and cuspidal consequences are reduced with the precise classical bounded-factorization input named. Ring-level nonflat/pure examples are checked. |
| OC-12 | Relative Frobenius splitting of the nodal family is explicit in the monomial basis. |
| OC-13 | O(p) on the projective line has the stated single zero-curvature connection but cannot have all Frobenius divisions; the degree obstruction detects the failure. |
| OC-14, OC-15 | Both all-test nonfaithfulness endomorphisms are constructed explicitly, with independence of nilpotence level and local lift proved. Their selected f-squared test values are nonzero. The non-Noetherian-base and noncoherent/nonflat-target failures stay separate. |
| OC-16 | The lifted-Frobenius mechanism and its finite-flat classical input are isolated. Iterated differences are killed by the combined nilpotent ideals. |
| OC-17 | The imperfect-field example is independently reconstructed on all tests using the unique perfect-root lift, which need not preserve the given imperfect base. The dual-number test with a perturbed base parameter detects nonzero multiplication. |

The complete ordinary fresh proof record is ORDINARY_CRYSTALS_STATEMENT_ONLY_REPROOF.md, SHA256 47c4a2e47d54daf5c2923d48bac6b538bc7c0e7f617bcb3dd70cbc972f72018e. Its unresolved steps are explicit. It was frozen before any original source proofs or outside sources were opened by that worker. Root's earlier records are unchanged; in particular root does not retroactively claim the fresh OC-5 method as part of its own original attempt.

## The four inline findings and their exact limits

**U2-NF1 / NF-1.** Root and the isolated worker independently compute the ordinary Hodge-completed derived de Rham model for Q[[t]] to Q[x]. The coefficient ring is Q[x][[t]]. Its ordinary derivative is surjective, while the t-scaled derivative has degree-one cohomology Q[x] dx. Antieau's exact v1 Theorem 10.3 and proof identify the ordinary completed object with the scaled model; the precise location is printed page 25, rather than a loose pages 25–26 range. The inference from Griffiths transversality to t-divisibility fails. This does not independently settle the prismatic-site computation or refute Theorem 4.12. Bhatt's exact v1 Theorem 4.10 supplies the underlying comparison at the required finite-type Noetherian rational-base scope.

**U2-NF2 / NF-2.** On the singular identity base K[epsilon]/epsilon^2, derived relative operators are derived Hom. The periodic epsilon resolution gives Ext^n(K,K)=K for every n>=0. This refutes the unrestricted boundedness assertion in the introduction's Theorem A normalization bullet of the exact supplied DDO TeX. The body Theorem 6.3 requires a perfect ambient complex and is not refuted by this nonperfect module. Public version-locked DDO endpoints could not be retrieved; the supplied artifact's hash is verified, and its v2 label remains the supplied designation rather than newly established public metadata.

**U2-NF3 / NF-3.** The full exterior Kahler de Rham complex of Q[u,v]/(v^2-u^3) has only Q in cohomology. Its two-term truncation has a two-dimensional first cohomology group. The torsion forms tau and u tau have nonzero differentials -5 du wedge dv and -7u du wedge dv; they are not cycles in the full complex. The supplied cote 7/036 explicitly defines the full exterior algebra, but contains no asserted cusp counterexample. No false cusp claim is attributed to that page. The quotient Omega^1/dA is described as a vector space.

**U2-NF4 / NF-4.** Both independent computations confirm the Legendre Picard–Fuchs identity and the nonzero square-zero characteristic-three curvature matrix. The fresh reconstruction supplies a necessary justification missing from a bare reduction of the characteristic-zero rational identity: compute first derivatives in the basis (dx/y,x dx/y) with simple-pole primitives, then change basis. The second-order primitive has pole order three, so reducing it alone would not justify a characteristic-three de Rham relation. The Taylor-iteration obstruction to ordinary stratification is explicit. This remains a classical worked calculation without priority language.

The frozen fresh finding proof has SHA256 96b29cd55e4e41203f54dea5528c98f3fa569de3c429ab61bee09d2be5e10a02. Its separate source comparison has SHA256 c0728155b6c1f4aefa17f93f427d6cef5889cff453d4de195998467ae90278bd. The newly prepared bibliography fragment and literature rows preserve every source-version caveat.

## Errors, scope repairs and computations since checkpoint 03

The substantive inherited proof clarification is the characteristic-three-safe Legendre reduction above. The source corrections and counterexamples NF1/NF2 have now been repeated and bound to actual source text, with narrower attribution than a blanket rejection of neighboring results. Bhatt Construction 4.7 has a localized kernel-target typo: its presentation and the proof identify the intended completion ideal as the kernel of the map to the quotient algebra, not the displayed map to the base. The proof of the comparison itself remains available and valid at the cited scope.

The CI formulation now separates the actual completed total complex, its spectral sequence, and the extra cohomology/base-change hypotheses. Raw ideal powers are not substituted for completed quotient kernels without a proof. Integral W(k), finite W_n(k), and field statements remain distinct; the historical Spec/Spf reading is not resolved by the later curated Artin-base wording. Two formerly routed ordinary statements are actually PD crystalline Dieudonne class assertions and are proposed for Chapter 4 with their definitions retained.

The root four-finding program checks Smith forms of ordinary versus scaled derivative matrices, actual dual-number maps, full cusp quotient modules in weights 0–30, and exact rational-function curvature identities. The fresh worker program uses a separate implementation and checks cusp weights through 40, connection basis change and two curvature formulas. Neither claims that finite samples prove all-degree acyclicity or unbounded Ext: the written contractions and resolution do so. The root CI program passes 32 wedge chain identities, 19 total-retraction identities, 24 diagonal-power annihilation checks, 216 Euler/Cartan identities and five prime/integral controls. It rejects a factorial in degree two and the reversed totalization sign.

Two harness errors were repaired transparently: root's finding program first reached JSON serialization with SymPy integer objects and required integer conversion; the fresh program's preliminary rational-expression display comparison required cancellation before structural comparison. Their mathematical target identities had passed. Frozen mathematical records were preserved; root's later execution note was moved to a separate file after verifying restoration of the original proof hash.

## Main question, smaller gates, and useful incoming material

The first formal movement review is affirmative. Since the start, a complete bounded Cartier unit and the entire selected 205-row Chapter 1 scope have been written, re-proved, refereed, built and visually inspected. Since checkpoint 03, the Chapter 2 CI and four-finding proof gates have narrowed to source/placement/production work, and OC-5's previously open exactness step is closed. This is proof and placement work on the tome, not movement inferred from packaging. The per-row open-state snapshot and dated review are in records/MOVEMENT_REVIEW_01.*. The next hourly movement review is due 15:17:47 UTC. No no-movement review has occurred.

Work continues on the remaining ordinary flatness gate, the supplementary elementary site and Ext statements, exact classical comparison locators, the integral Witt assertion and unresolved historical formulations. Chapter 2 is not declared complete while these remain. The full inventory, including every pending row, is retained.

Sources that could specifically move remaining provenance or formulation questions are: a public version-bound DDO v2 artifact or official metadata; a legible scan resolving Spec versus Spf on cote 7/017; the exact coefficient/topos reading of the first-Chern converse on cote 5/003; and any complete definition/proof for the two-index truncated-PD nerve in cote 5/030–031. The native SA15 D.tex file would strengthen version matching, although its clean and integration witnesses already retain the statement and proof. These requests suspend nothing. No new source is required merely to continue the active proof and writing work.

Checkpoint 05 is due 15:02:47 UTC on the original schedule. Earlier ZIPs are never nested in this archive.


### Last-minute work records included at the gate

The elementary site/nerve/Ext worker saved a separate statement-only record at14:17:06UTC, with the perfect-Witt lifting input explicitly left as a verification gate. The additional flat-comparison worker saved an unfinished derivation at14:17:21UTC: the nilpotent-filtration method and flat-target reduction lemma substantially narrow the Noetherian-test problem, but contraction, arbitrary-test approximation/gluing and Hom checks remain explicit gates. An incidental proof-bearing search snippet concerning the coherent case is recorded as exposure; no original flat-comparison proof was opened. Neither unfinished record is promoted to a complete Chapter2 theorem or printed settlement.
