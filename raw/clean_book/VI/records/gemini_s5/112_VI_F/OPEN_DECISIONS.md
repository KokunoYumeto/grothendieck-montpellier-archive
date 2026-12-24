# Open Decisions — Task 112_VI_F (cote 134-6, scans 81–92)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan081.tex` to `134-6_scan092.tex`, *Pursuing Stacks* typescript pp. 398–409) were written by Grothendieck in English; the base `fr/` and `en/` files are byte-identical.
   - *Options:* (a) Keep identical English prose in both `fr/` and `en/`, placing French editorial `\illegible{checked: ...}` descriptions in `pages/fr/` and English equivalents in `pages/en/`; or (b) keep editorial descriptions in English in both.
   - *Decision:* Applied option (a) across all 22 `\illegible{checked: ...}` entries (`EXTRA-VI-C112009`, `EXTRA-VI-C112016`, `EXTRA-VI-C112017`, `EXTRA-VI-C112021`, `EXTRA-VI-C112026`, `EXTRA-VI-C112042`, `EXTRA-VI-C112047`, `EXTRA-VI-C112048`, `EXTRA-VI-C112063`, `EXTRA-VI-C112071`, `EXTRA-VI-C112074`, `EXTRA-VI-C112076`, `EXTRA-VI-C112080`, `EXTRA-VI-C112090`, `EXTRA-VI-C112104`, `EXTRA-VI-C112113`, `EXTRA-VI-C112130`, `EXTRA-VI-C112135`, `EXTRA-VI-C112140`, `EXTRA-VI-C112143`, `EXTRA-VI-C112154`, `EXTRA-VI-C112156`), maintaining exact 1:1 FR/EN parity outside `\illegible{checked: ...}`.

2. **Typewriter single-letter overtypes, carriage jitter, and mechanical key bounce:**
   - *Case:* Many typed cells show an unmistakable second character in the same cell (e.g. `\overtyped{W}{A}s` on scan 81 L9, `c\overtyped{k}{h}ecking` on scan 84 L12, `\overtyped{P}{\handwritten{A}}` five times on scan 86 L23–24, `\overtyped{W}{w}here` on scan 91 L25, `\overtyped{L}{l}atter` on scan 92 L16), whereas several `h`/`o` strokes show only a faint vertically shifted mechanical key-bounce shadow (`The` on scan 81 L36, scan 82 L45, scan 88 L13, scan 89 L44; `(k-Mod)` on scan 84 L38), and four words show minor sub-space carriage jitter split by OCR (`c anoni-`, `denot ed`, `confusi on` on scan 82; `e qually` on scan 85).
   - *Decision:* Recorded every visually verified overtype with `\overtyped{old}{new}`; removed false overtype markup on mechanical key-bounce shadows (`EXTRA-VI-C112022`, `EXTRA-VI-C112114`) without fabricating underlying letters; closed the four OCR false word-splits (`EXTRA-VI-C112013`, `EXTRA-VI-C112019`, `EXTRA-VI-C112020`, `EXTRA-VI-C112069`).

3. **False deletion reversal on `there` (`134-6_scan089.tex` L44, `EXTRA-VI-C112130`):**
   - *Case:* Base transcribed `The suggestion\deleted{xxx} \inserted{for a} proof given \deleted{t}here seem\handwritten{s} convincing`, treating the heavy pen stroke on `t` as a deletion yielding `here`.
   - *Decision:* Tight closeup inspection shows a heavy handwritten `t` written over a covered typed letter (not a strikethrough), matching the preceding clause (`of page 403 above`, referring back to the proof outline given *there*). Reversed to live `there` with `\overtyped{\illegible{checked: ...}}{\handwritten{t}}here` (`medium` confidence).

4. **Remaining ambiguities retained as `\unsure{...}` or `\illegible{checked: ...}`:**
   - **22 `\illegible{checked: ...}` items** (`scan081` L40; `scan082` L36, L37, L44, L56; `scan084` L7, L14, L17; `scan085` L22, L36; `scan086` L14, L15, L24; `scan087` L9, L42; `scan088` L13; `scan089` L44; `scan090` L20, L27, L35; `scan091` L39; `scan092` L9): underlying glyphs completely covered by thick pen overstrokes, solid ink blots, or dense `x`-overstrikes; marked `\illegible{checked: ...}` rather than guessing.
   - **4 `\unsure{...}` items** remain across the 12 pages:
     - `134-6_scan083.tex` L27 (`\overtyped{\unsure{some|more}}{\handwritten{many}}`, `EXTRA-VI-C112035`): four typed letters under handwritten `many`, favouring `some`.
     - `134-6_scan084.tex` L14 (`\xout{\unsure{s|e}}`, `EXTRA-VI-C112047`): single x-ed final letter after overwritten `pairi[ng]`.
     - `134-6_scan086.tex` L32 (`equivalen\unsure{ce}`, unchanged): final two letters physically clipped past the right edge of the scan.
     - `134-6_scan092.tex` L11 (`denote\overtyped{\unsure{s|e}}{d}`, `EXTRA-VI-C112159`): rounded barred typed glyph beneath `d`, either `s` or `e`.
