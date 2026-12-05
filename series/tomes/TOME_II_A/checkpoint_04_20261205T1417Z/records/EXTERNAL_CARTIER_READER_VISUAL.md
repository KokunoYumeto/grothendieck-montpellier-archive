# Independent visual review of the reader edition

Reviewer: `TOME_II_A / sources`, GPT-6 Astra (OpenAI), ChatGPT Pro mode as designated; effort setting not exposed. Date: 5 December 2026. This is a separate-worker visual review, not a mathematical or human review.

## Initial rendered version

`TOME_WITH_HIS_TEXT.pdf`, 27 pages, SHA-256 `c1f49eea90865f9ca91743806f862c709ce028ef4112ea96be36bfaf205620e6`, as identified by the rendering manifest supplied with these images. All five six-page contact sheets were opened, covering PDF pages 1–27. Full images were separately opened for PDF pages **6, 8, 10, 11, 12, 13, 14, 16, 18, 19, 20 and 22**. The initial failure image is preserved as `checks/reader_before_margin_repair_p22.png`, SHA-256 `6620aadf19c317a33e1cadb5fdb0093b4f6a7052c85f4e433faa6f639abd99f7`. The JSON companion records the final image hashes; those hashes were captured after regeneration and are not assigned retroactively to the first render.

### Concrete findings sent for repair

1. **V1 — clipped historical margin notes, PDF page 22 / printed page 18.** Both the French and English historical diagram passages have their side notes outside the physical left page boundary. Their first words and parts of formulas are clipped. This is visible in the full image and contact sheet despite the reported clean build log. The central diagrams and the separately typeset five-star marginal sentence are visible. A clean overflow log is therefore not sufficient to accept this version.
2. **V2 — misleading page reference, PDF page 4 / printed page iv.** The final New findings paragraph sends the precise maps, adjoint convention and two elliptic examples to printed page 17. The transpose proposition is there, but Example 12.13 is on printed page 19. The examples require their own page reference.

### Other actual observations

- The historical anti-diagonal excerpt on PDF page 12 is fully inside the text area. Both language versions, case distinctions, anti-diagonal matrices and determinant comments remain readable.
- The historical boxed wedge formulas on PDF page 13 and the continuation on page 14 are within the page. Their stars and boxes are visible. These passages contain conspicuous vertical space inherited from the source layout, but no text is cut off there.
- The previous even-page running-header positions were inspected at full-page scale on PDF pages 6, 8, 10, 12, 14, 16, 18 and 20. The shortened chapter title stays within the page and clear of page numbers.
- PDF page 19, the former long notation/display location, has the W, V, H display and the primed bundles on separate lines, within the text area. The exact sequences and their equation numbers do not collide.
- The characteristic-two residue calculation on PDF page 20 is legible; its sum, exponents, subscript condition and equation context fit within the page.
- The contact-sheet sample spans the title, opening notes, contents, New findings, every chapter page and all three bibliography pages. No further clipped body text, overlapping diagrams, detached equation numbers or visible missing-glyph boxes were identified at that scale. This is not a claim that every glyph on every page was examined at full resolution.

## Repair review

The repaired `TOME_WITH_HIS_TEXT.pdf` still has 27 pages; its locally checked SHA-256 is **`9719bdf4de10ac7480d1d954e94fe6c53f0399a7fec15a252132e619fa8fa7b4`**. Full-page images were reopened for PDF pages **4, 21, 22, 23 and 24**, and contact sheets **1, 4 and 5** were reopened to sample the frontmatter, the affected later chapter pages and the bibliography.

**V1 is repaired.** PDF page 22 now shows both central diagrams followed by all six respective French and English note blocks inside the text width. The row/column exactness sentence, the one-star cohomology identity, the two-star filtration statement, the three-star quotient statement, the four-star restriction statement and the five-star transpose sentence are all visible. The previously clipped words and formulas are present. The ensuing modern prose and elliptic example flow onto pages 23–24 without overlap or lost continuation. Both diagrams retain readable arrows and labels.

**V2 is repaired.** The New findings page now gives printed page 17 for the maps and adjoint convention, and separately printed page 19 for the two elliptic examples. Example 12.13 visibly begins on printed page 19. The contents now places the final scope section on printed page 20, matching its visible heading on PDF page 24.

The title, frontmatter and bibliography remain within their page bounds in the renewed sample. No additional visible clipping or collisions were identified in the repaired pages. The final reader log was also read with explicit searches: **0 overfull boxes, 0 missing-character reports, 0 undefined-reference/citation warnings and 0 fatal errors**. Log and image hashes are in the JSON record.

The two concrete visual findings are therefore closed at the repaired PDF hash above. This conclusion covers the pages and viewing scales identified here; it does not assert pixel-level inspection of every glyph.
