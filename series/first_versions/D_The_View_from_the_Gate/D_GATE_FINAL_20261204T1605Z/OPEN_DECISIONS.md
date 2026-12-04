# Editorial decisions

## 2026-12-04: Scope follows the supplied page map

The archive manifest contains 291 files, all verified against the supplied byte counts and truncated SHA-256 values. The executable map assigns scans 003–060 and 079–136 of cote 119 to this part: two witnesses of the same 58-page text. Every witness is read separately, with its matching English. Differences, corrections and annotations are evidence; repetition does not remove a reading obligation. The aggregate `all` map row is explicitly an inventory row, not an instruction to incorporate absent packets.

The anchors table, papers table and background catalogue contain no data rows, and no volumes directory is supplied. The index's 17 cote-based entries and four linked entries concern other packets. Their placement is recorded after comparison with the actual pages; they are not silently promoted to results of the Esquisse. Nine of the ten field works identify themselves as this project's work. Their main results receive result and check records when discussed, even though the `ours` directory is empty. This follows the task's substantive purpose and avoids treating directory names as mathematical scope.

## 2026-12-04: Status, evidence and independent checking

A statement in the supplied field-state memorandum is a lead to its primary source. Current theorem status is checked there. A published formal verification is reported as an external verification; this run does not claim to have replayed a large Lean development. An unrefereed paper remains identified as such even if an independent AI reading finds its proof sound. Mathematical check outcome and publication standing are separate fields.

The current writing and separate reviewing instances are GPT-6 Astra Pro. No numeric effort setting is asserted for this run because the runtime does not expose it. The source papers' own model and effort credits are reproduced as credits, not as evidence of correctness. A reviewer is independent of the authoring instance, but uses the same model family.

## 2026-12-04: Reference-work boundaries

The book develops each mathematical line in the Esquisse and uses later manuscripts only through explicitly located comparisons and current results. The Hua collection is read in full by four allocated readers, including every mathematical part and both end matter tables; the allocation and mathematical dispositions are recorded in RESEARCH/hua_root.md, hua_early.md, hua_middle.md and hua_late.md. An earlier targeted-reading proposal was withdrawn before completion. Unrelated material is routed to later books only after reading it. This full expository reading does not claim that the collection's Lean repository or every imported formal dependency was replayed. A new mathematical observation discovered during preparation belongs in `NEW_FINDINGS.md`, not among results claimed by this reference work.

## 2026-12-04: Rights modules and source packaging

The Hexagon source is original exposition, and is checked for any ten-word overlap with either manuscript language. Selected manuscript text is generated solely from line references by the supplied passage tool. Generated `his/` files are omitted from all returned ZIPs. Both compiled PDFs are deliverables, including the requested reader edition. Source papers, downloaded PDFs and source text extractions remain outside deliverable ZIPs. The required build tools are treated as requested programs; unchanged attached tools are restored from the original package by the build script where possible, and any adapted style is supplied with its modifications documented. Fetch records identify URL, byte hash and locations read, without repackaging the fetched texts.

## 2026-12-04: Administrative and personal material

Pages with administrative or personal material are read and assigned a reasoned record. The exposition uses only mathematical content and dates needed to understand the programme, and neither repeats private names from such passages nor selects personal passages for the removable reader layer.

## 2026-12-04: Preservation cadence

The first preservation interval begins at the recorded start time in `WORK_STATE.json`. Checkpoints, if the task reaches them, occur at 45-minute intervals, are cumulative, and contain no previous ZIPs. The final package contains all deliverables and work documentation without the supplied or fetched sources. A checkpoint is not a completion claim.

## Build environment and archive style
The system LuaHBTeX executable has no lualatex format or latex packages. Install a private TeX tree without modifying source files or asking for approval, then compile both required LuaLaTeX editions. The supplied archive.sty references an absent archive_links.lua; the adapted style uses an authored support module for selected passages, preserving visible marks while omitting edition-wide scan overlays. The style also avoids a hyperref option clash and preserves the main document figure environment. This is a substantive adaptation, so no unchanged supplied style is returned.

The selected French source uses the legacy correction macro `\over` and raw TikZ alignment separators, whereas its English uses `\overtyped` and escaped separators. The companion environments provide locally scoped compatibility definitions; generated source text is unchanged. The source's corrected characters remain visibly marked.


## Primary web sources when original bytes are blocked

Some primary documents were readable through the web service although direct byte downloads returned403/502 or an error page. The reading record states the exact scope. A SHA of an error page is never represented as the paper's SHA. For the Hua pseudoline paper, Stasica, Koike–Shiota and three Stacks lemmas, separate acquisition rows hash the serialized primary web retrieval witness and label that material explicitly; they do not claim a hash of the unavailable original PDF bytes. The witnesses themselves remain outside the ZIP as source extractions. This preserves verifiable acquisition metadata without inventing a byte identity or redistributing another author's text.

## Final typography and visual evidence

The first complete visual review found a defective source locator, missing spaces in citations and labels, and BibTeX case conversion that changed the capital Q in Ribet's title. The HMM locator now names Corollaries 2.6 and 2.8 separately, because item 2.7 is a definition. All citation-spacing edits are recorded line by line. The assembler protects each complete bibliography title with an outer brace layer, preserving all original title words and mathematical symbols. Both the expert and newcomer readers checked the final changes; the original whole-book source hashes and the final section hashes are linked in `AUDIT/expert_release_hashes.tsv`.

The repaired PDFs are a separate render run. The original page-review records are retained with their original hashes and correction requests. A final page can carry an actual earlier observation only if the page raster is byte-identical and the earlier outcome is strictly PASS. Every other page is assigned a new visual inspection. This conservative comparison carries 85 prior actual inspections and requires 259 fresh final-image inspections, covering all 344 physical pages. The final reconciliation records the final PDF and raster, the image actually inspected, the authored observation and its reviewer; compilation and hash verification do not create an appearance verdict.

The ZIP preserves every authored observation, both image manifests, the comparison, assignments and rendering/consolidation programs. Large mechanically reproducible page PNGs and contact sheets stay outside the ZIP; their exact hashes and rendering settings are preserved, and both final PDFs are included. Downloaded primary sources, generated manuscript windows and original supplied files are likewise excluded under the task's packaging rule. Historical failed probes and earlier page counts remain explicitly historical rather than being rewritten as successful checks.
