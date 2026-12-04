# Independent review: Chapters 06 and 08

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro, separate maps-domain reading; effort setting not exposed. Date: 3 December 2026. No human or proof-assistant review is claimed. The reviewer did not edit the chapters.

## Finding and corrections

No failed main theorem or coefficient/counting discrepancy was found in the material checked. All eighteen main-theorem occurrences in the four original/successor papers are covered. The separate review TSVs contain thirteen actual check events and fourteen source-read records, with paths, hashes, primary URLs, exact locators and limits.

The editor reports applying these corrections already:

- Use `max_{|E|<=k}` in the largest-k variational formula. The original equality-cardinality maximum is empty when k exceeds the size of a finite group, although M_k is defined by zero-padding.
- Require N at least 2 for the cyclic interval classification.
- State that a row with a zero has exactly one **zero**, rather than ambiguously suggesting exactly one sign change.
- Specify the exceptional corridor restrictions: zero contacts or one contact on the old line; no interior old vertices, complete old chords, or off-line contact packets; all interior strands run from the boundary arc to the old arc; the sweep preserves an existing contact and uses the exposed packet side.
- Restore the missing backslash in the weak-replacement formula.

Two small remaining improvements:

1. Lev's Theorem 1 assumes an odd prime. Add: “For odd primes the indicator comparison is Lev's Theorem 1; for C2 it follows from the peak and total-mass bounds, the only two partial sums.” The full cyclic classification itself is correct.
2. Qualify `A_n=P_{n-2}+tP_{n-3}` by n at least 2; only `P_{-1}=0` is defined, so the separately specified formal value A1 is not obtained from that formula.

The complete source definition also requires an ordinary fan specialization to change only the chosen old-vertex coordinate while preserving all others. Stating this explicitly would finish the short construction definition.

## Exact source locators

The stated bibliography mapping is correct: `rootContact` is the 3 December successor and `rootSurface` the 30 November original. Their theorem letters agree with Chapter 06.

| Chapter 08 claim | Successor locator |
|---|---|
| Core equivalences and counterexample | Theorem C; Propositions 6.1, 6.3, 6.4 |
| Odd-order obstruction | Corollary 1.3; proof at end of Section 4 |
| Coset grading and reflection lift | Theorem A; Sections 4.1–4.3 |
| Weighted two-point classification | Theorem B; Sections 5.1–5.3 |
| Symmetry and permitted translations | Theorem 8.1; Example 8.3 |
| Interval structure and classification | Definition 9.1; Propositions 9.2, 9.4 |
| Binary core | Corollary 9.5 |
| Translation saturation | Proposition 7.4 |
| Remaining classification questions | Section 10 |

`rootOM` was downloaded directly from https://science-to-touch.com/Articles/jrg/21_OrientedMatroids.pdf . Sections 7.1.4, printed pp. 6–7, and 7.2.3, printed p. 10, support the pseudoline representation and the separate CHI1 underlying-matroid/CHI2 sign conditions. These are statement and axiom reads, not a new proof of topological representation.

The published Backman–Santos–Yuen localization statement was checked directly at https://link.springer.com/article/10.1007/s00454-026-00834-w , Section 2.1, Lemma 2.4 (retrieval `turn823504516view0`, lines 199–211). The arXiv copy calls it Lemma 2.6. The chapter's published-version qualifier is correct; Las Vergnas's historical proof was not read.

The original surface paper's contact-set counterexample is Section 10; its signed-polygon main theorem is E. The fixed-straight parameter-surface result is a later proposition in Section 8, not an omitted lettered main theorem. It is an optional illustrative addition.

## Lev: direct primary proof reading

Retrieved the author's 95,684-byte DVI from https://math.haifa.ac.il/seva/Papers/lineqs.dvi and converted it locally to a 22-page PDF. The guessed PDF URL returned 404. The research files are `work/maps_sources/Lev2001.dvi` and its converted `Lev2001.pdf`; their hashes are in the source-read TSV. Do not copy these external research inputs into the deliverable archive.

Reference: Lev, V. F. (2001). Linear equations over F_p and moments of exponential sums. *Duke Mathematical Journal, 107*(2), 239–263. https://doi.org/10.1215/S0012-7094-01-10722-9

Read Theorem 1, p. 5, and its complete Section 3 proof, pp. 9–11. The first assertion is exactly the required indicator-convolution majorization. Its proof converts Pollard's capped-sum inequality into decreasing-partial-sum inequalities; the balanced-order assertion then follows by induction, rearrangement and summation by parts. No flaw was found. Pollard's historical proof remains an established external input, not a fresh read.

Read Theorem 2, p. 6, and the complete layer-set proof, pp. 11–12. Its hypotheses require opposite allowed balancing signs for the first two functions and symmetry for every later function. They are essential. The chapter correctly uses Theorem 1 and its own common-order generator reduction instead of silently strengthening Theorem 2.

Inspected Lemma 8 and Corollary 3, pp. 15–16. Corollary 3 counts large Fourier coefficients of an arithmetic progression via `2 ceil(Z)-2`; it is unrelated to the chapter's interval argument. This review does not certify every analytic estimate of that separate section. No chapter claim needs Corollary 3.

## HRY and the binary core

Read the complete Section 3 compression proof and the complete Proposition 4.6 proof in the supplied primary source `hexagon/library/arXiv_2609.07855/main.tex`. The source-read record includes its SHA-256 and posted identifier https://arxiv.org/abs/2609.07855v1 ; no new claim of live availability or peer review is made.

The proof is valid: the chosen lower hyperplane is a subgroup complementary to the compression direction; the two-point fibre count therefore applies to zero-sum tuples. A gap y<x is removed by direction x+y. Simultaneous compression lowers a nonnegative integer weight until every participating set is an initial segment.

For Proposition 4.6 compare `C_t=I_t union {x_(t+1)}` with `I_(t+1)` in the already proved zero-sum inequality. Cancelling I_t gives `r(x_(t+1))<=r(x_t)`. This is not circular and supplies exactly the common order required for cone closure.

Independently checked the G×G core: projection rho, kernel embedding i, translated initial segments at first-coordinate zero, and constants elsewhere. Reflection, exact kernel covariance, closure, surjectivity and cardinality coverage hold, including n=0. The generator criterion gives all ordered finite-factor inequalities. No flaw was found.

## Other actual checks

Read the entire successor marked-comparison proof: sector/meridian separator, punctures, boundary-relative and equivariant gluing, bands, selected-square attaching maps, missing-cell count, fundamental-group quotient and band-core collapse. The required marking is supplied; the argument does not infer a punctured comparison from an unmarked sphere-homotopy theorem.

Read the whole coset proof, including index two and r=1, and the whole symmetry and translation-saturation proofs. Reconstructed the two-point overlap and segment-defect argument independently. The chapter's hypotheses and coefficient conventions agree.

Exact rational arithmetic for n=3 through 16 confirmed the contact formula's integrality, nonnegativity, both Euler identities, genus identity and nonnegative omitted-square count. This was formula consistency, not a second sign-array enumeration. The displayed table is correct:

| n | F_n(1) | Crosscaps | Unselected squares |
|---:|---:|---:|---:|
| 3 | 10 | 4 | 0 |
| 4 | 33 | 5 | 0 |
| 5 | 96 | 6 | 0 |
| 6 | 267 | 23 | 48 |
| 7 | 722 | 120 | 336 |
| 8 | 1921 | 537 | 1664 |

## Complete main-theorem coverage

| Source | Source theorems → chapter identifiers |
|---|---|
| `rootSurface` | A→R-SURFACE; B→R-SIXLINES; C→R-BOUNDARY; D→R-COMPARISON; E→R-POLYGON |
| `rootContact` | A→R-COEFFICIENTS; B→R-BOOLEAN; C→R-SATURATION; D→R-BOUNDARY; E→R-SURFACE; F→R-COMPARISON |
| `rootConvOriginal` | A→C-CORE and four-element subsection; B→C-ODD; C→C-SYMMETRY; D→C-TWOPOINT |
| `rootConvVolume` | A→C-COSETS; B→C-TWOPOINT; C→C-CORE |

Stronger successor statements are retained where they enlarge the originals. No lettered main theorem was lost by deduplication.
