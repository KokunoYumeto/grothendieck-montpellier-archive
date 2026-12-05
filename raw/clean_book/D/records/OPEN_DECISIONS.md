# Decisions about scope and procedure

## OD-001 — Source copies and required page deliverables
The prompt requires all 116 French and English page files after this run, including pages that need no textual change. These are explicitly requested transcriptions/translations and therefore fall under the prompt’s deliverable exception. They will be included. Input ZIPs, complete scans, unchanged edition tooling and other source documents will not be included. Required evidence closeups are included as requested.

## OD-002 — Drive access
At run start the Google Drive plugin was discoverable but not installed, and no Drive file tools were exposed. The prompt forbids opening connection or review flows. Therefore no Drive telegrams can be listed or accepted in this session; the last accepted telegram number is none. Checkpoints and their outgoing telegrams will be saved as requested using available persistent storage.

## OD-003 — Verifying actual work
The supplied checker is a structural gate, not evidence that a scan was read. A full-read record will be added only after visual comparison of that page. Decisions, crops, changed lines and English propagation will also be checked independently of its result.

## OD004 — A movement mark without a cancellation

Scan087 circles dans ce jeu and joins it by a leader to the position after Par suite. The supplied transcription inserted it at the destination but left the source occurrence active, making the reading edition repeat it. Encoding the old words as deleted would falsely assert a strikeout; dropping them would lose full-edition evidence. Decision: add a local `\movedfrom{...}` macro around the original occurrence and keep the existing inserted destination. Reading editions omit movedfrom; full editions identify the preserved source words explicitly as a movement record. The aligned English receives the same change; the minimal book extension and localized guide sentence document the macro. Apply this convention to any further equivalent move.

## OD005 — An obscured numeral without an honest second candidate

The pale marginal number groups on scan079 contain characters covered by darker ink. The original single-candidate `\unsure` notation is retained at D9/D59/D60, with `\illegible{1}` at the completely lost terminal digit. A forced second numeral would manufacture evidence; a second all-illegible alternative would add no information. These remain explicitly open, low-confidence, linked to their actual enlarged evidence, and enumerated in REMAINING. This applies only where no distinct alternative can be supported by surviving strokes.

## OD006 — French letter corrections without an English letter equivalent

D68 cancels the accidental g in identifigant; D73 adds agreement e in dégagée. Copying these literal letters into the corresponding English word produced a slash inside identified and an extraneous e after emerged. The English now gives the correct unchanged word; its full edition carries a short, explicit French-source correction footnote inside the existing `\ArchiveFullBlock` macro. Reading editions omit this note; full editions preserve the deletion/addition as French evidence. This applies when a source-letter correction has no meaningful English letter counterpart. Corrections with a natural English counterpart, such as pity→piety, retain their aligned replacement markup.

## OD007 — Intentional short front and closing matter

The prompt asks both to mend avoidable low-fill pages and to preserve the accepted masters’ unaffected title, guide, contents, chapter breaks, credits and rights layout. The measured low-fill pages contain the short guide/contents before the mandatory new chapter page, or final credits/rights/disposition matter after the complete body. Decision: retain these intentional short leaves, count them in the reported denominator, and inspect them with their neighbors. Do not inflate line spacing, shrink the whole book, reorganize the index or pull body text across a mandatory chapter break merely to conceal the metric. Any underfilled body page or avoidable gap would require a local repair; none was found in the accepted corrected PDFs. The final per-form measurements and actual views are in TYPESETTING.md and the linked reports.

## OD008 — Distinguishing an added single letter in the full edition

The full-edition visual check of D73 found that the existing handwriting macro prints a single token without its handwriting styling. The added e in dégagée was therefore present but indistinguishable from typed text. Options were a global style change, a new ad hoc macro, or the existing semantic insertion macro. Decision: encode this visibly separate handwritten addition as `dégagé\inserted{e}`, with the same French-source markup in the English full-only note. This uses the archive’s established addition convention, leaves the plain reading unchanged and affects only the confirmed addition. The crop was reinspected; the prior records and the final refinement are retained in `notes/D73_APPARATUS_REFINEMENT.json`. Full books and affected rendered pages are rebuilt and checked; unchanged earlier views are reusable only through exact page-image identity with their original provenance.
