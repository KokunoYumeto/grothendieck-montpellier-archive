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

## Cote 111, scan 5

VI-000004. Entry 01, image 01_4, shows a plain rightward arrow on a typescript. Comparing the ends with the G-to-H mark on sheet 4 confirmed the existing direction. The surrounding words describe a homomorphism. The generator-lifting lemma from the supplied note is absent.

VI-000005. Entry 05, image 05_3, distinguishes a crossed part of a numeral from the surviving neighboring letters. The x overtyping on 111/5 starts after the printed b). It helped delimit the cancellation, with no change to the reading.

The line-zero entries for this page would have been easier to localize with the original note body, the target cote and scan, and a quotation from its manuscript. For VI-000001 the available evidence is a heading about editorial practice.

## Cote 111, scan 17

VI-000006. Entry 03, image 03_6, helped follow the insertion stroke from the raised stable to its position after orientation. This confirmed the transcription. No specific error is quoted in the separate K111-01 Slips heading.

## Cote 162-5, scan 30

VI-000007. In entry 13, image 13_1, the lower index on a limit differs from the index of its terms. Comparing that example with the curvature identity helped keep the second X in the transcription. Its crossed strokes match the first X immediately beside it. The alternating two-form requires Y in that position for the claimed identity.

EXTRA-162-5-030-L13 and EXTRA-162-5-030-L17. Comparing the stroke joins as in entry 07, example 5 and its comparison image, helped distinguish the superscripts in the two commutators. The M over X has a broad valley and a descending right arm. The H over Y has two shorter uprights connected midway. The construction acts on M in both lines. Both source languages keep the written H.

## Cote 109, scans 2 and 5

VI-000008. Entry 05, example 1, helped isolate the crossed line on the notation sheet. The word Cat and its raised replacement notation remain outside the cancellation.

VI-000009 and VI-000010 identify the same word. Entry 08, example 3, distinguishes a medial crossed t by counting the strokes. In fiberting the tall stroke has a bar and the following i has a separate dot. His neighbouring cofibering has a low r and no intervening tall stroke. Both notices support keeping the spelling in both languages.

VI-000011 (109/30). Entry 18, example 1, illustrates following the terminal stroke of a word. On the correction sheet the raised stem closes covered, followed by the closing quote, then a separate parenthesis reading “typing slip.” The comparison confirmed the existing transcription.

## Cote 134-8, scan 69

VI-000012. Entry 18, example 2, shows the small downward turn of final s. The decisive comparison was on the sheet itself. Near the top, k-plats has the same deep p, rising l, shallow a, crossed t and short terminal s as the letters following co in the question above OK. Both the French coplats and the English coflat now have the doubt mark removed. The two comparison rectangles and witness fingerprints are in verification/manuscript_mathematics/134-8_069_k_coplats.json.

VI-000013 (134-8/73). Entry 04, example 10, helped trace the horizontal stroke under épi. It starts before the é, crosses the descending p and ends under the i. Both following question marks have independent dots outside the underline. The comparison confirmed the source reading.

VI-000014. Entry 01, image 01_4, was useful for distinguishing the arrow sign from its annotation. The arrow to z has a plain tail, and mono is a separate word under it. Unlike the question after épi above, no mark of interrogation follows mono. The corresponding formula needs a hypothesis for monicity.

EXTRA-134-8-073-L28. Entry 12, examples 1 and 2, distinguishes an inferred star from a mark with visible crossing strokes. The f in the same sheet’s Hom definition carries an attached star; the f in the rotated marginal composite ends in a flatter loop with no separately visible dot. This changed the second alternative in French and English from f with lowered ! to bare f. The attached star remains the first possible reading.

## Cote 134-8, scan 43

VI-000016. Entry 06, image 06_4, separates the dot over an i from a sign next to it. The second i in the upper-right diagram has both a dot and a farther-right raised prime. This supports (i,i′), the components of the coproduct map from the two copies of y.

EXTRA-134-8-043-L24. Examining both ends as in entry 01, image 01_4, revealed an extra arrowhead in the edition. The arc beneath the two headed maps through z has a simple stroke at each end. The numeral 1 is above the arc. Both page files now place 1 inside the unheaded curve.

VI-000017 (134-8/47). Entry 01, example 4, helped check heads and tails separately. The φ arrow points from M to Ab and the κ arrow returns. The handwritten phrase names them as adjoints. This confirmed the existing reading.

## Cote 134-8, scan 51

VI-000018. Comparing the cancellation with entry 05, image 05_1, keeps two distinct horizontal rules apart. One runs through the old abbreviation, the other beneath équiv. faible. The parenthetical abélienne falls outside both strokes. On the related scan 65 the heavily inked deletion is less certain than the replacement above it.

VI-000019 (134-8/55). Entry 05, example 1, helped track where the cancellation passes through the letters of est projectif. The raised repetition is separately crossed. The later numbered condition underlines plats and remains live, as does the conditional reference to the projective unit. The comparison confirmed the diplomatic distinction.

## Cote 134-8, scan 66

VI-000020. Entry 04, example 1, helped delimit the short underline under or. This conjunction separates two hypotheses of the English lemma. The French question followed by OK occurs instead on scan 69, where the reading was already settled under VI-000012.

VI-000021 (134-8/73). Reused entry 04, example 10, to follow the underline to its own endpoint. The adjacent two question marks survive the comparison with scan 77, where the author explicitly tests the unit and evaluation in a module example.

VI-000022. Entry 12, image 12_1, illustrates inferring an asterisk from a compact tick. The adjacent line with Hom favours a star after the second f here, but the flattened loop could be the end of f. The visible detached dot on the first exclamation has no counterpart after the second letter. The separate read of the same mark under EXTRA-134-8-073-L28 supports the two surviving alternatives. Pursuing Stacks VII, manuscript pp.568, 569 and 572, supplies the mathematical comparison in verification/manuscript_mathematics/VI-000022.json.

VI-000023 (134-8/75). Entry 03, example 3, helped place the raised words sommes d’ before objets in the resolution caption. The arrow below the raised words joins the beginning of objets, and the caption continues on the same baseline. This confirmed the current French and English.

EXTRA-134-8-075-L35 (134-8/75). Entry 07, example 5 and its comparison image, prompted a check of the rightmost stroke. The neighbouring N finishes high with a short hook; the M after the first u has a last downward stroke. The source correctly preserves both Ms. The domain of the first morphism calls for N.

## Cote 134-8, scan 75

VI-000024. Entry 23, image 23_1, prompted counting the strokes before the raised prime in the diagram's roman labels. In the middle row the two-headed sign joins (iii′) and (i).

EXTRA-134-8-075-L59. Entry 01, image 01_4, prompted checking the returns at the ends of the adjacent arrow separately. Only its left end has two barbs. The right end is a blot at the end of the shafts. The next equivalence has four distinct barbs, two at each end. The French and English now print the leftward implication without a doubt mark.

VI-000025 (161-2/6). Entry 07, example 5 and its comparison picture, helped distinguish the termination of the two ascenders. The first input letter has a plain upright like the same-page Latin d′; the adjacent Greek δ turns right across its top. Both editions keep the d₁ that is actually written, and the mismatch is flagged.

## Cote 161-2, scan 20

VI-000026. Entry 07, image 07_5, compares the shape of a capital with the same writer's neighbouring letters. In the middle functor category the target has R's round bowl and oblique leg. The two E targets beside it are angular and lack that leg. The restriction functor would keep E as target; the edition preserves his R and records the variable slip.

VI-000027 (161-2/47). Entry 22, example 1, suggested levelling the sloping marginal question. This separated its final réduit ? from the independent horizontal NB and confirmed the existing reading.

EXTRA-161-2-048-L37-PAIR (161-2/48). Entry 07, example 5 and its comparison image, guided the comparison with capital letters written by the same hand within this paragraph. Two Bs match the initial double-curved ambient category B. The right B has a short prime. The unprimed V and W on the preceding line have open oblique strokes.

EXTRA-161-2-048-L37-DOMAIN (161-2/48). Entry 07, example 5 and its comparison image, guided the comparison with capital letters written by the same hand within this paragraph. The letter before the denominator slash has the joined lobes of the capital B. Immediately above, the source in ℰ/e′ has a sharply bent, open E. The same precomparison photo includes the target V∩W.

VI-000030 (161-2/48). The bracket in 161-2/48 is independent of the immediately preceding dotted question mark. The supplementary 5× photograph of 49 shows a different ending after initial. The prior note’s “(initial ?)” added a question mark for which the native image provides no separate ink.

VI-000028 (161-2/47). Entry 01, photograph 01_6, shows how a narrow end thickening can supply an arrowhead. Here the two strokes meet at the right and form a distinct point. Both editions correctly give the forward implication from perfect to reduced.

VI-000031 (161-2/43). Entry 13, photograph 13_1, distinguished a plainly written sign from the variable that would make the formula true. The earlier item puts f after the closing parenthesis. This item puts it inside and e before the opening parenthesis. The example in the field of three elements distinguishes the readings. Both editions preserve the interchange.

VI-000033 (161-2/47). In the second supplied reference to this margin, entry 22’s levelled-line comparison confirmed the tall final t and separate question mark in réduit ?. The independently worded notes row points to the same place as VI-000027.

VI-000034 (161-2/48). Entry 02, image 02_6, prompted tracing the paired brackets on two lines. The opening hook follows the question mark and the right bracket encloses OK. The next conditional starts beyond a slash and continues on the next line. This establishes how far the author's affirmative answer extends.

VI-000036 (161-2/49). Entry 12, example 1, distinguishes an inferred star from a secure count of its strokes. The two raised marks beside the glued Z are more complex than the neighbouring primes; compact stars on f* and i* in scans 45–46 support the editorial star. The comparison supports an inferred reading and preserves the genuinely bare Z elsewhere.

VI-000037 (161-2/49). Entry 12, images 12_1 and 12_2, was compared with the two hooked superscripts on Z and the same notebook's inverse-image stars. The hooked form appears twice. Plain Z, a prime and a double prime each look different. The star remains an inference, and the manuscript gives no rule identifying either raised sign with the image of the glued topos.

EXTRA-161-2-049-L13-INTERSECTION. Entry 07, image 07_1, encouraged comparing the main shaft of the capital. The final Z in the clause about the intersection has an oblique shaft. The I after suivant on line 6 has a vertical shaft. Both suffice to distinguish the names although both letters have end bars.

VI-000038 (161-2/55). Entry 04, example 3, supplied a comparator for the extra lower stroke in a handwritten ≥. The enlarged hypothesis on the threshold agrees with the transcription. The error is in the resulting mathematical generality.

EXTRA-161-2-057-L52-DOMAIN (161-2/57). The same-sheet restriction display has E and C side by side. Example 15.1 encouraged checking for a second letter beneath the dark outer curve. The medial horizontal in the first character after the parenthesis belongs to E. There is no independent old C demonstrably recoverable from those strokes.

VI-000043 (161-2/53). Entry 18, example 4, distinguishes a terminal crossed t and a separate abbreviation point. On sheet 53, direct ends in a crossed t; the separate line suffisant has two tall f gestures and ends in another crossed t, with no final qualification omitted.

VI-000041 (161-2/51). Entry 04, image 04_5, helped trace both lines under the marginal lemma. The handwritten qualification and the restriction to full support are present. The local permutation check uses the nonzero connected factors.

VI-000044 (161-2/60). Entry 06, image 06_5, helped separate the raised index, the low index and the question mark at the end of the marginal inequality. Following the diagonal pointer between the boxed citation and part (a) established the scope of the SGA reference; the printed cardinal-filtration hypothesis could then be tested.

EXTRA-161-2-066-L34-TARGET (161-2/66). The separate lines of example 06.3 and distinguishable crossing in example 12.2 contrast with the merged dark mark here. Same-page source R′ and d″ supply closer single- and double-tick controls. They support registering a possible cancellation while preserving the uncertainty about the underlying number of strokes.

EXTRA-161-2-066-L13-A and B. Entry 07, image 07_2, suggested checking the separate upper turn and bottom loop. Both occurrences after type have the short plain d. The earlier Greek delta after type and the delta before a closing parenthesis each have a rightward cap. The probable variable slip was recorded independently for change of theory and for change of values.

VI-000048 (161-2/81). Entry 15, image 15_1, helped distinguish overwriting in a circled numeral from two consecutive numeral labels. The handwritten arrow reorders entries. The later note compares two digital files; neither file's timestamp can be determined from those pen strokes.

EXTRA-161-3-004-L19-VARIABLE (161-3/4). Example 07.5 asks for distinct letter-height comparisons before deciding case. The terminal y is a closer original comparator here. Its short head supports lowercase as the intended letter but cannot resolve the photographed thick retracing in the quantified capital-sized fork.

VI-000051 (161-3/41). Entry 12, photograph 12_1, shows how a small star can collapse into a tick. On this leaf the low asterisk recurs beside the f in the definition. The missing qualification on “any subcategory” turns on words and the available arrows, independently of the form of that star.

VI-000054 (115/11–12). Entry 06, photograph 06_3, shows the gap between two wavy pen strokes. On 115/12 the marks above each A can be located separately from the wavy equivalence between them. The word canonique and the componentwise swap of the pairing settle the meaning.

EXTRA-115-011-L15-TILDES (115/11). Example 06.3 prompted tracing both ends separately at the point where these two waves touch. The later single tilde gives a direct control, so the single-tilde alternative is removed here.

EXTRA-115-011-L15-LOOPS (115/11). Example 15.1 recognizes that even distinguishable overlapping shapes need not reveal which was written last. Here the greater limit is that the two rounded return strokes do not identify any second complete letter, even on the colour photograph. The full bilingual apparatus names the traces without imposing an order.

VI-000057 and EXTRA-157-4-081-L4-SIL. Entry 21, photograph 21_4, calls for a visible accent. In connait the isolated slant meets the tall t; the gap above the i remains clear. In s’il the dots and slants belong separately to the two intervening marks.

EXTRA-157-4-080-L18-GIVEN (157-4/80). Entry 18, photographs 18_1 and 18_3, focuses attention on the last turn after the accent. The decisive comparisons are all on this leaf. Ordonnée has the extra low stroke; ordonné stops beneath its accent; indexés has a visibly descending final curl. The short extra stroke in donnée agrees with the nearest noun, quillénisation.

EXTRA-157-4-163-L32-ENDING (157-4/163). Entry 18, images 18_1 and 18_3, distinguishes letter count from the turn of the final stroke. Two readers found the same short terminal hook in the unambiguous singular problème on 165. On 163 the writer also changed the accompanying count from deux to un.

VI-000063 (157-4/108–112). In image 06_5 the raised group can be examined separately from the adjoining letter. In 13_1 the written index is independently legible even though it disagrees with the formula. The first degree operator on 108 stayed open after comparison with the next plus. On 110 the inclusion has a clearly written X22 and on 112 the corner has X20. Each survives in the edition beside the mathematical assessment.

EXTRA-157-4-110-L59-INCL (157-4/110). Photograph 15_1 prompted a check of the doubled upper limb and the short internal upright against the neighboring clean inclusion. Two readers agreed that the inner strokes do not identify any earlier complete sign. On the next manuscript line the examples 09_3 and 09_4 showed why the diplomatic shape of an equals and the reading of the sentence must be checked separately. The clear same-page sont has a curved initial s before a small separate o. Its comparison supports ont in the shared-image sentence. The final noun has only a short return after g, consistent with singular image (18_1).

VI-000069 (157-4/54). Examples 15_1 and 15_2 show distinct traces identifying two letters at one position. Here the shared upright and the lower arm admit E and F, but no independent stem for T. On 53, image 06_2 prompted direct comparison of the two appearances of the number 1. On 52, example 02_1 helped distinguish actual written parentheses; the preceding nested class expression has two closing curves, the second one only one.

EXTRA-157-4-067-L4-OUVERTS (157-4/67). Illustrated entries 06 (separate strokes beside a letter) and 08 (word skeleton, especially example 7 and its comparison) directed attention to the small sign above the gap. The local l’espace and des exemplars then separated an apostrophe from a baseline shoulder and resolved d’ouverts. On the same sheet the extra return under the diagram label still left q/Q open; entry 06 prevented promoting that return to a second letter.

VI-000074 (157-4/93). Illustrated entry 08 example 7 and its comparison led to a complete independent word match. Three other original pages writing conséquence, including the exact expression en conséquence twice, resolved both the misread conjunction and adjective. The author’s isolated terminal e can turn downward, matching the final return here.

## Cardinal subscripts, slanting margins and arrows on 157-4/84–157

On 84 the raised n and the next capped π on the same baseline were more discriminating than the general small-sign pattern. Entry 06 flagged the possibility of a second bar in > or ≥. A blackened lower limb still prevents a certain decision. On 93 three examples of the same writer’s “en conséquence” selected a reading absent from the suggested pair. On 97 the oblique lines change slope and a single rotation cannot untangle the cancellations. On 99 a quarter turn puts both lim signs in reading order and shows an arrow below the first alone. The generic diagram signs did not decide the label on 156. Its three sides and the dotted j in the accompanying equation did. A separate and sharper exposure of 97’s heavily crossed right margin would help most.

## Distinguishing i and i′ on 157-4/179

A dot may stand to the right of the stem. The writer’s i′₀ lower on the same leaf has both a small near-vertical dot and another, longer diagonal. The second index in the displayed chain has just the short mark. Both original renditions and the neighbouring unprimed indices support removing the lowercase prime. The prime on the capital I′ is separate and clear. The denser, rewritten capital later in the line retains too little of its older strokes to recover a preceding letter. Points on the short right-facing limit arrows thicken differently even within this single display.

## Axiom numbers and marginal calls on 157-4/387–394

The two copies of 1 ter on scans 387 and 390 each have a tall unlooped stem ending in a low wave. Scan 269 gives the axiom’s definition and scan 393 puts that combination beside a distinctly looped bis. Entry 12 helped distinguish the writer’s reduced raised stars from ordinary letters. On 390 a small downward hook terminates the terminal functor’s arrow; entry 01 has a corresponding specimen and the arrow u on 329 is a control in the same notebook. Entry 22 helped level the two words Gare au in the margin of 394. Entry 06 helped place a separate star beyond the whole subscript in the formula to which that margin responds.

## The cofinality proof, equation numbers and proof endings

On 157-1/148, entries 06 and 07 prompted separate comparisons of the three family letters in one sentence. The middle sign has an extra loop. A looped ξ on 176 gives a plausible reading, while the simpler ξ examples on 254 resemble the surrounding ζ. Those comparisons changed the French and English from certain ζ to ξ or ζ at the middle occurrence. They also confirmed the missing primes at the two outer occurrences. Entry 09 helped distinguish the wavy upper stroke over a straight lower one in the limit display. It confirmed the written isomorphism sign; the subsequent mathematical check identified membership as the required relation.

Entries 02 and 12 drew attention to the shared ink between a possible star and the opening parenthesis in the evaluation on 148. They changed the order of the two readings while leaving the mark open. On 251 a star and a prime on the same original show how the two signs differ when clearly written. The final superscript of formula (8) has a thick foot and very short spurs. These controls kept both readings open, although both adjunctions require pullback. A clearly separated second use of the exact disputed notation would help more than further enlargement of its joined strokes.

Entry 06 also helped distinguish the plain prose reference (4.8) on 197 from the overwritten final digit of the preceding display. The forms of 8 and 9 on three successive leaves support two readings of the display number. Following the actual cited implication identifies the prose reference with the sufficient condition on leaves 194–195.

Entry 20 helped check eleven apparent double full stops after the English proof abbreviation. Ten originals end with a single mark, accounting for one terminal full stop in the translation. On 157-5/500, two dark marks have a clear white gap between them. That original is the reason the English double stop was retained there. The same visual check thus led to ten corrections and one confirmation.

Entry 13 was a reason to test a questionable formula without replacing its visible symbols. The right-unit question on 197–200 fails already in the category of one- and two-element sets. On 222 the literal ambient supremum can be tested in the manuscript’s next example, the orthogonality of subsets of a finite-dimensional vector space. Both tests leave the printed statement available to the reader and identify the mathematical qualification in the apparatus.

For 157-5/33:4, the separated dot in coch. functions as in 18.4 (the photographed d’int.). The expanded same-hand cochangement on 44:9 also has the c-o-c-h opening and identifies the pushout operation. The illustration supported retaining the abbreviation.

For 157-5/33:6, compare entry 18, illustrations 1–3. A downturned exit can suggest a final s, and that criterion on its own initially favored the plural. Here the demonstrably singular la composition on the same leaf has exactly the same down-and-left terminal as the disputed noun. The separate final stroke of its adjective also matches the unambiguous une hypothèse “transfinie”. Those same-page positive controls changed the result to singular in both languages. Scans showing a range of singular -tion endings would help when the terminal return resembles the s in the exemplars.

For 157-5/44:9–11 and 64:9, the illustrated same-hand comparaison in 08.7 was more informative than trying to recognize a familiar word in isolation. The extra co is physically present in cocartésiens and cofiltrantes, and absent in the corresponding cartésiens and filtr. The formal lemmas and counterexamples corroborate, but do not change, those literal readings. For PS_g 1, entry 06, illustrations 2 and 4, helped separate the lowered letter, the numeral’s foot and the potentially separate prime; the photographed unprimed and primed pair on 157-1/236 confirmed the first sign without alteration.


### The middle bar on 157-5, folio 37

At 157-5/37:15 the sign between the two x's has three strokes. The two inequalities on physical 25 show where this writer sets the extra bar of a weak inequality, and the same sheet supplies two membership signs and a strict inequality. The extra bar on 37 lies inside the angle. The two texts now give membership, while the flag gives strict descent as the mathematical correction. The enlarged examples 06_1 and 07_4 helped distinguish the extra mark from thickening at the vertex. Guide 13_3 helped keep the mathematical correction in the apparatus. A side-by-side set of the writer's order and membership signs would be worth adding to the guide.

At 157-5/64:9 the descending g and separate unprimed 1 of PS_g1 can also be compared with chapter II, physical 236, where the author writes the unprimed and primed variants successively. The cited proposition is on the next leaf, whose autograph folio number is 92. Its common-lower-bound criterion, and the failure when the arrows are reversed in a three-point fork, settle the intended direction.


### Reading the double negative on 157-5/85

Guide pictures 08_2 and 08_6 helped separate the final short upward stroke of est and the descender of the following pas from the adjacent struck word. The wide original also shows the q and dotted si of que si before W. A French spelling check alone would have missed the point of the negative. On the next leaf the author directly invokes positive stability of W under filtered colimits.

EXTRA-157-5-069-L27-FINAL (157-5/69). In picture 16.3 the stem of a T hangs from the middle of its roof even though its foot hooks left like J. The questioned final capital has that junction. Three actual TC initials on the same sheet repeat it. Four J or J′ on sheets 59–60 have their stems at the right extremity. The surviving uncertainty reflects a possible calligraphic J in this short parenthesis, whose whole attribution has no verified repetition.


### The sign for closure under retracts in 157-5

At six separately photographed sites on leaves 97, 98 and 101, the two bars and opposed stems make the same natural sign (♮). The marginal definition on 97 and the independent statement W=W♮ on 625 explicitly give closure under retracts. Treating the bars as separate arrows had given four formulas and one marginal definition a different appearance. The original on 625 was more decisive than the small-mark guide alone.

EXTRA-157-5-144-L25-RELATION (157-5/144–145). Picture 09.1 contrasts a straight bar and a hooked bar. In both arrows on 144 the horizontal shaft and the two undulating strokes are separate. On 145 the two undulations touch, but match the preceding leftward-arrow control. Establishing the physical equivalence sign made it possible to test essential surjectivity separately from full faithfulness.

EXTRA-157-5-176-L16-PROJECTION (157-5/176). Pictures 01_1, 01_3 and 01_6 show how little ink may form a directional head. Here the strongly marked right end agrees with both projections on 177. Only the finer return at the left remains ambiguous. A control with a left-pointing return at the tail of a securely identified right arrow would discriminate the two diplomatic readings. On 142:35 and :41 the same guide helped identify nearly headless shafts as type arrows from the stated source and target categories.

## Continuation from checkpoint 14: examples actually inspected

For the zero/pi decisions on 157-5/382, CS06 images 06_4 and 06_8 and CS13 image 13_1 were opened beside the local evidence. They helped distinguish a closed zero in the construction heading from a pi with a cap and legs. The preceding colimit has a separate compressed, open-bottom trace; its independent evidence supports zero with medium confidence rather than inheriting the heading's high confidence. CS06 image 06_2 was also inspected for the numerical reference on 157-5/386. It helped identify the written shortened reference; local theorem numbering supplies the separate intended reference, without replacing literal ink.

Source-bound, no-downsampling native crops and the observation-before-comparison gate continued to be useful. The slanted marginal qualification on 157-5/563 required a finite-angle viewing extension. Orthogonal crops retain the old exact byte behavior; new arbitrary-angle views use documented interpolation, expanded white bounds, a maximum side of 700 pixels and exact source replay. The viewer extension does not itself constitute a reading.

## Script capitals and complete marginal extent

For the ambient-category token on157-5/558:18, entry16 images16_2 and16_2_cmp1 were actually opened. Same-page domain and codomain controls were more decisive than the general examples: the N has a high right arch, while the M ends with a descent. The current N is faithful ink; the mathematical ambient category is separately flagged as M.

For VI186, entries22_1 and22_2 motivated leveling the note, and08_2,08_4,08_6 supported stroke accounting. Leveling alone did not reveal its complete extent. A narrow view produced the uncommitted hypothesis d’ailleurs non. The next-sheet verb control, the double-l form in d’ailleurs on608, and the newly exposed final word across body writing withdrew that hypothesis. The source phrase remains à vérifier avec soin!, with inference localized to the compressed connector. A marginal line crossing body text requires overlapping views through its actual end; a rectangle ending at the visual margin is insufficient.

## Checkpoint16: complete margin, letter controls and distinct mathematical claims

CS22 rotation helped separate the563 marginal lines, but a wider native extent was essential: the initially clipped middle group was not the end of the note. The provisional d’ailleurs non was withdrawn without editing. Fresh564 comparisons of the actual CS08,18,20,22 examples plus same-notebook soin/doute and adjacent563 supported avec soin only as inferred. Actual CS21_3,21_4,21_6 preserved e/é as a narrow doubt instead of adding an acute from spelling.

For606, CS05 and15 examples discouraged guessing correction order under reinforcement; J/D remains open. Same-page barred membership and inclusion curves were compared directly for608. Actual CS07 examples prompted the same-line616 Phi/Psi controls, which settled the prose letter from its closed loop. The complete xi-in-E crop separated the inferred compressed variable in193 from the clearer curled variable in194; genuine braces and relation bars were never discarded for mathematical convenience.

## Scan631: unread lower mark and conditional algebra

The actual CS06_6 star example and CS12_1,12_2,15_1,15_3 reinforcement examples were compared with an8x lower-mark view by the independent fresh reader. They did not disclose a separate cancellation stroke or a recoverable underlying glyph. The source's deleted-asterisk assertion therefore became a checked illegible lower trace in both languages; the F and upper star were separately retained from their clear strokes and same-page controls. An expected mathematical formula cannot determine whether a black lower cluster was struck out.

The mathematical review consequently uses two conditional readings and two different finite counterexamples. The special triple with W=identities and C=F=all refutes F^*=C; it does not refute (F_*)^*=C. The second triple W=all,C=identities,F=all refutes the latter. The local formula C<I>=(TF(I))^* follows from the actual lifting-pair definitions. These checks identify the mathematical correction without pretending that they settle the unread physical lower mark.

## Checkpoint17: later letter controls and full scope

Actual CS07_1 and the straight same-label I control on653 resolved both looped J forms. CS07_5 and07_5_cmp1, with two real657 lowercase controls, rejected the supplied capital-K claim and corrected both languages to k. Actual CS06_2 was useful for separating numeral strokes but did not by itself discriminate7/2; the same658 final2 and first-display2 did. Their lower turns differ from the disputed7 in3.17.2.

Keyword crops were insufficient to assess the scope of the134-2/094 map claim. Nine overlapping source-continuous views preserved the initial n-truncated motivation, the unrestricted generalX,Y maps clause and the explicit heuristics reservation. The n=1,S2 test refutes only the ordinary untruncated interpretation. The later088 note also required complete qualification views before distinguishing assumed higher notions from a proved classification.

For the090 naming note, actual CS03_2/03_6 helped attach the handwritten in to accurate on the distinct082 parallel. That addition cannot be transferred onto090, and its photograph does not establish chronological priority. Actual CS23_1 supports the Roman-numeral interpretation of the083 divider; that boundary-only observation confers no checked reading of unspecified mathematics.

###104 slanted note: crossed descender and capital I

Entry22 and its actual22_1/22_2 pictures reinforced leveling the handwritten baseline. The first leveled view left the connector unclear; separate2.5x native details resolved a capital I beneath the g descender and a terminal exclamation. The original observation and provisional omission remain in the reader history, followed by the positive refinement. The examples guided geometry rather than supplying a candidate glyph. The existing bilingual wording was already right.

###114-115: inference, crossed endings and missing photographic content

Actual08_2/08_11 and18_3 pictures prevented deciding the dense nor/not ending by grammar: a reduced final t remains possible. Entry22 and its22_1/22_2 pictures guided the two leveled margins. The6x PS detail favors an S-shaped continuation, and the exact later postscript supplies the reference interpretation; this is inferred rather than called visually certain. Entry06 actual06_4/06_8 helped distinguish actual lower marks from underline ends: both first-face indices and the round C subscript are present, while their numerical meanings are justified by the local definitions. The clipped word before should has only its final e-shaped portion inside the photograph; no spelling was restored from sense.

###105/025 and028 controlled details

Opened entries13 and20 with actual images13_1,13_3,20_1 and20_2 beside the native targets. Entry13 supports retaining the plain f despite the required p formula; it does not license a mathematical correction to ink. Entry20 directs attention to a dark o versus an absent i-dot. The actual same028 to controls, rather than a different-notebook example alone, decide the short word. The actual027 question mark distinguishes025!; the prior provisional readings remain in the history.

###105/010 and012 literal notation

Entry13 and its actual images13_1/13_3 were opened beside the targets. They reinforce retaining plain TC and A0,B0 despite a different mathematical convention. The actual same010 TF controls decide the C/F distinction; no T is supplied before the clear012 F. The full generator context prevents falsely labelling that F conclusion an authorial mathematical error.

###241–257 controls and reconstruction provenance

The actual046 primed/unprimed and en/un controls,048 question/P controls,051 direction/coordinate details and050 gamma controlC were decisive or qualification-preserving as recorded in their reader notes. These replays do not claim new cheat-sheet openings. The historical017 comparison used entries08_7 and18_1 plus actual same-hand Donc/Dans controls; it changed an earlier reviewer preference and left the source Donc unchanged. Locator255–257 opened entry22 and actual images22_1/22_2 for slanted-margin geometry. That improved continuous leveled crops without choosing their words. Keeping complete word boundaries and recording first observations separately from later candidate exposure prevented the mathematics from silently selecting ink. The original source-only line labels in one recovered account list were not trusted over their explicitly described physical roles.

###255–257 endpoint review and native controls

Root opened actual cheat-sheet images13_1,09_2,07_2 and23_1; locator also opened22_1/22_2 for geometry. Entry13 reinforces keeping plain mathematically faulty ink;09 distinguishes two straight equality bars from a word sign;07 directs attention to joined-letter structure, with actual same-page Ch controls deciding the group;23 guides counting strokes of the barredVII reference, which was successfully re-opened separately after the truncated display. None licenses a mathematical emendation. The staged target-only accounts for048 equality and415 prime were the strongest safeguards.049 slanted crossings required finer overlaps and remain partly open; a guessed complete marginal sentence would overstate the evidence.

###408 terminal exponent: mark presence and unranked identity

Opened entry06 and actual image06_5. Its separate raised minus-one is a presence/position control; it does not license adding such strokes to408. Actual same-hand controlsA/B/D were also opened by root, with all eight supplied images read independently. They do not settle the compressed shoulder count. The final checked mark names both letters, preserving the original weakn stage and later loss of ranking.

###261/262: entry18 followed by same-notebook terminal controls

Opened entry18 and actual image18_3. Its flat ending and downward turn initially favored an extra e for the independent reader. Same-notebook A–D changed that weight: a shorter group can also descend, so the complete internal sequence matters. The target’s reinforcement prevents that sequence from being counted securely. Keep both candidates in the checked mark, and retain the useful but nonexclusive visual comparison with its original provisional stage. Root independently opened all eight controls after source/candidate exposure; this was confirmation, not new blindness.

###118: relative position and one sign versus two

Opened07 with actual07_2 and06 with actual06_4 after independent target/literal stages. They illustrate joined-sign segmentation and mark placement in other notebooks, not the identity here. Actual same-notebook controlB has a clear alpha; same-pageA remains an uncertain small diagram label. The target’s position is clear but its reinforced internal division is not. Preserve the final alpha/op checked mark and the earlier cr and alpha preferences. Whole-word context/detail also prevented expanding signifie to signifierait or asserting an unsupported final s in mixte.

###193/194 comparison effects

Actual05_2/05_5 distinguish ordinary or retraced strokes from independent cancellation without settling the raised et; definite deletion certainty is withdrawn. Same-note d provides a distinct oval/upright absent from ces.08_3 helps count a crossed t in sorital without supplying its lexical identity. Original staged/candidate exposure history is preserved.


##273D/E actual guide comparisons before ordinary27 capture

Root and independent reader actually displayed08_2(reduced final t),08_7(inserted directe) and21_6(accent/dot distinction); the independent reader also displayed08_7_cmp1 and treated its machine labels only as context. The unusual separated d/i/r and tall t/e pattern in08_7 changed the independent provisional d’une interpretation to directe high.08_2supported the reduced final t in et sûrement at medium confidence; the compressed middle remains.21_6prevented selecting a detached tick merely from position. Other-notebook limits and all provisional/candidate-disclosure histories remain explicit. These are closed comparison results awaiting joint semantic registration, not new full-page or blind credit.


##273 accent comparison and direct(e) closure

The same-line accent comparator prevented promoting the target arch to a certain circumflex: two limbs occur on the neighboring mark as well. This changed the provisional category to a checked unranked grave/circumflex decision. Actual08_7, with08_7_cmp1 used visually rather than by its machine labels, settled directe through the dotted flat opening, separate joins and final t peak. Actual08_2 supported the reduced final t in et sûrement at medium confidence. All guide exposure and earlier hypotheses are retained; no image-generation, locator-QA or full-page credit is substituted for actual reader views.


### Post28 small-mark and word controls

Root opened06_small_marks,08_a_word_and_his_letters and18_word_endings. Its actual06_8 picture view controls visible-versus-invented additions, not C or prime identity; the separate same-page prime comparator decided247. The fresh247/251 reader used the authorized08/18 labeled guide details after disclosure, retaining two incomplete exploratory crops with zero intended-control credit. The guide supports reduced est and a terminal crossed ascender but does not settle the middle of filtrante. Separate252/253/259 same-hand controls and all source-awareness limits are retained for the unfinished280/281 word checks.


251: Actual08_2/08_10 guides supported the reduced leading est;18_3 supported only compatibility of the flattened ending. The same-scan comparator supplied better dot/ascender evidence but no independently resolved r/a division. No definite word was promoted from grammar or the desired filteredness claim.


280–281: Same-hand final-s and double-curve controls narrowed plausible readings without resolving every join. Actual08/18/20/21 guide-picture comparison is recorded in GUIDE280_ROOT_ACCEPTANCE and its unchanged supplement. The uncertain tout control was not used as a certified final-t comparator; a possible accent did not supply an absent lower a-body. Guide labels never replaced actual target shapes.


Cube283:06_2 shows that a labelled1 may have a dense foot, and13_2 illustrates retained real uncertainty. These examples do not identify a target digit across notebooks. The actual local controls09/10 did not provide a unique numeral key. Mathematics remains a conditional type test, never a choice of index.


297:01_2 confirms that a small terminal tick can be an arrowhead. Actual targets are clearer: two left branches in the upper final row, compact right wedge in the lower. The guide supports an endpoint criterion, while the separate product-adjunction proof establishes the written reversal; it never chooses the arrow.


318: Actual19_1 warns that multiple shallow humps may form a single word, but does not choose this target segmentation. The original source phrase remains physically compatible without independent recovery of every join. Secure bien and punctuation were retained; uncertain groups were not filled by grammar. The final-s check concerns a separate lower occurrence.

## Post30 staged readings and proof separation

Original guide entries 06 and 13 and their actual prior displays remain recorded. Root additionally read the guide texts and displayed 13_1 at 700 by 171 pixels at 22:47:52 UTC; this source-aware display is not a fresh blind comparison. The guide helped preserve an overworked mark and opposed arrowheads without assigning deletion chronology from mathematical expectation. No guide was displayed to the 118 first reader; its exact physical accounts precede all later context and candidate interpretation. Reconstructed records distinguish original exposure, later comparison and newly serialized registration.

##315/299 guide use after checkpoint31

Actual native15_3 lower-left target prevented presenting overlapping writing as a proved deleted label standing before a retained one. Actual02_5 lower-left target reinforced the need to identify an independent bracket before splitting the joined curve; it did not identify315 as7 or4. Native06_8 reinforced absence-before-identity at299, alongside the actual same-leaf upper wave and lower X2 label. Three other guide tiles added no relevant target and receive no evidential credit. Entry05 was read as text only. Complete guide/display logs and all earlier provisional readings are retained.

## Post32 reading feedback

Actual endpoint comparisons prevented an early two-headed/leftward classification from becoming a source reversal. Guide01 supports distinguishing a visible thickening from inferred direction; the ledger now uses inferred where appropriate. The separate full same-page Hot example clarified component segmentation without erasing extra lower ink. Guide06 and the enclosure examples helped separate raised marks from labels; the clipped independent guide23 tile was not treated as a complete numeral. Root later saw a complete barred XVII exemplar, but its delayed physical note is explicitly limited and is not a direct lowercase-ii template. The ink310 guide21 accent examples supported retaining uncertainty in vérifier rather than supplying a conventional acute. The corresponding independent guide scopes, exact clocks, and failed/truncated attempts remain in their sealed records.

## Post33 local comparison outcome

The ink310 guide21 accent comparison and actual tight refinement keep a connected letter tip separate from a free accent; no standard spelling is silently supplied. The direct adverb is retained with explicit SENSE provenance. The tiny initial strokes in cofibré and the lack of a separate index prime in Y_y survive independent staged reading and root source-aware reinspection. All four root physical accounts preceded their new literal adjudication.

## Post33 guide08/19 heading comparison

Guide08 supported checking descending and tall components before completing a familiar heading. Guide19, actually viewed at its complete marked target after two partial portions, shows that a detached-looking flat segment may belong to a word. Accordingly the Fibration-like middle and separator are inferred, not fully stroke-certified. The final like group weighs against the old Fibre-by-fibre candidate; identical FR/EN source text was never counted as independent ink evidence.

## Post33 scan 012 word comparison

The enlarged initial curl, small loop and long crossed stem outweighed the earlier familiar aspherical completion. Mathematical compatibility was checked separately: unique forward lifts establish discrete cofibering, while the two-object example refutes general asphericity. The theorem was not used as a substitute for the visible component sequence.

## Post33 compact separator and inferred case

The later complete guide comparison did not recover clean crossing diagonals or a distinct arrowhead. The transcription therefore preserves all three surviving operator alternatives. Letter case can be settled from the present presheaf context only with an inferred label; that reasoning is not converted into a claim of visibly uppercase strokes. The first-view physical account remains the observation basis, with its original failed-path retry and successful pre-literal save intact.

### Post34: guide 01, example 6, upper scan-023 square

The actual enlarged example shows that a small terminal thickening can serve as an arrowhead. It helped avoid treating the broad opposite hook as the direction by itself, while the target direction remains an explicit inference from the full local square. Both target endpoints were enlarged separately; no clean two-arm right head was claimed. Earlier contradictory contextual readings were retained rather than rewritten.

### Post34: guide 15, example 2, crossed scan-032 lower mark

The guide prevented treating all crossing ink as a visibly ordered overwrite. The present cancellation is explicitly inferred from the physical crossing and product context; no underlying/top replacement pair is asserted. The actual right-hand same-page lower stem was useful as a shape comparator. The unrelated C10 prose ending was not used as an index example.

### Post34: guides 08 and 09 resolve apparent tiny labels

Guide 08 example 2 shows the reduced terminal t; guide 09 example 7 supplies the complete descending-s, dot-o, flat-n and terminal-t pattern seen in the lower scan-022 word. The actual images changed the assessment from possible mathematical labels to prose. The upper word remains an explicit inference, supported by its same-page comparator and placement before produits fibrés. Wider line context was essential to bind both words.

### Post34: full328 comparison applied

The actual guide04 foot example kept two underline questions open. Guide06 helped identify the final i on041 while refusing to supply a dot to its first occurrence; guide07 left that first low shape unresolved. Guide15 supported recording overlapping C/H and Phi/Psi layers without an invented writing order. Guide05 separated visible cancellation from unreadable letters. Guide01 helped the weak077 arrowhead, and guide06 retained the real lowered index while leaving its identity open. No mathematical expectation was substituted for an added Co prefix, an absent p descender, or a clear zero loop.

### Post35: retained328 short context

The full entry08 and its actual reduced-t example discourage manufacturing a longer word from the short conditional, and leave the literal dans/ds extent open despite its fixed meaning. Entry07 and its actual flat-u example distinguish a low wave from a rounded oval but do not by themselves prove an Ob ligature. That choice, the psi notation, the product i and the base S are explicitly selected by the surrounding definitions and are recorded as inferred. The membership enlargement has a disclosed late physical-note defect; its earlier sealed observation remains primary.

### Post35: scan023 indices and connector labels

Guide06 and its actual example4 helped separate lowered indices from detached raised marks. The two primed-u labels and the unprimed middle w are kept distinct. The earlier actual guide01/6 comparison remained useful for a very small head opposite a conspicuous smooth hook. Same-page alpha and immersion-label comparisons narrowed the compressed forms. The parenthesis remains open because a mathematical objection to surjectivity cannot identify its p/j or s/r strokes.

### Post35 paired-line and retention boundary

The single English uncertainty marker on 077 preserves the French distinction between a full word and its abbreviation when both have the same meaning. The exact ink alternatives stay in French and in the paired change records. Newly retained guide comparisons in the 341 packet remain pending root semantic review; their closure does not by itself add a guide-based decision.

### Post36: 341–355 source/ink comparison

Actual guide18/3 and both reciprocal-word refinements keep an extra terminal component instead of imposing masculine agreement. Actual guide21/4 reinforces preserving an absent diacritic in the facons follow-up. Earlier actual guide06/4 helps separate the dotted i from d in the lower identity label. The initial third category contraction, compressed comprise and tiny prime-or-one shapes have their own distinct uncertainty/inference accounts; the guides never supply an invisible stroke. Root new views are later corroboration with prior source and candidate exposure disclosed.

### Post36: accents and short terminal components

The actual examples18/3 and21/4 help separate a low terminal component from a presumed grammatical ending and a visible accent from expected spelling. The149 detached mark is arched, while the094 short upright remains attached to the compressed word body; neither is silently normalized. The lower131 identity has a distinct dotted i, so its two-letter reading is stronger than the different upper delta/d question.

### Post37: short marks and explicit inference

Guide01/6 shows that a one-sided terminal thickening can be an arrowhead, but the151 upper thickening remains equally compatible with a pen start. Guide09/4 supports the115 barred-m sign through the lower shallow trough and upper straight bar. The tighter148 view distinguishes a low abbreviation point from the source’s expanded hyphenated wording. Same-page notation supports the compressed088 Fibsc and094 k only as disclosed inference. A cancelled symbol whose original outline remains unrecoverable is marked checked illegible with its Phi candidate retained.

## Checkpoint42 native and guide-use feedback

Nineteen individual root verification views supported the retained local readings and five paired changes. No guide image was newly opened in this reapplication; the historical target-specific guide uses and their limitations remain linked in each approved record. A single raised wave does not supply a separate leading numeral, and a count of continuation marks does not make all of their shapes round. Immediate physical records and explicit source exposure were useful for keeping those distinctions. The existing guide examples did not uniquely settle n/m/u or the crossed final letter. No historical timing, cognitive or vocabulary defect was repaired retroactively.

## Post42 guide comparisons and bounded context

Guide 01 example 3 was actually displayed at its native 700 by 70 size after an earlier output-truncated attempt. The physical account was saved before intentional comparison. Its poorly formed internal arrow shows why an existing shaft with a weak terminal turn can receive an inferred SENSE interpretation in a forced map context. That changed the provisional open conclusion for the 405 endpoint functor and withdrew the proposed open-arrow edit for the 425 named lifted morphism. Neither decision claims a visible full arrowhead or supplies a separate absent shaft.

The actual native middle/right panels of Guide 08 example 4 and lower panel of example 6 reinforce counting descenders and low stroke groups. They support Plus précisément against Plus généralement on scan 400 because the latter requires an internal tall l not present in the observed word skeleton. These other-notebook examples are not direct same-word comparators.

Guide 07 example 8 was viewed as a bounded native panel. Its flattened u versus a distinction does not resolve u versus v in the three scan 425 arguments. Those alternatives remain explicit despite the mathematical preference for v. The separate operator mu is not confused with its inner argument.

Guide 22's leveling instruction was applied to the bounded N128 marginal cluster. The new clockwise 45-degree view, enlarged from its original native rectangle without reduction, supports the Ch group and low n/comma/m-like forms in the 411 NB margin. It confirms an attachment, not a reading of the whole note. The wider N36 context places encore at scan 400 line 20; the narrower old left-margin interpretation remains in its historical provisional record. Every new root account retains prior source exposure.

### Main 431

Entries 04, 06 and 09 and images 04_5 (native left tile), 06_8 and 09_1 were opened. The underline example supports tracing its independent extent; the small-mark example prevents adding an absent index; the relation example distinguishes upper-wave/lower-bar from the reverse order. No source change follows, and ambiguous adjacent marks remain explicit.

### Main432

Entries08 and18 with native08_5 and18_1 pictures reinforce stroke counting and distinct final downturns. The same-cote113/012 comparison is more directly useful than cross-notebook letter generalization. The target side branch still admits a fused s, so both endings remain. A truncated guide-image emission and the P007 raw-save overlength failure remain in the evidence; no original account was rewritten.

### Main433 and incidental115/004 checks

Actually inspected entries01,06,09,21 and native reference images01_4,06_8,09_1,21_3. Entry01 example4 directly changes the barred maps-to to the bare arrow. Entry06 prevents supplying marks from mathematical convention; entry09 distinguishes upper/lower ordering but does not settle the vertical lower-arrow label. Entry21 supports attention to actual detached accents, without overriding fresh D002 uncertainty. The first four-guide emission was unavailable because truncated; each retained actual result was later emitted alone with its own first-available clock and its exact bytes checked. Guide01_4 and21_3 were bounded native left crops, with right-side clipping explicitly retained.

### Post46 native comparisons and scope

Entries07 and13 and their native reference images were actually inspected. The07 example was a bounded native crop with20pixels clipped at both sides; the13 example was shown at native700×171. Their letter structures inform comparison but do not establish a uniform hand across notebooks. RootJ001 provides same-page A/B comparators; J002 and the separate E004 later comparison favor a compressed B-like target while retaining the D/Delta-like silhouette alternative. No expected Hom type changes the ink. L001 separates a detached prime from a raised stacked-and-hooked mark; xi is only a provisional shape label, not a mathematical definition. L002's unacknowledged physical-save attempt has no resulting physical file and is excluded forward. Root's upper/lower context and the represented alternative prevent an unsupported author-error verdict on the lower exponential formulas.

### VI-000434: small marks and word skeleton

Entries 06 and 08 were opened with actual bounded native examples 06_8 and 08_6. Entry 06 reinforces distinguishing a present mark from a desired one; the target parenthetical numeral has no added loop. Entry 08 supports the descender comparison, but the deciding comparator is the clearer repeated word on the same target page. The independent reader’s unresolved alternatives are preserved and are not represented as unanimous confirmation.

### Checkpoint 48 evidence preservation

The twelve-word limit accepts the eleven-word physical accounts without exception. Delayed raw-file persistence in A001 is preserved separately from its valid physical-save-before-literal order. The independent reader’s unresolved alternatives are kept alongside the later source-aware root choice, not summarized as agreement. Rotated 114/005 views remain native or enlarged, below 700 pixels in both dimensions; the specific guide 22 picture check remains pending before final registration.

### Margin and raised-mark checks after48

Entry22 helped by turning the marginal word level and counting its terminal fleck; it did not settle abbreviation versus e. The source-aware root and separate ink reader agree only to preserve the ambiguity. On115/004, enlarged same-page views distinguish prime positions from stacked xi-like marks; proofs are kept conditional where the ambient convention is missing.

Entry12 and same-page fourfold views distinguished a radiating star from a looped alpha/a candidate without resolving the latter by mathematical expectation. The separate reader’s contrary candidate ordering remains available.

### Checkpoint 49: independent alternatives and scope

Turning the margin level preserved its terminal abbreviation/e ambiguity. A distinct same-page star prevented a plain-star transcription from overruling the closed loop in the NB. Entry12’s inferred-star example was kept separate from a stroke-based decision. The mathematical reproof distinguishes the fully faithful Hom construction from its non-Yoneda composite and states exactly which larger represented setting makes the later formulas valid. Neither proof supplies a missing stroke or ambient convention.

##114/006 guide feedback50

Entries08/20 prevented grammatical completion of the low word endings and preserved a possibly obscured i. Entry05 retained cancellation without erasing readable text. Entry06 counted a distinct roof and lowered suffix; clipped G005 was not used, and fresh G006 is separately recorded. Entry01’s small right arrowhead comparison mattered: root I006 found the right head missed by the earlier wider independent view, so the first lim keeps its actual double head. The two lim occurrences are not normalized to one another. A same-notebook clearer ne/va and finite/infinitive ending comparator would help the remaining opening ambiguity.

##Checkpoint50 method note

The small right arrowhead was resolved only by a tight4x crop after the wider separate reading had missed it. Keep the two limit occurrences distinct. Word-ending disagreements remain explicit and candidate order is not presented as unanimous. No cropped guide or earlier failed observation is upgraded by a later successful display.

The diagnostic fixture filename must remain reconstructible without silently omitting it or relaxing normal exclusions. The failed01 actual result and every original sealed packet remain unchanged. The independent reviewer's first readonly-copy timing assertion failure is also preserved separately from its successful later check.

##114/006 native-method feedback51

The triangular outline alone does not establish Delta: a crossbar is also visible in the enlarged overdrawn capital. The category label must remain abbreviated and uncertain instead of allowing an expected simplicial example to determine the ink. Cancellation extent and letter strokes are separate questions; grammar does not choose the weak verb ending.

## Final checkpoint 51 — explicit user stop

The latest user instruction requests a final checkpoint now and closure of this run, superseding continued work until completion. The manuscript remains incomplete: 26,923 main TODOs have no decision; 1,115 first-only FULL_READ records are missing; six 114/006 French change-history after-text checks fail. Pending443/444 native commits and seven incidentals remain unapplied, with four mathematical events already present. The resolver fix, 113/012 ink packet, incomplete113/013 root packet, and 445–460 proof preparations are retained without completion credit. Current validator results are preserved as actual outputs; no manuscript correction is made during closure. C001 of root113013 is excluded without backfilling. No new independent, FIRST, FULL_READ or complete-book credit is claimed.


## CP52 —115/011 bounded details

Independent reader actually viewed06_6,12_1/12_2 and01_6 for star height, prime separation and arrows;08_2,18_1,21_4 for the compressed introduction and accent;05_5 for cancellation scope. The small-mark and natural-sign comparisons supported existing labels. The word-ending and accent guides did not resolve the introduction, so the expanded physical alternatives remain open. The native7x tt and5x deduit details exposed an abbreviated word and a missing accent that normal French would conceal. Root comparisons were later source-aware displays and receive no blind-reader credit. The most useful distinction was observed stem topology versus grammatical expectation; an additional clear same-hand example of the exact introductory contraction could narrow its remaining word division.


## Post-checkpoint52 actual comparisons (2026-12-08T00:21:11.624499+00:00)

Root viewed guide04_2 and04_7 beside the117/004 Hom detail. They support following a distinct under-stroke and not manufacturing an overbar or extending an underline to the arguments. Guide09_4 was viewed for the separate unresolved two-stroke word-sign before un complexe; it has not yet been used to settle that occurrence.

Root viewed08_2,20_1 and20_4 beside the113/013 contracted words, terminal t and mono endings. The crossed final t is visible in the adverb. The dot guide prevents treating every detached dark mark as punctuation: the first mono dot remains open between a stop and reduced final o. The same images do not certify a final s in either later mono occurrence. Same-page enlarged observations helped more than grammatical agreement.


## Continuation57 source-comparison feedback

Same-page controls changed the assessment where an isolated crop misled:135/008 first/last product arguments and135/017 Ext degree retain the existing readings after comparison. The second135/008 group letter lacks the hook visible in two actual G controls, so C|G remains qualified. Guide pictures were actually viewed by the native readers and are individually hash-bound in their reports; their illustrative forms did not override local ink. The19/065 provisional prose segmentation was withdrawn after wider word grouping. Truncated or misframed image outputs were kept out of target-reading credit. The135/048 raised-mark case requires explicit visible uncertainty rather than a flag that leaves an apparently certain plain label.


## Continuation58 source-method feedback

The triangle a required visible uncertainty in the source because two raised ink marks remain unexplained. In the158/016 B case, a closed loop with descending tail differs from a separate ordinary comma; cancellation must be assessed separately from letter identity. The old mere-comma observation was withdrawn, and the draft's hidden cancelled-g treatment remains uncommitted while a bounded visible alternative is evaluated. Whole native geometric coverage alone supplies no FULL_READ credit. Own-ID crops and source-only sealing remain distinct from later theory-aware comparison.

The158 limit review confirms the importance of specifying the diagram shape and empty-case assumptions. Its second fibre lacks a terminal object, and the finite example is not a bifibration; neither missing condition is silently generalized away. For the powerset argument, admitting the empty subset is an explicit hypothesis, not an ink-based decision on the overwritten native mark.

## Checkpoint 62 · comparison notes

The table records the comparison used for each new original ID. The notebooks supplied the most useful comparison when a similar shape could belong to two alphabets. In particular the repeated exponent on 134-8/075 and 077 distinguished an ampersand from a flat, and the natural sign on 086 separated the two opposing arms from a b-shaped loop. More examples of adjacent degree marks, dense manuscript overwriting and the plotter form would help. An example may direct a test without settling the result.

| ID | Status | Comparison and effect |
| --- | --- | --- |
| VI-000498 | open | 15_2.jpg and 15_3.jpg confirmed separate layers. 07_10.jpg prompted a check for an independent bowl, hidden here. |
| VI-000499 | read | 02_5.jpg and 02_4.jpg prompted tracing C and the two separate full-height arcs, confirming the extra parenthesis. |
| VI-000500 | read | 02_4.jpg and 06_2.jpg confirmed that the right arc is distinct from the numeral. |
| VI-000501 | read | 05_3.jpg, 05_5.jpg, 05_8.jpg and 06_1.jpg helped recover the raised dot through the typed crosses. 07_10.jpg prompted a separate check of the first capital. |
| VI-000502 | read | 15_3.jpg separated the overlay from the stem. 06_2.jpg directed attention to the base of 1. |
| VI-000503 | read | 15_3.jpg prompted preserving F under L. 07_10.jpg and 13_1.jpg confirmed the need to distinguish the two capitals despite the context. |
| VI-000504 | read | 07_3.jpg clarified the extra cross-stroke. 12_1.jpg confirmed that the star is separate from the body of f. |
| VI-000505 | read | 12_2.jpg made the count of crossing strokes decisive, ruling out a two-stroke cross. |
| VI-000506 | open | 18_1.jpg and 05_3.jpg prompted separating the surviving s from the next, cancelled position. |
| VI-000507 | open | 05_7_cmp1.jpg distinguished the crossing from its substrate. 13_2.jpg supported retaining uncertainty under the scratching. |
| VI-000508 | open | 01_6.jpg prompted a search for a continuous shaft. 05_8.jpg revealed the importance of the surviving raised foot. |
| VI-000509 | read | 07_2.jpg prompted tracing the continuous letter through the apparent split. 06_6.jpg confirmed the span of the wave. |
| VI-000510 | read | 06_3.jpg confirmed one wave. 07_2.jpg prompted tracing the join at the baseline. |
| VI-000511 | read | 06_6.jpg and 07_2.jpg helped separate the long wave from the top of the single h. |
| VI-000512 | inferred | 20_1.jpg and 07_8.jpg cautioned that the oval alone cannot identify the letter. The repeated projection settled it. |
| VI-000513 | read | 06_9.jpg kept the bars on I distinct from the wave over Wh. 07_2.jpg confirmed the path to the h shoulder. |
| VI-000514 | inferred | 07_5.jpg prompted comparison of the stem and fork. 12_1.jpg prevented taking a dark junction alone for a star. |
| VI-000515 | open | 12_2.jpg prompted counting the rays. 15_2.jpg prompted checking for a second letter, whose outline cannot be separated. |
| VI-000516 | open | 06_2.jpg prompted checking for the bare stem of 1. Both counters remain. 15_3.jpg prompted checking for an overwritten digit, but no sequence is certain. |
| VI-000517 | read | 15_2.jpg and 15_3.jpg changed the reading to retain the underlying X as an overcorrection. 07_7.jpg confirmed the open contour can be traced separately. |
| VI-000518 | read | 06_4.jpg confirmed the offset of the index. 02_4.jpg and 05_7.jpg prompted separating the dark retraced right curve from the printed stem. |
| VI-000519 | inferred | 12_1.jpg and 12_2.jpg changed the status to inferred because the high stroke lacks a clear third arm. 13_1.jpg supports retaining the problematic inner symbol. |
| VI-000520 | inferred | 12_1.jpg and 06_6.jpg support inferring a compact star from the repeated argument without claiming three clear strokes. |
| VI-000521 | inferred | 12_1.jpg and 13_2.jpg ruled out treating the hook as an unequivocally written star. The parallel pair supports inference. |
| VI-000522 | open | 13_3.jpg prompted retaining the extra question mark. 09_1.jpg and 09_3.jpg prompted examining both strokes independently of the adjacent vertical arrow. |
| VI-000523 | read | none |
| VI-000524 | read | none |
| VI-000525 | read | 06_2.jpg prompted checking the foot of the digit against the neighbouring 1. |
| VI-000526 | open | 07_2.jpg supports tracing the alpha crossing. 13_1.jpg cautions against making indices agree by expectation. |
| VI-000527 | read | 06_5.jpg distinguished the two levels. 13_1.jpg supported retaining the clear right-hand letter. |
| VI-000528 | open | 07_8.jpg shows how flat a small index can be. 15_2.jpg prompted separation of the darker retracing. |
| VI-000529 | inferred | 06_4.jpg helped locate the lowered groups and 06_2.jpg the foot of the last digit. 13_2.jpg prompted checking the compressed second sign. |
| VI-000530 | inferred | 09_1.jpg prompted checking which stroke is wavy. 01_6.jpg separated the straight shaft from its label. |
| VI-000531 | inferred | 09_1.jpg helped compare the wave with its straight neighbour. 06_2.jpg prompted comparison of its end with a numeral. |
| VI-000532 | read | 07_2.jpg focused the comparison on self-crossing. The notebook example identifies the sign. |
| VI-000533 | read | 06_5.jpg prompted isolating the raised mark from the bracket. 07_2.jpg confirmed the crossing matters. |
| VI-000534 | inferred | 07_5.jpg prompted comparing the arm heights. 15_2.jpg drew attention to the retraced head without establishing a separate earlier letter. |
| VI-000535 | read | 07_2.jpg made the crossing of the long downstroke decisive. 06_4.jpg kept the low dot distinct. |
| VI-000536 | read | 05_7.jpg helped locate where the cancellation stops. 07_2.jpg supported tracing the live sign independently. |
| VI-000537 | read | 06_4.jpg prompted separating the lower index from the outer superscript. 07_2.jpg confirmed the leftward return. |
| VI-000538 | read | 06_5.jpg helped distinguish the two levels. 07_2.jpg directed attention to the crossed lower loop. |
| VI-000539 | read | 07_2.jpg prompted following the stroke through the lower crossing. 06_5.jpg confirmed its height. |
| VI-000540 | read | 06_5.jpg prompted isolating the exponent. 07_2.jpg confirmed the crossing is internal to the sign. |
| VI-000541 | read | 12_2.jpg helped distinguish radial marks from crosses. The printer spacing determined the count. |
| VI-000542 | inferred | 01_5.jpg and 12_2.jpg left the junction equivocal. 13_1.jpg prompted checking the explicit gloss against both signs. |
| VI-000543 | read | 16_2.jpg and 16_3.jpg prompted comparing the curled foot and the position of the arch with the plain source letter. |
| VI-000544 | open | 05_7.jpg and 06_5.jpg brought the oblique strokes over the offset into view. Neither settled the remaining hook. |
| VI-000545 | read | 06_2.jpg confirmed the short foot. 05_5.jpg and 17_1.jpg separated the long crossing from it. 01_3.jpg prompted checking the adjacent arrow. |
| VI-000546 | read | 02_4.jpg prompted counting the delimiters separately. 13_3.jpg confirmed retaining the incomplete sign. |
| VI-000547 | inferred | 06_2.jpg prompted checking the short foot against the unambiguous 2 in the adjacent column. |
| VI-000548 | inferred | 07_10.jpg prompted tracing the bowl down to its base. 13_1.jpg kept the residual foot separate from the inference about the terminal object. |
| VI-000549 | read | 07_2.jpg prompted counting the two crossings. 06_4.jpg confirmed the raised position of the distinct sign. |
| VI-000550 | read | 07_2.jpg made the crossing of the return distinct from the separate bowl of P. |
| VI-000551 | open | 06_1.jpg and 12_2.jpg prompted separating the dot position from the countable rays above. 05_8.jpg left the lower shape unresolved. |
| VI-000552 | read | 06_6.jpg prompted checking the full scope of the decoration. 07_2.jpg distinguished the two crossings from a single bowl. |
| VI-000553 | read | 07_2.jpg directed the comparison with the adjacent h. 06_4.jpg kept the low degree dot separate. |
| VI-000554 | read | 06_6.jpg prompted checking for two distinct parts of the exponent. 07_2.jpg confirmed the upper loop crossing the stem. |
| VI-000555 | open | 17_1.jpg separated the arc from the superscript. 05_7_cmp1.jpg helped distinguish ink densities but did not recover the first letter. |
| VI-000556 | read | 02_4.jpg prompted comparing both tips with the rounded pair about x. The squared corners confirmed the brackets. |
| VI-000557 | inferred | 15_3.jpg changed the reading by preserving the lower layer of an overwritten letter. 07_2.jpg prompted following the descender below the cross. |
| VI-000558 | read | 07_2.jpg prompted tracing the angular change of direction through the uninterrupted descender. |
| VI-000559 | read | 02_4.jpg distinguished the enclosing curves. 07_2.jpg confirmed that the internal bend belongs to one letter. |
| VI-000560 | read | 07_2.jpg prompted tracing the two crossings as a single character. 06_4.jpg kept the adjacent equality strokes separate. The notebook control changed the reading to an ampersand. |
| VI-000561 | read | 07_2.jpg and 06_6.jpg prompted following the closed loop past the edge of the parenthesis. The parallel exponent identifies the ampersand. |
| VI-000562 | open | 07_8.jpg prompted checking the oval. 18_1.jpg made the downturned final stroke significant and added a possible s. |
| VI-000563 | inferred | 06_4.jpg confirmed the level of the small strokes. 13_2.jpg prevented treating the fused signs as a fully visible plus and numeral. |
| VI-000564 | open | 01_6.jpg confirmed the independent left arrow. 09_1.jpg and 05_7.jpg prompted separating the wave from a possible crossing stroke. |
| VI-000565 | read | 06_6.jpg confirmed the reach of the superscript beyond the parenthesis. 07_2.jpg helped distinguish the return stroke from a second letter. |
| VI-000566 | read | 07_2.jpg prompted tracing the diagonal across both levels. 06_4.jpg confirmed a single raised sign clear of the incoming shaft. |
| VI-000567 | read | 07_2.jpg prompted counting the crossing below the oval. 06_6.jpg kept the separate upper arrow label out of this exponent. |
| VI-000568 | read | 07_2.jpg and 06_4.jpg prompted separating the raised double return from the bowl and stem of P. The control settles the shortened lower loop. |
| VI-000569 | inferred | 12_1.jpg and 12_2.jpg changed the status to inferred because the local fork lacks the three distinct strokes visible on 063. |
| VI-000570 | read | 07_2.jpg prompted following the bend as one letter. 06_4.jpg kept the adjacent comma separate. |
| VI-000571 | read | 07_2.jpg focused the comparison on the join between symbols. |
| VI-000572 | read | 07_2.jpg helped separate the single descending stroke from its neighbours. 06_4.jpg located the comma. |
| VI-000573 | read | 21_3.jpg and 21_6.jpg prompted counting the two joined strokes of the circumflex before comparing the vowel. |
| VI-000574 | read | 15_2.jpg showed how to preserve both layers. 06_9.jpg and 07_1.jpg identified the two serifs of I. |
| VI-000575 | read | 07_1.jpg and 06_9.jpg prompted checking for the two missing bars of I. 13_1.jpg supported retaining the mismatch. |
| VI-000576 | open | 05_7.jpg and 05_8.jpg prompted distinguishing the diagonal hatching from the loops and low index. |
| VI-000577 | read | 07_2.jpg prompted tracing the self-intersection. 06_5.jpg confirmed the raised position. |
| VI-000578 | open | 07_5.jpg prompted comparing the arms with both W indices and the k of k-plat. |
| VI-000579 | open | 07_5.jpg prompted comparing the joined arm with the fork in the later W pair. |
| VI-000580 | inferred | 15_2.jpg and 15_3.jpg changed the single-letter choice to an overwrite. 13_1.jpg prompted checking the two other occurrences. |
| VI-000581 | read | 07_8.jpg made the eye significant. 13_1.jpg supported retaining the letter actually present. |
| VI-000582 | inferred | 07_8.jpg prompted comparing the reduced bowl. 13_2.jpg prompted testing whether the adjacent formula settles it. |
| VI-000583 | open | 06_1.jpg and 06_5.jpg prompted retaining ink at both heights. 13_1.jpg discouraged regularizing the left side to the right. |
| VI-000584 | inferred | 15_3.jpg and 15_2.jpg prompted retaining the triangular letter under the two added curves. 13_1.jpg prompted checking the lower line. |
| VI-000585 | read | 06_4.jpg resolved the height of the separated stroke and dot. 06_5.jpg supplied the raised comparison. |
| VI-000586 | read | 06_4.jpg fixed the level of the hook. 12_1.jpg prompted checking for other strokes before reading it as a prime. |
| VI-000587 | open | 06_8.jpg and 12_1.jpg kept the possibility of a joined index separate from the visible f stroke. 22_2.jpg prompted the level view. 13_1.jpg confirmed the need to preserve the uncertainty. |
| VI-000588 | read | 07_5.jpg prompted the height comparison. 15_3.jpg showed what to look for under the retracing, which yields no distinct second letter. |
| VI-000589 | read | No matching entry for counting clipped printer impressions. The adjacent type supplied the comparison. |
| VI-000590 | read | 05_3.jpg and 05_7.jpg supported separating the thin printed strokes from the dark pen movement across them. |
| VI-000591 | read | 05_3.jpg confirmed the distinction between handwriting and printer type at the start of the row. The terminal D was settled by its outline. |
| VI-000592 | read | 05_7.jpg guided the separation of the two ink weights. 07_10.jpg prompted counting the upper bowls alone. |
| VI-000593 | read | 07_10.jpg and 05_7.jpg confirmed that the final sweeping stroke cannot supply another P bowl. |
| VI-000594 | read | No comparable printer-edge example in the index. The row spacing and both curved ends settle it. |
| VI-000595 | read | No matching clipped-type example. The immediately preceding D supplies a complete model. |
| VI-000596 | read | 06_5.jpg prompted isolating the raised strokes. 22_2.jpg helped separate them by turning the line level. The L comparison changed the reading to natural. |
| VI-000597 | read | 06_5.jpg and 22_2.jpg guided isolation of the mark beside the bracket. The second same-notebook L comparison confirms the natural. |
| VI-000598 | inferred | 05_3.jpg and 13_3.jpg prompted distinguishing the typed x and the added strokes above it. 12_2.jpg did not settle the handwritten layer. |
| VI-000599 | read | 05_4.jpg helped distinguish the oblique pen stroke from the type. The known typed Fl on 011 settled the letter. |
| VI-000600 | read | 19_4.jpg and 04_7.jpg led to checking whether the low line belonged to the letter. The repeated gap on 007 confirms the handwritten join. |
| VI-000601 | read | 12_2.jpg prompted counting the crossing strokes. 13_3.jpg confirmed the need to check the typewriter layer separately. |
| VI-000602 | read | 06_5.jpg and 22_2.jpg prompted checking the small sign beside the bracket. Its independent apex is visible in the repeated formula. |
| VI-000603 | read | 04_7.jpg and 19_4.jpg helped distinguish an extended pen line joining letters from a hyphen or a piece of type. |
| VI-000604 | indecipherable | 20_3.jpg and 20_4.jpg prompted checking both dots for neighbouring letter strokes. 19_4.jpg made the absence of a linking line apparent. |
| VI-000605 | read | 15_3.jpg and 05_7.jpg helped separate the old lower curve from the superposed F. This changed the identification of the earlier letter. |
| VI-000606 | inferred | 05_3.jpg and 13_3.jpg prompted checking the x type and residual letters. 12_1.jpg led to testing the star reading against the higher shared baseline, which favours cancellation. |

## Checkpoint 63 · comparisons used

Comparing the same notation on the same scan helped separate the author’s corrections from the original type. In particular the two triangles at 134-7/085 allowed the three changed letters to be tested at each vertex. A second example of a raised call obscured by x type and paired views of typed and handwritten cancellations would help. The individual records distinguish the examples that helped from those that left the reading unchanged.

| ID | Result | Comparison and effect |
| --- | --- | --- |
| VI-000607 | read | 05 img/05_3.jpg prompted a check for selective deletion. Recurring slashed l on 024 and 026 rules it out. |
| VI-000608 | read | 02 img/02_6.jpg confirmed the continuous bend as a corner. |
| VI-000609 | read | 07 img/07_1.jpg confirmed the J profile. 15 img/15_3.jpg prompted separating the dark lower overlap from the raised cap. |
| VI-000610 | read | 18 img/18_1.jpg confirmed the descending end. 03 img/03_2.jpg helped separate the added letters from the typed line. |
| VI-000611 | read | 15 img/15_3.jpg prompted checking the underlying letter. Its level foot lacks the upturn of a typed lowercase t. |
| VI-000612 | read | 05 img/05_4.jpg led to isolating the tops and feet beneath four separate cancellations. |
| VI-000613 | inferred | 05 img/05_3.jpg helped distinguish the bare third x from the capital under the last one. |
| VI-000614 | read | 02 img/02_6.jpg and 17 img/17_1.jpg led to tracking the two rules to their separate left ends, adding the second corner. |
| VI-000615 | read | 15 img/15_3.jpg prompted preserving the earlier form under the g, changing the markup. |
| VI-000616 | read | 06 img/06_1.jpg confirmed that a small isolated spot can be recorded separately from its neighbours. |
| VI-000617 | read | 15 img/15_1.jpg and 13 img/13_3.jpg prompted separating the dark correction from the faint typed shoulder and lower bar. |
| VI-000618 | inferred | 15 img/15_3.jpg helped isolate the open C from the residual foot, without settling the earlier character. |
| VI-000619 | read | 07 img/07_1.jpg encouraged checking the two stem endings separately. The next unambiguous h confirms the case. |
| VI-000620 | read | 05 img/05_4.jpg helped distinguish the small typed mark under the cancellation. |
| VI-000621 | read | 15 img/15_3.jpg prompted following the two outlines separately and changed the earlier letter to O. |
| VI-000622 | read | 04 img/04_1.jpg confirmed the short underline belongs to I alone. 05 img/05_4.jpg prompted counting the cancelled positions through the final bars. |
| VI-000623 | read | 05 img/05_3.jpg and 06 img/06_1.jpg prompted separating the cancellation from the low mark. The parallel at 620 settles the choice. |
| VI-000624 | read | 06_1.jpg prompted checking the interior of the mark. The uninked center decides it. |
| VI-000625 | read | 03_8.jpg separated the insertion stroke from the text. 05_3.jpg prompted checking the actual limits of any cancellation. |
| VI-000626 | open | 05_3.jpg prompted checking both ticks separately. The lower traces still cannot be allocated. |
| VI-000627 | open | 15_3.jpg prompted assigning the right leg to the new G. 06_9.jpg suggested testing the two exposed bars as the ends of I. |
| VI-000628 | open | 05_3.jpg supported recognizing cancellation. 06_4.jpg made the level of the damaged type distinct from the comma. |
| VI-000629 | indecipherable | 12_2.jpg prompted counting the arms. 13_2.jpg discouraged inventing an additional diagram label. |
| VI-000630 | read | 22_2.jpg prompted separating the turned note from the upright sign. 06_9.jpg identified the foot and 04_2.jpg confirmed the additional underline. |
| VI-000631 | read | 06 img/06_5.jpg and img/06_8.jpg prompted separating the upper and lower signs. Type height distinguishes o from 0. |
| VI-000632 | read | 15 img/15_3.jpg prompted preserving the two superposed letters. 05 img/05_3.jpg and 21 img/21_3.jpg helped separate a scratched ascender from an accent. |
| VI-000633 | read | 15 img/15_3.jpg helped distinguish the lower hook of the new y from the old type. 13 img/13_1.jpg supported retaining the awkward wording. |
| VI-000634 | read | 15 img/15_3.jpg directed attention to the lower letter extending beyond its replacement. |
| VI-000635 | read | 15 img/15_3.jpg prompted checking the exposed right edge under the pen. 18 img/18_3.jpg prompted reading the actual ending. |
| VI-000636 | open | 06 img/06_8.jpg prompted checking attachment to A. 13 img/13_1.jpg cautioned against assigning an index from the meaning. |
| VI-000637 | read | 03 img/03_2.jpg helped separate the insertion above from the pen on the baseline. 15 img/15_3.jpg supported keeping both layers. |
| VI-000638 | read | 05 img/05_3.jpg prompted testing for deletion. The recurring slash in this exact notation identifies the letter. |
| VI-000639 | read | 04 img/04_8.jpg helped trace the nearby curve beyond the letter. 16 img/16_2.jpg prompted checking for any separate script stroke. |
| VI-000640 | read | 02_4.jpg clarified the free ends of the parenthesis. 15_3.jpg located the older sign under the capital. |
| VI-000641 | open | 02_5.jpg suggested checking the C separately. 15_2.jpg helped separate the lower arc from the dark A. |
| VI-000642 | open | 05_3.jpg showed why to test for a cancelled type separately. 06_4.jpg established that the crossed sign stands low. |
| VI-000643 | open | 05_7.jpg directed the eye to the paler type on either side of the ink. 15_2.jpg left a possible second impression. |
| VI-000644 | read | 01_6.jpg separated the downward shaft from the short stem. 07_5.jpg helped identify the bowl. |
| VI-000645 | read | 06_4.jpg located the lowered type. 13_1.jpg confirmed that the inconsistent subscript should stand. |
| VI-000646 | inferred | 12_1.jpg prompted checking the upper tick in isolation. 02_4.jpg showed why the finer arc is a separate concern. |
| VI-000647 | inferred | 05_4.jpg helped distinguish the surviving type from the extra diagonal. 13_2.jpg prompted checking the expansion in words. |
| VI-000648 | read | 15_3.jpg exposed the p occupying the same position as m. 18_1.jpg and 19_1.jpg prompted checking the last letter against the beginning of for. |
| VI-000649 | read | 02_4.jpg established the shape of the closing arc. 05_3.jpg separated the four struck letters. |
| VI-000650 | read | 12_1.jpg helped distinguish the raised tick from the adjacent crossbar. |
| VI-000651 | read | 12 img/12_2.jpg prompted counting the cross strokes. 20 img/20_2.jpg prompted checking the lower dot independently against the two examples of The. |
| VI-000652 | read | 05 img/05_3.jpg confirmed the local cancellation of a single typed letter. |
| VI-000653 | open | 05 img/05_3.jpg helped delimit the affected type cell. 12 img/12_2.jpg prompted checking for the distinct crossed stems of a typed x. |
| VI-000654 | read | 15 img/15_3.jpg prompted distinguishing the newer continuous outline from the paler crossbar. |
| VI-000655 | open | 15 img/15_3.jpg prompted separating the left shoulder from the overlying loop. 07 img/07_10.jpg prompted counting any surviving bowls. |
| VI-000656 | read | 15 img/15_3.jpg helped isolate the pale return across the open interior of the c. |
| VI-000657 | read | 05 img/05_3.jpg prompted checking for cancellation. The identical slashed form in the same expression on 073 confirms l. |
| VI-000658 | read | 05 img/05_3.jpg helped distinguish the recurring slash on the type from a local striking in the definition of saturation. |
| VI-000659 | read | 15 img/15_3.jpg guided tracing the hidden stem. 07 img/07_10.jpg prompted checking the lower return inside the two oblique legs. |
| VI-000660 | read | 15 img/15_3.jpg prompted separating the pale low crossbar from the waist of the later capital. |
| VI-000661 | read | 07 img/07_10.jpg prompted checking the second bowl next to the slash. 15 img/15_3.jpg supported keeping both capitals in a single position. |
| VI-000662 | not on the page | 22 img/22_1.jpg and img/22_2.jpg prompted reading the adjacent note level, which removes the apparent wedge. |
| VI-000663 | inferred | 22 img/22_2.jpg resolved both letters on rotation. 06 img/06_8.jpg prompted checking the raised ring separately from the exclamation mark. |
| VI-000664 | inferred | 15 img/15_1.jpg showed why to distinguish superposition from its order. 05 img/05_3.jpg prompted checking for a separate cancellation. |
| VI-000665 | inferred | 15 img/15_1.jpg prompted retaining both layers and inferring their order. 05 img/05_3.jpg ruled against treating the first layer as separately struck. |
| VI-000666 | read | 15 img/15_3.jpg helped follow the superposed correction to its last letter. 05 img/05_3.jpg distinguished it from the x-struck n after C. |
| VI-000667 | read | 09 img/09_2.jpg prompted checking whether the two arms are separate. A single curve joins them here. |
| VI-000668 | read | 05 img/05_3.jpg prompted a check for cancellation. The same slash on 078 identifies the l. |
| VI-000669 | read | 20 img/20_4.jpg focused attention on the terminal point. Its descending hook supports a comma here. |
| VI-000670 | read | 05 img/05_3.jpg prompted checking for a cancelled character. The matching slash on both earlier scans supports retaining l. |
| VI-000671 | read | 03 img/03_8.jpg separated the brace from the raised mark. 13 img/13_1.jpg supported retaining the divergent index. |
| VI-000672 | read | 05 img/05_3.jpg showed how to isolate the cancelled type. 15 img/15_3.jpg prompted checking the lower layer separately. |
| VI-000673 | read | 15 img/15_3.jpg supported keeping both original letters beneath the single replacement. |
| VI-000674 | read | 22 img/22_2.jpg prompted levelling the note. 09 img/09_2.jpg showed to check both strokes for waviness. Both are straight here. |
| VI-000675 | read | 15 img/15_1.jpg prompted separating the displaced and complete impressions. The surviving arch supports lowercase in both. |
| VI-000676 | read | 22 img/22_2.jpg prompted rotation. 02 img/02_6.jpg identified the continuing corner, 04 img/04_2.jpg helped separate the two underlines and 01 img/01_4.jpg confirmed the rightward arrow. |
| VI-000677 | inferred | 15 img/15_1.jpg prompted distinguishing overlay from order. 13 img/13_1.jpg prompted checking the displaced index against the next f. |
| VI-000678 | inferred | 12 img/12_1.jpg prompted checking the hooks separately from the star. 03 img/03_8.jpg separated the insertion line from the subscripts. |
| VI-000679 | read | 01 img/01_4.jpg focused attention on the plain tail and the right head, confirming the arrow. |
| VI-000680 | read | 05 img/05_3.jpg prompted isolating the diagonal and comparing it with the intact abbreviation in the earlier formula. |
| VI-000681 | inferred | 15 img/15_1.jpg prompted retaining the superposition. 07 img/07_7.jpg emphasized checking the G against its local plain form, and 06 img/06_8.jpg separated the raised prime. |
| VI-000682 | inferred | 07_2.jpg made the crossing significant. The repeated parameter in the display settles the ambiguous head. |
| VI-000683 | inferred | 15_2.jpg prompted checking for an earlier E. The lower thickening does not independently establish a second letter. |
| VI-000684 | indecipherable | 05_7.jpg prompted separating cancellation ink. Here the overlapping strokes have the same weight. |
| VI-000685 | superseded | 06_8.jpg helped rule out a further index beside the overwritten patch. |
| VI-000686 | open | 22_1.jpg led to viewing the note level at a clockwise turn of 26 degrees. 01_6.jpg kept a faint arrowhead possible. |
| VI-000687 | open | 06_2.jpg prompted tracing the bottom of the low digit. 05_7.jpg showed why the darker overlap must be tested separately. |
| VI-000688 | open | 05_2.jpg and 05_7.jpg prompted checking if the apparent strike extends beyond the letter. Neither edge separates cleanly. |
| VI-000689 | open | 06_4.jpg and 06_8.jpg prompted distinguishing the faint speck from an independent subscript stem. |
| VI-000690 | open | 07_7.jpg prompted tracing the descending limb to see whether it is part of the one curve. |
| VI-000691 | indecipherable | 15_3.jpg and 05_7.jpg prompted tracing both possible layers. They cannot be separated here. |
| VI-000692 | superseded | 05_2.jpg prompted checking the gap between the knot and the arrow for a further mark. |
| VI-000693 | read | 07 img/07_7.jpg and img/07_10.jpg distinguished the open G spur from the rounded lower lobe. 15 img/15_3.jpg prompted checking for an independent underlying letter. None is separable here. |
| VI-000694 | read | 07 img/07_9.jpg prompted checking the lower loop against the s in the argument. The notebook δ provides the closer match. |
| VI-000695 | read | 06 img/06_4.jpg and 17 img/17_1.jpg helped distinguish the low index from the long independent rule touching its foot. |
| VI-000696 | inferred | 06 img/06_2.jpg prompted comparison of digit endings. 13 img/13_1.jpg cautioned against changing an unequivocal index. The abbreviated arc here allows 2. |
| VI-000697 | inferred | 06 img/06_4.jpg and 13 img/13_1.jpg prompted checking for a single vertical 1. This mark bends right and ends before forming a full numeral. |
| VI-000698 | read | 16 img/16_3.jpg located the stem under the cap. 15 img/15_3.jpg and 09 img/09_3.jpg supported keeping both horizontal strokes under the new argument. |
| VI-000699 | inferred | 15 img/15_3.jpg and 09 img/09_3.jpg helped separate the oval from its bars. 06 img/06_2.jpg prompted comparing the raised angle with 1 in the 0 and 1 equalizer below. |
| VI-000700 | read | 10 img/10_1.jpg established the two curved lobes of script E. 05 img/05_3.jpg helped locate the end of the adjacent cancellation. |
| VI-000701 | read | 06 img/06_9.jpg confirmed that the two bars belong to I. The pair beside it encloses the same flattened n as in the exponent. |
| VI-000702 | read | 01 img/01_1.jpg confirmed the rightward point. 05 img/05_5.jpg helped distinguish the lower sweep of X and the shaft from a separate strike. |
| VI-000703 | read | 15 img/15_3.jpg prompted preserving the two letters in one position. 06 img/06_1.jpg located the surviving dot of the index. |
| VI-000704 | read | 07 img/07_8.jpg prompted checking the short arch. 06 img/06_1.jpg helped distinguish this unpointed index from the dotted i. |
| VI-000705 | open | 07 img/07_8.jpg helped identify the low n and 05 img/05_5.jpg prompted isolating the dark end. The alpha beside Y on 039 and red under A here both have a small loop. |
| VI-000706 | read | 02 img/02_1.jpg prompted tracing the independent right bow. 05 img/05_5.jpg helped check for a crossing stroke distinct from the short retracings. |
| VI-000707 | indecipherable | 05_7.jpg and 15_3.jpg prompted isolating the strokes from the preceding line. 07_5.jpg suggested comparing the height and arm endings. The F in 039 and f near the top of 040 both have outlines lost here. |
| VI-000708 | inferred | 07 img/07_8.jpg prompted checking for a flat U. 13 img/13_1.jpg led to comparing the abbreviated bowl with the left argument before inferring O. |
| VI-000709 | read | 05 img/05_5.jpg distinguished the t crossbar from a lower stroke across the abbreviation. |
| VI-000710 | read | 07 img/07_9.jpg prompted comparison of the sigma head with 027. The short inward turn here and absence of an extra enclosing flourish favour O. |
| VI-000711 | read | 03 img/03_2.jpg prompted checking the available type space. 15 img/15_3.jpg clarified the second h on the original shoulder. |
| VI-000712 | read | 15 img/15_3.jpg helped trace the unshared diagonal through the new j. |
| VI-000713 | read | 15 img/15_3.jpg exposed the importance of the surviving crossbar. 13 img/13_3.jpg supports preserving both visible layers despite the resulting repetition. |
| VI-000714 | open | 06 img/06_4.jpg distinguishes the lowered dotted i. 15 img/15_3.jpg prompted preserving the loop underneath, whose tail is shared. |
| VI-000715 | read | 15 img/15_3.jpg and 05 img/05_7_cmp1.jpg helped distinguish the pale bowl from the descending pen stroke. |
| VI-000716 | read | 06 img/06_4.jpg prompted checking heights against the dropped k and both surrounding k″ groups. |
| VI-000717 | inferred | 05 img/05_3.jpg and img/05_7_cmp1.jpg helped isolate the remnants at the edges of the typewriter x. |
| VI-000718 | read | 05 img/05_3.jpg confirms checking each cell at the boundary, leaving m intact. |
| VI-000719 | inferred | 22 img/22_2.jpg prompted rotating the note by 23 degrees. 07 img/07_5.jpg helped check the short arm but did not by itself settle k. |
| VI-000720 | read | 21 img/21_3.jpg prompted checking for an accent. 15 img/15_3.jpg helped separate a full typed bowl from the vertical stroke. |
| VI-000721 | read | 06 img/06_7.jpg confirmed that the two separate marks introduce a display. |
| VI-000722 | not on the page | 06 img/06_8.jpg prompted checking whether a complete separate sign exists. The H and h remnants belong to the typing. |
| VI-000723 | read | 22 img/22_2.jpg led to turning the note 46 degrees. 06 img/06_4.jpg helped distinguish the lower index from another baseline word. |
| VI-000724 | read | 15 img/15_3.jpg prompted tracing the older a and n beneath the pen. 03 img/03_2.jpg helped separate the following insertion. |
| VI-000725 | read | 02 img/02_6.jpg prompted checking for the corresponding opening mark and separating the two commas. |
| VI-000726 | inferred | 12 img/12_2.jpg prompted counting the strokes. 05 img/05_3.jpg helped delimit the single canceled cell to the right of the leader. |
| VI-000727 | read | 05 img/05_7_cmp1.jpg helped distinguish the surviving M from the typewriter crosses. 06 img/06_4.jpg prompted checking the height of the second stroke. |
| VI-000728 | not on the page | 20 img/20_4.jpg prompted checking the distance to the preceding sign and the shape against nearby typed stops. |
| VI-000729 | read | 15 img/15_3.jpg distinguished the two coincident uprights. 03 img/03_2.jpg prompted checking the cramped r in the space before get. |
| VI-000730 | read | 02 img/02_6.jpg prompted tracing the long curve and 15 img/15_3.jpg helped separate it from the second typed stroke. |
| VI-000731 | read | 05 img/05_3.jpg distinguished a single canceled sign from its neighbor. 06 img/06_4.jpg helped check the difference in height of the old star and the live dot. |
| VI-000732 | read | 15 img/15_3.jpg separated the overwritten i from the adjacent cancellation. 05 img/05_3.jpg prompted checking where the pen scratches stop. |
| VI-000733 | inferred | 06 img/06_8.jpg prompted checking for an actual low mark. The outer curve survives here. |
| VI-000734 | read | 02 img/02_4.jpg confirmed the free round bracket. 15 img/15_3.jpg prompted preserving the crossing foot. |
| VI-000735 | read | 01 img/01_4.jpg focused attention on each end. 05 img/05_3.jpg showed how only one part is cancelled. |
| VI-000736 | read | 15 img/15_3.jpg helped separate the upright underneath. 13 img/13_3.jpg supports retaining the anomalous visible index. |
| VI-000737 | inferred | 06 img/06_8.jpg checked the low oval against an absent zero. The same dark impression occurs at M on scan 020. |
| VI-000738 | read | 08 img/08_6.jpg confirmed the long descender. 15 img/15_3.jpg helped distinguish the lower typed f from the corrected r. |
| VI-000739 | read | 06 img/06_6.jpg prompted following the separate stroke, which stops before the zero. |
| VI-000740 | read | 05 img/05_8.jpg prompted checking above the x row for a lost raised mark and below its last cell for punctuation. |
| VI-000741 | read | 06 img/06_4.jpg separated dot and foot. 15 img/15_3.jpg prompted preserving the visible baseline type beneath the index. |
| VI-000742 | read | 16 img/16_1.jpg led to checking the missing left curl. 13 img/13_1.jpg supported retaining the discrepant symbol. |
| VI-000743 | open | 05 img/05_3.jpg directed attention to the uncancelled serif edges. 07 img/07_5.jpg prompted checking K arms against the typed K on the resolution line. |
| VI-000744 | read | 06 img/06_4.jpg prompted separating the dot of the index from the bent right leg of pi. |
| VI-000745 | read | 12 img/12_1.jpg prompted counting the star strokes in the marginal copy. 15 img/15_3.jpg helped separate the old low index from the later pen. |
| VI-000746 | read | 15 img/15_3.jpg prompted retaining the typed curve beneath the upright. 08 img/08_6.jpg helped distinguish the handwritten ascender from the printed x-height. |
| VI-000747 | indecipherable | 01 img/01_6.jpg prompted searching for a shaft. 20 img/20_4.jpg showed a discrete punctuation dot unlike this large wedge. |
| VI-000748 | read | 06 img/06_2.jpg prompted tracing the lower end of the numeral. 15 img/15_3.jpg confirmed the superposition. |
| VI-000749 | indecipherable | 05 img/05_3.jpg separated cancellation from the covered impression. 12 img/12_1.jpg led to checking for a separate third stroke, which is not resolved. |
| VI-000750 | read | 02 img/02_4.jpg helped trace the first curve to its full depth. 15 img/15_3.jpg prompted preserving the covered bracket. |
| VI-000751 | read | 06 img/06_4.jpg prompted separating the dot and foot of the index from the low stroke of the comparison. |
| VI-000752 | read | 01 img/01_4.jpg supplied the short typewritten comparison. The longer variable-weight shaft here is drawn. |
| VI-000753 | read | 06 img/06_6.jpg prompted checking the extent of the ink below the angle. Both arms are darker and wider than the adjacent type. |
| VI-000754 | read | 02 img/02_4.jpg confirmed the independent rounded opening. 15 img/15_3.jpg prompted retaining the comma underneath. |
| VI-000755 | read | 05 img/05_3.jpg prompted testing cancellation. The same slash on both l types is distinctive. |
| VI-000756 | inferred | 15 img/15_2.jpg exposed the earlier Z beneath the arc. 04 img/04_1.jpg confirmed the single underline below both strikes. |
| VI-000757 | read | 05 img/05_3.jpg prompted distinguishing the repeated slash from the cancellation after the parenthesis. |
| VI-000758 | read | 05 img/05_3.jpg prompted checking for a deletion. The crossed form recurs in the group two lines below. |
| VI-000759 | read | 05 img/05_3.jpg helped isolate the slash to one letter, retained by comparison with the upper display. |
| VI-000760 | read | 15 img/15_2.jpg and 13 img/13_3.jpg prompted retaining the two impressions at a single position. |
| VI-000761 | read | 03 img/03_2.jpg distinguished a squeezed addition from a repeated type. 15 img/15_2.jpg prompted retaining both impressions. |
| VI-000762 | read | 12 img/12_1.jpg and 12_2.jpg prompted counting the crossing arms. 05 img/05_8.jpg helped distinguish the denser pen strike covering the raised type. |
| VI-000763 | read | 15 img/15_2.jpg prompted tracing each oval through the overlap. 06 img/06_1.jpg prompted checking for any separate added sign. |
| VI-000764 | read | 05 img/05_3.jpg prompted isolating the two kinds of strike. 06 img/06_2.jpg prompted following the numeral to its lower end. |
| VI-000765 | read | 06 img/06_2.jpg and 13 img/13_3.jpg favoured the visible solitary digit over sequential numbering. 05 img/05_3.jpg helped delimit the scratched x types. |
| VI-000766 | read | 06 img/06_1.jpg and 21 img/21_5.jpg prompted isolating the upper arc. Its position varies between impressions in this typescript. |
| VI-000767 | read | 21 img/21_5.jpg prompted testing the crescent as an accent. 15 img/15_2.jpg helped separate the displaced lower impression. |
| VI-000768 | read | 21 img/21_5.jpg prompted checking the upper mark independently. 15 img/15_2.jpg supported retaining the extra round impression in the same cell. |
| VI-000769 | inferred | 15 img/15_2.jpg helped separate the underlying upright. 06 img/06_1.jpg prompted locating the detached dot over the final pen i. |
| VI-000770 | read | 15 img/15_2.jpg prompted following the lower arch through the zero. 06 img/06_1.jpg helped distinguish the repeated dot from a new symbol. |
| VI-000771 | read | 15 img/15_2.jpg helped isolate the shorter type. 13 img/13_3.jpg prompted preserving the visibly revised bound. |
| VI-000772 | read | 15 img/15_2.jpg prompted checking the old type below the pen correction. 05 img/05_8.jpg helped separate the small lowered index from the blackened M. |
| VI-000773 | read | 06 img/06_2.jpg prompted comparing the height against the adjacent digit. 13 img/13_3.jpg supported keeping the keyed form o. |
| VI-000774 | read | 05 img/05_3.jpg helped delimit the local strike. 04 img/04_1.jpg confirmed the short underline and 18 img/18_1.jpg prompted checking the s. |
| VI-000775 | open | 05 img/05_3.jpg prompted separating the horizontal strike and the x row. 08 img/08_7.jpg and 18 img/18_1.jpg prompted comparing the four types without completing the verb. |
| VI-000776 | read | 04 img/04_1.jpg helped distinguish the underline from the foot. 15 img/15_3.jpg prompted following the pen loop through the old type. |
| VI-000777 | open | 06 img/06_8.jpg prompted checking the lower position against the uncanceled sphere. 05 img/05_3.jpg helped delimit the struck cell. |
| VI-000778 | read | 05 img/05_3.jpg helped isolate the canceled type before the space. 01 img/01_2.jpg prompted looking for a continuous horizontal, absent here. |
| VI-000779 | open | 05 img/05_3.jpg showed how the pen hatches isolate a cancellation. 04 img/04_8.jpg prompted checking the supposed comma for a free tail. |
| VI-000780 | read | 15 img/15_3.jpg prompted isolating both outlines. 06 img/06_8.jpg helped distinguish the displaced impression from the index after t. |
| VI-000781 | read | 02 img/02_4.jpg focused attention on the separate arc before but. 05 img/05_3.jpg helped trace the small deletion after the bracket. |
| VI-000782 | read | 15 img/15_3.jpg prompted following the newer stem through the old diagonal. 01 img/01_2.jpg helped separate the nearby arrowhead. |
| VI-000783 | read | 04 img/04_8.jpg helped recognize the detached tail. 05 img/05_3.jpg prompted checking the extent of the strike to the right. |
| VI-000784 | read | 07 img/07_5.jpg prompted comparison of the arms with lowercase k. 04 img/04_1.jpg and 15 img/15_3.jpg helped assign the bottom bar to the old capital. |
| VI-000785 | read | 06 img/06_8.jpg helped verify that the ring and ab occupy separate positions. The named model on 086 identifies the ring. |
| VI-000786 | open | 06 img/06_5.jpg prompted checking the place after the raised dash. 06 img/06_2.jpg helped identify the possible foot, and 05 img/05_3.jpg the canceled type. |
| VI-000787 | read | 19 img/19_4.jpg prompted tracing the join within a single word. 20 img/20_2.jpg helped separate the i dot from the pen mark. |
| VI-000788 | read | 15 img/15_3.jpg prompted following the low return separately from the stem of the f. |
| VI-000789 | open | 15 img/15_3.jpg helped follow the old bowl through a correction. 07 img/07_10.jpg prompted checking for a surviving vertical beside that bowl. |
| VI-000790 | read | 18 img/18_3.jpg prompted checking the final cell independently. 05 img/05_3.jpg helped delimit the strike to the s. |
| VI-000791 | read | 03 img/03_2.jpg prompted counting the squeezed letters before a. 15 img/15_3.jpg helped trace the loop above the short type. |
| VI-000792 | read | 03 img/03_2.jpg guided counting the strokes between two type cells. 15 img/15_3.jpg prompted comparison of the square and looped tops. |
| VI-000793 | read | 07 img/07_8.jpg prompted distinguishing the open cup from the following a. 15 img/15_3.jpg helped separate the descending y and the pen strokes. |
| VI-000794 | open | 15 img/15_3.jpg helped trace the loop over the first serif. 05 img/05_3.jpg and 18 img/18_3.jpg prompted checking each struck cell through the end. |
| VI-000795 | read | 20 img/20_2.jpg prompted examining the marks off the line. 15 img/15_3.jpg helped check for traces belonging to a different character. |
| VI-000796 | read | 15 img/15_3.jpg prompted checking the lower rim before naming the underletter. 06 img/06_8.jpg separated the true index after t. |
| VI-000797 | read | 15 img/15_3.jpg helped follow the outer pen outline. 06 img/06_8.jpg prompted checking the index beyond ab independently. |
| VI-000798 | read | 06 img/06_2.jpg prompted tracing the bottom of the old digit. 15 img/15_3.jpg helped separate the long new horizontal from the shorter head. |
| VI-000799 | read | 06 img/06_8.jpg prompted distinguishing the index after t from the extra ring under o. 15 img/15_3.jpg helped compare the two outlines. |
| VI-000800 | read | 06 img/06_2.jpg prompted tracing the inner foot. 15 img/15_3.jpg helped separate the original straight side from the enclosing pen loop. |
| VI-000801 | open | 09 img/09_2.jpg prompted checking which stroke bends. Both bars run straight beyond the old impression. 15 img/15_3.jpg helped isolate its rim. |
| VI-000802 | read | 16 img/16_1.jpg prompted checking the extra stroke. The parallel oval on 134-3/091 confirms that it belongs to the symbol. |
| VI-000803 | read | 03 img/03_8.jpg prompted distinguishing added ink from a leader. 06 img/06_8.jpg prompted isolating the raised tick. |
| VI-000804 | open | 05 img/05_3.jpg prompted isolating the crossing type. 12 img/12_2.jpg prompted counting points, but the centre hides the number of crossing strokes. |
| VI-000805 | read | 18 img/18_1.jpg focused attention on the downturned final stroke. It is separate from the n. |
| VI-000806 | read | 18 img/18_1.jpg prompted checking for the final downward return. 03 img/03_8.jpg helped distinguish the crowded ending from a leader. |
| VI-000807 | read | 22 img/22_1.jpg prompted rotation, 01 img/01_4.jpg focused attention on the head and 04 img/04_2.jpg on the extent of the shaft. |
| VI-000808 | read | 06 img/06_8.jpg prompted checking for a separate, hollow lowered mark. The two impressions in (16) identify it. |
| VI-000809 | read | 06 img/06_8.jpg prompted comparison of the two lower marks, distinguishing ribbon density from a change of symbol. |
| VI-000810 | read | 03 img/03_2.jpg confirmed the position of the inserted vowel and img/03_8.jpg kept the leader distinct from s. |
| VI-000811 | read | 06 img/06_8.jpg directed attention to the adjacent dot, which is separate from the two legs of Pi. |
| VI-000812 | inferred | 15 img/15_1.jpg prompted retaining the older letter and distinguishing stroke identification from correction order. |
| VI-000813 | open | 05 img/05_3.jpg prompted isolating the x cancellation. 15 img/15_3.jpg focused attention on the superimposed horizontal stroke. |
| VI-000814 | read | 06 img/06_8.jpg prompted isolating the two points. 13 img/13_1.jpg supported retaining the odd punctuation in the formula. |
| VI-000815 | read | 06 img/06_8.jpg prompted checking the exact height of the low ring against the neighbouring type. |
| VI-000816 | inferred | 06 img/06_8.jpg prompted measuring the low impression. 13 img/13_1.jpg prompted checking the actual dark mark before inferring the degree. |
| VI-000817 | open | 12 img/12_1.jpg prompted checking the expected star against the local examples. 05 img/05_3.jpg prompted testing whether the raised type was cancelled. |
| VI-000818 | read | 15 img/15_3.jpg prompted tracing the older serif feet below the pen letters. 06 img/06_8.jpg distinguished those feet from added subscripts. |
| VI-000819 | read | 15 img/15_1.jpg helped distinguish the right foot of q from the superposed p stem. 06 img/06_8.jpg prompted checking both old bases. |
| VI-000820 | read | 06 img/06_3.jpg supplied a true double tilde with two distinct continuous waves. The faint stroke here merges with the stronger one. |
| VI-000821 | read | 17 img/17_1.jpg and 02 img/02_6.jpg prompted following the line through its turn, ruling out independent emphasis. |
| VI-000822 | read | 15 img/15_2.jpg prompted retaining the older digit. 06 img/06_2.jpg directed the comparison to its crossbar and foot. |
| VI-000823 | read | 03 img/03_6.jpg prompted following the cramped final strokes to the edge. 18 img/18_4.jpg helped separate terminal punctuation from letter strokes. |
| VI-000824 | read | 06 img/06_9.jpg and 15 img/15_3.jpg prompted distinguishing displaced type from a diacritic. The lower arc and upper remnant occupy one type column. |
| VI-000825 | read | 03 img/03_2.jpg and 15 img/15_3.jpg prompted testing whether the lower h had a distinct insertion point. It shares the typed column. |
| VI-000826 | read | 05 img/05_5.jpg and 20 img/20_4.jpg helped separate the cancelled punctuation from the thicker adjoining dash. |
| VI-000827 | read | 15 img/15_3.jpg and 05 img/05_5.jpg prompted keeping the comma beneath the new s. 03 img/03_7.jpg helped locate the additional strokes within the gap. |
| VI-000828 | read | 03 img/03_8.jpg separated the start of the leader from punctuation. 20 img/20_4.jpg helped count a single comma on the type line. |
| VI-000829 | read | 15 img/15_3.jpg distinguished replacement in place from a deletion followed by new type. 03 img/03_6.jpg helped separate And from the next stem. |
| VI-000830 | read | 03 img/03_7.jpg and 15 img/15_2.jpg prompted measuring the available letter positions and retaining the displaced t beneath the correction. |
| VI-000831 | read | 20 img/20_4.jpg helped isolate the baseline point. 06 img/06_4.jpg prompted checking the independent raised impression. |
| VI-000832 | read | 05 img/05_3.jpg isolated the surviving lower punctuation under the cancelling type. 20 img/20_4.jpg helped identify its downward tail. |
| VI-000833 | read | 06 img/06_4.jpg prompted checking both raised marks against their respective X. |
| VI-000834 | read | 01 img/01_1.jpg directed attention to the tail and the two edges of the head. |
| VI-000835 | read | 03 img/03_2.jpg helped align the body of the word. 15 img/15_3.jpg prompted preserving the partial second impression. |
| VI-000836 | read | 15 img/15_3.jpg helped trace the lower letter independently. 05 img/05_5.jpg prompted matching each label to its side of the square. |
| VI-000837 | not on the page | 19 img/19_3.jpg prompted counting the intervening groups on the page before retaining an apparent repetition. |
| VI-000838 | read | 15 img/15_3.jpg prompted tracing the earlier horizontal independently of the visible arc. |
| VI-000839 | read | 06 img/06_2.jpg prompted comparing the full digit contours and placement with numbered references. |
| VI-000840 | read | 06 img/06_2.jpg helped distinguish the low bar from the diagonals. 15 img/15_3.jpg prompted separating cancelling ink from type. |
| VI-000841 | open | 06 img/06_4.jpg prompted separating the dot from the higher and longer prime. 15 img/15_3.jpg helped isolate the arrow drawn across the x strikes. |
| VI-000842 | read | 06 img/06_4.jpg focused attention on the offset from W and the intervening underline. |
| VI-000843 | read | 06 img/06_2.jpg prompted comparing the complete numeral against a known numbered heading. |
| VI-000844 | read | 06 img/06_2.jpg prompted matching the top and the shape of the open lower bowl in separate occurrences. |
| VI-000845 | read | 15 img/15_3.jpg prompted following the old cross stroke through the re-inked loops. 06 img/06_4.jpg distinguished the raised o from the upper loop. |
| VI-000846 | read | 06 img/06_4.jpg helped separate the dot over i from the raised circle, and 03 img/03_2.jpg prompted checking both insertions. |
| VI-000847 | read | 15 img/15_3.jpg prompted preserving the loop under the corrected letter. 07 img/07_1.jpg directed attention to the lower end. |
| VI-000848 | read | 05 img/05_7_cmp1.jpg helped distinguish the high type contours from the lower cancellation letters. |
| VI-000849 | read | 06 img/06_7.jpg clarified the original two dots and 05 img/05_3.jpg helped delimit the cancellation to the upper one. |
| VI-000850 | read | 05 img/05_3.jpg prompted preserving the untouched bottom dot. 06 img/06_7.jpg confirmed the original colon spacing. |
| VI-000851 | read | 16 img/16_4_cmp1.jpg prompted comparing the extra stroke to the paired geometric signs in this line. |
| VI-000852 | read | 09 img/09_2.jpg prompted inspecting both bars, and 05 img/05_7_cmp1.jpg helped follow the H through the x row. |
| VI-000853 | read | 07 img/07_1.jpg prompted checking the descender. 15 img/15_3.jpg helped separate the typed foot and the loop below it. |
| VI-000854 | read | 05 img/05_3.jpg prompted isolating both x positions and 06 img/06_4.jpg comparing the second mark’s height to the live hat. |
| VI-000855 | read | 15 img/15_3.jpg prompted isolating the serifs left behind the pen diagonals. |
| VI-000856 | inferred | 02 img/02_1.jpg resolved the apparent parentheses as an insertion. 15 img/15_3.jpg helped trace the two initials but clause position determines their order. |
| VI-000857 | open | 05 img/05_3.jpg and 06 img/06_4.jpg helped distinguish the low cancellation from a high live sign. 12 img/12_2.jpg prompted counting the crossing strokes. |
| VI-000858 | inferred | 15 img/15_1.jpg and img/15_3.jpg prompted following the correction through all three shared cells and separating letter identification from revision order. |
| VI-000859 | read | 16 img/16_4_cmp1.jpg prompted tracing the outer and inner outlines separately against the other two geometric signs. |
| VI-000860 | read | 06 img/06_4.jpg established the index level. 13 img/13_1.jpg prompted retaining a visible index despite the terminology used later. |
| VI-000861 | read | 15 img/15_3.jpg separated type and pen. 06 img/06_4.jpg drew attention to the high dot over the first cell. |
| VI-000862 | read | 20 img/20_4.jpg prompted checking the break and tail below the small punctuation mark against the round stops nearby. |
| VI-000863 | open | 15 img/15_3.jpg prompted testing the remaining foot and ascender separately from the freehand loop. 20 img/20_4.jpg helped locate the abbreviation points. |
| VI-000864 | read | 02 img/02_1.jpg established that the apparent opening parenthesis belongs to the insertion line. 15 img/15_3.jpg separated the initial forms. |
| VI-000865 | inferred | 15 img/15_3.jpg helped follow the thin outer a and e across the two darker remnants. The earlier verb follows from the singular construction. |
| VI-000866 | inferred | 12 img/12_2.jpg prompted counting the arms of the raised cross. 05 img/05_3.jpg guided separation of the extra vertical from the x. |
| VI-000867 | read | 15 img/15_3.jpg directed attention to the superposed lower hook, and 12 img/12_2.jpg to the separate central bar of the star. |
| VI-000868 | read | 05 img/05_3.jpg prompted following the type concealed in each canceled cell. 06 img/06_4.jpg kept the lowered A distinct from the cancellation. |
| VI-000869 | open | 06 img/06_7.jpg prompted checking for two independent dots. 15 img/15_3.jpg helped distinguish the crossing stroke and the separate numeral. |
| VI-000870 | read | 09 img/09_2.jpg prompted tracing the curvature and the separate straight stroke instead of combining them into two parallel bars. |
| VI-000871 | read | 05 img/05_3.jpg helped count the canceled letter positions. 06 img/06_4.jpg located the original and new baselines. |
| VI-000872 | read | 15 img/15_3.jpg prompted preserving the foot under the added loop. 06 img/06_4.jpg helped isolate the low index. |
| VI-000873 | read | 06 img/06_4.jpg prompted checking below the heavy foot for a second sign. No extra digit or descender appears. |
| VI-000874 | read | 01 img/01_6.jpg prompted checking both ends. 05 img/05_3.jpg helped distinguish the small crossing strokes from a head. |
| VI-000875 | read | 05 img/05_3.jpg confirmed the short local strike. 02 img/02_4.jpg separated it from the next bracket. |
| VI-000876 | indecipherable | 12 img/12_2.jpg prompted counting crossings. 06 img/06_4.jpg helped distinguish the raised type from adjoining ink. |
| VI-000877 | read | 15 img/15_3.jpg prompted checking the lower letter at the left of the pen t. 08 img/08_6.jpg helped distinguish the tall pen stroke from the low type. |
| VI-000878 | read | 05 img/05_8.jpg prompted recovering the original high mark under cancellation. 12 img/12_2.jpg checked the missing middle bar. |
| VI-000879 | read | 05 img/05_8.jpg prompted checking above and below the cancellation. 06 img/06_6.jpg helped separate the small roof from the higher zigzag. |
| VI-000880 | read | 06 img/06_6.jpg prompted checking the extent of the short bar. It meets the curve on the left only. |
| VI-000881 | read | 15 img/15_3.jpg prompted looking one cell left of the t. 08 img/08_6.jpg separated the long cross-stroke from the typed e. |
| VI-000882 | read | 20 img/20_4.jpg focused attention on the low stop. 15 img/15_3.jpg helped retain the high correction separately. |
| VI-000883 | read | 06 img/06_2.jpg prompted comparing the foot of the digit. 05 img/05_3.jpg showed how to isolate the single cancelled cell. |
| VI-000884 | read | 02 img/02_4.jpg separated the arcs. 20 img/20_4.jpg confirmed the short stop inside the final bracket. |
| VI-000885 | read | 23 img/23_1.jpg confirmed that the short enclosing bars add no numeral strokes. |
| VI-000886 | read | 20 img/20_4.jpg prompted isolating the low stop. 15 img/15_3.jpg helped distinguish the higher remnant in the same position. |
| VI-000887 | inferred | 06 img/06_8.jpg prompted checking for the physical index. Its outline has the diameter of the open zero under pi above. |
| VI-000888 | read | 05 img/05_3.jpg prompted isolating the old typed label. 02 img/02_4.jpg helped distinguish its surviving right delimiter from the brace. |
| VI-000889 | read | 15 img/15_3.jpg prompted separating the original loop. 01 img/01_4.jpg helped identify the two arrowheads without adding a separate x row. |
| VI-000890 | read | 04 img/04_2.jpg prompted comparing the straight and bent arrow labels. The lower stroke is separate from the shaft and does not reach the zero. |
| VI-000891 | read | 15 img/15_3.jpg prompted tracking the diagonal pen tail past both surviving type feet. |
| VI-000892 | read | 15 img/15_3.jpg helped separate the central stem from the two lower diagonals. |
| VI-000893 | open | 15 img/15_2.jpg prompted preserving the loop and damaged tail separately from the later c. 05 img/05_8.jpg helped isolate the struck subscript. |
| VI-000894 | inferred | 15 img/15_2.jpg prompted retaining the inner typed B. 07 img/07_1.jpg prompted checking the outer contour against the other membership clauses. |
| VI-000895 | inferred | 15 img/15_2.jpg helped separate a typed spine and superposed arc in the arrow source. |
| VI-000896 | read | 15 img/15_2.jpg confirmed that the two contours share a cell. The lighter upper terminal belongs to C. |
| VI-000897 | read | 15 img/15_2.jpg helped identify the underlying C. 02 img/02_2.jpg separated the brace tip from the comma following B. |
| VI-000898 | read | 03 img/03_2.jpg prompted locating the cramped letters. 15 img/15_2.jpg showed why the coincident a belongs in an overtype. |
| VI-000899 | read | 15 img/15_2.jpg prompted following the old curved left edge separately from the pen stem. |
| VI-000900 | read | 15 img/15_2.jpg prompted separating the printed loop and retracing. 06 img/06_1.jpg prompted checking that the rising stroke has no detached tip. |
| VI-000901 | read | 05 img/05_3.jpg prompted retaining the pen strike on the typed x. 06 img/06_2.jpg helped separate the low curved type from the extra stroke. |
| VI-000902 | read | 04 img/04_1.jpg confirmed the bar spans one type. 05 img/05_3.jpg helped separate the x arms. |
| VI-000903 | inferred | 06 img/06_1.jpg prompted checking the raised cell separately. 05 img/05_8.jpg revealed an extra pen strike at the type cancellation. |
| VI-000904 | read | 06 img/06_1.jpg helped distinguish the high dot from the lower point. 05 img/05_3.jpg prompted separating this token from the remaining x row. |
| VI-000905 | read | 02 img/02_2.jpg helped separate the two typed arcs from the correction. 06 img/06_1.jpg prompted checking the raised roof independently. |
| VI-000906 | read | 15 img/15_2.jpg prompted retaining the typed loop beneath the capital, and 07 img/07_1.jpg prompted looking at the lower end of the letter. |
| VI-000907 | read | 05 img/05_3.jpg prompted separating the cancellation from the covered characters. 02 img/02_2.jpg prompted checking for the absent closing curve. |
| VI-000908 | read | 04 img/04_1.jpg fixed the extent of the bar. 05 img/05_3.jpg prompted preserving the oblique pen stroke as well as the x types. |
| VI-000909 | read | 06 img/06_1.jpg helped distinguish the detached high ring. 05 img/05_3.jpg prompted preserving the lower cancelled type. |
| VI-000910 | read | 05 img/05_3.jpg prompted distinguishing x types over spaces from the surviving letters. 06 img/06_1.jpg confirmed the separate high stroke belongs to the last sign. |
| VI-000911 | read | 05 img/05_3.jpg helped delimit the cancellation to the punctuation. 20 img/20_4.jpg prompted checking for the tail below the line. |
| VI-000912 | read | 05 img/05_8.jpg helped separate the masking strokes from the small surviving hook. 02 img/02_2.jpg prompted tracing the opening arc independently. |
| VI-000913 | read | 15 img/15_2.jpg prompted tracing the displaced foot. 06 img/06_1.jpg helped isolate the high dot from the pair at right. |
| VI-000914 | read | 16 img/16_1.jpg prompted checking whether the inner stroke changes the symbol. The repeated geometric series fixes it as part of the circular sign. |
| VI-000915 | inferred | 05 img/05_3.jpg and 15 img/15_2.jpg prompted separating the lower x cancellation from the legible upper replacement. |
| VI-000916 | read | 05 img/05_3.jpg prompted checking the height of the crossing strokes. 20 img/20_4.jpg helped distinguish the low tail from a full stop. |
| VI-000917 | read | 16 img/16_1.jpg prompted checking the extra upright. 05 img/05_3.jpg helped delimit the lower x type. |
| VI-000918 | read | 09 img/09_1.jpg prompted checking which stroke waves. Its position above the bar identifies the relation here. |
| VI-000919 | read | 16 img/16_1.jpg prompted checking the extra stroke. Comparison with line 21 shows a doubled rim belonging to the same glyph. |
| VI-000920 | read | 16 img/16_1.jpg prompted testing whether the inner curve changes the sign. It parallels the left edge and stays within the contour. |
| VI-000921 | read | 03 img/03_2.jpg prompted checking for an insertion. 15 img/15_2.jpg supported retaining the repeated impression in one cell. |
| VI-000922 | read | 02 img/02_2.jpg prompted checking for a separate closing curve. 05 img/05_3.jpg helped distinguish the pen strike from the typewriter cancellation. |


## Local return 001_VI_P · 11 December 2026

# Feedback on the illustrated reading guide

| Entry | Effect on this packet |
| --- | --- |
| 01, dash or arrow | Counting heads and following the shafts distinguished the two separate margin arrows on scan 067. The parallel shafts in the identity-functor sign on scan 021 are both visible. |
| 02, brackets or insertion mark | Following each curve to its end helped identify the paragraph sign on scan 003 and the single closing parenthesis after 40 on scan 063. |
| 03, written-in words | The example of a pen letter squeezed into type helped identify the endings on scans 026 and 043. In the label on scan 018 the inserted-looking vowel has the printed form. |
| 05, struck writing | Comparing the extent of the strike helped separate a cancelled cell on scan 033 from the individually barred asterisks on scan 062. |
| 06, small marks | Checking the full span of each accent established both hats on scan 019. The digit examples directed attention to the old serifs inside the revised endpoints on scan 061. |
| 07, one letter or another | The examples indicate which parts of a letter to compare. For the buried type on scan 061, the typewriter's own repeated capitals and vowels gave the closer comparison. |
| 08, a word and its letters | Counting the ascenders in the slanted note on scan 055 supports “sentences”. The compressed middle letters still call for an inference. |
| 12, star or tick | Looking for independent crossing strokes helped distinguish the right-edge punctuation on scan 028 and the ordinary typed stars on scan 062. |
| 13, a sign at odds with its context | This preserved the drawn triangle on scan 033. The explicit distinction between simplicial and cubical directions belongs in the separate flag. |
| 15, one sign written over another | This affected the reading of the typed q and handwritten “eq” on scan 009, the 8 beneath 21 on scan 016, and the original digits on scan 061. |
| 17, a line continuing past a sign | Following both long rules identified the stepped mark on scan 003. The bar under the relation on scan 019 is short and belongs to the relation. |
| 18, word endings | The terminal strokes supported the manuscript completions on scans 026 and 043 and the ending of the rotated note on scan 055. |
| 20, dots | Ink weight and baseline distinguished the pen stop outside the reference on scan 048. The same-sheet typewritten commas were important on scan 006. |
| 22, slanting marginal notes | Turning the note on scan 055 through 31 degrees clockwise separated its last two lines and made the abbreviation point visible. |
| 23, barred Roman numerals | Against the numeral example, the staggered rules and repeated inline sign on scan 003 established its function as a paragraph mark. |

Pairs of clear and overwritten typewriter impressions from this typescript would extend the guide, especially for the shared digit-one and lowercase-l form, displaced type, and the way the typewriter makes an asterisk. In this packet the clearest comparisons often came from another word or formula on the same scan.


## Local return 003_VI_P · 11 December 2026

# Feedback on the reading aids

Entry 06, especially the double tilde in example 3, helped distinguish the two waves on 134-3 scan 76. The footnote calls on scans 72 and 73 provided a closer model for the first digit of the call on scan 69. Entries 03 and 22 helped separate the raised “not” from canceled ink on the rotated note on scan 82. The barred numeral in entry 23 and the star in entry 12 supported the chapter reference on scan 73.

Entry 15 helped identify two letters in one cell on scans 72, 73, 85 and 88. Entry 05 helped restrict a cancellation to the covered punctuation on scan 83 and the brackets on 106 scan 4. Entry 02 supplied a comparator for the brackets. Entry 13 supported keeping both visible waves on scan 76 and recording the mathematical difficulty separately.

On 106 scan 3, entries 01 and 07 helped distinguish the arrow shafts from the labels. Entry 08 supported reading the complete annotation under the pointer. The equality column on that same sheet was the strongest evidence for the looped \(x\). Entry 19 helped place the beginning of “discrete” on scan 77 in its actual cell. The examples in entries 09, 16, 18 and 20 supplied no further change to a reading.

Examples showing misregistered type and partly obscured typewriter cells from this typescript would help distinguish a second impression from stray ink, especially on scans 69 and 72.


## VI-001001 – VI-001008

On 161-1/017, entry 15 changed the field from an either-or choice to an overwritten K with L standing. Entry 07 helped separate the branch of k from a plain V. The same-page cocharacter was a better control for j. Entry 01 supported the comparison of shafts but could not settle their count by itself. Entries 05 and 06 distinguished strokes of the cancelled label from the exponent beneath the brace and discouraged adding a second horizontal to T. Entry 12 did not resolve the raised cross. A dated pair of examples of both star and times in this notebook would help.


## VI-001009 – VI-001022

### Cote 134-6, scans 002–033, VI-001009 through VI-001022

Entry 02, especially its eighth example, changed the reading on scan 025. The line continues from the left curl below all four words and rises at the far right, leaving only the already typed closing parenthesis. Entry 03 helped place the insertion and distinguish the two vertically separated letters at the head of diagram (19). Entry 05 helped identify the cancelled star after the j on 006 and the crossed prefix of (ii) on 033. The cancellation before (12) on 015 remains opaque.

Entry 06 helped separate the raised circle from the comma on 011 and trace the extra digit in (17). Entry 07 kept the overwritten a on 017 in play alongside alpha. Entries 09 and 13 prompted comparison of the relation on 033 with its two neighbors and the earlier definition. Entry 12 supplied the three-stroke test for a pen star, supplemented by the typewriter star on 007. Entry 15 changed the readings of the displaced o on 005 and the two corrected cells in “simplices” on 011. Entry 20 helped distinguish a low fleck from the main stop on 015, but its connection remains uncertain. A pictured series of typewriter stars, repeated impressions and pen cancellations from Pursuing Stacks would help distinguish the two layers more quickly.


## VI-001023 – VI-001038

### Cote 134-6, scans 034–048 · VI-001023 to VI-001038

Entries 03 and 15 made a practical difference. In 048 the second f occupies a space after a complete typed f. In 043 the first Y of the product on the same page supplies the fork and central foot visible under the two handwritten stems of H. Entries 05 and 06 helped keep the raised type in 037 distinct from the cancellation and separate the dot of the inserted i from the chain-complex notation in 044. Entries 01, 07, 12, 13 and 20 served as comparisons and did not decide a reading independently. Clear typed characters in the same line provided the best tests. A plate comparing typewriter corrections of punctuation, lower-case l, the digit 1 and capital I on this machine would help.


## VI-001039 – VI-001056

### VI-001039–VI-001056, 134-6

Entries 01 and 02 helped separate the two marginal arrows at VI-001049 and identify the cancelled opening curve at VI-001046. Entry 05 changed how much of the abandoned formula was recovered at VI-001051. Entry 06 confirmed the raised tick of (12′) and the two marks on the circled b. Entry 07 confirmed the capital I. Entry 15 distinguished a superposed v and b from a sequence and helped recover f below p. Entries 12 and 13 prompted a comparison of the apparent stars at VI-001055 and VI-001056 with the typewriter x plus horizontal stroke on the direct image functor. Neither doubtful cross has that middle bar. Entry 20 supported the separate stop at VI-001048. Examples of his typewriter punctuation before and after cancellation, including the low x, would make these comparisons easier.


## VI-001057 – VI-001066

The paired waves in 06, example 3, helped identify the top of (4′) and both relations in (**). Entry 09 prompted a separate count of the straight lines in (30). Entry 16 suggested copying out script capitals from adjacent lines, which showed why N belongs in the text of scan 073 despite the mathematical objection. The cancellations in 15 help separate crossing strokes from letter strokes, but a set of typewritten overstrikes with matching intact letters would help more for scan 079. The closed loop in (39′) and the punctuation in (40) were clear on the enlargements alone.


## VI-001067 – VI-001082

### Cote 134-6, scans 081–092, VI-001067 through VI-001082

Entry 22 made the slant on 081 readable, especially the gap between the two lobes of the 8 and the following bracket. Entries 06 and 20 helped separate the pen circle over P on 086 from the typed comma. Entry 12 prompted checking the strokes of the star, though the same typescript gave the strongest examples. Entry 05 helped separate the strikes above B on 090 and below the product on 092. Entry 15 changed the readings of the first arguments in (66) by drawing attention to the small upturned lower serifs below both handwritten L strokes. Entry 01, example 4, confirmed three plain arrows on 092. The left bar in (65) gives a clear contrast on the same sheet. Examples of typewriter errors shifted by a half-line, with both old and replacement characters, would be especially helpful.


## VI-001083 – VI-001100

### Cote 134-6, scans 093–103 · VI-001083 to VI-001100

Entry 04 changed the marginal Z in (72). Following its diagonal to the end accounts for one of the two horizontal strokes at the foot. Entry 05 changed the duplicated name of the functor on 097. A lighter zigzag passes through the stem and tilde of the first copy. Entry 06 helped distinguish (82) from the preceding handwritten number. Entry 22 made the two lines of the pencil note readable after a 29-degree clockwise turn. Entry 15 prompted separate checks of the raised ink above the o of (94) and the typed letters below it. Entries 01, 07, 12, 13, 16 and 20 supplied comparisons without independently changing a decision. For the star signs in (84), the most useful comparison was between the actual two lines of b) and b′). A sample of his handwritten circles over type, including partial and faint circles, would help.


## VI-001101 – VI-001125

### VI-001101–VI-001125, 134-6

Entries 01 and 02 changed the readings of the capped lines in the margins of pages 437 and 438. Entry 03 identified the stroke below however as the connector of the insertion at VI-001116. Entry 04 supplied the test for the underline below Z. Entries 05, 06 and 15 separated the former last digit in (122) from the new ending in (121′), and the two signs inside the cancelled start of (131). Entry 07 helped identify the B visible under script N. Entry 09 confirmed the order of the waves and bar. Entry 12 confirmed both star references on page 441. Entry 13 supports retaining the reversed letters in (112). Entry 18 confirmed which part of objects is cancelled. Entry 20 prompted a search for a filled o in a word, found in tensor on page 437. A set of typewriter examples showing clogged counters and off-register letters would be useful.


## VI-001126 – VI-001139

Entry 01, example 3, changed the treatment of the short head after X on 007. Its completion is inferred, as in 13. The full arrowheads elsewhere on 011 were the best control for the short upturn there. For 022 the position of the insertion (03) and the run of the cancellation (05) determined what belongs in the full form. Example 5 of 09 supported reading the pair of strokes as “même” in prose. Entries 06, 07, 08, 12 and 15 guided comparison of dots, stars, small letters and overstrikes. A pair of dated before-and-after overwrites in this notebook could help determine which ink layer is later.


## VI-001140 – VI-001157

### Cote 157-4, scans 072–079, VI-001140 through VI-001157

Entry 01 changed the first reading on 077 and 078. Its examples of a one-sided tip or a thickened end also confirmed both arrows already set on 079. Entries 06 and 20 helped distinguish a dot from a prime and led to the additional correction of the formula for mu on 078. Entries 07 and 16 prompted comparing the retraced I with the ordinary capitals in the slice argument and checking the terminal stroke of G on each leaf. Entry 13 provided a check on the types of the two arguments. Entries 12 and 15 helped separate the rays of the stars from retracing in the two functor labels.

Entries 02, 03 and 04 turned attention to the long curve beneath the end of the marginal phrase on 078. Its return before the primed object may place an insertion. Entries 08 and 19 helped identify the descender, two high loops and word break. A second example of a phrase carried across a line at the margin of this notebook could help place it with more confidence.


## VI-001158 – VI-001176

### Cote 157-4, scans 080–084 · VI-001158 to VI-001176

Entry 01.6 identified the downturned nib on the first of the three arrows. The last arrow on 080 confirms the other two right ends. Entry 07.4 helped with the tall stem of p, and 07.7 prompted a second look at the turn of G. Entries 08 and 19 made the boundaries of the words after « changer » doubtful. Entry 12 prompted comparison with the actual pair of stars in Definition 1, scan 011, the strongest evidence for both lifting operations on 082. Entries 03, 05 and 15 showed how to check the local retracing of « est » against the insertion stroke on 083. Entries 06, 13, 16 and 20 provided useful comparisons without independently changing a decision. A specimen of a crossed false start after a capitalized name would help at « Cat » on 082.


## VI-001177 – VI-001189

### VI-001177–VI-001189, 157-4

Entries 05 and 08 kept both les and Dans in live text. Entries 06 and 13 helped distinguish a raised 2 with a short foot from punctuation. Entries 07 and 15 identified the former I behind J, and entry 16 helped distinguish the script P by its hooks. Entry 12 reinforced the earlier rejection of a star above I. Entries 01, 04 and 09 confirmed the wave on the comparison and the bare lim in the last formula of scan 091. Examples of arrows and underlines with downturned ends on the same sheet would help distinguish the short bar in the intervening remark.


## VI-001190 – VI-001198

For 1190, 1193 and 1195 the small heads in 01 and the endpoints in 04 made me separate a downward turn from a rounded stop. Entry 07, example 1, directed comparison of the foot of I with J. In this notebook even a serifed I can close a triangle. Entries 06 and 13 reinforced the need to account for a wave and a letter at different heights. Entry 08 did not resolve the contractions on 104. A local example of “pris” would help.


## VI-001199 – VI-001218

### Cote 157-4, scan 108, VI-001199 through VI-001218

Entries 01 and 17 changed the reading of the compact vertical mark and ruled out a cancellation of Y where a diagonal continues across the grid. Entry 05 confirmed the correction over the lower left corner of the large array. Entries 06 and 15 helped distinguish the extended stem in the Z column on line 20 from the open zero immediately below it. Entry 07 suggested comparing the angular B with its occurrence in the bottom row of the last table and the tail of e with that of rho. Entry 02 clarified the closing bracket at the cut edge. Entry 09 confirmed the single wave in the top sequence. Entries 13 and 16 supported keeping the two index doubts and the lettering doubt in the degree formula. Examples of this notebook’s overwritten negative indices would make good additions.


## VI-001219 – VI-001238

### Cote 157-4, scans 110 and 112 · VI-001219 to VI-001238

Entry 01 settled the small right end before T and helped distinguish a left-hand spur from a second head in the square on 110. Entry 02 made the unfinished parenthesis in the small upper-right sketch visible. Entry 06 helped separate the dot above X from the end of the downward arrow and distinguish the two levels of dots by the right edge of the grid. Entry 15 changed the reading of the hourglass shape at the bottom right of the fibre diagram to X written over Z. Entries 07, 13 and 20 supplied checks without changing a reading independently. The best digit comparisons were the final isomorphisms and the small diagram of the two alpha maps. More examples of numerical indices written over closed loops would help.


## VI-001239 – VI-001259

### VI-001239–VI-001259, 157-4

Entries 01, 06 and 20 prompted comparison with other endpoints of the sketches on scan 114. The narrow white gaps recur inside filled vertices. Entry 02 helped separate the left parenthesis from a doubled slope on scan 117. Entry 16 confirmed the folded left stroke of the category name, with a second loop that varies in size. Entry 07 helped distinguish the staff of Phi from the tail of a Q. Entry 13 prompted the check against the heading Cart(5), while entry 15 brought out the changes of X to Y and 6 to 5. Entries 05 and 17 changed how I traced the cancellation under the two bottom vertices on scan 122. A comparison sheet of script C and E and of small versus full O after H would be useful in this notebook.


## VI-001260 – VI-001275

At 157-4/123 entries 08 and 18 made the separate final e decisive. Entry 15 led to tracing the short v over the old f, as well as the replacement letters on scans 127 and 128. Entry 16 helped distinguish the two H forms and the inserted universe symbol. Entry 07 favoured the short w and the sigma without a descender. Entry 06 was useful for separating digits from overwritten strokes. Entry 12 confirmed the already transcribed star. The distinction in entry 01 moved the upper arrow in (1.10) to inferred because of the left spur. Entry 13 prompted a comparison with the actual heading on 260. A paired example of an index entry and a later heading would help here.


## VI-001276 – VI-001294

### VI-001276–VI-001294, 157-4

Entry 01 resolved the short ends of the two labelled arrows in (4.6) and in the margin, and the lower edge of (4.1.1) by the lifting identities. It leaves the right end of the first M1 symbol open. Entries 02, 03 and 17 separated the line of the insertion above the repeated label on scan 156. Entries 06 and 12 support a raised star by i. Entries 07 and 13 changed the reading of the apparent triangle to j by the open left corner and the hooked foot in the nearby equations. Entries 08 and 18 prompted comparison of dans and des on the same sheet. Entry 14 helped set the short slash at the level of the small A and entry 15 distinguished a retraced u. Entry 22 made it possible to compare the two marginal conditions with the main list. Entry 09 prompted checking the joins of both bars before TF′. Add a comparison of the compressed forms of j in (4.2.1.) and the factorization at the foot of scan 156 beside the j in qj on scan 155.


## VI-001295 – VI-001313

### Cote 157-4, scans 183–226, VI-001295 through VI-001313

Entry 01 changed all three arrows in the amalgamated sum condition on 203. Entry 22 prompted turning the note on 183, and 05 separated the cancellation from the isolated mark beyond it. Entry 03 clarified the replacement before the cardinal condition. Entries 06, 07 and 12 prompted comparisons of pi, the lifting star, Ss and F in the same notebook. Entry 20 highlighted the position of the faint stroke over W and the lack of the usual dots in the alternatives to ou on 225. Entry 15 helped separate a live W from the cancelled writing at the lower edge of that page.

Entries 08 and 19 supported reading type injectif as two words and checking the phrase on 225. Entries 13 and 18 changed the upper label of condition 3 to objet, with no final stop. The strongest comparisons were the identical sequence of descender, small hump and final upright in objet on 203 and the explicit label of the axiom in 157-2. Another example of the fourth joined stroke in the abbreviation of cocartésien would help clarify his shortening practice.


## VI-001314 – VI-001335

### Cote 157-4, scans 227–231 · VI-001314 to VI-001335

The pictures in entry 16 settled the distinction between the curled M of the category and the plain M of a subset. Entry 15 helped recover C beneath the plain M on scan 229. Entries 02, 04 and 22 helped disentangle two writing directions on 231. The apparent extra label in the note belongs to the horizontal line below the circled first part. Entry 07.9 established the resemblance to sigma on 228, while the list and marginal W(6) on 226 supplied the better comparison. Entry 06 helped distinguish a real prime in the preceding list from the rising end of e on repetition. Entry 18 made comparison with the singular stable in the next paragraph especially useful. Entries 01, 05, 08, 13, 20 and 23 provided checks without independently changing a reading. A pair of numeral labels from this notebook with a short upright 2 and a comparable b would help.


## VI-001336 – VI-001354

### VI-001336–VI-001354, 157-4

Entry 01 example 6 settled the abbreviated arrowhead on scan 238 and helped compare the other short arrows. Entries 02, 05 and 15 helped identify a likely cancelled parenthesis on scan 341. Entries 06, 07, 16 and 22 led to direct comparisons of I, the two script category letters and the doubled W. Entry 13 kept the T in TC and D in Doc visible despite their context. Entries 08, 18 and 20 confirmed the point before the raised t in the cobase abbreviation. Entry 09 confirmed both short forms of même. Entry 12 helped distinguish the cluster following Loc(6a) from the separate dot beneath the question mark on the same sheet. Examples of stops after mathematical symbols would help in distinguishing a heavy stop from a small index on scan 236.


## VI-001355 – VI-001375

### Cote 157-4, scans 343–366, VI-001355 through VI-001375

Entry 01 drew attention to the small spurs on the two X to Y shafts, both inferred from the factorization. At the foot of 366 the change of base has a reinforced head and a shaft which narrows to one line in the middle. Entries 06 and 07 prompted comparing the bottom indices in the forks and diamond on 343, the letter after D on 359–366 and the raised u after W on 360, 361 and 363. Entry 12 helped isolate the tall loop of the f in Parf. Entry 09, especially examples 4 and 5, clarified the lower hook in the diagonal note on 364 when turned upright.

Entry 13 prompted two separate tests. On 363 the dot is separated from the exponent by a space and has no corresponding i stroke. On 362 the two exceptions in a) name different things in the ink. The later insertion names a condition where the earlier sentence requires a localizer. A paired example showing that D next to the double-stemmed W of the first exception would help future readers distinguish his slip from an error in transcription.


## VI-001376 – VI-001395

### Cote 157-4, scans 367–379 · VI-001376 to VI-001395

Entry 01 helped recover the short tip of the arrow in the ordered-set map. Entry 06 drew attention to the lowered point before Cat and the different open and closed curves after W. Entry 12 made it worth checking the little fork against all three forms of the same star in the summary on scan 384. Seeing that comparison changed the reading of the third sign on scan 377 as well. Entry 21.1 helped exclude the supposed accent on Der. Entries 02 and 22 helped delimit the marginal parenthesis. Entries 04, 07, 08, 13, 15, 16, 18, 20 and 23 supplied checks without changing a decision by themselves. More examples of terminal g written with a very short return and of the abbreviation Dia beside Diag would help.


## VI-001396 – VI-001419

### VI-001396–VI-001419, 157-4

Entry 01 confirmed the directional shafts and revealed three more terminal arrows transcribed as bars on 388 and 389. Entry 06 together with 07 turned the comparison on 363 into a useful test for the two low loops of omega. It changed the existing infinity subscripts on 341 and 342. Entry 22 made the second comparison legible in the tilted note. Entries 05 and 15 helped separate the crossed material following the O in the localization. Entries 08 and 18 settled the baseline ending on 388. Entries 12 and 13 supported the previously inferred stars on 387 and 390. Entry 16 confirmed the visibly doubled S despite the simpler letter later. Entry 20 helped distinguish the lowered oval and the stop on 381 and entry 17 helped place the same index above an underline on 384. A pair of samples from 363 would illustrate the difference between omega under W and infinity under a doubled W.


## VI-001420 – VI-001436

Entry 02 made me follow the diagonal on 391 to the cut edge. The edge leaves the closing bracket doubtful. Entry 01 settled the marks after S and M(S) by the short terminal projections. Entry 06 prompted comparison of the quantity after 7 with both the earlier and the later occurrence. Entries 07 and 12 made the repeat above 4, 5, 6 more informative than the shape of any single superscript. The last two stars in the table on 395 can individually look like alpha. The best check is Proposition 7.7.1 on 393 and the table on 384. Entries 08 and 18 help distinguish the plural at the foot of 395. A few more examples of a single variable in a hurried argument and the same one in a full display would be useful.


## VI-001437 – VI-001466

### Cotes 157-4 and 157-1, VI-001437 through VI-001466

Entry 01 helped identify the small terminal spurs in the argument about the empty category and on the direct image squares. Entry 13 prompted the independent test of the direction of the map, and separate flags for the J and the index next to G. Entries 02 and 05 helped separate the closing bow from the cancellation on 022. The bow is still doubtful. Entry 03 placed the restriction under 4a, and 08 and 20 helped read the dot between the two humps as part of non.

Entries 06 and 07 were most useful for the loop of gamma and the hooked foot of f. The page with three superposed product formulas shows both round and squared tops above that foot. Entry 09 resolved three occurrences of même. The downward curve at the start of the lower bar on 024 is especially clear. Entries 12 and 15 left the overwritten exponent of 6 uncertain. Entry 21 prompted keeping the unaccented spelling in the question on 402. Entry 22 exposed the relationship of the transfer mark to the displaced 7. Entry 23 encouraged counting the uprights of the paragraph number independently of the top and bottom bars. A comparison with another chapter number corrected in the same hand would help.


## VI-001467 – VI-001489

### Cote 157-1, scans 036 and 067–071 · VI-001467 to VI-001489

Entry 09, particularly 09.5, changed the supposed relation on 067 to the abbreviation for *mêmes*. Its two strokes also match the abbreviation at the foot of 066 and the plural in 157-2, scan 068, line 13. Entry 01 helped distinguish a tiny arrowhead under a wave on 070. Entry 06 confirmed the relative heights of small circles and indices. Entry 22 prompted the rotation of the note on 070 and made its detached prime legible. Entries 02, 07, 08 and 15 helped check boundaries, letter shapes and retracing without independently changing a choice. The most useful comparison was the full definition on 157-1, scan 066, lines 22–27. It gives both the strongly tilted and the upright forms of the same phi. A pair of those forms would make a useful addition to the pictures. The terminal g on 036 also supplies a control for 157-4 scan 374.


## VI-001490 – VI-001515

### VI-001490–VI-001515, 157-1

Entry 01 changed the apparent dashes on 241 to arrows. Entry 19 helped exclude a second word before the slice on 242. Entries 04, 06 and 12 distinguished the prime touching a rule from the raised star before the digit. Entries 05, 07 and 15 helped isolate the head and unbarred foot of F. Entry 10 led to the clearer local epsilon on 243. Entries 08 and 20 supported the abbreviated predicates. Entry 02 helped trace the arc after the parallel arrows. A verified example of the doubled loop on the two arrows of 242 would help identify that sign.


## VI-001516 – VI-001544

Entries 08 and 18 helped distinguish the compact ps prefix, the possible co written into the loops and the full ending te on 243 and 245. The clearest control was the same property fully written at the right of the latter diagram. Entry 21, example 4, kept the absent grave accent out of the example under the coproduct. Entry 06 helped separate a second 1 from the double shaft at the top of 245. Entry 01 on its own could not settle the shaft on 271. The ensuing inverse image fixes the direction. Entries 02 and 13 kept the missing close at the cut edge on 256 tentative. Entries 07, 15 and 16 drew attention to the overlapping initials, especially in the name of the external Hom on 257. A run of his abbreviated names for this operation, with explicit examples of the two Greek variables written side by side, would help.


## VI-001545 – VI-001570

### Cote 157-5, VI-001545 through VI-001570

Entry 01 helped isolate the tiny barbs on the restriction maps of 005 and the terminal hook on the assignment to X on 028. Entry 13 helped test those arrows and identify the wrong index in the union on 024. Entry 05 helped distinguish the two superposed pairs on 011. Entry 15 showed how to follow the original pointed S under the new X on 005.

Entries 06 and 07 helped especially with the different heights of h and H on 009. The little star of a lifting class was clearest by comparison with both forms in 157-4 scan 224. Another example of this notation would help when the tooth is very short. Entry 09 settled the barred m of lui-même and the adverb before a membership sign on 024.


## VI-001571 – VI-001594

### Cote 157-5, scans 071, 090–094 and 125–129 · VI-001571 to VI-001594

Entry 01 changed the treatment of the small end ticks in Remark 3.6 and Proposition 4.8. Picture 01.6 shows the minimal barb. Picture 01.3 gives a reason to infer the direction for two unbarbed shafts, one on the right of (6.3.6) and the other after the introduction of the map on the pushout. Entries 05 and 12 helped separate a retraced star from a cancellation in Lemma 4.5.3. Entries 02, 06, 08, 15, 16 and 18 guided comparisons of the bracket, primes, abbreviation, overwriting and script H. The local controls settled these where possible. Entries 07 and 13 prompted a fresh comparison of the small lobes of p and beta on 124 and 127–128. That comparison changed the ranking at VI-001591. A paired example of the wide-loop versions of these two letters in this notebook would help most.

The additional image controls were 157-5 scans 122 and 124, for the ordered family of partial lifts and the two diagrams before (6.3.6). The text of 070 gives the preceding adjunction. The references on 094 were followed to 097 line 24 and 104 lines 5–38. Proposition 5.1 gives the inclusion under closure. Proposition 5.8 takes up the equality under stronger hypotheses and names (4.7.4) explicitly.


## VI-001595 – VI-001622

### VI-001595–VI-001622, 157-5

Entry 16, example 4, gave a diagnostic central bar for Fraktur X. The returning feet on the associated Y and the two lobes of Z vary within the same display, so a labelled alphabet from these pages would help. Entry 01 distinguished short right hooks from dashes in (4.1.10). Entries 02, 05 and 07 helped separate a letter from an adjoining parenthesis or stroke. Entries 06 and 13 helped with raised circles and reference figures, especially the table's 168, confirmed by the start of the corollary on scan 252. Entry 12 supported the star near “espace”. Entries 08 and 20 suggested the abbreviated connective in the two names for sheaves on 142, settled by comparison with 141.


## VI-001623 – VI-001639

Entry 16 supplied the third reading in both occurrences marked X on 143–144 and in the unmarked repetition below. Entry 15 helped isolate the surviving strokes of epsilon on 171 and the cap of pi on 173. Entries 06 and 07 supported retaining the different letters on 172 and 184 even where the formula suggests a correction. Entry 13 prompted the check against (4.4.6.3) and the triangle on 184. Entry 08 gave no doubled letter at the universal sign. Entries 01 and 04 helped separate a hooked limit arrow from an underline, leaving only the initial return on 176 unresolved. Entry 09 confirmed the expansion on 181 and the separation of the waves from the arrow on 180. It supplied no linguistic reason for expanding the isolated marginal pair on 184. A comparison of small i attached to the stroke of g in this notebook would be useful.


## VI-001640 – VI-001662

### Cote 157-5, VI-001640 through VI-001662

Entry 01 helped identify the tip in the inserted functor and the composite into z. Entry 02 settled the central spur of the brace after Phi and helped divide the two adjacent cups after g on 323. Entry 06 suggested comparing the width of the primes on 303. Entry 07 made the return of j in the sign labels clearer. Neither entry 07 nor entry 12 separated the short second stroke of the label above the projection on 321 from the first loop.

Entry 13 made the order of composition a useful test in both the sign category and the equalization proof. Entry 15 helped with the overwritten pi but left the first tag after 4.9.2 uncertain. Entry 21 supported preserving the unaccented def. Entry 22 prompted turning the sloping cardinal bound level. Entry 23 left the altered numeral open. More examples of his detached corner signs and labels with letters added to the numbering would help.


## VI-001663 – VI-001687

### Cote 157-5, scans 324, 349, 375–379, 390–391 · VI-001663 to VI-001687

Entry 01, especially pictures 01.3 and 01.6, restored the directed edges in the diagram on 324. Some end with just a blob, but the sources and targets are specified immediately below. Entries 05, 06, 12 and 13 together changed the reading of the crowded mark over PF1. On 378 the low loop after the star has the exit of alpha. Entries 19 and 22 used together removed a whole spurious word on 379. Reading the turned note alone leaves the impression of a q or g on that line. Turning back assigns all the letters in question to the horizontal text. Entries 02–04, 07, 08, 15, 18 and 21 helped check brackets, added letters, an underline, abbreviated endings and small overlapping strokes. A worked comparison of a long-tailed j with an h added in the same place would be particularly useful here.

Controls include the conditions on 309, the two forms of PF1 on 321–322, the continuation of the proof on 325, the distinct propositions on 205 and 291, the two comparisons on 377, the remarks on 382 and 386–387 and conditions c and d on 389. Additional image controls from this local part were 382, 386 and 387, including the actual phrase at the start of 387. The cursive r and the p of pour on 387 confirm the wording on 379.


## VI-001688 – VI-001711

### VI-001688–VI-001711, 157-5

The decisive comparison for the three labels above equality was entry 21. The separate tick near the first belongs to the line above, and all three read def. Entry 01 helped recover the short transitions on 399. Entries 02, 03 and 07 separated the squeezed forms of J, L and the curled phi. Entries 06, 12 and 15 led to the distinction between the dark exponent stroke and the star at the end of the same equation, supported by 4.13.16. Entries 08, 18 and 20 favoured contracted endings. Entries 05, 09 and 13 prevented treating the mark before the slash on 394 or the two joined strokes on 399 as complete relations. Examples of false starts repeated beside a slash would help.


## VI-001712 – VI-001739

Entry 01, especially example 6, recovered the small head on 417 and the top edge on 404. The blunt stroke on 402 still needed an inference. Entry 02 helped distinguish the low comma on 419 from a second parenthesis. Entry 06 separated the prime on beta from the dot of i. Entry 07 supported rho and the doubled J by comparison with the notebook. Entry 12 suggested checking the star against the original label. Entry 13 helped preserve the i endpoints of the primed transition despite the wrong type. Entry 15 led to comparisons between the overwritten letters on 396 and 419. Two such diagrams with a reliable reading of both layers would be especially useful here.


## VI-001740 – VI-001767

### Cote 157-5, VI-001740 through VI-001767

Entry 01 helped resolve the small end strokes in both inserted and continuous text, including the arrow under lim. Entry 05 drew attention to the zigzag after the index on 441. Entry 06 made the low circle on the displayed product a useful test for the two bare projection sources on 485. Entry 07 helped identify the G before both hyphens and the unaccented red in two bounds. Entry 13 tested the domain of the class in the proof on 441 and the number of factors composed on 485. Entry 22 prompted rotating the later marginal note, but at this size the two signs introducing definitions still resemble colons. Examples of compressed equal signs in marginal definitions would help.


## VI-001768 – VI-001795

### Cote 157-5, scans 486–488 and 490–492 · VI-001768 to VI-001795

Entries 06, 07, 13 and 15 worked together in the cospan on 486. The thin dark one still crosses the low zero in the argument of the functor, while the functor index has to be recovered in a smear. Picture 01.6 supported the small heads on 488 and 492. Entries 02 and 06 changed the punctuation after the list on 488. The two stray marks trace the inner edge of a redrawn parenthesis. Entry 22 made the identity in the margin of 490 readable. The comparisons in entries 04, 05, 08, 12, 18, 20 and 21 helped identify the underlined letter, the diagram label and short words. A pair illustrating the very short raised return that accompanies a single prime would help with signs like the one above M on 492.

The additional image comparisons were 482 and 489 from part 16. The opposing signs for direct and inverse change of base at the top and bottom of 482 settle the raised flat on 490. The inserted arrow at the foot of 489 accounts for the switch of target names. The statements on 479 and 481, the fibre product and the triples on 485, and the two equality tests on 493 were also consulted in the French text.


## VI-001796 – VI-001825

### VI-001796–VI-001825, 157-5

Entry 01 distinguished several weak heads and exposed three additional dashes in functor types on 498 and 502. Entries 06, 07, 12 and 13 helped separate the raised loop in 493 from a star and keep the written argument of F in 494 despite the construction on 495. Entries 05, 15 and 16 clarified the replacement F and the bar over M. Entries 02 and 03 resolved the curved marks beside insertions, and 08, 18 and 20 supported both unpointed abbreviations for resp. Entry 09 identified the abbreviation for même. More comparisons of flat superscripts with raised letters from the same period would help.


## VI-001826 – VI-001850

Entries 01 and 02 distinguish the left hook on 508 from the assignment bar and isolate the bracket of the reference mark on 506. Entry 05 kept dans on 506 active but did not settle the zero below. Entry 06 separated a silent subscript from a comma in the last formula. Entries 07, 08 and 18 aided the comparisons of xi and the final d of red. Entry 09 guided the reading of the plural shorthand on 506. Entry 12 helped identify the star there. Entry 13 led to a check of the free j on 505. Entries 15 and 16 drew attention to the straight outline over a rounded E on 506. More examples of the shorthand for two sides of an equality would help with VI-001836.


## VI-001851 – VI-001875

### Cote 157-5, VI-001851 through VI-001875

Entry 01 helped distinguish the bare tails of both assignments on 509 from the barred tail on 510. It also supported looking for the smallest terminal tick in the typing of the functor. Entry 06 gave the useful test of a distinct mark below x in the Hom expression. Entry 07 helped identify the lower-case inclusions from the components of F and G. Entry 13 helped identify the evaluation on 510 and the source and target on 511. Entry 15 showed what to check in the retracing of the first capital on 509, without settling its form. Entry 16 supported script M through the shape of the initial curved stroke. Entry 21 kept the abbreviations red on 509 and def on 512 unaccented. A picture showing two versions of his script and plain E together in a display would be helpful.


## VI-001876 – VI-001900

### Cote 157-5, scans 575–614 · VI-001876 to VI-001900

The self-crossing loop of 07.2 decided the abbreviation for algebras. The turned margin on 579 (entry 22) has a second N stroke and two matching script U forms (06 and 16). Examples 01.6 and 05.6 helped separate an arrow tip from a pen stop on 580–581 and the edge of a cancellation from the closing parenthesis on 613. Entries 04 and 15 helped associate the underline on 610 with the displaced S. Entries 02, 03, 08, 09, 12, 13, 18, 19 and 20 supplied comparisons for insertion, abbreviation, reference digits and punctuation. A picture showing the author's complete set of lifting signs would help decide how often he accidentally draws a second barb.

Comparison leaves from part 16 were 601, 605, 607 and 609 for the example and 637, 640 and 645 for the table on 612. The example in the margin on 579 uses the least universe of 601. Products with projections give a diagram in the open class on 607. A sufficiently complete filter of co-small sets makes the index large relative to the chosen infinite cardinal. The reduced product has no point by the exclusion of nonprincipal complete ultrafilters. This proves the failure of accessibility of the open class. Proposition 4 b) bears a question in the margin on 605 and the argument on 609–610 leaves the closed case unresolved there. The equivalence in 4.16.7.8–10 supplies that implication. The labels of the table agree with the theorem headings on pages 25 and 28 and the section heading on page 33.


## VI-001901 – VI-001928

### VI-001901–VI-001928, 157-5

Entry 01 settled the small terminal heads on functor types, including the additional localization arrow on 658. Entries 02, 03, 06 and 20 helped separate the annotation, numerals and formula labels from the edge of the sheet. Entry 09 supported the two bars after F(I). Entries 07 and 13 prompted comparisons with the signs before one on 655 and 657 and the natural signs on 646. The comparisons ruled out both proposed readings at three places. Entries 05 and 15 left the retracing after D unresolved. Entries 08, 18 and 19 led to the comparison with 644 that identified the shared t-bar in a single live word. Entry 16 supported the looped capitals. More examples of truncated subscripts would help.


## VI-001929 – VI-001949

Entries 01 and 13 separated the headless map from the one-tick arrow on 027 and 031 and kept a type error visible on 041. Entry 09 changed 105/043 to his prose sign for même. The bend under the cap is small but distinct. Entries 05, 06 and 15 helped identify the struck prime on the same leaf. Entries 07 and 16 helped compare the repeated capital Pi and doubled triangles. Entry 12 changed the apparent wedge in the cohomology coefficients to an inferred star. Entry 22 was decisive for the two different subscripts in the sloping note. Entries 08 and 18 supported the short proof ending. A pair of examples showing a superscript i next to an equally small 1 in a margin would help.


## VI-001950 – VI-001975

### Cote 157-3, VI-001950 through VI-001975

Entry 01 separated the small tooth on the fiber inclusion on 153 from the nearly square end after V on 150, where the direction came from the functor. Entry 04 helped distinguish the lower rule in the relative components on 156 from the free tail on 153. Entries 06 and 07 helped with the raised numeral over the triangle, the two applications of the exclamation sign and the narrow primed letter in the square. Entry 13 settled the base of the relative construction on 152. Entry 16 gave a useful check on the forms of W. Turning the marginal notes as in entry 22 separated Phi from Psi and supplied a comparison for the numeral over the triangle.

Entries 05, 12 and 15 helped narrow the raised sign on U on 156. Its low crossbar and descending leg look like 4. A crossed prime remains possible. Examples of the same prime cancelled repeatedly over several lines would help, as would a set of his consecutive parenthesized labels in this notebook.
