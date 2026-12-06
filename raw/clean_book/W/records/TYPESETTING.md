# Typesetting — final checked books

Every value below is bound to the final PDF and its strict audit. The before column uses the preserved baseline006 audit for the same language and form; all intervening candidate results and unresolved observations remain in their historical folders.

## Before and after

| Form | Pages | Boxes over 2pt | Largest overflow (pt) | Missing characters | Body ends above 60% |
| --- | --- | --- | --- | --- | --- |
| French reading | 588 → 582 | 0 → 0 | 0.03862 → 0.03862 | 0 → 0 | 16 (2.721%) → 7 (1.203%) |
| French full | 621 → 620 | 17 → 0 | 538.19301 → 0.87056 | 0 → 0 | 16 (2.576%) → 8 (1.290%) |
| English reading | 586 → 580 | 0 → 0 | 0.03862 → 0.03862 | 0 → 0 | 17 (2.901%) → 9 (1.552%) |
| English full | 622 → 621 | 17 → 0 | 538.19301 → 0.87056 | 0 → 0 | 19 (3.055%) → 13 (2.093%) |

The fill measure uses the bottom of the supplied audit's intersecting body rectangles relative to physical page height, excluding running headers, footers and scan-margin metadata. It examines text, image and drawing bounds after the physical rotation transform. A horizontal or vertical path can have a zero-area bounding rectangle even with a visible positive stroke width; that rectangle fails the supplied intersection test. The exact example in `work/continuation_cp20/integrity/FRFULL05_NATIVE_RULE_FILL_MEASURE_NOTE.json` records a0.563485 content-bottom fraction while three native account rules extend below60%. The before/after table uses the same unchanged computation. The denominator is all physical pages. Each flagged page has an individual image observation and disposition below. The final assigned sets also cover former overflow sites, consecutive chapter runs, figure locations, front matter and back matter.

## Exact local repairs

The retained repair records give the actual source spans and inverse maps. They include argument-fitting circles and measured native-frame reservations; row-preserving page breaks for the 57 stock tables and 113 program output; measured first-row reservations and repeated copies of the original table headers; scoped leading changes for the 105 listings with unchanged glyph sizes; bounded orientation changes; and reading projections of fully deleted regions that retain every enclosed source byte in the full forms. The recorded French and English reservations keep their specifically measured headings and proof leads with the opening statements or displays identified in each repair map. At eighteen wrapped illegible annotations in each full form, the recorded local repair restores the per-line cancellation strokes while retaining the enclosing cancellation strokes. The complete-production comparison binds every glyph, font, size, position, scan-link rectangle and prior drawing path, and the final-page observations bind all thirty-six annotations. Exact declaration maps and their exercised inverses preserve the source text and earlier master bytes. The late-cancellation resolution receipt identifies the complete proof and fresh final-page image evidence. Rejected trials and their actual page observations remain preserved.

One visible paragraph boundary is retained explicitly under OD040. In the French full edition, the separate source paragraph beginning “Prouvons… le” ends on physical page 45 (printed page 44); the complete heading of Theorem 2, its hypothesis and its first formula appear together on physical page 46 (printed page 45). Both pages were individually inspected. Their glyph geometry and paragraph positions match the preserved FR09 pages exactly, and the source places a blank line between the introductory paragraph and theorem. The decision preserves that existing layout under the instruction to leave unaffected material in place. The original issue, actual observations and precise supersession of the page-45 disposition remain in `work/continuation_cp20/integrity/ROOT_FR11_45_46_RETAINED_BOUNDARY_DISPOSITION.json` and its bound records. The final cancellation repair above the introductory paragraph changes only the documented annotation rules.

The source corpus and figure assets remain under their exact freeze guards. Every generated master has its source coverage and inverse-transform record. The supplied logs show zero boxes over2pt and zero missing characters in all four final books. Each compile manifest records successful passes, settled references, stable inputs and all recorder inputs captured. No whole-book scaling operation was introduced.

## Marks and scan links

| Form | Expected visible logical marks | Linked logical marks | Marks suppressed by reading projection |
| --- | --- | --- | --- |
| French reading | 3081 | 3081 | 1944 |
| French full | 5025 | 5025 | 0 |
| English reading | 3081 | 3081 | 1944 |
| English full | 5025 | 5025 | 0 |

The full-form projection consists of 1,039 scan marks,907 manuscript-page marks,2,363 unsure marks and716 illegible marks:5,025 logical marks. The reading projection consists of1,039+907+1,021+114=3,081, with1,944 marks inside suppressed deleted content. The inventory and projection maps specify every member of these sets. PDF link rectangles and logical marks are related through their recorded mark identifiers, including marks with more than one rectangle.

## Final visual evidence and short-page dispositions

### W_FR_lecture

PDF SHA-256: `8480f30cca4d90dc54111531e1873d1f69dcff5413aa73b01af8e7d7f5788d14`. All 164 assigned pages have passing observations: 118 fresh displays and 46 exact-image evidence transfers. Every current assigned image was independently reproduced byte for byte. The assignment is [work/final_visual_review/W_FR_lecture_candidate06_cp20/W_FR_lecture_ASSIGNMENT.json](work/final_visual_review/W_FR_lecture_candidate06_cp20/W_FR_lecture_ASSIGNMENT.json); its neighboring render and view receipts bind the complete set.

Consecutive chapter runs (physical pages): W.1: 7, 8, 9; W.2: 84, 85, 86; W.3: 493, 494, 495.

| Physical page | Recorded low-fill disposition |
| --- | --- |
| 6 | Contents end on this page. The following page begins W.1 on its required new chapter page; the open lower area belongs to that front-matter boundary. |
| 83 | Retain the natural chapter ending. W.1 ends here, and W.2 begins on its required fresh page84; shifting the next chapter onto this page would violate the chapter boundary. |
| 231 | Retained fixed-position annotated107 code canvas: its handwritten overlays and underlying row geometry are preserved together. The low measured fill follows this source canvas boundary; flowing the following native canvas into its open area would change those bound positions. |
| 232 | Retained second annotated107 program canvas with original code-to-arrow/circle positions. The next source canvas begins on the next page; the observed lower margin records the exact fixed canvas layout. |
| 304 | Letter and signed stamp end here. The following page contains the tall135/37 five-tiger artwork with its heading and credits, actually inspected on305; retaining that complete artwork explains this boundary. |
| 330 | The short162-1/2 cover is followed by the complete tall162-1/3 annotated list canvas on331, actually inspected. Its bound lettering, detached traces and drawn strokes stay together on the next page. |
| 492 | This short final W.2 entry precedes the required W.3 new-page opening, actually inspected on493. Its reading-form source projection and preceding-page capacity are retained; the chapter cannot begin in the lower space of492. |

### W_FR_complet

PDF SHA-256: `20aaa42f28babdae67eec917c898e0ac41da52feff8ef8386bbdb1444f4f5438`. All 191 assigned pages have passing observations: 20 fresh displays and 171 exact-image evidence transfers. Every current assigned image was independently reproduced byte for byte. The assignment is [work/final_visual_review/W_FR_complet_candidate11_cp24/W_FR_complet_ASSIGNMENT.json](work/final_visual_review/W_FR_complet_candidate11_cp24/W_FR_complet_ASSIGNMENT.json); its neighboring render and view receipts bind the complete set.

Consecutive chapter runs (physical pages): W.1: 7, 8, 9; W.2: 98, 99, 100; W.3: 523, 524, 525.

| Physical page | Recorded low-fill disposition |
| --- | --- |
| 6 | The final contents entry, Pages absentes ou non reproduites, is complete. The following page opens W.1 as a new chapter. The unused lower area is the end of the contents, with no continuing contents row stranded. |
| 97 | Retain as the final W.1 page: the displayed lemma/proof and source1/150–151 concluding inequality finish in the upper half, leaving ordinary chapter-end space. The next assigned page98 begins W.2; its exact prior-view transfer and current chapter mapping provide the adjoining boundary. No surviving continuation of this W.1 text is pushed past that chapter boundary. |
| 170 | The portrait listing ends here immediately before the full-width landscape105/41 banner on171. The full form preserves the original array layout and glyph size; the neighboring169 and171 images confirm the listing/banner orientation boundary and complete rows. |
| 234 | The remaining space precedes the complete75/30 native letter canvas on235. Its heading and source marker remain on234; the next image retains the whole letter's address/date/body/signature layout. This source/canvas adjacency is explicit and preserves the fixed letter geometry. |
| 251 | The complete107/9 fixed native canvas ends here before the next107/11 canvas on252. Its source marker on250 and canvas on251 are bound by the exact source/canvas association certificate and OD030; the preserved spacing follows the native coordinates and glyph size. |
| 351 | Retain the observed space. Source 162-1/2 contains only the short right-aligned Papiers pretes title and two margin marks after the preceding mathematical continuation. The immediately following source 162-1/3 explicitly opens ArchiveWidePage{210mm}{470mm}; its complete tall fixed canvas occupies the separately displayed page352. This exact source/master boundary accounts for the unused lower area on351 while preserving the full canvas geometry and source order. No content has been removed or compressed. |
| 419 | The unchanged body-fill measurement stops at the account text, while the visible native vertical account rules extend substantially farther down the page. These fixed-height ruled account canvases and the following source boundary are retained; the final report explicitly records the metric's zero-area path limitation. |
| 620 | This is the terminal page of the full edition. Its remaining provenance rows follow the full preceding table page and are followed by the required absent/not-reproduced page list; no later body content remains to move into the open space. |

### W_EN_reading

PDF SHA-256: `06c8620d6da5fe986f05d320c8aa1a8b7f9e8b486617abffbc692b7580e5c296`. All 156 assigned pages have passing observations: 8 fresh displays and 148 exact-image evidence transfers. Every current assigned image was independently reproduced byte for byte. The assignment is [work/final_visual_review/W_EN_reading_candidate08_cp22/W_EN_reading_ASSIGNMENT.json](work/final_visual_review/W_EN_reading_candidate08_cp22/W_EN_reading_ASSIGNMENT.json); its neighboring render and view receipts bind the complete set.

Consecutive chapter runs (physical pages): W.1: 7, 8, 9; W.2: 84, 85, 86; W.3: 492, 493, 494.

| Physical page | Recorded low-fill disposition |
| --- | --- |
| 6 | Retain the completed contents ending before the W.1 chapter boundary. The last contents item is present and no continuing contents row is stranded in the blank lower interval. |
| 83 | Accepted end of W.1: final proof text ends here and W.2 starts on the following displayed chapter-opening leaf. |
| 230 | Accepted fixed native annotated-block boundary: retain the complete row/annotation geometry. The following page contains another complete native block, whose original height exceeds this lower remainder. |
| 231 | Accepted native annotated listing boundary: this complete fixed-geometry code/annotation canvas occupies the upper portion; the following native block is kept intact. |
| 300 | Accepted boundary before the independent70/82 Watts letter. Current image shows roughly300bp free; the retained letter heading/body/enclosure span is about611pt and its480pt start reservation protects a substantial start. The next actual image confirms the intact letter. |
| 315 | Accepted boundary before source158/81 programme. Current page has roughly330bp remaining; the following heading and framed programme require about448pt at retained size. Its frame cannot fit in that remainder. |
| 330 | Accepted sparse source cover before the tall native162-1/3 canvas. Cover and canvas are retained as recorded independent source objects. |
| 411 | Accepted boundary before the intact83/79 native diagram and heading. The retained330pt reservation exceeds the remaining text area; source77 body is wholly cancelled, with its linked metadata retained. |
| 491 | Accepted chapter-ending page: the entire63/97 source letter body is cancelled, leaving its live title/metadata/scan mark after the mathematical continuation; the next displayed page begins W.3 as a chapter opening. |

### W_EN_full

PDF SHA-256: `d365ff9c5246ec095c4e3a030a7104ae2102147dbd35490b57a63e76da972022`. All 203 assigned pages have passing observations: 20 fresh displays and 183 exact-image evidence transfers. Every current assigned image was independently reproduced byte for byte. The assignment is [work/final_visual_review/W_EN_full_candidate10_cp23/W_EN_full_ASSIGNMENT.json](work/final_visual_review/W_EN_full_candidate10_cp23/W_EN_full_ASSIGNMENT.json); its neighboring render and view receipts bind the complete set.

Consecutive chapter runs (physical pages): W.1: 7, 8, 9; W.2: 99, 100, 101; W.3: 526, 527, 528.

| Physical page | Recorded low-fill disposition |
| --- | --- |
| 6 | Retain the natural end of the complete contents before the first chapter. The assignment places chapterW.1 at physical7; no body page is missing from this contents tail. |
| 98 | Retain this natural W.1 ending. The assignment starts W.2 at physical99, so the white space is at an explicit chapter boundary; no isolated ordinary table or displaced live continuation is visible. |
| 170 | Retain this22-row continuation at the established full-form font/leading and portrait-to-landscape boundary. The preceding dense util/utils page and the following wide banner were actually inspected. This is a substantial two-grid continuation, not a six-row-only orphan; there is no visible clipping or detached table heading. |
| 200 | Retain the completed article ending before the tall source67/8 canceled list. The master has a670pt reservation for that next source, and its actual full-page property-list layout was inspected; compressing or splitting its cancellation/list geometry was not proposed. |
| 251 | Retain the whole annotated coordinate canvas and its original geometry. The next assigned page252 was actually displayed and contains a further tall annotated code canvas; the lower white area does not result from an ordinary breakable prose/table wrapper. |
| 252 | Retain this fixed annotated code canvas at its recorded dimensions. Its detached handwritten REGION note, arrows, circles and crossed row depend on the canvas coordinates; the low-fill flag does not authorize repacking those native relationships. |
| 325 | Retain the letter ending and its signature/stamp together before the whole native Five Tigers artwork. The next source has the recorded700pt reservation and actually fills most of326; no source text or artwork is omitted to improve fill. |
| 339 | Retain the completed pension letter before the framed announcement. The master reserves480pt for the next header/form; its actual tall frame, programme rows and address were inspected on340 and require their connected layout. |
| 354 | Retain the sparse source cover. The frozen source itself contains only the title and two marginal annotations; the following full native canvas has a taller page format and its original coordinated marks must remain intact. |
| 411 | Accepted source-layout boundary after the verse continuation of135/4. The next source135/6 retains two simultaneous .48-linewidth minipages and an explicit560pt reservation, visible on412 as a tall canceled two-column leaf with its title/metadata. That block cannot fit in the remaining lower region of411; keeping the intact columns and verse line breaks accounts for the blank remainder. |
| 423 | Retain the native ruled-table geometry. The text-only lower occupancy is sparse, but the long rules and deliberately blank accounting cells are authored content spanning most of the page; collapsing those cells would change the observed layout. |
| 503 | Retain the source ending before the connected Atkin opening. The master reserves420pt for the next title/signature/rules and start of its introduction; their actual layout on504 was inspected. No separate plain-array orphan is visible here. |
| 520 | Retain the source63/72 ending before the Tate manuscript opening. The master reserves310pt for the next title/native mark/initial-formula group; the actual521 layout was inspected, including its initial elliptic-curve equation. |

The final consolidated evidence-chain and render-reproduction audit is [work/continuation_cp20/integrity/FINAL_ALL_FOUR_06_08_11_10_VISUAL_EVIDENCE.json](work/continuation_cp20/integrity/FINAL_ALL_FOUR_06_08_11_10_VISUAL_EVIDENCE.json). The supplied checker output ends with `complete` in [work/continuation_cp20/integrity/FINAL_CHECKER.stdout.txt](work/continuation_cp20/integrity/FINAL_CHECKER.stdout.txt).
