# Open Decisions — Task 115_VI_F (cotes 134-6 scans 117–125 and 134-7 scans 2–4)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan117.tex`–`134-6_scan125.tex` and `134-7_scan002.tex`–`134-7_scan004.tex`, *Pursuing Stacks* typescript pp. 434–445) were written by Grothendieck in English; all 12 base `fr/` and `en/` files were byte-identical.
   - *Options:* (a) Keep Grothendieck's English verbatim in both `fr/` and `en/`, placing French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave editorial notes in English in both trees.
   - *Decision:* Applied option (a) across all 14 `\illegible{checked: ...}` entries (`EXTRA-VI-C115002`, `EXTRA-VI-C115009`, `EXTRA-VI-C115024`, `EXTRA-VI-C115025`, `EXTRA-VI-C115079`, `EXTRA-VI-C115083`, `EXTRA-VI-C115085`, `EXTRA-VI-C115094`, `EXTRA-VI-C115098`, `EXTRA-VI-C115103`, `EXTRA-VI-C115108`, `EXTRA-VI-C115110`, `EXTRA-VI-C115112`, `EXTRA-VI-C115114`), preserving exact 1:1 FR/EN correspondence.

2. **Vertical rust/tape stain across `134-7_scan002.tex` (MS p. 443):**
   - *Case:* A continuous vertical stain runs down the right column of `134-7_scan002.tex`, obscuring 1–4 characters per line across 19 `\unsure{...}` spans (`L11`, `L14`, `L29`, `L31`–`L39`, `L42`–`L45`, `L47`–`L48`) plus a right-edge blot covering `c` in `stru\unsure{c}` (`L29`) and the last two letters of `\xout{to ...}` (`L28`).
   - *Decision:* Resolved every non-stain `\unsure` on the page (`L15`, `L40`, `L46`) and decoded `to ` on `L28`, while retaining the stain-obscured `\unsure{...}` restorations as faithful codicological markers of physical occlusion rather than claiming clear ink where the stain is opaque.

3. **Typewriter overtypes versus mechanical key bounce and clogged ink:**
   - *Case:* Visually unmistakable typewriter overtypes (including repeated adjacent-letter transpositions such as `prob\overtyped{e}{l}\overtyped{l}{e}m`, `na\overtyped{e}{m}\overtyped{m}{e}ly`, `ins\overtyped{a}{t}\overtyped{t}{a}nce`, `diago\overtyped{a}{n}\overtyped{n}{a}l`, `s\overtyped{a}{m}\overtyped{m}{a}ll`, `fun\overtyped{a}{d}\overtyped{d}{a}mental`, `sch\overtyped{m}{e}\overtyped{e}{m}es`) were verified on enlarged closeups, whereas vertical mechanical `h`/`n` key bounce (`The` on `134-6_scan122` L36/L41, `Indeed` on `134-6_scan123` L9, `There` on `134-6_scan125` L39, `In` on `134-7_scan003` L17, `The` on `134-7_scan004` L32) and clogged `o` bowls (`tensor`, `Hom_k`, `only`) show no distinct underlying letter.
   - *Decision:* Recorded every visually certain overtype with `\overtyped{old}{new}`; skipped mechanical bounce, clogged ink, and ambiguous dark strikes (`formula` on `134-6_scan118` L18, `base` on `134-7_scan003` L30).

4. **Remaining two-candidate `\unsure{a|b}` marks:**
   - `134-6_scan118.tex` L39 (`\overtyped{\unsure{ass|ess}}{suf}ficiently`), `134-6_scan121.tex` L19 (`pres\xout{\unsure{c|e}}heaves`), and `134-6_scan122.tex` L19 (`powers\deleted{\xout{\unsure{;|,}}},`) remain explicit two-candidate `\unsure{a|b}` tags where tight closeups narrow the ink to two forms without allowing a single-letter claim.
