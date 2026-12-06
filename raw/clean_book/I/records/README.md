# Book I working edition

15,232 of 20,800 original places and 109 of 109 added priority claims have decision records. All 506 required first-only full readings and 440 historical English reconciliations are carried from checkpoint 07. Documentary-only dispositions are distinguished in CHECK_EVENTS.tsv from examinations of manuscript ink.

10,435 French change records and 13,210 uncertainty/illegibility marks are present. REMAINING.tsv includes status (open or indecipherable).

## Working files

DECISIONS.tsv records each inspected place. CHECK_EVENTS.tsv gives its check and result. READING_FLAGS.tsv distinguishes a source slip from a misreading or a misplaced editorial claim. CHANGES_FR.tsv and CHANGES_EN.tsv contain the changes, with additional by-eye findings in EXTRA.tsv. FULL_READ.tsv lists only sheets compared in their entirety. REMAINING.tsv enumerates doubtful and unread marks still present in the current text. SOURCES.tsv gives external archival citations, URLs, hashes and pages used. FEEDBACK.md and OPEN_DECISIONS.md retain observations and editorial decisions by batch. VALIDATION.txt is the supplied checker’s output on this working tree. TYPESETTING.md distinguishes the unedited measurements from publication QA.

## Restore

Unpack the four original archives into one directory. Unpack this ZIP over that directory and run python work/scripts/restore_checkpoint.py there. BASE_REUSE.tsv maps unchanged output pages to their exact supplied file and SHA-256. EDITED_PAGES.tsv identifies all newly written page files. The two lists reconstruct the complete French and English page trees while keeping the attached source bytes out of the ZIP. Ownership and publication exclusions in edition 2 are recorded separately from availability of page files.

## Continue the checks

The work directories retain independent check records, corrected-page fragments, supporting scripts, and labelled close-ups. For continuation fragments, run python work/continuation/integrate_resume.py; do not run the old collector over them. Only count a targeted scan check after examining the source, and only count a first-only sheet when its entire text has been compared. English reconciliation work in progress is in work/english. For the completion test, run python tools/check_clean_book.py out. The original check program and manuscript images come from the attached archives.

The supplied manifest was verified for all 8,792 entries, including byte length, SHA-256 and archive membership. Some tier-1 references point outside the supplied cote or sheet. For each such reference consult the decision and its stated external archival comparison. Telegram 001 was read at continuation intake; its four instructions are installed. See work/continuation/TELEGRAMS.tsv.


## Current CP26 continuation snapshot

Checkpoint27 uses SNAPSHOT_LOGICAL_MANIFEST.tsv, SNAPSHOT_SOURCE_REUSE.tsv, SNAPSHOT_DUPLICATES.tsv and RESTORE_SNAPSHOT.py for exact recovery with supplied sources. No unchanged source bytes or earlier checkpoint ZIP is embedded. The551 recovered earlier decisions retain their original attribution;84 new decisions were made in this continuation. Telegrams001–004 are incorporated. The four books remain unbuilt, and the task is not complete.
