# Typesetting and publication verification

Build date: **2026-12-02**. The final set has **44 PDFs, 7,588 physical pages, 22 annotated masters and one shared style**. All figures and mathematical text are generated from the supplied transcription; no scan images are embedded.

## Verification result

- The complete layout baseline has **142 overfull boxes**, of which **136 exceed 2pt**. The final books have **zero boxes over 2pt**. Four 0.39999pt boxes remain in the four AR109 versions at source 109_scan031, within the requested tolerance.

- All final logs report **zero missing characters**. Every final PDF was checked for text and drawing bounds against the physical sheet; no out-of-sheet candidates remain. Reviewers independently checked link rectangles as well.

- The actual PDF annotation dictionaries contain **46,088 archive URI annotations**. All URLs match the authoritative source viewer addresses. Every expanded visible doubt/illegible mark also has a non-scan text/drawing annotation; scan backstops are not used to conceal missing visible links. All **38,240 registered source markers** are represented; none is unlinked.

- The 1,086 scans appear once, in source order, in each language/form family: 4,344 scan occurrences across the 44 PDFs. All first-reading flags are inherited from the source record: 246 per family, 984 across the four forms.

- Every distinct `\var` source ID represented in a master has a full apparatus entry. French/English ID inventories agree; all four variant kinds are covered.

- **928 final physical pages** have recorded visual coverage. Exact-image or folio-only reconciliations refer to content already inspected by a reviewer; they are not described as new visual inspection. Final rechecks include the restored metadata-comment tails, localized headings/omission reasons and corrected 109 margin note.

## What “before” means

The complete baseline is a separate build using the same final text, syntax repairs, source-mark handling and editorial labels, but without the 43 source-local page-fit settings. It is not a partial failed build. Its logs and source-to-physical-page link tables are in `logs/before_layout_complete/`. Earlier developmental failures are retained in `logs/initial/` and `logs/before_layout/` as history. The final table below uses the complete baseline.

## Layout decisions

Twenty-four identified source pages use 9.5pt text, thirteen use A4 landscape, and six use A3 landscape foldouts. All other pages use the normal 11pt A4 design. No book is blanket-scaled. Pre-existing resize wrappers were removed and drawing scales below 70% were raised to 70%. The A3 foldouts preserve large diagrams without reducing their labels further. `scripts/page_layout.json` names every affected source page; `audit/LAYOUT_EDITS.tsv` records each exact presentation repair.

Long or unfit marginal notes are placed inline at their source position in small type with a label. The left-margin cancellation note at 109_scan022 was found clipped in an early render and is now inline, with all source words and strokes retained. Landscape geometry reserves room for scan numbers and notes. The note/rule following 34_scan205 may continue onto the adjacent physical page, complete and in source order; this was inspected and accepted.

The four metadata-comment tails at 34_scan058:24, 77_scan038:25, 70_scan099:5 and 83_scan092:13 are printed after removal of only their run-in metadata prefixes in the masters. Diplomatic page files are unchanged. French editorial headings and omission reasons are localized through the shared label map.

## Link accounting

The original source records count 8,137 doubt/illegible marks. Five belong to excluded printed substrates on 43_scan101, 77_scan075 and 109_scan006. The edition registers 8,132 doubt/illegible marks per language, including scan-link coverage for omitted or zero-ink readings. The complete per-source accounting is in `audit/SOURCE_MARK_ACCOUNTING.tsv`.

A visible doubt or illegible run links to its scan. Doubts inside omitted deletions or nonselected alternatives remain represented by the scan-number link, without adding unwanted signs to the reading text. One mark can wrap into multiple linked runs, and one scan annotation can represent several omitted marks. Therefore raw URI annotation counts are not expected to equal source-mark counts. The PDF dictionaries, marker inventory, source URL and parent/nesting coverage were compared directly. Cached underline rules were prevented from contributing stale source IDs to annotation metadata.

## Per-PDF results

“Marks” includes scan marks, manuscript-page labels, doubts and illegibles. “D/I” is the represented doubt/illegible inventory. “Visual pages” counts distinct final physical pages, regardless of whether inspected directly or reconciled to an already inspected identical rendering.

| PDF | Pages | Boxes >2pt before → after | Max final pt | Missing glyphs | Scans / D-I / all marks | URI links | Visual pages |
|---|---:|---:|---:|---:|---:|---:|---:|
| AR34_FR_lecture | 216 | 2 → 0 | 0.00000 | 0 | 203 / 1856 / 2253 | 848 | 17 |
| AR34_FR_complet | 535 | 4 → 0 | 0.00000 | 0 | 203 / 1856 / 2253 | 4889 | 30 |
| AR34_EN_reading | 216 | 2 → 0 | 0.00000 | 0 | 203 / 1856 / 2253 | 829 | 12 |
| AR34_EN_full | 539 | 6 → 0 | 0.00000 | 0 | 203 / 1856 / 2253 | 4878 | 26 |
| AR-SGA-EGA_FR_lecture | 63 | 0 → 0 | 0.00000 | 0 | 52 / 309 / 364 | 171 | 23 |
| AR-SGA-EGA_FR_complet | 116 | 0 → 0 | 0.00000 | 0 | 52 / 309 / 364 | 675 | 24 |
| AR-SGA-EGA_EN_reading | 63 | 0 → 0 | 0.00000 | 0 | 52 / 309 / 364 | 157 | 6 |
| AR-SGA-EGA_EN_full | 117 | 1 → 0 | 0.00000 | 0 | 52 / 309 / 364 | 662 | 6 |
| AR43_FR_lecture | 227 | 12 → 0 | 0.00000 | 0 | 194 / 1493 / 1736 | 1161 | 45 |
| AR43_FR_complet | 412 | 14 → 0 | 0.00000 | 0 | 194 / 1493 / 1736 | 3085 | 71 |
| AR43_EN_reading | 227 | 13 → 0 | 0.00000 | 0 | 194 / 1493 / 1736 | 1098 | 34 |
| AR43_EN_full | 413 | 18 → 0 | 0.00000 | 0 | 194 / 1493 / 1736 | 3026 | 60 |
| AR55_FR_lecture | 24 | 0 → 0 | 0.00000 | 0 | 16 / 148 / 170 | 67 | 10 |
| AR55_FR_complet | 42 | 0 → 0 | 0.00000 | 0 | 16 / 148 / 170 | 386 | 11 |
| AR55_EN_reading | 24 | 0 → 0 | 0.00000 | 0 | 16 / 148 / 170 | 60 | 5 |
| AR55_EN_full | 44 | 0 → 0 | 0.00000 | 0 | 16 / 148 / 170 | 376 | 5 |
| AR70_FR_lecture | 135 | 5 → 0 | 0.00000 | 0 | 117 / 781 / 900 | 441 | 23 |
| AR70_FR_complet | 260 | 8 → 0 | 0.00000 | 0 | 117 / 781 / 900 | 1747 | 41 |
| AR70_EN_reading | 135 | 11 → 0 | 0.00000 | 0 | 117 / 781 / 900 | 416 | 22 |
| AR70_EN_full | 260 | 14 → 0 | 0.00000 | 0 | 117 / 781 / 900 | 1725 | 40 |
| AR77_FR_lecture | 169 | 0 → 0 | 0.00000 | 0 | 157 / 1031 / 1190 | 553 | 23 |
| AR77_FR_complet | 342 | 6 → 0 | 0.00000 | 0 | 157 / 1031 / 1190 | 2391 | 35 |
| AR77_EN_reading | 169 | 1 → 0 | 0.00000 | 0 | 157 / 1031 / 1190 | 532 | 22 |
| AR77_EN_full | 343 | 3 → 0 | 0.00000 | 0 | 157 / 1031 / 1190 | 2377 | 35 |
| AR83_FR_lecture | 234 | 1 → 0 | 0.00000 | 0 | 213 / 1442 / 1694 | 912 | 39 |
| AR83_FR_complet | 487 | 2 → 0 | 0.00000 | 0 | 213 / 1442 / 1694 | 3134 | 50 |
| AR83_EN_reading | 234 | 3 → 0 | 0.00000 | 0 | 213 / 1442 / 1694 | 845 | 18 |
| AR83_EN_full | 487 | 4 → 0 | 0.00000 | 0 | 213 / 1442 / 1694 | 3071 | 29 |
| AR109_FR_lecture | 42 | 0 → 0 | 0.39999 | 0 | 34 / 336 / 371 | 252 | 14 |
| AR109_FR_complet | 84 | 0 → 0 | 0.39999 | 0 | 34 / 336 / 371 | 548 | 20 |
| AR109_EN_reading | 42 | 0 → 0 | 0.39999 | 0 | 34 / 336 / 371 | 245 | 12 |
| AR109_EN_full | 84 | 0 → 0 | 0.39999 | 0 | 34 / 336 / 371 | 541 | 18 |
| AR121_FR_lecture | 81 | 0 → 0 | 0.00000 | 0 | 64 / 434 / 542 | 285 | 12 |
| AR121_FR_complet | 159 | 0 → 0 | 0.00000 | 0 | 64 / 434 / 542 | 991 | 17 |
| AR121_EN_reading | 82 | 1 → 0 | 0.00000 | 0 | 64 / 434 / 542 | 269 | 12 |
| AR121_EN_full | 158 | 1 → 0 | 0.00000 | 0 | 64 / 434 / 542 | 974 | 17 |
| AR160_FR_lecture | 31 | 0 → 0 | 0.00000 | 0 | 21 / 152 / 174 | 80 | 5 |
| AR160_FR_complet | 55 | 0 → 0 | 0.00000 | 0 | 21 / 152 / 174 | 310 | 5 |
| AR160_EN_reading | 31 | 0 → 0 | 0.00000 | 0 | 21 / 152 / 174 | 75 | 5 |
| AR160_EN_full | 55 | 0 → 0 | 0.00000 | 0 | 21 / 152 / 174 | 304 | 5 |
| AR161-1_FR_lecture | 25 | 1 → 0 | 0.00000 | 0 | 15 / 150 / 166 | 71 | 6 |
| AR161-1_FR_complet | 51 | 1 → 0 | 0.00000 | 0 | 15 / 150 / 166 | 282 | 6 |
| AR161-1_EN_reading | 24 | 1 → 0 | 0.00000 | 0 | 15 / 150 / 166 | 69 | 6 |
| AR161-1_EN_full | 51 | 1 → 0 | 0.00000 | 0 | 15 / 150 / 166 | 280 | 6 |

## Rendered and inspected physical pages

Page numbers below are one-based PDF physical pages, not manuscript folios. The exact image path, PDF hash, evidence category and observation for every entry are in `audit/PUBLICATION_VISUAL_COVERAGE.tsv`; reviewer-specific reports retain raw-pixel comparisons and contact-sheet hashes.

### AR34_FR_lecture

- **direct visual:** 61, 201, 203, 206, 208, 210.

- **exact pixel match:** 1, 7, 107–108, 112, 158, 163, 180, 204–205, 212.

### AR34_FR_complet

- **direct visual:** 147–149, 514, 517, 522, 526, 529.

- **exact pixel match:** 1, 7, 268–270, 283–288, 409–410, 422–424, 451, 518–521, 531.

### AR34_EN_reading

- **direct visual:** 61.

- **exact pixel match:** 1, 7, 107–108, 112, 158, 163, 180, 204–205, 212.

### AR34_EN_full

- **direct visual:** 147–149.

- **exact pixel match:** 1, 7, 270–273, 286–291, 412–413, 425–427, 454, 522–525, 535.

### AR-SGA-EGA_FR_lecture

- **direct visual:** 8–19, 50–54, 56.

- **exact pixel match:** 1, 7, 33, 57, 62.

### AR-SGA-EGA_FR_complet

- **direct visual:** 8, 10, 13, 15, 18, 21, 23, 25, 27, 30–31, 33, 91, 94, 97, 100–101, 106.

- **exact pixel match:** 1, 7, 59, 96, 107, 115.

### AR-SGA-EGA_EN_reading

- **exact pixel match:** 1, 7, 33, 52, 57, 62.

### AR-SGA-EGA_EN_full

- **exact pixel match:** 1, 7, 60, 97, 108, 116.

### AR43_FR_lecture

- **direct visual:** 101, 103, 115, 117, 119, 128, 134, 138, 140, 152, 154, 156, 158–159, 161, 211–215, 222.

- **exact pixel match:** 1, 7, 14, 25, 29, 100, 102, 114, 136–137, 146–147, 160, 180–181, 187–190, 194, 199, 201, 207, 223.

### AR43_FR_complet

- **direct visual:** 172, 175, 196, 200, 203, 227, 239, 246, 249, 280, 283, 286, 288–289, 291, 384–385, 387, 390, 392, 407.

- **exact pixel match:** 1, 7, 22–23, 42–43, 48–49, 170–171, 173–174, 206, 243–245, 265–269, 290, 320–325, 333–336, 338–340, 345–346, 355–356, 359–363, 374–378, 408.

### AR43_EN_reading

- **direct visual:** 115, 117, 119, 211–215, 222.

- **exact pixel match:** 1, 7, 14, 25, 29, 100, 102, 114, 136–137, 146–147, 159–160, 180–181, 187–190, 194, 199, 201, 207, 223.

### AR43_EN_full

- **direct visual:** 195, 199, 203, 385–386, 388, 391, 393, 408.

- **exact pixel match:** 1, 7, 22–23, 42–43, 48–49, 169–170, 172–173, 206, 243–245, 265–269, 289–290, 321–326, 334–337, 339–341, 346–347, 356–357, 360–364, 375–379, 409.

### AR55_FR_lecture

- **direct visual:** 8, 10, 12, 14, 16, 18, 20.

- **exact pixel match:** 1, 7, 24.

### AR55_FR_complet

- **direct visual:** 9, 13, 20, 24, 27, 31, 34.

- **exact pixel match:** 1, 7, 23, 42.

### AR55_EN_reading

- **exact pixel match:** 1, 7, 14, 20, 24.

### AR55_EN_full

- **exact pixel match:** 1, 7, 24, 36, 44.

### AR70_FR_lecture

- **direct visual:** 33, 61, 83, 85, 88, 106, 131–132.

- **exact pixel match:** 1, 7, 20, 22, 24–26, 40, 42, 69, 74–75, 81, 112, 133.

### AR70_FR_complet

- **direct visual:** 62, 112, 154, 158, 162, 194–196, 256–257.

- **exact pixel match:** 1, 7, 30–31, 35–37, 40–48, 76–78, 82, 131, 133–138, 148–149, 219, 258.

### AR70_EN_reading

- **direct visual:** 33, 83, 85, 88, 106, 131–132.

- **exact pixel match:** 1, 7, 20, 22, 24–26, 40, 42, 69, 74–75, 81, 112, 133.

### AR70_EN_full

- **direct visual:** 62, 154, 158, 162, 194–196, 256–257.

- **exact pixel match:** 1, 7, 30–31, 35–37, 40–48, 76–78, 82, 131, 133–138, 148–149, 219, 258.

### AR77_FR_lecture

- **direct visual:** 44, 77, 79, 81, 83, 85, 87, 89, 131, 165, 167–169.

- **exact pixel match:** 1, 7, 11–12, 22, 25, 48, 76, 140, 166.

### AR77_FR_complet

- **direct visual:** 87–88, 162, 165, 168, 173, 177, 180, 184, 265, 338, 340–342.

- **exact pixel match:** 1, 7, 17–19, 37–39, 43–45, 94–96, 158–161, 172, 288, 339.

### AR77_EN_reading

- **direct visual:** 44, 77, 79, 81, 83, 85, 87, 89, 165, 167–169.

- **exact pixel match:** 1, 7, 11–12, 22, 25, 48, 76, 140, 166.

### AR77_EN_full

- **direct visual:** 88–89, 163, 166, 169, 174, 178, 181, 185, 339, 341–343.

- **exact pixel match:** 1, 7, 17–19, 37–40, 44–46, 95–97, 159–162, 172, 288, 340.

### AR83_FR_lecture

- **direct visual:** 7, 9, 12, 14, 16, 18, 21, 24, 84, 98, 100, 134, 199, 201, 204, 206, 209, 213, 215, 217, 219, 221, 224, 226, 228–229, 231–234.

- **exact pixel match:** 1, 31–32, 77, 85, 117, 160, 195, 230.

### AR83_FR_complet

- **direct visual:** 7, 13, 21, 27, 32, 39, 46, 55, 185, 217–219, 223, 286, 411, 420, 425, 428, 435, 444, 452, 456, 459, 465, 471, 475, 479, 482, 484–487.

- **exact pixel match:** 1, 14–16, 78–81, 172–173, 189–191.

- **folio-only match:** 243, 339, 408, 453, 483.

### AR83_EN_reading

- **direct visual:** 98, 229, 231–234.

- **exact pixel match:** 1, 7, 9, 31–32, 77, 85, 117, 160, 195, 215, 230.

### AR83_EN_full

- **direct visual:** 218–220, 482, 484–487.

- **exact pixel match:** 1, 7, 13–16, 79–82, 173–174, 190–192.

- **folio-only match:** 243, 340, 408, 453–454, 483.

### AR109_FR_lecture

- **direct visual:** 11, 15–19, 41.

- **exact pixel match:** 1, 7, 23–24, 33, 35, 42.

### AR109_FR_complet

- **direct visual:** 16, 24–28, 83.

- **exact pixel match:** 1, 7, 36–39, 44, 63–66, 70, 84.

### AR109_EN_reading

- **direct visual:** 11, 17–19, 41.

- **exact pixel match:** 1, 7, 23–24, 33, 35, 42.

### AR109_EN_full

- **direct visual:** 16, 26–28, 83.

- **exact pixel match:** 1, 7, 36–39, 44, 63–66, 70, 84.

### AR121_FR_lecture

- **direct visual:** 79, 81.

- **exact pixel match:** 1, 7, 42–43, 50–52, 65, 67, 80.

### AR121_FR_complet

- **direct visual:** 157, 159.

- **exact pixel match:** 1, 7, 81, 83–85, 97–100, 127–129, 134, 158.

### AR121_EN_reading

- **direct visual:** 80, 82.

- **exact pixel match:** 1, 7, 42–43, 50–52, 65, 68, 81.

### AR121_EN_full

- **direct visual:** 156, 158.

- **exact pixel match:** 1, 7, 81, 83–85, 97–100, 126–128, 133, 157.

### AR160_FR_lecture

- **exact pixel match:** 1, 7, 17, 25, 31.

### AR160_FR_complet

- **exact pixel match:** 1, 7, 29, 44, 55.

### AR160_EN_reading

- **exact pixel match:** 1, 7, 17, 25, 31.

### AR160_EN_full

- **exact pixel match:** 1, 7, 29, 44, 55.

### AR161-1_FR_lecture

- **exact pixel match:** 1, 7, 13, 15, 21, 25.

### AR161-1_FR_complet

- **exact pixel match:** 1, 7, 22, 27, 42, 51.

### AR161-1_EN_reading

- **exact pixel match:** 1, 7, 12, 14, 20, 24.

### AR161-1_EN_full

- **exact pixel match:** 1, 7, 22, 27, 42, 51.

## Reproducible checks and retained evidence

`scripts/verify_delivery.py` checks the English inventory and line counts, original-English protection, master/book identity, scan order, French/English source-ID parity, final logs, actual PDF URI annotations, marker coverage and whole-sheet text/drawing bounds. It writes `audit/PDF_AUDIT.tsv`, `audit/PDF_LINK_COVERAGE.tsv`, `audit/PDF_SHEET_BOUNDS.tsv`, `audit/PAGE_INTEGRITY.tsv` and `audit/VERIFICATION.json`. The final bounds table has its header and no findings.

`audit/APPARATUS_COVERAGE.tsv`, `audit/FIRST_READING.tsv`, `audit/BOOK_COVERAGE.tsv`, `audit/SOURCE_MARK_ACCOUNTING.tsv` and `audit/SOURCE_INTEGRITY.json` provide the corresponding structural receipts. `logs/publication_build.stdout` records all 44 successful two-pass builds. The unmodified source checker’s 42 lexical/parser flags concern translation validation, not missing PDF glyphs or layout failures; see REPORT_EXCEPTIONS.md.

## Storage of rendered evidence

The 2,876 original PNG paths are preserved in the lossless `qa_bundle/` payload. Run `python scripts/restore_qa.py` to expand `qa/`, or add `--verify-only` to check every reconstruction without writing images. Every original encoded PNG SHA-256 is verified; the rendered evidence and its existing hashes are unchanged. All PDFs, TeX files, logs and reports are directly accessible ordinary ZIP entries. See the restoration receipts and audit/DELIVERY_TRANSPORT.md.
