# Editorial decisions

This is a record of decisions made during preparation, not a request for user input.

## D01 — Source map and research collection have different boundaries

The six archival groups of Book IV include 23 cotes. The accompanying research collection also treats cotes 67 (conformal surgery), 68 (convolution), and 154 (pseudoline relative positions), whose page transcriptions are not in the supplied Book IV selection. Options were omission, pretending those pages were supplied, or including clearly identified bridges. Decision: include substantive mathematical bridges, credit their archival attribution through the supplied papers, choose no nonexistent passages, and recommend fuller treatment in Books V/VI where appropriate. Apply this distinction throughout SOURCES.tsv.

## D02 — Later volume results versus prepared papers

Some volume manuscripts dated 3 December contain stronger results than the prepared paper versions. Decision: read and state both when mathematically distinct, deduplicate equivalent clauses, cite the later manuscript as in preparation, and retain the actual public identifier only for the deposited version. A posting record is evidence of publication status, not a proof check.

## D03 — Exceptional recent claims

The context file reports major developments after the model's training. Decision: verify the named primary sources and precise statements before reporting them. Respect the distinction between formal checking that can be inspected, a claimed formalization not released, and a readable proof. Do not replace source verification with assumptions based on training dates.

## D04 — No unchanged attachments versus build support

The prompt both requests the two supplied style files beside POST.tex and forbids unchanged copies of attachments in any returned ZIP. Decision: deliver adapted style support with documented functional changes needed for this monograph; preserve all archival input files unchanged outside the deliverable. The generated passage directory is omitted from every archive. The GitHub PDF necessarily embeds the explicitly requested selected passages; this is the intended exception for the reader, not permission to bundle source manuscripts.

## D05 — Provenance and checking claims

The current assistant identity is GPT-6 Astra (OpenAI), ChatGPT Pro. A separate effort setting is not exposed and is not invented. Delegated mathematical readings identify their actual domains. Earlier Claude and GPT credits are quoted as metadata claims in provenance records, with no new claim of human review or formal certification.

## D06 — Small independent computations

Exact finite enumerations are used for their specified examples and as checks on formulas. Passing a finite range does not certify a universal theorem. The records distinguish these computations from reading a proof and from replaying a formal proof.

## D07 — PDF inspection and source distribution

Both PDFs are built with LuaLaTeX, with the original-text layer disabled or enabled respectively. Final logs are checked for missing glyphs, unresolved references, and overfull boxes exceeding 2pt. All final pages are rendered and visually inspected. Build and validation programs are included; the external sources and unchanged attached files are not.

## D08 — Citations for anonymous project papers

The supplied papers disclaim human authorship. Their citations use the paper title as the authorless bibliographic entry and retain their actual model credits in notes. No human author, DOI, public identifier, journal status, or external review is invented.

## D09 — Missing transcription-support dependency

The supplied archive style referenced archive_links.lua, which was absent from the source ZIP. A small authored metadata auditor supplies the used interface; the passage heading gives the repository pointer. The original source markup and selected lines remain unchanged. The ordinary reader uses block notes so no narrow margin or hidden annotation carries mathematical content.

## D10 — Auxiliary proof/uniqueness issues

The MWW pointwise sorted-entry line is repaired by the standard partial-sum argument, with no change to the cited lemma. The Voight–Wu characteristic-two example is confined to the literal auxiliary uniqueness characterization and documented in NEW_FINDINGS; the main Clifford–norm theory is not called refuted. The exposition does not depend on that disputed uniqueness clause.

## D11 — Stable result identifiers

Two independently prepared chapters initially used R-OPEN for different statements. The relative-position open-question group was renamed RP-OPEN; the faithful-incidence locus retains R-OPEN. The merged registry rejects all duplicate identifiers and confirms each displayed result marker has a registered statement and checking event.

## D12 — Final visual and bibliographic corrections

The first full visual pass inspected all pages of both editions. It identified a missing backslash in a cubic-surface spacing command, stale unnumbered running headers, isolated chapter-ending lines, adjacent archive anchors without separators, and duplicate bibliographic identities for Dolgachev and Hua. The final source corrects the spacing and headers, uses ragged-right chapter titles, removes redundant closing prose, separates archive locators, and prints one reference for each duplicated work. CITATION_ALIASES.tsv preserves the correspondence with domain reading records. DOI and primary URL metadata are included in printed bibliography notes because the selected author–date style does not print those fields automatically. These are editorial repairs, not changes to theorem content.
