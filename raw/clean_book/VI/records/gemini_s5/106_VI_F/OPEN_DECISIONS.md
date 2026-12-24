# Open Decisions — Task 106_VI_F (cote 134-6, scans 9–20)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan009.tex` through `134-6_scan020.tex`, *Pursuing Stacks* typescript pp. 327–338) were written by Grothendieck in English; the base `fr/` and `en/` files are byte-identical.
   - *Options:* (a) Keep identical diplomatic English text in both `fr/` and `en/`, placing French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave editorial notes in English in both.
   - *Decision:* Applied option (a) across all 5 `\illegible{checked: ...}` entries (`EXTRA-VI-C106016`, `EXTRA-VI-C106048`, `EXTRA-VI-C106062`, `EXTRA-VI-C106102`, `EXTRA-VI-C106104`), and replaced the pre-existing English checked note on `134-6_scan015.tex` L40 with the fully decoded reading `\xout{= n}` (`EXTRA-VI-C106069`).

2. **Typewriter shift-release key bounce (`H`/`h` and `o`):**
   - *Case:* Several typed capital+lowercase sequences show a vertically shifted duplicate of the same letter caused by slow Shift release (`Hotab` on scan 10 L18/L24/L34 and scan 14 L41; `The` on scan 10 L28, scan 11 L8, scan 19 L45; `There` on scan 11 L12, scan 15 L15, scan 19 L29; `More` on scan 10 L40; `Remark` on scan 14 L11).
   - *Decision:* Left clean single letters untouched for mechanical key-bounce shadows (and resolved `H\unsure{e|o}tab` on scan 14 L41 to `Hotab`), while resolving the pre-existing doubt mark `T\overtyped{h}{\unsure{H}}e` on scan 12 L14 to `T\overtyped{H}{h}e` where the shift-raised `H` was already recorded in base.

3. **Remaining ambiguities retained as `\unsure{a|b}` or `\illegible{checked: ...}`:**
   - Five completely obliterated single marks/letters remain `\illegible{checked: ...}` after tight closeup inspection: `134-6_scan010.tex` L36 (`EXTRA-VI-C106016`), `134-6_scan014.tex` L12 (`EXTRA-VI-C106048`), `134-6_scan015.tex` L22 (`EXTRA-VI-C106062`), `134-6_scan017.tex` L45 (`EXTRA-VI-C106102`), and `134-6_scan018.tex` L7 (`EXTRA-VI-C106104`).
   - Two genuine two-candidate underlying letters remain `\unsure{a|b}`: `134-6_scan012.tex` L27 (`s\overtyped{\unsure{e|a}}{\handwritten{q}}uare`, `EXTRA-VI-C106032`) and `134-6_scan017.tex` L22 (`\deleted{\unsure{e|c}}\handwritten{c}`, `EXTRA-VI-C106095`).
   - Three medium-confidence calls where ink is slightly obscured but favours one reading: `134-6_scan015.tex` L20 (`\handwritten{,}`, `EXTRA-VI-C106061`), `134-6_scan020.tex` L21 (`\uline{\overtyped{o}{C}hain complex}`, `EXTRA-VI-C106134`), and `134-6_scan020.tex` L38 (`while, \overtyped{wr}{\handwritten{wi}}th`, `EXTRA-VI-C106143`).
   - On `134-6_scan020.tex` L16 (`\uline{Remarks}. \deleted{1)}`), the final `s` of `Remarks` bears a small dark brown ink mark on its upper loop (possibly a partial touch or blot when `1)` was hatched out), but the letter and its underline remain intact; retained `\uline{Remarks}.` rather than claiming a deletion of `s`.
