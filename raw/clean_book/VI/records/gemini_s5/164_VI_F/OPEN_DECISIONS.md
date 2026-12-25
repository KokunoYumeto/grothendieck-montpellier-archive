# Open Decisions (`164_VI_F`)

All 5 remaining `\unsure{...}` marks across the 12 pages were re-examined on enlarged high-resolution closeups (and upright rotated crops for slanted marginal notes) and remain genuinely ink-ambiguous; they are documented below together with notable diplomatic/structural choices.

1. **`157-5_scan483.tex` L9 (`\deleted{\unsure{E|\Gamma}}`) & `157-5_scan487.tex` L10 (`\deleted{\unsure{\Gamma|E}}`):**
   - *Case:* Immediately before `$M$` on both leaves, a single capital letter is densely cancelled with diagonal/zigzag strokes. In both places the ink shows a square top-left corner and horizontal strokes compatible with either `$\Gamma$` (with zigzag cross-out bars creating a middle/lower horizontal look) or `$E$`.
   - *Options:* Force `$\Gamma$` from mathematical context, replace with `\illegible{checked: 1 lettre biffée}`, or retain the two narrow binary doubts.
   - *Decision:* Kept `\deleted{\unsure{E|\Gamma}}` on `157-5_scan483.tex` L9 and `\deleted{\unsure{\Gamma|E}}` on `157-5_scan487.tex` L10 unchanged, since the ink narrows the cancelled capital to those two letters without resolving between them.

2. **`157-5_scan484.tex` L7 (`\deleted{\unsure{\Gamma|M}_{c}\xleftarrow{\sim}}`):**
   - *Case:* Above the displayed brace, the cancelled capital letter preceding `_{c}\xleftarrow{\sim}` has a sharp square top-left corner resembling `$\Gamma$` (cf. `$\overtyped{\Gamma}{M}_{c\pi}$` directly below on L9), but three heavy diagonal cancellation slashes create two upper peaks that visually resemble `$M$`.
   - *Options:* Force `$\Gamma$` by analogy with L9 or keep the explicit binary doubt.
   - *Decision:* Kept `\deleted{\unsure{\Gamma|M}_{c}\xleftarrow{\sim}}` unchanged to avoid guessing under dense zigzag cancellation.

3. **`157-5_scan485.tex` L16 (`$F\unsure{:|=}p_1\operatorname{pr}_1$` & `$G\unsure{:|=}p_2\circ\operatorname{pr}_2$`):**
   - *Case:* In the 45-degree slanted left-margin note (inspected on an upright 42-degree clockwise rotated closeup), the two tiny marks separating `$F$` from `$p_1\operatorname{pr}_1$` and `$G$` from `$p_2\circ\operatorname{pr}_2$` are compressed into 4-pixel stacked ticks/dots. After `$F$` they lean slightly toward short parallel bars (`=`), while after `$G$` they look like two vertical dots (`:`), yet both sit in an extremely cramped line half the height of `$\Pi=\mathcal{E}_1\times\mathcal{E}_2$` directly above.
   - *Options:* Force `=` on both from mathematical syntax, mix `=` and `:`, or keep both `\unsure{:|=}` marks.
   - *Decision:* Kept both `\unsure{:|=}` marks unchanged because the ink itself does not cleanly distinguish `=` from `:` at that cramped scale.

4. **`157-5_scan490.tex` L21 (omitted short word in slanted margin note between `que` and `si $\lambda$`):**
   - *Case:* On an upright 36-degree clockwise rotated closeup (`EXTRA-VI-C164098.jpg`), an ink word of roughly 3 strokes (a `q`-like bowl with vertical stem, an apostrophe or dot, and a tall angled stroke resembling `l` or `$\lambda$`, with a small stray mark above `que` under `$\mathcal{E}_t$`) plainly sits between `On suppose que` and `si $\lambda$`, and was omitted completely in the base transcription. In line 7 of the same note, Grothendieck wrote `choisit` (`EXTRA-VI-C164099.jpg`) with a clear final `t` and no preceding `on`.
   - *Options:* Omit the undeciphered ink word silently, guess `qu'il` (ungrammatical before `si $\lambda$`), or mark the ink explicitly with `\illegible{checked: ...}`.
   - *Decision:* Recorded `\illegible{checked: 1 mot court illisible}` in FR and `\illegible{checked: 1 illegible short word}` in EN between `que` and `si $\lambda$` while resolving `suppose` and `choisit` cleanly.

5. **English mirroring of French single-letter overwrites (`157-5_scan483.tex` L7, `157-5_scan484.tex` L25, `157-5_scan485.tex` L18, `157-5_scan486.tex` L11, `157-5_scan489.tex` L5):**
   - *Case:* Five French manuscript overwrites (`\overtyped{D}{L}es`, `\overtyped{S}{C}onsidérons`, `\overtyped{A}{L}a`, `\overtyped{E}{C}ette`, `Soi\overtyped{t}{e}nt`) alter French initial letters or singular/plural inflection whose English equivalents (`The`, `Consider`, `The`, `this`, `Let`) do not share the same letter-level overwrite.
   - *Options:* Invent artificial English letter overwrites or render clean fluent English while logging the exact French diplomatic edit in `CHANGES_EN.tsv`.
   - *Decision:* Rendered fluent English (`The`, `Consider`, `The`, `this`, `Let`) and documented all 5 correspondences explicitly in `CHANGES_EN.tsv`.

6. **Preservation of Grothendieck's 15 verified authorial slips (`READING_FLAGS.tsv`):**
   - *Case:* Line-by-line scan verification confirmed 15 places where Grothendieck's actual ink contains a mathematical, index, or grammatical slip (e.g., `$\forall s\in S$` for `$\forall s\in\operatorname{Ob} C$` on `scan483` L9; uncancelled closing `)` in `(\mathcal{E}\deleted{(\pi})/C)` on `scan484` L18; `$M$` for `$M_0$` on `scan485` L8 and `scan487` L16; `$\Gamma_1$ est évidemment accessible dans $M$` for `dans $\Gamma$` on `scan486` L33; `$\underline{F}$` for `$\underline{\Gamma}$` on `scan487` L6; `l'image d'inverse` on `scan487` L12; `$(i\in\{0,1\})$` for `$(i\in\{1,2\})$` on `scan488` L7; `$\underline{\Gamma}(\mathcal{E}/S)$` for `$\underline{\Gamma}(\mathcal{E}/C)$` on `scan490` L23; `l'une et l'égalité` omitting `l'autre par` at line break on `scan492` L21).
   - *Options:* Silently normalize the transcription or preserve the diplomatic ink verbatim and flag each item.
   - *Decision:* Preserved every slip verbatim in the FR/EN `.tex` pages and documented all 15 in `READING_FLAGS.tsv` (`his slip`: 14 `sure`, 1 `likely`).
