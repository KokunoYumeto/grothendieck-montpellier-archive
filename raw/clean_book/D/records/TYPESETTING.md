# Final typesetting check — Book D

Date: 4 December 2026. All four corrected forms were built from the accepted edition2 masters and the final corrected source pages. No whole-book scaling, diagnostic suppression or unrelated redesign was used.

## Measured before and after

The **before** state is the first successful compilation that actually used the corrected master and passed source-input identity checks. Earlier runs that selected the inherited same-named master through the search path are rejected integration attempts, retained under `reports/rejected_master_resolution/`; they are not valid before-layout measurements. Font-cache discovery attempts are also retained separately.

| Form | Pages before → after | Overfull boxes >2pt before → after | Missing characters before → after | Pages ending above60% before → after | Final share |
|---|---:|---:|---:|---:|---:|
| D_FR_lecture | 59 → 59 | 0 → 0 | 0 → 0 | 2 → 2 | 3.3898% |
| D_FR_complet | 59 → 59 | 0 → 0 | 0 → 0 | 1 → 1 | 1.6949% |
| D_EN_reading | 56 → 56 | 0 → 0 | 0 → 0 | 2 → 2 | 3.5714% |
| D_EN_full | 57 → 57 | 0 → 0 | 0 → 0 | 2 → 2 | 3.5088% |

The final logs contain **no overfull box of any size** and **no missing-character diagnostic**. There are consequently no overflow pages requiring separate after-repair views. The local visual repair concerned the *meaning of the full apparatus*: D73’s added e was present but visually plain under the inherited single-token handwriting rule. Its markup was changed to the existing insertion macro in French and in the English full-only source note. Plain reading remains unchanged; the full forms now distinguish the addition. This did not require a pagination adjustment.

## Page-fill method and disposition

Every physical PDF page is included in the denominator, including title, guide, contents, index, credits and rights. The supplied edition2 `meaningful_content` method finds the lowest meaningful body text/drawing position, excluding running headers, footers and source-margin metadata. A page is flagged when that endpoint is above0.60×the physical page height. This is an endpoint measure, not the percentage of page area covered with ink. The page-level top/bottom coordinates and counts are in `reports/typesetting/*_fill.tsv`.

| Form | Flagged physical page | Bottom endpoint / page height | Explanation after viewing with adjacent context |
|---|---:|---:|---|
| D_FR_lecture | 2 | 52.8304% | Short guide/contents before mandatory D.1 new-page opening; complete and legible. |
| D_FR_lecture | 59 | 27.0578% | Natural final rights/disposition matter after the complete body and index/credits. |
| D_FR_complet | 2 | 55.1971% | Short guide/contents before mandatory D.1 new-page opening; the final full-form closing leaf is above threshold. |
| D_EN_reading | 2 | 52.8304% | Short guide/contents before mandatory D.1 new-page opening. |
| D_EN_reading | 56 | 25.6377% | Natural final rights/absence notice; previous scan-index/credits page is full. |
| D_EN_full | 2 | 55.1971% | Short guide/contents before mandatory D.1 new-page opening. |
| D_EN_full | 57 | 22.7266% | Natural final provenance-table continuation and absence notice; preceding closing page inspected. |

There is **no underfilled body page**. These intentional short leaves are retained in the reported share and explained rather than concealed by changing the denominator or artificially stretching the book. OD007 records the decision to preserve the accepted front/back-matter organization and mandatory chapter start. No avoidable body gap was found to mend.

## Actual rendered-page inspection

All selected pages were rendered separately at120dpi and actually viewed; no contact sheet was used as the basis for acceptance. Each form includes physical pages3–5 as a consecutive run of chapterD.1, the title and guide, both witness openings with context, the movement and uncertainty regions, the restored marginal n, all low-fill leaves and their neighbors, and the closing matter. Diagram and source-spelling-note pages received additional attention. This is a targeted visual typesetting review, not a claim that every physical PDF leaf was visually reread. All116 manuscript scans were separately read in full in PartB.

After D73 was repaired, earlier actual observations were reused only for **identical page images**: the final PDF/image hashes are checked against the earlier image bytes and retain the original reviewer/time/finding. Changed images were actually viewed anew. This is recorded by the page-image identity map and final consolidated visual-review audit. It is not a second invented viewing event.

The review found clear reading/full distinctions: moved words occur once in reading mode and retain an explicit former-position note in full mode; deleted and overwritten letters remain visible in full mode; the three English French-source notes are full-only; uncertainty marks are faint linked underlines in the reading forms and explicit alternatives in the full forms. D73’s final added e is now distinguished in the full forms. The restored marginal n, neutral diagonal mark and both incidence diagrams are legible. A provisional running-header concern was refuted by actual enlarged header inspection and exact header-region comparisons; headers were present.

Actual observations, planned-page lists, old/new identity checks, detail images and current hashes are under `reports/visual_review/`; consolidated acceptance is in `reports/VISUAL_REVIEW_AUDIT.json`.

## Source identity, links and reproducibility

The final recorder input is explicitly checked to be the exact `out/books` master, not the inherited same-named file. All464 final source blocks (116×4) and their embedded normalized hashes match the final page files through the supplied normalizer/projector. Scan-checked labels appear for all116 source pages in each form. Each PDF has **243 of243 expected visible archive marks linked**, with zero URI or mark-visibility errors. Reference settling and successful exit codes are recorded in `reports/BOOK_COMPILE.tsv` and the per-form compiler manifests.

The title hierarchy, which-book guide, contents, text headings, scan index, prior credits and rights notice are retained. The localized status/movement extension and current-run credits are documented in the masters; the semantic insertion repair uses the existing archive macro. The original source/tool hashes remain unchanged. The final PDFs are the exact artifacts bound by the source, link, fill and visual audits.

| Final PDF | SHA-256 |
|---|---|
| D_FR_lecture.pdf | `aaef3b08cddd0b72063c0ccdb7522f995cde181d4b26f2d3e8eeb367af6aae09` |
| D_FR_complet.pdf | `809c60f3f83708d16fd29c0b585f60a6fe65c07d68cef63270bb282d561d2b97` |
| D_EN_reading.pdf | `a8a25c8d19810519d94518c61ac50cb6f3bf4d15dbd7e6373f82bcbd78657124` |
| D_EN_full.pdf | `f06ab0578c068c469ec70c779d37097a9bcd393dc1a2304d050da995ef2a5b0c` |
