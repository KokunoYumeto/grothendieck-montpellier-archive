# READERS III — checkpoint 01

Scheduled interval:45 minutes from the recorded start at2026-12-04 19:55:20 UTC. The package records its actual creation time and digest separately.

## Messages

No incoming telegram has been taken in. This session has no callable Google Drive connector; no installation, approval, confirmation or sign-in has been opened. This message is included in the checkpoint, and work continues without Drive access.

## Completed work and current step

Part A is complete:85 outdated English pages were updated against the current French and23 missing English page files were supplied. All2,891 French and2,891 English page files are present.

Part B has passed the final72-cell gate. All11,564 scan visits reached their expected end; there are no compiler errors, missing characters, or overflows above2pt. All5,782 files are normalization-idempotent, with zero blocking lint findings and266 reviewed W9 warnings. The gate binds actual compiled page copies, source/style manifests, raw logs, exact scale dispositions and current files. No cell remains to rerun.

The first production form, `III_FR_lecture`, has been generated and its first complete book compilation is running. It is not yet a finished book. No later form has been started. The next steps are the first complete PDF's source/destination/link audit, before/after fill measurement, required image review, and any local repairs, before the next form.

## Errors and discrepancies found since the start

The complete error/repair register is `out/FIXES.tsv` and its chronological journals; exact diagnostics and retained before/after artifacts are in `out/work/standard/` and `out/evidence/`. It includes every finite TeX repair rather than only a selected sample. The main classes were unprotected TikZ alignment tokens; empty alignment cells; misplaced math boundaries around doubt alternatives; nested TikZ labels inheriting matrix hooks; ellipse parsing; wide formulas, diagrams and printer tables; unavailable glyphs in the selected font; empty canceled resize boxes; and source page breaks incompatible with continuous flow. Local reflow, native-font selection, spacing, guarded fitting and documented larger sheets address those classes without changing manuscript readings.

The mathematical underline macros did not form an atom, so an external subscript could attach to an already indexed interior symbol. The standard now groups the underlined expression as an atom; the full-cote tests cover the correction.

The compact metadata schema did not match the historical builder's expected files. The explicit adapter preserves the supplied page identities and credits without inventing missing per-page translator identities. The LM masters use scanpage in practice, not the marker name stated in the prompt.1,583 allocated identities were extracted in each language; five cover/blank identities remain explicitly unallocated.

Image review found overlapping arrow labels, landscape scan references too close to the physical edge, and a multiline cancellation initially marked across only one row. The final source repairs and actual image observations are retained. The source54% mathchoice records were evaluated but not shipped: allfour form-specific probes show only100% or72% glyph branches. The28 raw records remain visible with narrow, exact source/style/probe-bound dispositions. The minimum surviving measured fitting factor is71.5893%.

A preliminary word-sign regex could consume the brace of a surrounding doubt mark; independent review caught this before production building. Strictly balanced tokens and an independent exact-inversion/mark-nesting gate now pass for all2,891 French pages. One rotated mathematical equals sign at142/011 was incorrectly classified as prose in the preliminary table; it is now retained. The final projection records877 lexical token expansions, including hidden alternatives/deletions. Source page files are untouched by this projection.

Suspected transcription problems remain unchanged in `out/READING_FLAGS.tsv`, including three apparent inherited encoding artifacts on144/031. They are flags, not corrected readings or mathematical refutations.

## Statements proved or refuted

None. No mathematical statement or manuscript reading was independently checked. `CHECK_EVENTS.tsv` contains the required header and `none`.

## Material that could help a later run

Per-page model/translator attribution for inherited English pages would remove the documented compact-record credit gap. Scan-based decisions for the exact places in `READING_FLAGS.tsv` could settle the retained reading flags. Neither is required to continue this typesetting run, and no response is awaited.

## Resumption

Unpack this checkpoint over the original attachment, then run `python out/scripts/restore_work.py` from the package directory to reconstruct identical omitted diagnostic snapshots and install the modified walker/linter. The original source ZIP, downloaded dependency archives and prior checkpoints are not copied into this package. The current book build is work in progress; only the hash-bound completed gates are reported as complete.
