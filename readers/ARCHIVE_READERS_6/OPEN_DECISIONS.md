# Decisions and unresolved source readings

This log records editorial and implementation choices. It does not replace the
page-level suspect-reading table and does not settle any manuscript reading.

## D001 — Number of sets

The prose mentions six sets, while `records/BOOKS.tsv` specifies ten. The explicit
table governs: all ten sets, twenty masters and forty editions are required.

## D002 — Empty change list and missing English

The archive has zero French-change hunks. `CHANGES_EN.tsv` therefore has a header
and no hunk rows. All 113 pages marked English missing require a prepared English
file; a blank page or an already-English source is copied without inventing text.

## D003 — Other authors and reused sheets

All 658 raw English pages are retained as requested. A reader uses a scan-linked
omission notice for material explicitly attributable to another author or an
unrelated reused sheet. `THIRD_PARTY.tsv` records the page-specific evidence.
Unassigned handwriting is not attributed to Grothendieck merely because it
appears in an archival cote. The notice preserves the scan's place in the book.

## D004 — Original checker and reviewed exceptions

The supplied checker is run unchanged and its actual output is delivered. Its
regular expressions can mistake a row break followed by optional spacing for a
display delimiter, and do not recognize every prose-bearing TeX command or
written-out shorthand. Such a false positive is documented by page, line and
exact difference; it is not described as malformed French. Altering correct
English or mathematics solely to silence this checker would defeat the task.
Supplementary marker, line, hash and paired-reading checks accompany it.

## D005 — Terminology and authorial English

Family-specific and sense-specific glossary rules take precedence over a broad
default. Mathematical notation remains unchanged. Existing authorial English is
not Americanized. Translated prose uses American spelling. The glossary permits
both “iff” and “if and only if”; both occur in the final translations, according
to the recorded contextual choices.

## D006 — Credits and supplied provenance

The requested global credit sentences are printed verbatim. The final page table
preserves the actual provenance supplied for each page, including Claude
second-pass records. The present run did not consult scans or an external
transcription witness. Michel Hua's Commutator witness is acknowledged as part of
the supplied workflow and is not reproduced.

## D007 — Presentation repairs

TeX syntax and layout repairs are explicit, page-local patches used only while
generating the masters. Raw French is not edited and raw English mathematical
notation is not altered by a presentation repair. Patches retain a reason.

## D008 — Reading variants and suppressed doubts

The reading edition uses the first top-level alternative, integrates insertions
and suppresses deletions. A zero-width mathematical atom preserves empty diagram
targets after a deletion. Doubts within suppressed material remain reachable
through the scan-number link; the audit distinguishes those anchor links from
direct links on visible marks. Full editions retain all alternatives and entries.

## D009 — Mathematical check events

Translation and typesetting are not proof checks. Only checks actually performed
are listed as targeted checks, computations or certificates. Model and run
attribution follow the recorded work; no unrecorded effort setting is added.

## D010 — Premature first checkpoint

Checkpoint 01 was saved at approximately 19:14 UTC, about ten minutes after the
19:04:47 UTC start. A local-time filesystem listing was mistakenly compared with
UTC. This was earlier than the requested 45-minute interval. The immutable
checkpoint is retained, and subsequent scheduling uses UTC clock readings.

## D011 — Execution interruption and reconstruction

The execution environment became unavailable around 19:33 UTC and returned at
20:23 UTC with an empty workspace. The task stayed open and periodic retries
continued. Checkpoint 01 and the supplied attachments were restored; manifest
sizes and hashes all matched. Post-checkpoint edits, reports, compiler fixes and
QA were reconstructed and rerun. A checkpoint due during the interruption
could not be made. Checkpoint 02 was saved at 20:35:02 UTC; its receipt is recorded
in `qa/CHECKPOINT_LOG.json`. The subsequent schedule used 45-minute intervals.
Lost visual checks are not represented as inspections of newly rebuilt PDFs.

## D012 — Shared compiler limit

Every build uses a common file-lock gate permitting at most two simultaneous
LuaLaTeX processes. This reduces resource demand. The cause of the interruption
is unknown; it is not asserted to have been compiler load.

## D013 — Nested marks in manuscript page numbers

The independent source census found doubts and insertions nested inside
`mspage`. They receive the same variant treatment, source identifiers and link
accounting as marks in the body. Queued marginal page numbers retain their source
identifier when printed later.

## D014 — Reversed margin notes

The source sometimes reverses margins. The available left margin is 22 mm, less
than the ordinary 24 mm note width plus 5 mm separation; a rendered AR63 page
confirmed clipping. Reversed notes now use a 16 mm text box aligned to the
inner edge of the ordinary margin box, and the three-line trial uses that
actual width. Longer notes move into the text. Right-side geometry is unchanged.

## D015 — Empty doubt marks

Some sources contain an explicitly empty unsure argument, including the empty
arrow label at 143_scan014:27. It has no visible glyph to carry a direct link.
Its source identifier remains covered by the scan-number link and is reported
as anchor-only, separately from visible doubts and cancelled material.

## D016 — Body-empty source page

The supplied `129_scan112` file contains only `\scanpage{112}` and the comment
“archive foliation: 113”. It is the only supplied page with no body beyond its scan or
manuscript-page markers. The editions include a bracketed editorial notice that
no text is transcribed for this scan and give that archival foliation. This does
not assert that the unseen original scan is blank. Raw source and English files
and source identifiers are unchanged.

## D017 — Repeated calculation events

The integration run reproduced the algebra reviewer's 16 calculation records,
with identical output and passing assertions, and separately logged their 21
statement references. These events overlap the earlier local checks. Event
counts are not presented as counts of additional independently proved theorems.

## D018 — Files retained from earlier checkpoints

The first checkpoint included three Python bytecode files for scripts written
during this task. The final packaging check initially excluded them as caches,
which conflicted with the explicit instruction to retain everything the
checkpoints held. Their current files are therefore included under their original
paths, alongside the corresponding Python sources, and appear in the checksum
manifest. This exception applies only to those three existing checkpoint entries;
font caches, downloaded dependencies, other runtime caches and earlier checkpoint
ZIPs are excluded. No original attached source file is added by this decision.
