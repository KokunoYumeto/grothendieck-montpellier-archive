# Independent first-section audit: late-range sources

Auditor: GPT-6 Astra Pro, `/root/read_late`, 4 December 2026. The inherited effort setting is not independently visible. The first-section catalogue was written by the coordinating reader. I compared my allocated entries against the primary sources actually read; the changes below are direct corrections to `sections/01_new_findings.tex`. No later expository section was written during this gate.

## Sources and extent of reading

- Carlson–Haine–Wolf: all 39 pages of the author PDF, SHA256 `6e74324cd4dd6c31e521c7e2911ceefaba6b7e3f9b047eddaf679dedafd2a939`; publisher metadata independently checked at DOI 10.1007/s00029-025-01054-5, publication 10 July 2025, Selecta Mathematica 31, article 65. Theorem 0.1 and the proof through §6.3 support the catalogue.
- Carlson–Stix: all 26 pages of arXiv:2410.22474v2, SHA256 `ad566cc8a8f900005ec7e69a5114702a1a4874d9bc40e022e14966c67d366479`. Version posted 20 September 2026; PDF dated 22 September. Theorems A and D, Proposition 5.6, Theorem 6.12 and its proof were read.
- Berens: all 26 pages of arXiv:2509.23485v2, SHA256 `83536fef00006f72a633788706f72440956252d7850cdc7c929c4718018ed9de`. Theorem 3.10, Corollaries 3.11–3.12, decompletion Proposition 3.8, and the explicit correction in Remark 1.3 were read.
- Horel: all 24 pages of the author PDF, SHA256 `46fa06050815f7958c530fdb23fc81f1f9a1e8fee04044687fc7e8e272551c5e`. Theorems 5.4 and 6.1 support the recovery/completion entry; publication in J. reine angew. Math. 813 (2024), 283–305 was checked at the journal source.
- OpenAI homotopy preprint: all 26 pages of the 24 September 2026 PDF, SHA256 `489bb8f5a448c3fc1e9f74e06cbf21d811bb03ec7049bf1dbf30dbf6764984fb`. Theorem 1.1 and Corollaries 5.1–5.2 were read with their arguments. The entire current `lean/docs/312.md` scope was read, SHA256 `4b5e55c90cbd20a84a8150b8e0c6253fc7d88da29df8e0c07ad80a786130b0b2`.
- Hua, supplied 2611.00125v3: source lines 680–824 were read, including the complete pseudoline proof and exact formalization disclaimer. Earlier source readings by the coordinating reader are separate checks, not substituted for this reading.
- OpenAI CM-Hodge: PDF pages 1–4 read to check the statement, source SHA256 `6e3e66a407773ad5091d4cb48d9b4dc55a69c58fb0948a88daf19f3bb21bf27b`; complete current `lean/docs/032.md` scope read, SHA256 `14165b08face95c3497cb67370cc01705bd887ef87c53c1a692e0463b2e171e2`. This is a catalogue-statement/scope audit only. The coordinating reader is responsible for the complete mathematical proof reading.

## Entry-level decisions

| Entry and proof label | Audit result |
|---|---|
| CHW, `proof:topoi-chw` | Pass. Infinite finitely generated base field, universal-homeomorphism localization and pinned morphisms are retained. The published status is now correct. Exact proof locators in the book must distinguish the author-preprint numbering from the revised publication numbering. |
| Carlson–Stix, `proof:topoi-relative` | Corrected. The catalogue now explicitly requires **componentwise** universal openness, a **noetherian Nagata geometrically unibranch** base and sub-p-adic function fields of its components. The topos morphisms preserve constructible images. Normal Nagata is a sufficient special case, but ordinary universal openness is not the stated general condition. |
| Berens, `proof:topoi-berens` | Added after reading the complete argument. Standing remains an unrefereed claim, and the overlapping positive-characteristic theorem already has CHW's refereed support. The book will use the prime-to-p Kummer/decompletion mechanism and will not import the source's overbroad auxiliary formulations. |
| Berens correction, `proof:topoi-r1` | Added. Independently rechecked the ring A=k+(x,y)^2, its finite universal-homeomorphism normalization k[x,y], regularity off the origin, and the Picard calculation by the Milnor-square unit sequence. The displayed group is k^+ direct-sum k^+, not a finitely generated group in characteristic zero. |
| Horel, `proof:schematization-horel` | Corrected for scope. The general statement now explicitly retains connected finite type and names Bousfield–Kan integral completion. Nilpotence is required for recovery of the original space. |
| OpenAI homotopy, `proof:homotopy-coherator` | Corrected for hypotheses and scope. The elementary expansion statement applies to boundary-cellular models of the specified Ara–Henry coherator. The left semi-model structure and comparison are later deductions and are both outside the reported formalization. No local Lean replay is claimed. |
| Hua pseudolines, `proof:combinatorics-numbering` | Corrected to finite non-pencil arrangements and to the exact formalization boundary. A pencil has only one vertex per line and would otherwise satisfy the literal condition “no line has exactly two vertices,” so non-pencil must be explicit. The elementary proof is valid with this hypothesis. The topological-to-combinatorial construction is not reported formalized. |
| OpenAI CM-Hodge, `proof:motives-cm` | Pass against Theorem 1.1, p. 1, and the current scope document. The statement covers every dimension and codimension for complex CM abelian varieties, including products and powers. The scope reports the full rational theorem, not merely a reduction. Arithmetic consequences are separate deductions and are outside the selected formalized statement. No proof audit of the full 53-page paper is claimed here. |

## Proof-reading limitations that must remain visible

1. Carlson–Stix's introductory Proposition C has the hyperbolic hypothesis used by the argument. Its body Proposition 3.17 prints only nontrivial geometric fundamental group for the target, but the displayed covering argument needs negative Euler characteristic. The book will use the hyperbolic form, which is sufficient for its application to the thrice-punctured projective line. This audit does not certify the wider printed intermediate formulation.
2. Berens Lemma 2.15, as printed for arbitrary schemes over a separably closed field, is too broad: over an algebraically closed field k of characteristic different from two, Spec(k(t)(sqrt(t)))→Spec(k(t)) is étale and injective on the one-point underlying spaces, but is not a monomorphism. The actual finite-type geometric-fiber argument can be made with the correct universal-injectivity criterion. The book will use the CHW formulation of that step. This does not refute the positive-characteristic reconstruction theorem.
3. This audit checks source statements and proof mechanisms, not machine certificates. The repository descriptions establish reported formalization scope only.

## Gate outcome

**PASS after the recorded edits for these eight entries.** The proof labels are agreed destinations; they will be created in the corresponding whole expository sections after release of the first-section gate. The catalogue's other thematic entries were not assigned to this auditor and are not certified by this report.
