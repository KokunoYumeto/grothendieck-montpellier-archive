# Feedback on the Book VI production package

## What helped

The immutable MANIFEST, the current French pages, the older French used for the English, and ENGLISH_TODO made the translation update auditable. They support exact line comparisons, a record of every changed English line, and independent checks that unchanged English stayed unchanged. The current inventory also identified the two missing English leaves and the 1,637 stale English pages.

The edition-2 builder, normalizer, linter, standard-test runner, map, names and terminology provided a coherent starting point. Reusing their actual compilation and editorial behavior kept the four forms attached to the same edition. The complete-cote before/after matrix exposed markup failures that isolated line inspection would have missed. The reversible journals now preserve the exact input and output of each repair.

The source macros make the intended reading/full behavior explicit. They allowed linked uncertainty marks, unread places, cancelled passages and insertions to be checked individually. The source record and credit links also provided an evidential basis for honest provenance statements, including places where exact current English provenance remains unresolved.

The requirement to look at rendered pages was decisive. Logs exposed horizontal and vertical overflow, while actual images exposed crossed labels, cancelled material that left an empty page, cramped small lettering, rotated minipages with excessive empty space, and diagrams whose nominal size looked acceptable until compounded font context was measured. The before/after images and their observations are retained as evidence.

## What would make the next run easier

A reduced package should carry an explicit mapping from every current source identity to its edition-map position, including bibliographic leaves. Here the current inventory and the inherited map needed a finite reconciliation for 162-5/20. An explicit list would make that reconciliation a direct check at ingest.

Current per-page English provenance should travel with the current English file. A historical model credit is useful context, but it does not by itself identify the pass that produced a later English file. Exact pass IDs, model names and exposed effort settings would resolve the remaining credit questions without inference.

Large diagrams benefit from presentation metadata kept separate from the diplomatic transcription: their intended local width, rotation, font context, and whether a multi-line container is ordinary prose or a mathematical script. Several ordinary prose labels used standalone substack containers inside an already small font. Actual PDF measurements showed why an explicit outer font-size command alone did not establish their final lettering size. Genuine mathematical indices and the two notation-only stacks were retained.

TeX cell-font options and quoted arrow labels need separate scope accounting in a font census. Actual PDF measurements showed two labels that already had the intended size even though a lexical scan assigned them the smaller cell-font context. Retaining these measured exceptions avoided unnecessary changes.

Cancelled-only display and pen-trial blocks should suppress their reading-mode spacing as well as their ink. The complete cancelled payload must remain available to the full edition. A source-bound full-only wrapper supplied that behavior without changing the diplomatic page.

The compilation recorder should capture every input actually used by later production passes, including font caches first touched after discovery. The first complete diagnostic output omitted two such cache inputs from its initial inventory; it was retained as a diagnostic and replaced by a strictly captured first-success baseline. Interrupted runs and signals are reported as observed outcomes, without an unsupported diagnosis of their cause.

## Reusable results from this run

The package now includes exact current metadata, source and style projection journals, complete-cote tests, a strict compilation-input recorder, runtime scale evidence, physical-boundary and fill audits, actual-view ledgers, source-to-PDF coverage checks, and a full-edition strike-control comparison. The completion receipts identify which concrete PDF passed these checks; a prepared master, a rendered image, or an isolated object probe carries no completion claim.

No mathematical reading was adjudicated by these typesetting checks. The unresolved transcription questions remain in READING_FLAGS.tsv for a later scan review, and CHECK_EVENTS.tsv records none for mathematical statement checking.

## CLEAN_BOOK_VI continuation

Before deciding any manuscript reading, the continuation read READING_KNOWLEDGE.md. The paired examples for 162-5/46 have so far served only to test page identification and native-image registration. One successfully located the marked area against the Montpellier witness. The other gave comparable matches on neighboring pages. No cheat-sheet illustration or registration score has yet settled a reading in this continuation. Each later manuscript decision must record the specific example inspected and its effect.

The running edition benefited from retained SHA-256 hashes of the omitted masters, printed page rasters and overflow tables. They made it possible to distinguish two different French reading masters and to identify the original 37 printed overflows. A surviving source-to-physical-page table alongside the earlier checkpoint would have avoided regenerating the historical baseline for this purpose.

The reading knowledge and the cheat-sheet index were read before opening the ordered manuscript queue. Printed diagrams in Part R were checked against the edition and its source marks. No manuscript decision or individual cheat-sheet comparison is attributed to those print checks. A physical line or short neutral locator would have helped for the 480 page-level claims without one.

The historical French reading master preserved usable solutions for diagrams in which two labels occupied the same position. Its before-and-after source table made it possible to locate those diagrams in the later editions. On 134-8/73 the English “isomorphism ?” still crossed the return curve when placed at the position that cleared the French “iso ?”. The English proof required a wider chart. Keeping the physical page, the before-and-after diagram and its apparatus mode together would make that distinction easier to recover in a future edition.

## Recovering the supplied scan images

Telegram 001 made it possible to recover the exact grayscale witnesses. The university PDF, the physical page number, the grayscale transform, the JPEG quality and the manifest checksum together identify each photo. The recipe reproduced all 3,565 expected JPEGs, totalling 1,874,904,208 bytes. The source package would be easier to restore if the same recipe travelled alongside MANIFEST.tsv. The available Drive reader accepts a file of at most 268,435,456 bytes, which explains why it could list all four source archives but could not download them.
