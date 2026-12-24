# Open Decisions — Task 119_VI_F (cote 134-7, scans 41–52)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan041.tex` through `134-7_scan052.tex`, *Pursuing Stacks* Part VI *Schematization*, typescript pp. 482–493, site pages 40–51) were written by Grothendieck in English; the 12 base `fr/` and `en/` files were byte-identical.
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/`, placing French editorial `\illegible{checked: ...}` descriptions in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` descriptions in English in both.
   - *Decision:* Applied option (a) across all 11 settled `\illegible{checked: ...}` entries (`EXTRA-VI-C119061`, `EXTRA-VI-C119085`, `EXTRA-VI-C119097`, `EXTRA-VI-C119099`, `EXTRA-VI-C119102`, `EXTRA-VI-C119103`, `EXTRA-VI-C119117`, `EXTRA-VI-C119135`, `EXTRA-VI-C119150`, `EXTRA-VI-C119151`, `EXTRA-VI-C119170`), including localizing the pre-existing English checked tag on `134-7_scan045.tex` L12 into French in `pages/fr/`.

2. **Ink-clogged solid-black typed lowercase `o` vs mathematical `\bullet`:**
   - *Case:* On this typewriter, the lowercase `o` slug periodically clogs solid black (`134-7_scan042.tex` L9 `to`, `134-7_scan043.tex` L37 `of`, `134-7_scan044.tex` L16 and L26 `Pro`, `134-7_scan045.tex` L19 `Pro`, `134-7_scan049.tex` L9 `For` and L14 `from`). In `134-7_scan044.tex`, the base transcription misread three clogged `o` glyphs in `Pro` as `\mathrm{Pr}\bullet`.
   - *Decision:* Corrected all three `\mathrm{Pr}\bullet` instances on `134-7_scan044.tex` L16 and L26 to `\mathrm{Pro}` (`EXTRA-VI-C119048`, `EXTRA-VI-C119051`), while leaving the genuine raised superscript dot in `U(k)^{\bullet}` (`134-7_scan044.tex` L35) untouched.

3. **AZERTY keyboard substitutions (`à` under handwritten `)`, `6` under `c`):**
   - *Case:* On a French AZERTY keyboard, `à` sits directly beside `)` and `6` shares the `-` key. Three times Grothendieck typed `à` instead of `)` and drew a handwritten `)` directly over it (`134-7_scan042.tex` L7, `134-7_scan046.tex` L10, `134-7_scan047.tex` L40), and once he typed `6` inside `quasicoherent` and overtyped `c` (`134-7_scan043.tex` L10, verified directly against the typed digit `6` in page number `486` on scan 45).
   - *Decision:* Recorded all four explicitly with `\overtyped` (`EXTRA-VI-C119015`, `EXTRA-VI-C119030`, `EXTRA-VI-C119075`, `EXTRA-VI-C119100`).

4. **Composite typewriter+pen symbols and complex multi-layer formula ink left normalized:**
   - *Case:* Recurring composite mathematical symbols built from a typed character plus a pen stroke — `\Gamma` (typed `I` + pen top bar), `*` (typed `x` + pen crossbar), `\neq` (typed `=` + pen slash), `\otimes` (typed `O`/`o` + `x`), and handwritten `^{\wedge}` — are kept in standard mathematical notation matching the surrounding edition.
   - Additionally, on `134-7_scan045.tex` L9 (`\mathrm{Pro}(\handwritten{A}\mathrm{b}_k)`), `134-7_scan045.tex` L22 (`\handwritten{k}-linear`), and `134-7_scan046.tex` L10 (`\mathrm{Ext}^{i}_{\underline{O}_{\handwritten{k}}}(` where a second typed `O` sits behind handwritten `k` and `(`), dense pen strokes partially obscure an underlying typed character; rather than introducing heavy nested `\illegible` markup inside single formula letters, the surviving pen symbols are recorded cleanly and the obscured strokes noted here.

5. **Handwritten insertion brackets misread as parentheses or cancellations, and mechanical key bounce / ambiguous dark strikes left untouched:**
   - *Case:* Three insertion carets/trays were misread in the base transcription as literal parentheses (`134-7_scan044.tex` L23 and `134-7_scan045.tex` L27 `\inserted{(quasi-coherent)}` -> `\inserted[typed]{quasi-coherent}`; `134-7_scan048.tex` L41 `\handwritten{(}\inserted{members}` -> `\inserted{members}`), and a crossed-out right downward insertion-bracket tail on `134-7_scan048.tex` L45 was misread as a handwritten comma after `cohomology`. All four were corrected.
   - *Left untouched after closeup inspection:*
     - Mechanical key bounce / shift ghosts / heavily inked single letters where no distinct underlying letter is established: `134-7_scan042.tex` L13 (`assump-`, margin-lock strike), `134-7_scan043.tex` L21 (`sets`, heavily inked final `s`), `134-7_scan045.tex` L28 (`substitute`, pen `t` over ambiguous letter), `134-7_scan047.tex` L21 (`N`, light bounce) and L35 (`(23)`, ambiguous digit beneath `3`), `134-7_scan048.tex` L27 (`The`, vertical bounce of `h`) and L41 (`viewed`, pale ghost under `v`), `134-7_scan050.tex` L19 (`what`, vertical bounce of `w`), `134-7_scan051.tex` L27 (`anyhow`, slight crowding/double-strike on `y`) and L29 (`\uline{finite presentation}`, hand-drawn underline lifting naturally across the descender of `p`).

6. **Settled `\illegible{checked: ...}` items and medium-confidence decodes (0 remaining `\unsure`):**
   - All **37 / 37** base `\unsure` tags were resolved or settled on enlarged closeups (`0` remaining `\unsure`). Of **4** bare base `\illegible{1}` tags, 1 was decoded (`134-7_scan047.tex` L43 `\deleted{of this,}`) and 3 were settled to `\illegible{checked: ...}`; of **2** pre-existing base `\illegible{checked: ...}` tags, 1 was removed as a non-textual margin dab (`134-7_scan043.tex` L25) and 1 was localized (`134-7_scan045.tex` L12). One hallucinated word (`134-7_scan047.tex` L43 `\deleted{expected}`) over solid black pen scribble was replaced by `\illegible{checked: ...}`.
   - **11 items remain `\illegible{checked: ...}`** where solid black pen obliteration, dense overwriting, or combined `x` + pen strikes genuinely destroy the underlying glyphs:
     - `EXTRA-VI-C119061` (`134-7_scan045.tex` L12): smudged mark beneath `x`, possibly a comma (pre-existing checked item, localized FR/EN).
     - `EXTRA-VI-C119085` (`134-7_scan046.tex` L30): 1 blackened letter between `Mittag` and `-Leffler`.
     - `EXTRA-VI-C119097` (`134-7_scan047.tex` L28): 1 blackened character between `$L$` and `$_{pt}(X_*)$`.
     - `EXTRA-VI-C119099` (`134-7_scan047.tex` L38): 1 blackened letter after `here,`.
     - `EXTRA-VI-C119102` (`134-7_scan047.tex` L43): 1 blackened inserted word after `I` (base `\deleted{expected}` was ungrounded).
     - `EXTRA-VI-C119103` (`134-7_scan047.tex` L43): 1 blackened letter after `should demand`.
     - `EXTRA-VI-C119117` (`134-7_scan048.tex` L26): 1 typed letter completely covered by bold handwritten `h` in `had`.
     - `EXTRA-VI-C119135` (`134-7_scan049.tex` L39): 1 blackened word at end of line after `for`.
     - `EXTRA-VI-C119150` (`134-7_scan050.tex` L37): 1 blackened mark between `perspective` and `-`.
     - `EXTRA-VI-C119151` (`134-7_scan050.tex` L42): 1 blackened handwritten word before `\deleted{which}`.
     - `EXTRA-VI-C119170` (`134-7_scan052.tex` L31): 1 letter struck by `x` and heavy pen Z-stroke between `vector-bundle,` and `hence` (no trace of `t`).
   - **2 items carry `confidence = medium`:**
     - `EXTRA-VI-C119082` (`134-7_scan046.tex` L25): `quasi\overtyped{o}{c}oherent` (closed round bowl of `o` with partial central ink fill beneath `c`).
     - `EXTRA-VI-C119115` (`134-7_scan048.tex` L23): `\overtyped{Th}{\handwritten{wh}}at` (handwritten `wh` over `Th` from `That`, partially obscured by pen stems).
