# Mathematical architecture and completion obligations

5 December 2026. Analyst: TOME_II_A architecture worker, GPT-6 Astra Pro; inherited effort setting is not numerically exposed. This is a source-structure analysis, not a proof certification.

## What the archive actually contains

The index has 6,897 rows: 3,521 claims, six conjectures, 1,286 lemmas, 858 theorems, 803 propositions, 390 corollaries, eighteen constructions, ten counterexamples and five computations. Its statement count is not the count of distinct proved theorems. Multiple versions, historical ideas and assertion/proof records overlap.

The 110 TeX files under the newer book directory contain 40 top-level mathematical bodies. Twenty-eight are in Tome A. The eight `b_*.tex` cycle/motive bodies and four `c_fourier_*.tex` bodies belong to Tome B. The remaining seventy TeX files are wrappers, preambles, smoke files, compiled-build copies or superseded revisions. In whitespace-token counts the 110 files have 739,047 tokens; the forty canonical bodies have 248,802; the twenty-eight Tome A bodies have 175,597. These are reproducible text counts, not a disagreement about a human word-count convention. The bibliographic and audit files are additional evidence and must remain attached to their canonical bodies, but are not duplicate mathematics.

The nine expanded volume manuscripts have 765 theorem-like environments, counting the custom `maintheorem` environment, and 756 `proof` environments. These counts do not measure unique results: an introduction theorem can recur, a proof can establish several assertions, and some mathematical content is in prose. The manuscripts total 398,430 whitespace tokens. Exact per-paper counts are in `ARCHITECTURE_VOLUME_COUNTS.tsv`. The shorter book bodies cannot replace this expanded proof corpus.

The source library has 3,314 numbered entries. The integration record has 946 decisions: 799 known, 91 refinements, 39 labelled ours and seventeen merges. Those are inherited judgments, not current novelty or validity decisions. The source cleanup's earlier check event must not disappear when a current check is still pending.

## Canonical reuse and version discipline

`ARCHITECTURE_UNIT_MAP.tsv` identifies every one of the 110 TeX paths. Canonical top-level bodies are the sole starting body for each topic; wrappers and historical revisions are comparison evidence. No canonical designation means that a proof is accepted. A changed statement is compared against both the newer cleanup and its earlier printed version before it is rewritten.

The nine volume papers cover different quantifiers. In particular:

- Ordinary hypersurfaces distinguish projective space from a prescribed general ambient embedding, and geometric from arithmetic monodromy.
- The large-prime inertia result gives a uniform upper bound for every field at an index, but its sharp lower example may exist only over some field at that index. The prescribed-field assertions are separate.
- Theta stable ranks and theta monodromy groups are different questions. Fixed-surface results cannot be inferred merely from a geometric-generic theorem.
- Integral weak Lefschetz and the Frobenius-stable comparison must retain their different kernels and torsion terms.
- Ordinary infinitesimal comparisons do not supply a mixed-characteristic PD comparison or an unrestricted cohomology comparison.
- Weak-formal integral degree one and rational higher cohomology have different remaining questions.

The older `NEW_FINDINGS.md` is principally a source reconciliation record and says it claims no new theorem. Its Jacobian/formality dependency issue lies in Tome B. Its weak-formal and weak-Lefschetz version distinctions do belong to this tome. The newer `NEW_FINDINGS_C_CARTIER_TRACE.md` contains five bounded corrective findings. Additional `NEW_FINDINGS*.md` occur below `work/` and inside units; they are not exhausted by a top-level glob and must all be inventoried.

## Current routes and unresolved scope

Every eid has a provisional route in `ARCHITECTURE_ROW_ROUTES.tsv`, using the requested schema. An exact expanded volume path takes precedence; otherwise a mathematical statement, then a research source, supplies the initial route. Every row is explicitly provisional. Of 6,897 rows, 2,476 have no reliable subject placement yet and remain in Appendix B's reconciliation queue; ninety-one are provisionally ancillary descent/coefficient rows in Appendix A. These are not omissions or findings that the statements are unimportant. They require individual mathematical judgment.

The assignment includes mathematical records from cotes outside the eighteen attached cotes, for example graph embeddings from cote 132 and central profinite extensions from cote 138. All remain part of the task. An auxiliary result actually used here can be proved in an ancillary appendix; a known result can be stated at the required scope and cited; a true duplicate can be joined to its survivor. An excluded Tome B subject receives only the exact input needed here and its source. None of these dispositions may be inferred merely from source location. Inherited historical reading is preserved but cannot be renamed a fresh reading of an absent page.

## Source-reported open gates

The expanded volume's `QUESTIONS.tsv` has 57 rows. They include proved statements and scope qualifications as well as genuinely open questions. Open or partial gates requiring separate end-of-chapter treatment include higher p-power plane-curve images; finite étale integral trace on arbitrary weak-formal tests; varying stable kernels on parameter strata; minimal weak-Lefschetz counterexamples; explicit finite-field branch tuples for particular large covers; the geometric-point Picard question; mixed-characteristic ordinary comparison beyond the checked hypotheses; and unrestricted cohomology comparisons. The paper descriptions additionally record fixed nonordinary-surface gaps and rational second weak-formal cohomology of the affine line. Their exact source rows and theorems must be retained, rather than replacing them with a generic statement that the subject is open.

## What the supplied completion checker does and does not establish

The checker is preserved unmodified. It is necessary but not sufficient for the user's mathematical completion standard.

It checks required columns, every indexed eid's presence, nonempty fields, label existence, bounded repetition of reasons, proof-environment proximity or a proof label, a current-run check event, library-link page syntax, New findings and public-domain text, phrase overlaps, historical passage line bounds, PDF/log existence, log overflow thresholds and bibliography verification words.

It does not verify whether an inventory statement is mathematically exact; whether a reason actually justifies omission; whether all unindexed paper or idea statements were included; whether a proof environment contains a proof; whether a check event happened; whether a source was opened and matched; whether hypotheses were silently changed; whether a current check was independent; whether duplicated labels share the right result; whether library page/theorem numbers really came from the compiled auxiliary file; whether every main theorem has adversarial tests; whether the PDFs were visually read; or whether the referee and two reader reports describe actual readings. Its valid-state vocabulary is not enforced, and a syntactically plausible not-printed row could evade a proof test. None of these weaknesses is permission to manufacture a pass.

It expands TeX inputs up to depth ten and uses textual extraction for quotations. Macro expansion, bibliographic rendering and material in excluded layers need a separate textual review. The log test detects horizontal overflows over two points and missing glyphs, but not every possible visual defect. Mathematical display formulas are suppressed from phrase comparisons; common mathematical wording still needs a reasoned decision, not an automatic rewrite.

## First independent packet and exposure record

The architecture worker read earlier exposition and correction records in order to select the packet, and therefore is not a blind reprouver for these results. `BLIND_STATEMENTS_FIRST.md` contains only statements, conventions, provenance and earlier status. It was sent to root before root saw this worker's source-proof analysis. Root preserved its independent derivation of CT9-1 through CT9-5 in ROOT_CARTIER_BLIND.md before source comparison. A second statement-only reconstruction of higher boundary duality is preserved in BOUNDARY_BLIND_SOURCES.md. The architecture worker has written the corresponding chapter and recorded targeted source/proof checks in CARTIER_SOURCE_CHECKS.md; those roles remain distinct from the current separate chapter referee and from final production gates. No stage is called formal verification unless an actual formal checker has been executed on the relevant theorem and hypotheses.

## Subsequent source recovery and Chapter 1 packet

The original routing counts above describe the initial index snapshot. The inventory worker subsequently recovered 745 truncated excerpts by matching their exact IDs to a permitted final-dossier supplement. The recovered records remain distinguished from the earlier checkpoint, with their own exact JSON locators and hashes in INVENTORY_MISSING_STATEMENTS.tsv and the recovery receipt. That recovery does not itself update a mathematical status or turn a provisional subject route into an examined route. A new review of the recovered statements, especially the 197 claim records, remains required before replacing their routes; titles, reading questions, and withdrawn assertions need individual documentary dispositions.

The next isolated statement packet is BLIND_STATEMENTS_CHAPTER_01.md, SHA256 9f17f63b74d27e2dd6896aa3bdc310d6716f04203aed2b87fe24c5f696d5edec. It contains 28 core Chapter 1 groups, six explicit Chapter 2 handoffs, and one documentary formalization group. CHAPTER_01_STATEMENT_MAP.tsv maps all 29 unit3 and three unit1 cited outputs, additional body and diagnostic statements, and the seven distinct finite-PD dossier components. This is coverage of those two canonical source units, not a claim that every Chapter 1 index row has been reconciled. The current writer has read their proofs and is not their blind re-prover. The root has authorized chapter construction after preserving the packet boundary.

## Chapter 1 current successor and remaining scope

The full selected algebra/transport chapter has now been written in chapters/02_divided_powers_transport.tex. The initial packet was supplemented by the exact canonical-weight bound DP-23, arbitrary-module transport TR-7, nine extra statements, the torsion-safe principal-ideal criterion, and the complete three-part PD-envelope ring presentation. Frozen separate-worker same-model derivations precede source comparison for these statements; their exact files and hashes are in CHAPTER_01_SOURCE_CHECKS.md and CHAPTER_01_OPENED_IDENTITIES.json. The writer remains source-exposed.

The ordinary ring presentation of the universal envelope is proved; it is categorically distinct from a list of operations already required to act on a fixed ideal. The clean relation question on 5/033 is answered. The overwritten final 5/035 box remains a reading problem. The higher historical cartesian Q^i assertion remains unmatched as a whole; Liu's bounded-shift formalization and Fiorot's ordinary Pro(Coh) comparisons are precisely scoped components. The characteristic-two Stacks detector is likewise only a component of broader all-prime/Dieudonné index rows.

The initial 80-row Chapter 1 route set has been reconciled from actual statements. The inventory agent assigns 51 unrelated original routes to later mathematical chapters with row-specific reasons. No statement is omitted because it fell outside the selected packet. CHAPTER_01_COVERAGE.tsv maps 77 physical ledger/body records, including 67 selected mathematical records, two documentary formalization records and eight Chapter 2 handoff mappings. The totals count physical versions rather than unique theorems.

The full referee has read the PE successor and found no mathematical failure, with a Hasse-sum notation repair and an explicit historical-scope sentence requested. Final typesetting and actual rendered review remain root-owned gates; their eventual recorded verdict, not this architectural note, governs chapter acceptance.

## Chapter1 scope completion after checkpoint02

The successor at SHA25655f552483c5494e093c7e7402f42041fa882cbee655fc83ef2c1994fe00a309a resolves the exact ordinary-pro cartesian assertion of SA15-205, including arbitrary sheaves and a specific canonical AR non-isomorphism. CL-SA15-182 is the separate formalization/stationary component, without a cartesian clause. V1,D1, the full coefficient/refinement/reconstruction statements, finite W(k) local-Artinian consequence, digit bounds and small source-domain corrections are now printed. Exact maps are in CHAPTER_01_PRINTED_LABELS.tsv; the independent source-exposed referee and fresh build/render gates remain root-owned. The inventory's96 former scope gates have individual dispositions in INVENTORY_CHAPTER01_GAP_CLASSIFICATION.tsv; site/cohomology and differential-smoothness assertions remain explicit Chapter2 assignments, not discarded or accepted from a narrower theorem. Classical attribution of PE1/PE3 and pointwise Exp/Log is corrected using currently opened primary sources; prior complete rederivations are preserved in records.
