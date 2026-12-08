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
