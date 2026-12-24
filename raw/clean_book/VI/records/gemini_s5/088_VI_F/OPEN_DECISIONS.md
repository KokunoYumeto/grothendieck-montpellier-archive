# Open Decisions — Task `088_VI_F` (`134-4/24`–`35`)

All 12 pages in this packet (`134-4_scan024.tex` through `134-4_scan035.tex`, typescript pp. 111–122 of *Pursuing Stacks*) were read line by line on overlapping horizontal strips cut from the full-resolution scans, with tight enlarged closeups verified for every candidate discrepancy. Cases where conventions or genuine ink ambiguities required an explicit judgment are recorded below.

## 1. Typewriter shift-bounce ghosts (`T\handwritten{h}e` / `THe` vs genuine handwritten `h`)
- **Cases**: `134-4_scan024.tex` L15, L21 (`T\handwritten{h}e`); `134-4_scan029.tex` L25 (`THe`); also observed on `scan026` L19/L36, `scan027` L25, `scan028` L29/L36, `scan029` L44 (`Int(M)`), `scan035` L10 (`For`), L15, L31, L39, L47.
- **Options**: (a) Keep first-reading `T\handwritten{h}e` / `THe` markup; (b) normalize mechanical shift-bounce ghosts to plain typed `The` while reserving `\overtyped{H}{\handwritten{h}}` for genuine pen corrections over a typed capital `H`.
- **Decision**: (b). High-resolution closeups clearly distinguish mechanical typewriter bounce (a faint raised/lowered ribbon ghost around a normal typed lowercase `h`, with zero pen ink) from genuine handwritten `h` written in black ink over typed capital `H` (`134-4_scan029.tex` L33 `T\overtyped{H}{\handwritten{h}}e`, L39 `\overtyped{H}{\handwritten{h}}omotopy`, and `134-4_scan035.tex` L17 `T\overtyped{H}{\handwritten{h}}at`). Applied uniformly across all 12 pages.

## 2. Slashed `l` in `$F\!\not{l}(M)$`
- **Cases**: `134-4_scan024.tex` L41 (2×), L43; `134-4_scan026.tex` L35, L37; `134-4_scan029.tex` L29, L33; `134-4_scan032.tex` L22.
- **Options**: (a) Leave inconsistent base forms (`\mathrm{Fl}(M)` / `Fl(M)` omitting the slash alongside `F\!\not{l}(M)` on `scan025` and `$F\ell(M)$` on `scan027`); (b) restore the handwritten diagonal slash using `$F\!\not{l}(M)$` (matching `134-4_scan025.tex` L9, L10, L48) wherever the slash was dropped, while leaving `$F\ell(M)$` on `scan027` untouched since it already distinguishes the glyph.
- **Decision**: (b). On every single occurrence in `024`, `026`, `029`, and `032`, Grothendieck drew a bold diagonal pen slash through the `l` (to distinguish `l` from numeral `1`, which share a key on his typewriter).

## 3. Stet cancellation (`biffé par erreur` + dashed underline) on `134-4_scan034.tex` L46–47
- **Case**: `134-4_scan034.tex` L46 (`\deleted{of type Hom\handwritten{$_{3}$}  (a weak homotopy interval structure)}`) accompanied by L47 `\margin{biffé par erreur}` (EN: `\margin{crossed out by mistake}`).
- **Options**: (a) Keep bare `\deleted{...}` (omitting the dashed stet underline visible on the scan); (b) drop `\deleted{...}` and use `\dashuline{...}` alone (losing the horizontal strike line in full diplomatic mode); (c) encode `\deleted{\dashuline{...}}` so full mode records both the strike and the dashed stet underline.
- **Decision**: (c). Because `archive.sty` defines `\dashuline` but has no dedicated `\stet` macro, `\deleted{\dashuline{...}}` faithfully records both marks in full mode without inventing an undefined macro. **Editorial flag**: in `reading` mode `\deleted{...}` omits its argument, which suppresses a phrase Grothendieck explicitly restored via stet + marginal note; a future `archive.sty` `\stet` macro could restore it in reading mode.

## 4. Indeterminate overtype order on `134-4_scan034.tex` L18 (`of` vs `in`)
- **Case**: `134-4_scan034.tex` L18 (`\uline{final object} \unsure{of|in} \uline{the  category}`).
- **Ink evidence**: Closeup shows both `of` and `in` typed directly in the same two character cells, underlined continuously with `the category`. Both narrow strokes (`i` from `in`, `f` from `of`) strike dark while both wider letters (`o` from `of`, `n` from `in`) strike light, proving the contrast comes from typewriter impact area rather than typing order. Both readings ("final object of the category" and "final object in the category") are grammatical.
- **Decision**: Preserve `\unsure{of|in}` (do not fabricate an unprovable `\overtyped` direction) and extend `\uline{...}` to cover the continuously underlined span: `\uline{\unsure{of|in} the  category}`.

## 5. Margin note on `134-4_scan028.tex` L20 (`\overtyped{\unsure{correction}}{proof}`)
- **Case**: Diagonal handwritten margin note `* 3.4. See \S 52 for a ... of this rash statement!`.
- **Ink evidence**: Rotated level closeup confirms thick dark pen letters `proof` written directly over a lighter earlier word beginning with `c` and ending in `-on` (length and letterforms strongly match `correction`, though middle letters are heavily covered by `proof`).
- **Decision**: Encode `\overtyped{\unsure{correction}}{proof}` (`confidence=medium`), resolving the base `\unsure{proof}` while remaining honest about the partially obscured underlying word.

## 6. Genuine unreadable deletions inspected on closeups and kept conservatively
- `134-4_scan024.tex` L51 (`\margin{*}`): small irregular ink blot near the right edge of the sheet; unclear whether a blotted asterisk or stray ink speck. Left unchanged.
- `134-4_scan026.tex` L22 (`\deleted{\unsure{Bx|Ex}}`): two typed characters below the baseline heavily scribbled in pen; left as `\unsure{Bx|Ex}` (`confidence=medium`).
- `134-4_scan026.tex` L41 (`\deleted{\illegible{checked: ...}}`): heavy pen scribble over both cancelled formula fragments; `=` is visible on the left and final `$M_h$` on the right, recorded in FR/EN `checked:` notes without guessing obscured tokens.
- `134-4_scan028.tex` L18 (`equivalently`): handwritten `alent` sits over heavily obscured typed letters; reading `equivalently` is completely certain, so left without noisy `\illegible` markup inside a clear word.
- `134-4_scan028.tex` L21 (`\xout{$C_{\unsure{21|12}}$}`): three columns of two-row `x`-outs over `C` and a two-digit subscript ending in `1`; kept `\unsure{21|12}` (`confidence=medium`).
- `134-4_scan028.tex` L32 (`\xout{xxx}`), `134-4_scan034.tex` L45 (`\xout{xx}`), `134-4_scan035.tex` L25 (`\xout{xx}`): all three short `x`-out spans were inspected on enlarged closeups and found genuinely unreadable underneath the `x`-outs (plus pen strokes on `035` L25); left unchanged rather than guessing.
- `134-4_scan029.tex` L43 (`\overtyped{\unsure{can}}{\handwritten{may}}`): handwritten `may` is written directly over a single 3-letter typed word (probably `can`), with no separate typed `may`; kept `\unsure{can}` (`confidence=medium`).
- `134-4_scan030.tex` L6, L38; `134-4_scan033.tex` L26; `134-4_scan035.tex` L25: heavily blotted/obscured single symbols or cancelled interlinear word encoded with explicit FR/EN `\illegible{checked: ...}` descriptions.
- `134-4_scan034.tex` L47 (`the`): first letter `t` sits over an unclear capital letter ghost; word `the` is uncontroversial, left plain without guessing the ghost.
- `134-4_scan035.tex` L37 (`\xout{and}`): typed `and` is plainly visible under the last three `x`-outs (refuting base `\deleted{\unsure{hence}}`); the preceding `x`-ed cell aligns with a double space after the comma and carries a short cancelled pen stroke (possibly an aborted handwritten `h`). Recorded conservatively as `\xout{and}` (`confidence=medium`).

## 7. Secondhand note corrected directly from primary ink
- `COMMON_ERRORS_SHEET.md` cited `134-4/28` L11 (`\unsure{comrresponding|corresponding}`) as `r` typed over `m`. Direct high-resolution closeup inspection shows two-legged `n` under `r`, encoded as `co\overtyped{n}{r}responding`.
