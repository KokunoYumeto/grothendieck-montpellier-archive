# Open Decisions — Packet `100_VI_F` (`134-5`, scans 69–80)

All editorial judgments and unresolved ambiguities encountered during line-by-line visual verification of `134-5_scan069.tex` through `134-5_scan080.tex` (manuscript pages 255–266 of *Pursuing Stacks*) are recorded below.

## 1. Editorial Conventions Applied Consistently

1. **Slanted top-left marginal note on `134-5_scan076.tex` (L5, L6, L10; `EXTRA-VI-C100059`–`061`)**
   - In the base transcription, a single slanted handwritten marginal note (rotated roughly 60 degrees in the top-left margin) was split across L5 (`\margin{...}`), a spurious standalone L6 (`\margin{\illegible{4}}`), and a spurious L10 token (`\handwritten{\unsure{\&}}`) caused by the lower end of the note colliding with typed body text.
   - Decision: consolidated the entire marginal note into L5; replaced L6 with a TeX comment (`% note marginale integree en ligne 5` in FR, `% marginal note merged into line 5` in EN) to preserve exact 1:1 line count without introducing a blank paragraph break; removed the spurious L10 `\handwritten{\unsure{\&}}`.
   - For the roughly five words in the middle of the note that physically overwrite the typed text at lines 6–10 and remain genuinely unreadable, used `\illegible{checked: env. 5 mots traversant le texte}` in FR and `\illegible{checked: about 5 words crossing typed text}` in EN (`medium` confidence on `EXTRA-VI-C100059`).

2. **Grothendieck's continuous insertion braces vs. parentheses (`134-5_scan072.tex` L30, `134-5_scan079.tex` L49)**
   - On `134-5_scan072.tex` L30 (`EXTRA-VI-C100031`), the base file read `\inserted{(modelizing}` with an unbalanced opening parenthesis; the left stroke is the upward curl of Grothendieck's handwritten insertion brace framing the typed insertion `modelizing`, corrected to `\inserted[typed]{modelizing}`.
   - On `134-5_scan079.tex` L49 (`EXTRA-VI-C100094`), the base file read `\inserted{(and ``\uline{canonical functor}'' from M to Hot).}`; the outer curved stroke is the insertion brace while `Hot` itself carries parentheses, corrected to `\inserted{and ``\uline{canonical functor}'' from M to (Hot).}`.

3. **Stet dots beneath struck-out `being` (`134-5_scan073.tex` L12; `EXTRA-VI-C100034`)**
   - Four deliberate ink dots sit directly below the struck-out typed word `being`, indicating a handwritten *stet* (cancellation of the deletion) while the sentence grammatically requires `being`.
   - Decision: transcribed faithfully as `\deleted{\dotuline{being}}` and logged in `READING_FLAGS.tsv` (`his slip`, `likely`).

4. **Plain-ink spelling, punctuation, and mechanical slips kept verbatim (25 rows in `READING_FLAGS.tsv`)**
   - Consistent with the transcription rules, plain-ink English/Frenchified spellings (`essential distinct`, `deve\overtyped{k}{l}opped`, `developping`, `developped`, `forshadowed`, `assuption`, `correspondance`, `did'nt`, `was'nt`, `independa\overtyped{t}{n}t`, `independant`, `dependance`, `unadequate`), plain-ink typing slips (`Taking into, account`, `trahsitivity`, `can be describes as`, `on M ),`, `IJt\overtyped{eh}{he}n`, `testnfunctors`, `w\overtyped{e}{\handwritten{he}}ther which among`), and the plain typed underscore on `$h_{\underline{W}_a}$` (`134-5_scan070.tex` L15, unlike surrounding `$h_{W_a}$`) are preserved faithfully in the transcription and logged as `his slip`.
   - On `134-5_scan080.tex` L61 (`EXTRA-VI-C100100`), the base transcription had silently normalized the slanted marginal note to `inadequate, cf. note`; restored the plain handwritten `unadequate, cf note` and flagged `unadequate` as `his slip`.

5. **Typewriter `x` cancellations over spaces and overtyping**
   - Literal trailing or inter-word `x` strokes that cancel whitespace inside `\xout{...}` runs (e.g., `scan073` L23, L39; `scan077` L39; `scan079` L53) were cleaned into standard `\xout{...}` text without retaining cancellation `x`s as text letters.
   - Clear typewriter overtypes and handwritten overwrites were encoded with `\overtyped{old}{new}` (never `\over{}`).
   - Purely mechanical typewriter vertical shifts (such as slightly raised `h` in `The`/`There` on `scan074` L7, L41; `scan077` L25; `scan078` L11) were left untouched as normal typed characters.

6. **FR/EN parity on English-written *Pursuing Stacks* pages**
   - All 12 pages are written in English; base FR and EN files were identical on 11/12 pages and differed only on `134-5_scan077.tex` L5 (`\margin{à la ligne}` in FR vs. `\margin{new line}` in EN, preserved untouched). Every ink fix was mirrored identically in both FR and EN (with language-appropriate checked `\illegible` wording on `scan076` L5 and comment wording on `scan076` L6).

## 2. Medium-Confidence Edits (9 of 100 EXTRA Rows)

| EXTRA ID | Page & Line | Change | Reason for `medium` confidence |
|---|---|---|---|
| `EXTRA-VI-C100001` | `134-5_scan069.tex` L15 | `\unsure{any one conv.?} p. 347 for \unsure{strong version}` -> `\unsure{comp. our cor.?\|comp. see cor. 2} p. 347 for stronger version` | `stronger version` is clear; the opening abbreviated words remain cursive and ambiguous between `comp. our cor.?` and `comp. see cor. 2`. |
| `EXTRA-VI-C100006` | `134-5_scan069.tex` L27 | `in M}\handwritten{)}` -> `in M}\handwritten{),}` | Short handwritten stroke below `)` at right margin reads as a comma, though tight against the edge. |
| `EXTRA-VI-C100010` | `134-5_scan069.tex` L42 | `\handwritten{]}it` -> `\overtyped{i}{\handwritten{I}}t` | Tall curved vertical stroke over typed `i` fits Grothendieck's continental capital `I` (matching the preceding added period), replacing an ungrammatical `]`, though the stroke is narrow. |
| `EXTRA-VI-C100013` | `134-5_scan070.tex` L13 | `\deleted{\unsure{xas}}` -> `\deleted{\xout{t}\overtyped{h}{a}s}` | Initial `t` under `x` and final `s` are clear; middle letter shows `h` ascender overwritten by `a`, though ink is dense. |
| `EXTRA-VI-C100024` | `134-5_scan071.tex` L35 | `p. 133\xout{7}.)` -> `p. 133\xout{\unsure{)\|?}}.)` | Cancelled glyph clearly lacks the flat top bar of `7` (unlike `77` on the same page), but the heavy `x` leaves `)` vs. `?` open. |
| `EXTRA-VI-C100058` | `134-5_scan075.tex` L40 | `\xout{Wx}` -> `\xout{W_{\unsure{o\|a}}}` | Second `x` sits on the subscript baseline cancelling a round subscript, but heavy ink leaves `o` vs. `a` ambiguous. |
| `EXTRA-VI-C100059` | `134-5_scan076.tex` L5 | Slanted margin note resolved and consolidated | `property`, `could call them`, and `équivalence'' with localizer $\underline{W}_0$` are clear; the middle ~5 words colliding with typed lines 6–10 remain unreadable (`\illegible{checked: ...}`). |
| `EXTRA-VI-C100066` | `134-5_scan076.tex` L50 | `moreover\unsure{,}` -> `moreover,` | Left edge of the typed comma is visible at the scan border (and fits syntax), though the right tail is slightly clipped. |
| `EXTRA-VI-C100086` | `134-5_scan078.tex` L30 | `development` -> `developme\overtyped{b}{n}t` | Tall left ascender and closed lower bowl under typed `n` indicate `b` (adjacent keyboard key), though slight overlap with `h` cannot be 100% excluded. |

## 3. Remaining Unresolved `\unsure` and `\illegible` Spots Left Open

These passages were inspected at high magnification and remain genuinely obscured or ambiguous in the scan; no guesses were forced:

- `134-5_scan069.tex`: L9 `\xout{\illegible{1}}`, L14 `\xout{\illegible{1}}`, L15 `\unsure{comp. our cor.?|comp. see cor. 2}`, L23 `\deleted{\illegible{1}}`, L32 `\xout{\illegible{1}}`.
- `134-5_scan071.tex`: L21 `\deleted{\illegible{1}}`, L35 `\xout{\unsure{)|?}}`.
- `134-5_scan072.tex`: L25 `\xout{\illegible{1}}`.
- `134-5_scan073.tex`: L11 `\handwritten{\unsure{--}} \overtyped{O}{\unsure{o}}ne` (handwritten dash and ink over `O` remain genuinely ambiguous), L41 `\xout{\illegible{1}}`.
- `134-5_scan075.tex`: L40 `\xout{W_{\unsure{o|a}}}`.
- `134-5_scan076.tex`: L5 `\illegible{checked: env. 5 mots traversant le texte}` (EN: `\illegible{checked: about 5 words crossing typed text}`).
- `134-5_scan077.tex`: L35 `\inserted{\deleted{\illegible{1}}}` (blackened blot).
- `134-5_scan078.tex`: L26 `\uline{aspher\deleted{\illegible{1}}icity}` (solid blackened character between `aspher` and `icity`).
- `134-5_scan079.tex`: L35 `\deleted{M \to \illegible{1}\ \mathrm{Hot}_{\underline{W}}}`, L36 `\deleted{\illegible{3}}` (heavily blackened symbols beneath cancellation).
