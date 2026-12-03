# Typesetting and PDF verification

**COMPLETE: all 40 editions pass the current source, build, PDF, and recorded-visual-evidence gates.**

The delivered readers contain 4,139 physical PDF pages. 712 distinct edition/page pairs have actual inspection records whose retained images match the current PDFs pixel for pixel. Numerical checks cover every PDF page; visual inspection is a documented sample, including every source span implicated by the retained overflow history.

The final root gate is qa/FINAL_VALIDATION.json, with the forty numerical audits in qa/ALL_PDF_AUDITS.json. The machine-readable counterpart of this report is qa/TYPESETTING_SUMMARY.json. It includes the full current PDF hashes, image hashes, per-page validation results, baseline paths, and hashes of every input used here.

## Scope and baseline limitations

The execution environment was lost during the work. Only retained checkpoint material survived; the earlier engine logs and PDFs were not recoverable. The main before/after table therefore uses each edition's earliest retained **completed** engine log after restoration, not an invented measurement of the untouched package. Some source-local and shared-style repairs were already in place when these complete baselines were captured.

AR147_EN_reading has an additional limitation: its first validated completed log was overwritten during the later visual repair before it was copied. Its retained completed baseline is a later successful run. It is explicitly labeled below and is not called the initial unrepaired or first successful measurement.

Earlier aborted attempts and intermediate diagnostic logs are listed separately. An aborted log measures only the material reached before its source-LaTeX error. In particular, the AR147/AR129 worker's BOOK_QA before-counts use those aborted attempts; the global complete-baseline table deliberately uses the completed snapshots instead. The old AR150 overflow locations 150_scan053 and 150_scan094 were retained as inspection targets, but no pre-outage width is reconstructed.

## Whole-PDF numerical result

| Measure | Final result |
| --- | --- |
| Editions / physical PDF pages | 40 / 4,139 |
| Log errors / missing characters | 0 / 0 |
| Horizontal overfull boxes / boxes >2pt | 29 / 0 |
| Largest horizontal overflow | 0.19415pt |
| Ink items beyond the physical sheet | 0 |
| Geometry tolerance | 0.01pt for floating-point bounds |
| Measured resize calls | 54 |
| Minimum measured resize ratio | 0.832748 |
| Minimum measured effective size / 11pt | 0.828963 |
| Required floor | 0.70 for both measured ratios |

The size measurements come from the emitted resize inventory, including the enclosing font size. Discarded measurement trials are excluded. A ratio of 1 with zero calls means no resizebox operation was used. Explicit 10pt displays are 90.9% of the 11pt body size; unresized 8pt diagram labels are 72.7%. Ordinary mathematical subscripts retain their mathematical role. The report does not infer a universal font-size census from the resize log.

## Before and after, every edition

All counts in this table are horizontal overfull boxes. The all-box count includes positive widths within the accepted 2pt limit; the >2pt column separates failures. Maxima are in points. Missing-character counts are from the same retained complete baseline and the final log. Every final error count and off-sheet-ink count is zero in a complete report.

| Edition | PDF pp. | All boxes before → after | >2pt before → after | Max pt before → after | Missing chars before → after |
| --- | --- | --- | --- | --- | --- |
| AR147_FR_lecture | 198 | 1 → 1 | 0 → 0 | 0.00525 → 0.00525 | 2 → 0 |
| AR147_FR_complet | 340 | 1 → 1 | 0 → 0 | 0.00525 → 0.00525 | 0 → 0 |
| AR147_EN_reading | 198 | 2 → 2 | 0 → 0 | 0.0256 → 0.0256 | 0 → 0 |
| AR147_EN_full | 340 | 2 → 2 | 0 → 0 | 0.0256 → 0.0256 | 0 → 0 |
| AR129_FR_lecture | 123 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR129_FR_complet | 153 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR129_EN_reading | 125 | 1 → 0 | 1 → 0 | 30.14127 → 0 | 0 → 0 |
| AR129_EN_full | 153 | 1 → 0 | 1 → 0 | 30.14127 → 0 | 0 → 0 |
| AR150_FR_lecture | 91 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR150_FR_complet | 211 | 1 → 1 | 0 → 0 | 0.19415 → 0.19415 | 0 → 0 |
| AR150_EN_reading | 91 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR150_EN_full | 211 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR63_FR_lecture | 105 | 2 → 3 | 0 → 0 | 0.03239 → 0.03783 | 0 → 0 |
| AR63_FR_complet | 136 | 2 → 3 | 0 → 0 | 0.03239 → 0.03783 | 0 → 0 |
| AR63_EN_reading | 105 | 2 → 3 | 0 → 0 | 0.03239 → 0.03783 | 0 → 0 |
| AR63_EN_full | 135 | 2 → 3 | 0 → 0 | 0.03239 → 0.03783 | 0 → 0 |
| AR16_FR_lecture | 60 | 3 → 0 | 3 → 0 | 35.81773 → 0 | 1 → 0 |
| AR16_FR_complet | 135 | 1 → 0 | 1 → 0 | 4.66772 → 0 | 1 → 0 |
| AR16_EN_reading | 60 | 3 → 0 | 3 → 0 | 42.42056 → 0 | 0 → 0 |
| AR16_EN_full | 135 | 8 → 0 | 8 → 0 | 218.93404 → 0 | 0 → 0 |
| AR145_FR_lecture | 42 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR145_FR_complet | 92 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR145_EN_reading | 42 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR145_EN_full | 92 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR143_FR_lecture | 37 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR143_FR_complet | 62 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR143_EN_reading | 37 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR143_EN_full | 62 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR120_FR_lecture | 31 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR120_FR_complet | 55 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR120_EN_reading | 31 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR120_EN_full | 55 | 0 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| AR-SGA7-PICARD_FR_lecture | 41 | 2 → 2 | 0 → 0 | 0.00726 → 0.00726 | 0 → 0 |
| AR-SGA7-PICARD_FR_complet | 85 | 7 → 3 | 3 → 0 | 79.89558 → 0.00792 | 0 → 0 |
| AR-SGA7-PICARD_EN_reading | 41 | 2 → 2 | 0 → 0 | 0.00726 → 0.00726 | 0 → 0 |
| AR-SGA7-PICARD_EN_full | 85 | 7 → 3 | 4 → 0 | 42.85974 → 0.00792 | 0 → 0 |
| AR-ASPHERICITY_FR_lecture | 26 | 1 → 0 | 1 → 0 | 5.08197 → 0 | 0 → 0 |
| AR-ASPHERICITY_FR_complet | 46 | 1 → 0 | 1 → 0 | 56.38579 → 0 | 0 → 0 |
| AR-ASPHERICITY_EN_reading | 26 | 1 → 0 | 1 → 0 | 4.11836 → 0 | 0 → 0 |
| AR-ASPHERICITY_EN_full | 46 | 1 → 0 | 1 → 0 | 55.42218 → 0 | 0 → 0 |

### Exact completed-baseline provenance

| Edition | Retained complete baseline | Scope |
| --- | --- | --- |
| AR147_FR_lecture | review_147_129/typesetting/baseline/AR147_FR_lecture/AR147_FR_lecture.log | earliest retained completed run after restoration |
| AR147_FR_complet | review_147_129/typesetting/baseline/AR147_FR_complet/AR147_FR_complet.log | earliest retained completed run after restoration |
| AR147_EN_reading | review_147_129/typesetting/baseline/AR147_EN_reading/AR147_EN_reading.log | later retained successful run; first successful log was overwritten |
| AR147_EN_full | review_147_129/typesetting/baseline/AR147_EN_full/AR147_EN_full.log | earliest retained completed run after restoration |
| AR129_FR_lecture | review_147_129/typesetting/baseline/AR129_FR_lecture/AR129_FR_lecture.log | earliest retained completed run after restoration |
| AR129_FR_complet | review_147_129/typesetting/baseline/AR129_FR_complet/AR129_FR_complet.log | earliest retained completed run after restoration |
| AR129_EN_reading | review_147_129/typesetting/baseline/AR129_EN_reading/AR129_EN_reading.log | earliest retained completed run after restoration |
| AR129_EN_full | review_147_129/typesetting/baseline/AR129_EN_full/AR129_EN_full.log | earliest retained completed run after restoration |
| AR150_FR_lecture | review_topology/baseline/AR150_FR_lecture.log | earliest retained completed run after restoration |
| AR150_FR_complet | review_topology/baseline/AR150_FR_complet.log | earliest retained completed run after restoration |
| AR150_EN_reading | review_topology/baseline/AR150_EN_reading.log | earliest retained completed run after restoration |
| AR150_EN_full | review_topology/baseline/AR150_EN_full.log | earliest retained completed run after restoration |
| AR63_FR_lecture | review_algebra/layout_before/AR63_FR_lecture.log | earliest retained completed run after restoration |
| AR63_FR_complet | review_algebra/layout_before/AR63_FR_complet.log | earliest retained completed run after restoration |
| AR63_EN_reading | review_algebra/layout_before/AR63_EN_reading.log | earliest retained completed run after restoration |
| AR63_EN_full | review_algebra/layout_before/AR63_EN_full.log | earliest retained completed run after restoration |
| AR16_FR_lecture | review_algebra/layout_before/AR16_FR_lecture.log | earliest retained completed run after restoration |
| AR16_FR_complet | review_algebra/layout_before/AR16_FR_complet.log | earliest retained completed run after restoration |
| AR16_EN_reading | review_algebra/layout_before/AR16_EN_reading.log | earliest retained completed run after restoration |
| AR16_EN_full | review_algebra/layout_before/AR16_EN_full.log | earliest retained completed run after restoration |
| AR145_FR_lecture | review_topology/baseline/AR145_FR_lecture.log | earliest retained completed run after restoration |
| AR145_FR_complet | review_topology/baseline/AR145_FR_complet.log | earliest retained completed run after restoration |
| AR145_EN_reading | review_topology/baseline/AR145_EN_reading.log | earliest retained completed run after restoration |
| AR145_EN_full | review_topology/baseline/AR145_EN_full.log | earliest retained completed run after restoration |
| AR143_FR_lecture | review_topology/baseline/AR143_FR_lecture.log | earliest retained completed run after restoration |
| AR143_FR_complet | review_topology/baseline/AR143_FR_complet.log | earliest retained completed run after restoration |
| AR143_EN_reading | review_topology/baseline/AR143_EN_reading.log | earliest retained completed run after restoration |
| AR143_EN_full | review_topology/baseline/AR143_EN_full.log | earliest retained completed run after restoration |
| AR120_FR_lecture | qa/AR120/baseline/AR120_FR_lecture.log | earliest retained completed run after restoration |
| AR120_FR_complet | qa/AR120/baseline/AR120_FR_complet.log | earliest retained completed run after restoration |
| AR120_EN_reading | qa/AR120_EN_reading/baseline.log | earliest retained completed run after restoration |
| AR120_EN_full | qa/AR120_EN_full/baseline.log | earliest retained completed run after restoration |
| AR-SGA7-PICARD_FR_lecture | review_algebra/layout_before/AR-SGA7-PICARD_FR_lecture.log | earliest retained completed run after restoration |
| AR-SGA7-PICARD_FR_complet | review_algebra/layout_before/AR-SGA7-PICARD_FR_complet.log | earliest retained completed run after restoration |
| AR-SGA7-PICARD_EN_reading | review_algebra/layout_before/AR-SGA7-PICARD_EN_reading.log | earliest retained completed run after restoration |
| AR-SGA7-PICARD_EN_full | review_algebra/layout_before/AR-SGA7-PICARD_EN_full.log | earliest retained completed run after restoration |
| AR-ASPHERICITY_FR_lecture | review_algebra/layout_before/AR-ASPHERICITY_FR_lecture.log | earliest retained completed run after restoration |
| AR-ASPHERICITY_FR_complet | review_algebra/layout_before/AR-ASPHERICITY_FR_complet.log | earliest retained completed run after restoration |
| AR-ASPHERICITY_EN_reading | review_algebra/layout_before/AR-ASPHERICITY_EN_reading.log | earliest retained completed run after restoration |
| AR-ASPHERICITY_EN_full | review_algebra/layout_before/AR-ASPHERICITY_EN_full.log | earliest retained completed run after restoration |

### Earlier and intermediate diagnostic logs

These are historical evidence, not an additional delivered edition. They also contribute overflow locations to the required visual sample.

| Log | Completed PDF? | All / >2pt boxes | Max pt | Missing chars | Errors |
| --- | --- | --- | --- | --- | --- |
| review_147_129/typesetting/initial_failed_logs/AR147_FR_lecture.log | yes | 1 / 0 | 0.00525 | 2 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR147_FR_complet.log | yes | 3 / 2 | 308.1541 | 2 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR147_EN_reading.log | no — partial attempt | 0 / 0 | 0 | 0 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR147_EN_full.log | no — partial attempt | 3 / 3 | 381.59573 | 0 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR129_FR_lecture.log | no — partial attempt | 1 / 1 | 77.00983 | 0 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR129_FR_complet.log | no — partial attempt | 1 / 1 | 26.02994 | 0 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR129_EN_reading.log | no — partial attempt | 2 / 2 | 85.72188 | 0 | 0 |
| review_147_129/typesetting/initial_failed_logs/AR129_EN_full.log | no — partial attempt | 2 / 2 | 30.14127 | 0 | 0 |
| review_algebra/layout_before/AR63_FR_lecture.round2.log | yes | 3 / 0 | 0.03783 | 0 | 0 |
| review_algebra/layout_before/AR63_FR_complet.round2.log | yes | 3 / 0 | 0.03783 | 0 | 0 |
| review_algebra/layout_before/AR16_FR_lecture.round2.log | yes | 1 / 1 | 4.66772 | 1 | 0 |
| review_algebra/layout_before/AR16_FR_complet.initial-failed.log | no — partial attempt | 9 / 8 | 210.40399 | 2 | 0 |
| review_algebra/layout_before/AR16_FR_complet.round2.log | yes | 1 / 1 | 4.66772 | 1 | 0 |
| review_algebra/layout_before/AR-SGA7-PICARD_FR_complet.initial-failed.log | no — partial attempt | 4 / 1 | 57.98563 | 0 | 1 |
| review_algebra/layout_before/AR-SGA7-PICARD_FR_complet.round4.log | yes | 3 / 0 | 0.00792 | 0 | 0 |
| review_algebra/layout_before/AR-SGA7-PICARD_EN_full.initial-failed.log | no — partial attempt | 4 / 1 | 20.94978 | 0 | 0 |
| review_algebra/layout_before/AR-SGA7-PICARD_EN_full.round4.log | yes | 3 / 0 | 0.00792 | 0 | 0 |

## Source marks and actual PDF links

**Annotated items** includes insertions, deletions, margin notes, scan marks, manuscript-page marks, doubts and illegible passages. **Required source IDs** counts scan marks, manuscript-page marks, doubts and illegible passages, including nested marks and marks inside cancellations. These IDs must be linked in every edition. Manuscript-page marks are also shown separately.

**Registered IDs** is the unique source-marker inventory used for PDF links. **Named runs** counts actual PDF link annotations with source-marker names. **Raw links** counts all PDF link annotations, including ordinary links. A single annotation can carry several nested source IDs, while a source mark can appear in several runs after wrapping or repetition in the full apparatus. Consequently, raw link counts cannot be substituted for unique-source coverage.

**Anchor-only** identifies required marks with no direct visible-content run, but with a working scan anchor. This preserves access to doubts inside canceled material omitted from reading editions. They are covered IDs, not missing links. Direct and anchor runs remain separate in logs/*.ar-links.tsv. The root gate checked each named PDF annotation against the exact archival viewer URL and scan number.

| Edition | Scans | Annotated items | Required IDs found / expected | Mspage found / expected | Registered IDs | Named runs | Raw links | Anchor-only |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AR147_FR_lecture | 189 | 3337 | 1683 / 1683 | 139 / 139 | 1683 | 1038 | 1040 | 715 |
| AR147_FR_complet | 189 | 3337 | 1683 / 1683 | 139 / 139 | 1683 | 5618 | 5620 | 1 |
| AR147_EN_reading | 189 | 3337 | 1683 / 1683 | 139 / 139 | 1683 | 1040 | 1042 | 715 |
| AR147_EN_full | 189 | 3337 | 1683 / 1683 | 139 / 139 | 1683 | 5622 | 5624 | 1 |
| AR129_FR_lecture | 111 | 884 | 401 / 401 | 46 / 46 | 401 | 316 | 318 | 94 |
| AR129_FR_complet | 111 | 884 | 401 / 401 | 46 / 46 | 401 | 1071 | 1073 | 0 |
| AR129_EN_reading | 111 | 884 | 401 / 401 | 46 / 46 | 401 | 315 | 317 | 95 |
| AR129_EN_full | 111 | 884 | 401 / 401 | 46 / 46 | 401 | 1071 | 1073 | 1 |
| AR150_FR_lecture | 77 | 2271 | 1143 / 1143 | 45 / 45 | 1143 | 688 | 690 | 476 |
| AR150_FR_complet | 77 | 2271 | 1143 / 1143 | 45 / 45 | 1143 | 3997 | 3999 | 5 |
| AR150_EN_reading | 77 | 2271 | 1143 / 1143 | 45 / 45 | 1143 | 687 | 689 | 477 |
| AR150_EN_full | 77 | 2271 | 1143 / 1143 | 45 / 45 | 1143 | 4001 | 4003 | 6 |
| AR63_FR_lecture | 90 | 606 | 338 / 338 | 24 / 24 | 338 | 224 | 226 | 140 |
| AR63_FR_complet | 90 | 606 | 338 / 338 | 24 / 24 | 338 | 1023 | 1025 | 0 |
| AR63_EN_reading | 90 | 606 | 338 / 338 | 24 / 24 | 338 | 224 | 226 | 140 |
| AR63_EN_full | 90 | 606 | 338 / 338 | 24 / 24 | 338 | 1021 | 1023 | 0 |
| AR16_FR_lecture | 52 | 1303 | 621 / 621 | 46 / 46 | 621 | 328 | 330 | 310 |
| AR16_FR_complet | 52 | 1303 | 621 / 621 | 46 / 46 | 621 | 2167 | 2169 | 0 |
| AR16_EN_reading | 52 | 1303 | 621 / 621 | 46 / 46 | 621 | 330 | 332 | 310 |
| AR16_EN_full | 52 | 1303 | 621 / 621 | 46 / 46 | 621 | 2170 | 2172 | 0 |
| AR145_FR_lecture | 36 | 920 | 485 / 485 | 45 / 45 | 485 | 299 | 301 | 191 |
| AR145_FR_complet | 36 | 920 | 485 / 485 | 45 / 45 | 485 | 1684 | 1686 | 0 |
| AR145_EN_reading | 36 | 920 | 485 / 485 | 45 / 45 | 485 | 299 | 301 | 191 |
| AR145_EN_full | 36 | 920 | 485 / 485 | 45 / 45 | 485 | 1684 | 1686 | 0 |
| AR143_FR_lecture | 31 | 525 | 341 / 341 | 47 / 47 | 341 | 269 | 271 | 76 |
| AR143_FR_complet | 31 | 525 | 341 / 341 | 47 / 47 | 341 | 978 | 980 | 1 |
| AR143_EN_reading | 31 | 525 | 341 / 341 | 47 / 47 | 341 | 269 | 271 | 76 |
| AR143_EN_full | 31 | 525 | 341 / 341 | 47 / 47 | 341 | 976 | 978 | 1 |
| AR120_FR_lecture | 24 | 530 | 292 / 292 | 35 / 35 | 292 | 220 | 222 | 78 |
| AR120_FR_complet | 24 | 530 | 292 / 292 | 35 / 35 | 292 | 892 | 894 | 0 |
| AR120_EN_reading | 24 | 530 | 292 / 292 | 35 / 35 | 292 | 218 | 220 | 78 |
| AR120_EN_full | 24 | 530 | 292 / 292 | 35 / 35 | 292 | 890 | 892 | 0 |
| AR-SGA7-PICARD_FR_lecture | 32 | 709 | 324 / 324 | 9 / 9 | 324 | 165 | 170 | 168 |
| AR-SGA7-PICARD_FR_complet | 32 | 709 | 324 / 324 | 9 / 9 | 324 | 1159 | 1164 | 0 |
| AR-SGA7-PICARD_EN_reading | 32 | 709 | 324 / 324 | 9 / 9 | 324 | 166 | 171 | 169 |
| AR-SGA7-PICARD_EN_full | 32 | 709 | 324 / 324 | 9 / 9 | 324 | 1161 | 1166 | 0 |
| AR-ASPHERICITY_FR_lecture | 16 | 365 | 198 / 198 | 9 / 9 | 198 | 121 | 125 | 82 |
| AR-ASPHERICITY_FR_complet | 16 | 365 | 198 / 198 | 9 / 9 | 198 | 663 | 667 | 0 |
| AR-ASPHERICITY_EN_reading | 16 | 365 | 198 / 198 | 9 / 9 | 198 | 121 | 125 | 82 |
| AR-ASPHERICITY_EN_full | 16 | 365 | 198 / 198 | 9 / 9 | 198 | 663 | 667 | 0 |

Across all forty editions there are 23,304 covered required source-ID instances out of 23,304, including 1,780 manuscript-page instances. The PDFs contain 45,848 named source-link runs and 45,948 raw link annotations. These are per-edition totals; deduplicating the archival IDs across languages and forms gives 5,826 required archival source IDs. No hyperlink count is described as a mathematical check.

## Measured resize floor, every edition

| Edition | Resize calls | Minimum ratio | Minimum effective / 11pt |
| --- | --- | --- | --- |
| AR147_FR_lecture | 8 | 0.832748 | 0.828963 |
| AR147_FR_complet | 8 | 0.832748 | 0.828963 |
| AR147_EN_reading | 8 | 0.832748 | 0.828963 |
| AR147_EN_full | 8 | 0.832748 | 0.828963 |
| AR129_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR129_FR_complet | 0 | 1.000000 | 1.000000 |
| AR129_EN_reading | 0 | 1.000000 | 1.000000 |
| AR129_EN_full | 0 | 1.000000 | 1.000000 |
| AR150_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR150_FR_complet | 0 | 1.000000 | 1.000000 |
| AR150_EN_reading | 0 | 1.000000 | 1.000000 |
| AR150_EN_full | 0 | 1.000000 | 1.000000 |
| AR63_FR_lecture | 3 | 0.995544 | 0.991019 |
| AR63_FR_complet | 3 | 0.995544 | 0.991019 |
| AR63_EN_reading | 3 | 0.995544 | 0.991019 |
| AR63_EN_full | 3 | 0.995544 | 0.991019 |
| AR16_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR16_FR_complet | 0 | 1.000000 | 1.000000 |
| AR16_EN_reading | 0 | 1.000000 | 1.000000 |
| AR16_EN_full | 0 | 1.000000 | 1.000000 |
| AR145_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR145_FR_complet | 0 | 1.000000 | 1.000000 |
| AR145_EN_reading | 0 | 1.000000 | 1.000000 |
| AR145_EN_full | 0 | 1.000000 | 1.000000 |
| AR143_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR143_FR_complet | 0 | 1.000000 | 1.000000 |
| AR143_EN_reading | 0 | 1.000000 | 1.000000 |
| AR143_EN_full | 0 | 1.000000 | 1.000000 |
| AR120_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR120_FR_complet | 0 | 1.000000 | 1.000000 |
| AR120_EN_reading | 0 | 1.000000 | 1.000000 |
| AR120_EN_full | 0 | 1.000000 | 1.000000 |
| AR-SGA7-PICARD_FR_lecture | 2 | 1.059021 | 1.054207 |
| AR-SGA7-PICARD_FR_complet | 3 | 1.059021 | 1.054207 |
| AR-SGA7-PICARD_EN_reading | 2 | 1.059021 | 1.054207 |
| AR-SGA7-PICARD_EN_full | 3 | 1.059021 | 1.054207 |
| AR-ASPHERICITY_FR_lecture | 0 | 1.000000 | 1.000000 |
| AR-ASPHERICITY_FR_complet | 0 | 1.000000 | 1.000000 |
| AR-ASPHERICITY_EN_reading | 0 | 1.000000 | 1.000000 |
| AR-ASPHERICITY_EN_full | 0 | 1.000000 | 1.000000 |

## Actual rendered and viewed physical pages

The page numbers below are one-based positions in the delivered PDF, not archival scan numbers. Each table entry lists the worker's planned rendered sample and actual inspected sample. The generator validates every retained PNG by re-rasterizing that page from the current PDF in memory at 1.5×, then comparing dimensions, channels and every pixel. This automated comparison is a freshness check; the human/model observations remain in the named inspection ledgers and are not generated by this script.

Current inspection PDF hashes bind AR147/AR129 directly. Algebra's final inspection rows are bound by the current BOOK_QA hash and each rendered folder's PDF_SHA256.txt. AR120's current-hash BOOK_QA row records the actual viewed pages. For the topology volumes, a current-hash inspection row or the recorded prior-view → identical-final-raster chain is required. Changed sample images were re-viewed and have new inspection rows.

The overflow check includes every positive horizontal or vertical overflow found in the retained baseline, intermediate, aborted and final logs, with all final physical pages associated with that source span. This includes accepted sub-2pt warnings. The samples also span early, middle and late text; front matter, repaired diagrams, apparatus and editorial notices are included where selected in the workers' ledgers.

| Edition | Rendered pages | Actually viewed pages | Current raster validations | Ledger |
| --- | --- | --- | --- | --- |
| AR147_FR_lecture | 1, 2, 3, 7, 36, 50, 76, 99, 141, 142, 146, 147, 148, 156, 177, 197, 198 | 1, 2, 3, 7, 36, 50, 76, 99, 141, 142, 146, 147, 148, 156, 177, 197, 198 | 17 | review_147_129/typesetting/INSPECTION.tsv |
| AR147_FR_complet | 1, 2, 3, 7, 45, 46, 85, 119, 120, 170, 246, 247, 248, 249, 250, 251, 255, 256, 257, 258, 259, 273, 274, 275, 309, 310, 339, 340 | 1, 2, 3, 7, 45, 46, 85, 119, 120, 170, 246, 247, 248, 249, 250, 251, 255, 256, 257, 258, 259, 273, 274, 275, 309, 310, 339, 340 | 28 | review_147_129/typesetting/INSPECTION.tsv |
| AR147_EN_reading | 1, 2, 3, 7, 36, 50, 76, 99, 141, 142, 146, 147, 148, 156, 177, 197, 198 | 1, 2, 3, 7, 36, 50, 76, 99, 141, 142, 146, 147, 148, 156, 177, 197, 198 | 17 | review_147_129/typesetting/INSPECTION.tsv |
| AR147_EN_full | 1, 2, 3, 7, 45, 46, 85, 118, 119, 170, 246, 247, 248, 249, 250, 251, 255, 256, 257, 258, 259, 273, 274, 275, 309, 310, 339, 340 | 1, 2, 3, 7, 45, 46, 85, 118, 119, 170, 246, 247, 248, 249, 250, 251, 255, 256, 257, 258, 259, 273, 274, 275, 309, 310, 339, 340 | 28 | review_147_129/typesetting/INSPECTION.tsv |
| AR129_FR_lecture | 1, 2, 3, 7, 31, 50, 62, 84, 92, 101, 102, 103, 109, 110, 111, 115, 117, 120, 122, 123 | 1, 2, 3, 7, 31, 50, 62, 84, 92, 101, 102, 103, 109, 110, 111, 115, 117, 120, 122, 123 | 20 | review_147_129/typesetting/INSPECTION.tsv |
| AR129_FR_complet | 1, 2, 3, 7, 38, 50, 76, 90, 91, 115, 121, 122, 123, 124, 125, 126, 134, 135, 136, 137, 142, 144, 149, 152, 153 | 1, 2, 3, 7, 38, 50, 76, 90, 91, 115, 121, 122, 123, 124, 125, 126, 134, 135, 136, 137, 142, 144, 149, 152, 153 | 25 | review_147_129/typesetting/INSPECTION.tsv |
| AR129_EN_reading | 1, 2, 3, 7, 31, 50, 62, 84, 85, 94, 103, 104, 105, 111, 112, 113, 117, 119, 122, 124, 125 | 1, 2, 3, 7, 31, 50, 62, 84, 85, 94, 103, 104, 105, 111, 112, 113, 117, 119, 122, 124, 125 | 21 | review_147_129/typesetting/INSPECTION.tsv |
| AR129_EN_full | 1, 2, 3, 7, 38, 50, 76, 90, 91, 115, 121, 122, 123, 124, 125, 126, 134, 135, 136, 137, 142, 144, 149, 152, 153 | 1, 2, 3, 7, 38, 50, 76, 90, 91, 115, 121, 122, 123, 124, 125, 126, 134, 135, 136, 137, 142, 144, 149, 152, 153 | 25 | review_147_129/typesetting/INSPECTION.tsv |
| AR150_FR_lecture | 1, 2, 3, 7, 8, 9, 16, 18, 23, 39, 46, 52, 53, 61, 68, 86, 87, 90, 91 | 1, 2, 3, 7, 8, 9, 16, 18, 23, 39, 46, 52, 53, 61, 68, 86, 87, 90, 91 | 19 | review_topology/VISUAL_QA.tsv |
| AR150_FR_complet | 1, 2, 3, 7, 11, 12, 13, 14, 15, 16, 17, 18, 33, 34, 35, 36, 40, 41, 53, 89, 90, 91, 92, 106, 124, 125, 126, 127, 146, 147, 148, 158, 203, 204, 205, 210, 211 | 1, 2, 3, 7, 11, 12, 13, 14, 15, 16, 17, 18, 33, 34, 35, 36, 40, 41, 53, 89, 90, 91, 92, 106, 124, 125, 126, 127, 146, 147, 148, 158, 203, 204, 205, 210, 211 | 37 | review_topology/VISUAL_QA.tsv |
| AR150_EN_reading | 1, 2, 3, 7, 8, 9, 16, 18, 23, 39, 46, 52, 53, 61, 68, 86, 87, 90, 91 | 1, 2, 3, 7, 8, 9, 16, 18, 23, 39, 46, 52, 53, 61, 68, 86, 87, 90, 91 | 19 | review_topology/VISUAL_QA.tsv |
| AR150_EN_full | 1, 2, 3, 7, 11, 12, 13, 14, 15, 16, 17, 18, 33, 34, 35, 36, 40, 41, 53, 89, 90, 91, 92, 106, 124, 125, 126, 127, 146, 147, 148, 158, 203, 204, 205, 210, 211 | 1, 2, 3, 7, 11, 12, 13, 14, 15, 16, 17, 18, 33, 34, 35, 36, 40, 41, 53, 89, 90, 91, 92, 106, 124, 125, 126, 127, 146, 147, 148, 158, 203, 204, 205, 210, 211 | 37 | review_topology/VISUAL_QA.tsv |
| AR63_FR_lecture | 7, 13, 14, 15, 16, 17, 20, 35, 70, 85, 86, 104 | 7, 13, 14, 15, 16, 17, 20, 35, 70, 85, 86, 104 | 12 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR63_FR_complet | 7, 16, 17, 18, 19, 20, 21, 22, 23, 26, 27, 45, 91, 103, 104, 135 | 7, 16, 17, 18, 19, 20, 21, 22, 23, 26, 27, 45, 91, 103, 104, 135 | 16 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR63_EN_reading | 7, 13, 14, 15, 16, 17, 20, 35, 70, 85, 86, 104 | 7, 13, 14, 15, 16, 17, 20, 35, 70, 85, 86, 104 | 12 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR63_EN_full | 7, 16, 17, 18, 19, 20, 21, 22, 23, 26, 27, 45, 90, 102, 103, 134 | 7, 16, 17, 18, 19, 20, 21, 22, 23, 26, 27, 45, 90, 102, 103, 134 | 16 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR16_FR_lecture | 7, 8, 9, 20, 27, 28, 30, 36, 40, 43, 59 | 7, 8, 9, 20, 27, 28, 30, 36, 40, 43, 59 | 11 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR16_FR_complet | 7, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 45, 72, 73, 74, 77, 78, 79, 87, 88, 89, 90, 91, 92, 104, 105, 134 | 7, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 45, 72, 73, 74, 77, 78, 79, 87, 88, 89, 90, 91, 92, 104, 105, 134 | 28 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR16_EN_reading | 7, 8, 9, 20, 27, 28, 30, 36, 40, 43, 59 | 7, 8, 9, 20, 27, 28, 30, 36, 40, 43, 59 | 11 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR16_EN_full | 7, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 45, 72, 73, 74, 77, 78, 79, 87, 88, 89, 90, 91, 92, 104, 105, 134 | 7, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 45, 72, 73, 74, 77, 78, 79, 87, 88, 89, 90, 91, 92, 104, 105, 134 | 28 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR145_FR_lecture | 1, 2, 3, 6, 7, 10, 17, 21, 32, 41, 42 | 1, 2, 3, 6, 7, 10, 17, 21, 32, 41, 42 | 11 | review_topology/VISUAL_QA.tsv |
| AR145_FR_complet | 1, 2, 3, 6, 7, 8, 23, 33, 34, 35, 36, 46, 69, 91, 92 | 1, 2, 3, 6, 7, 8, 23, 33, 34, 35, 36, 46, 69, 91, 92 | 15 | review_topology/VISUAL_QA.tsv |
| AR145_EN_reading | 1, 2, 3, 6, 7, 10, 17, 21, 32, 41, 42 | 1, 2, 3, 6, 7, 10, 17, 21, 32, 41, 42 | 11 | review_topology/VISUAL_QA.tsv |
| AR145_EN_full | 1, 2, 3, 6, 7, 8, 23, 33, 34, 35, 46, 69, 91, 92 | 1, 2, 3, 6, 7, 8, 23, 33, 34, 35, 46, 69, 91, 92 | 14 | review_topology/VISUAL_QA.tsv |
| AR143_FR_lecture | 1, 2, 3, 7, 9, 18, 28, 30, 34, 35, 36, 37 | 1, 2, 3, 7, 9, 18, 28, 30, 34, 35, 36, 37 | 12 | review_topology/VISUAL_QA.tsv |
| AR143_FR_complet | 1, 2, 3, 7, 11, 12, 16, 27, 28, 31, 46, 50, 56, 57, 58, 59, 60, 61, 62 | 1, 2, 3, 7, 11, 12, 16, 27, 28, 31, 46, 50, 56, 57, 58, 59, 60, 61, 62 | 19 | review_topology/VISUAL_QA.tsv |
| AR143_EN_reading | 1, 2, 3, 7, 9, 18, 28, 30, 34, 35, 36, 37 | 1, 2, 3, 7, 9, 18, 28, 30, 34, 35, 36, 37 | 12 | review_topology/VISUAL_QA.tsv |
| AR143_EN_full | 1, 2, 3, 7, 11, 12, 16, 27, 28, 31, 46, 50, 56, 57, 58, 59, 60, 61, 62 | 1, 2, 3, 7, 11, 12, 16, 27, 28, 31, 46, 50, 56, 57, 58, 59, 60, 61, 62 | 19 | review_topology/VISUAL_QA.tsv |
| AR120_FR_lecture | 1, 2, 3, 7, 8, 16, 23, 30, 31 | 1, 2, 3, 7, 8, 16, 23, 30, 31 | 9 | review_integration/BOOK_QA.tsv |
| AR120_FR_complet | 1, 2, 3, 7, 14, 28, 41, 54, 55 | 1, 2, 3, 7, 14, 28, 41, 54, 55 | 9 | review_integration/BOOK_QA.tsv |
| AR120_EN_reading | 1, 2, 3, 7, 8, 16, 23, 30, 31 | 1, 2, 3, 7, 8, 16, 23, 30, 31 | 9 | review_integration/BOOK_QA.tsv |
| AR120_EN_full | 1, 2, 3, 7, 14, 28, 41, 54, 55 | 1, 2, 3, 7, 14, 28, 41, 54, 55 | 9 | review_integration/BOOK_QA.tsv |
| AR-SGA7-PICARD_FR_lecture | 7, 8, 9, 10, 13, 14, 26, 27, 30, 32, 36, 38, 39, 40 | 7, 8, 9, 10, 13, 14, 26, 27, 30, 32, 36, 38, 39, 40 | 14 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-SGA7-PICARD_FR_complet | 7, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 28, 43, 44, 45, 46, 55, 56, 57, 58, 62, 63, 64, 65, 66, 67, 74, 75, 76, 78, 79, 80, 81, 82, 83, 84 | 7, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 28, 43, 44, 45, 46, 55, 56, 57, 58, 62, 63, 64, 65, 66, 67, 74, 75, 76, 78, 79, 80, 81, 82, 83, 84 | 37 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-SGA7-PICARD_EN_reading | 7, 8, 9, 10, 13, 14, 26, 27, 30, 32, 36, 38, 39, 40 | 7, 8, 9, 10, 13, 14, 26, 27, 30, 32, 36, 38, 39, 40 | 14 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-SGA7-PICARD_EN_full | 7, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 28, 43, 44, 45, 46, 55, 56, 57, 58, 62, 63, 64, 65, 66, 67, 74, 75, 76, 78, 79, 80, 81, 82, 83, 84 | 7, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 28, 43, 44, 45, 46, 55, 56, 57, 58, 62, 63, 64, 65, 66, 67, 74, 75, 76, 78, 79, 80, 81, 82, 83, 84 | 37 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-ASPHERICITY_FR_lecture | 7, 9, 12, 13, 17, 19, 25 | 7, 9, 12, 13, 17, 19, 25 | 7 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-ASPHERICITY_FR_complet | 7, 15, 16, 17, 18, 19, 20, 21, 31, 45 | 7, 15, 16, 17, 18, 19, 20, 21, 31, 45 | 10 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-ASPHERICITY_EN_reading | 7, 9, 12, 13, 17, 25 | 7, 9, 12, 13, 17, 25 | 6 | review_algebra/VISUAL_INSPECTIONS.tsv |
| AR-ASPHERICITY_EN_full | 7, 15, 16, 17, 18, 19, 20, 21, 31, 35, 45 | 7, 15, 16, 17, 18, 19, 20, 21, 31, 35, 45 | 11 | review_algebra/VISUAL_INSPECTIONS.tsv |

### Current PDF hashes

These are the hashes against which receipts and visual evidence were checked.

| Edition | SHA-256 |
| --- | --- |
| AR147_FR_lecture | a5fdfb4921e0ff2840015f1576b531a2609d87447c603d3e4c5c3658250f3c5f |
| AR147_FR_complet | ef932dc9325600abf564867545dd591579711eb015b58e683c9247323377fd0d |
| AR147_EN_reading | c3b8a67dbf7ca91451750182417e65cdc1f0953537b7da6c0d5c11f29071173c |
| AR147_EN_full | ebbe7cc72e315529bc276acf7e3597cfa991cd2e61f00900e4887294c66af03c |
| AR129_FR_lecture | cb960419910dfaab1e943cf1cf261bd9cb9f0e494682cc66720107adf08f29c5 |
| AR129_FR_complet | 88c62e9bc6d6a0b578075da29cd750e3b531729a7bb2b092436335ed33efa7d2 |
| AR129_EN_reading | 92dac6f92cace46b3d61e4ddc4133e22627a63eeaea524e14df386eb00fd0d27 |
| AR129_EN_full | 96f91f12dc7598086b5fb4a727d3fda9225ff173ba6275fad5e0bc7c2d4d5157 |
| AR150_FR_lecture | e1733740cc64a6b3abc340df0bf61153af084846f902e38b0d68d4f8a2e37664 |
| AR150_FR_complet | e96b3fd327a90de2a6f18c5038fc2383375a6a832fd0d8a9b2ff6d0fb9baa349 |
| AR150_EN_reading | 57d42ff130b69921c18c9fa4963907e63efe8a1ebb2791d128d5740c76bd9a4d |
| AR150_EN_full | e7398e05dd8b043555a23e594e9e72b00fd5743079e026d592deab82a8c0a113 |
| AR63_FR_lecture | a7aa47fc3f54fa4c89ec6de0897190239ecf946f8b0c19afe66311515bdcc4d9 |
| AR63_FR_complet | e2cb52806e8109725bfd11dc5d57b5b0a2a6492e738340727596fc400b8c7b74 |
| AR63_EN_reading | d3bee57b3675edb4cc3338617a993befe2e55977fa370cfdb4438ecd8c307e3f |
| AR63_EN_full | 3273833fe5702c0d15837376f804064da4d55fdf30fbd8bc25eaea8c8ae73242 |
| AR16_FR_lecture | 2e6d855bab3aebba24e866af08201aba7c9d61aef1a96525516942eb939dab29 |
| AR16_FR_complet | 28ae2477fa384ed32ebaf6c8be9a68d8df604a1f644d48353156b11841157f4f |
| AR16_EN_reading | 1460276e8c1e8098b2c867e0eb372eb81ce7e5713720b98e3f7983bc5a9605f4 |
| AR16_EN_full | 674522a2918a1215b631732d376e9c0b29820a0fc512ad050131d9a18ae40c14 |
| AR145_FR_lecture | fa6ead97027f7308c6df1d900acb5d2d1d97a773f229d4a43cd96d91d0664d75 |
| AR145_FR_complet | 27c8e5d96cd4e6e32cee999a7b19ffd4d285fa66ac4bdc6f94d5ed53c7a71bab |
| AR145_EN_reading | 6b120cc9cafd41cac138ee4541c1a61c7e97edff3b6820db8704427ab0f72542 |
| AR145_EN_full | 24809c01c16365750931646a3bc58325d0d66354f768995674b14fbf95bc76df |
| AR143_FR_lecture | 1e5357b8ca57649229ae17a3ed3fbb892490d87ed10dce6ecf74ee65f84f73a4 |
| AR143_FR_complet | d1742cf287a91774cf3ca4f004efc96246c6ff30de113624f9d5140da9e79f39 |
| AR143_EN_reading | a2c6bfa0de4075bcc24c85fb745fce48ebf61b219b4b8582c0c7dcd4695e4a60 |
| AR143_EN_full | aba031a328097cc486cd887514e6b45084365feb5a4303abe519f41af8ea6cda |
| AR120_FR_lecture | 071cf34be87643bd1110103128fc524fff20b0abd60dbe6c7c14b8836ea3e150 |
| AR120_FR_complet | c1834d8739a515367529f1fbd9b2751de47c38aee7eb5c9c5f67447e9e6c24db |
| AR120_EN_reading | 4f6dc4f878433e0b10176fb02ede0641333c403a121e03345c0a3dd6dba14ba7 |
| AR120_EN_full | e2182ecf6ae12ff007f478fb80888fd72d4ad63a3b12ffe175628b23bf2f1f54 |
| AR-SGA7-PICARD_FR_lecture | ad15deeac2f631a5cd6b439ceb6ec980457c70a0f53b93ec37056fdcf92416c0 |
| AR-SGA7-PICARD_FR_complet | 6d3155a469fabb045d898ca000ac2d25ee4502c04ecaa5c0739d74e536bce575 |
| AR-SGA7-PICARD_EN_reading | cefa82580fd466a7b499a5a428452d561a3df95d3efbf5f388b2539a4b52afb0 |
| AR-SGA7-PICARD_EN_full | e14b00de2e96343d7974d55d0bef96792b0c8eda448324206d9cb14e177bd2ae |
| AR-ASPHERICITY_FR_lecture | 6cae61d6073b4092877aaa9a1292bb178e04a0ee2ef88bf183c744fe513c21c8 |
| AR-ASPHERICITY_FR_complet | e793e265111bbfe7bd5eaf6f505fc57208ead5c98f5b29ff6f180d14b9ecca6f |
| AR-ASPHERICITY_EN_reading | 1d1f925a752a52260adee7960d51c4a5375fdef58633c48d8518059b1af5ad29 |
| AR-ASPHERICITY_EN_full | a2ddcb8df4136b4b0467824fc5aee66c2b2077070bf244f4ea31be1b1ed0d4ec |

## Presentation repairs and verification limits

Presentation changes are source-local substitutions applied by the build script to generated reader source. The raw French and the mathematical readings of english_new remain the source of record. Exact substitutions are in scripts/*presentation_patches*.json; worker mappings and observations are in review_topology/PRESENTATION_CHANGES.tsv, review_147_129/typesetting/PRESENTATION_CHANGES.tsv, and review_algebra/PRESENTATION_REPAIRS.tsv.

The repair methods include breaking long displays at existing mathematical boundaries, spacing diagrams locally, carrying canceled diagrams' local styles into the apparatus, placing ordinary accented labels in text mode, using a landscape page for the elliptic-curve classification table, and keeping margin material within the sheet. A visually colliding English diagram on 147_scan138 required a repair despite a clean width log; its changed page was inspected again. The 129_scan112 notice describes the absence of transcribed body text, without asserting anything about the unseen scan.

No scan image was used to settle a transcription. Neither successful typesetting nor a visual inspection establishes a mathematical statement. Linguistic decisions and suspected readings remain in their separate review tables; actual mathematical checks remain in CHECK_EVENTS.tsv.

## Reproduction and refusal conditions

Run from the deliverable directory:

    python scripts/verify_deliverable.py
    python scripts/write_typesetting_report.py

The second command reads the final root audits, the live receipts and source/master hashes, link/scan/scale inventories, retained baseline logs, worker BOOK_QA tables, and inspection evidence. It writes this report and qa/TYPESETTING_SUMMARY.json only. It does not rebuild or change the PDFs. Use --check-only to validate without replacing either output. A custom --root or --source can locate the same package and original source tree.

The command exits nonzero and labels the report INCOMPLETE if an edition is missing, a receipt or audit is stale, source coverage fails, a numerical limit fails, any planned or historical-overflow page lacks an actual view, an image differs from its current PDF, or evidence changes while the report is being assembled. It never manufactures a successful baseline or converts rendering alone into a visual-inspection claim.
