# Open Decisions — Task 124_VI_F (cote 134-7, scans 101–112)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan101.tex` to `134-7_scan112.tex`, *Pursuing Stacks* Part VI *Schematization*, typescript pp. 542–553, folios 100–111) were written by Grothendieck in English; the base `fr/` and `en/` files were byte-identical on all 12 pages (including the base marginal note `\margin{q.c.h. (circled)}` on `134-7_scan102.tex` L33).
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/` (preserving the base `\margin{q.c.h. (circled)}` on `134-7_scan102.tex` L33), placing French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` descriptions in English in both.
   - *Decision:* Applied option (a) across all 18 `\illegible{checked: ...}` tokens (17 `EXTRA` rows: `EXTRA-VI-C124007`, `EXTRA-VI-C124038`, `EXTRA-VI-C124039`, `EXTRA-VI-C124054` [2 tokens], `EXTRA-VI-C124057`, `EXTRA-VI-C124059`, `EXTRA-VI-C124071`, `EXTRA-VI-C124080`, `EXTRA-VI-C124084`, `EXTRA-VI-C124086`, `EXTRA-VI-C124095`, `EXTRA-VI-C124130`, `EXTRA-VI-C124139`, `EXTRA-VI-C124144`, `EXTRA-VI-C124152`, `EXTRA-VI-C124156`, `EXTRA-VI-C124157`).

2. **Half-space typed letter squeezes on the same baseline:**
   - *Case:* Seven words show a missing letter typed back into a half-space gap on the same baseline without overwriting another letter: `134-7_scan101.tex` L39 (`considered`, `e`), `134-7_scan103.tex` L14 (`makes`, `s`), `134-7_scan104.tex` L21 (`context`, `t`), `134-7_scan105.tex` L39 (`Spec(k)`, `(`), `134-7_scan106.tex` L13 (`time`, `i`), `134-7_scan107.tex` L27 (`maps`, `s`), and `134-7_scan110.tex` L20 (`components`, `n`).
   - *Decision:* Left as plain text rather than `\inserted[typed]{...}` or `\overtyped{...}{...}`, because each letter sits on the main line without an insertion mark and replaces no other character.

3. **Typewriter overtypes vs mechanical key bounce, heavy strikes, stray marks, and metadata/notation conventions:**
   - *Case:* Unmistakable overtypes with clear underlying letterforms (including lowered platen-roll mis-strikes encoded via math-wrapped `${}_o$`, `${}_n$`, `${}_h$` inside `\overtyped{...}{...}` and handwritten overwrites `\overtyped{old}{\handwritten{new}}`) were recorded in `EXTRA.tsv`, while the following were inspected on enlarged closeups and left untouched rather than fabricated:
     - Mechanical key-bounce shadows / dark strikes of the same letter: `134-7_scan101.tex` L9 (`have`, `clear`), `134-7_scan103.tex` L31 (`The`, faint shift ghost), `134-7_scan104.tex` L31 (`ca` smudge in `category`), L41 (`corean`), `134-7_scan105.tex` L23 (`transitive`), L34 (`applies`), L43 (`semisimplicial`), `134-7_scan106.tex` L24 (`Sym_k`, bounced lowercase `k` verified against `A^o=k` and capital `K`), L26 (`implies`), `134-7_scan110.tex` L7 (`feature`), `134-7_scan111.tex` L21 (filled `o` and stray dot under `i` in `co-Lie`), L31 (`and`), `134-7_scan112.tex` L42 (`co-semisimplicial`).
     - Stray ink flecks and non-textual marks: `134-7_scan102.tex` L40 (ink speck above `But`), `134-7_scan112.tex` L11 (stray downward pen curve below `o` in `cohomological`).
     - Typed `\oplus` constructed from `o` + `+` (`134-7_scan106.tex` L41, `k \oplus M`): kept as `\oplus`.
     - Handwritten solid filled bullet on `\Delta` (`134-7_scan112.tex` L8, `\handwritten{\Delta^{\bullet}}`): verified as solid filled ink dot matching base `\handwritten{\Delta^{\bullet}}`.
     - Overtyped digit inside metadata macro `\mspage{545}` (`134-7_scan104.tex` L5, `5` over `4`): kept clean as `\mspage{545}` (contrast `134-7_scan103.tex` L5 where base already carried `\mspage{54\overtyped{\illegible{1}}{4}}`, refined to `\mspage{54\overtyped{3}{\handwritten{4}}}` in `EXTRA-VI-C124027`).
     - Pen-cancelled word `\deleted{adjunction}` (`134-7_scan107.tex` L36): shows messy typed overstriking underneath the pen stroke (likely an aborted start such as `fonct...`/`formu...` replaced by `adjunction` before pen deletion); left as base `\deleted{adjunction}` rather than guessing obscured letters beneath a struck word.
     - Physical paper/scan edge clips: `134-7_scan107.tex` L27 (`semisimpl%` — a small rectangular marginal notch clips the `i` before line-break hyphenation on L28, base left verbatim) and `134-7_scan109.tex` L43 (`correspondin\illegible{checked: 1 lettre coupée au bord}` — final letter lost in the black right scan border, logged in `EXTRA-VI-C124130`).

4. **Settled `\illegible{checked: ...}` items and medium-confidence decodes (0 remaining `\unsure`):**
   - All 23 base `\unsure` tags were resolved on enlarged closeups (`0` remaining `\unsure`), and 8 of 14 base `\illegible` tags were decoded (`6` base `\illegible` spans settled as `\illegible{checked: ...}`, `0` bare `\illegible` remaining).
   - **18 `\illegible{checked: ...}` tokens across 17 `EXTRA` rows** record genuinely obliterated, covered, or physically clipped characters:
     - `EXTRA-VI-C124007` (`134-7_scan101.tex` L27): 1 character obliterated by heavy `x`-strike after `to` (not literal `x`).
     - `EXTRA-VI-C124038` (`134-7_scan103.tex` L27): 1 solid ink-blackened mistyped character between `l` and `v` in `involved`.
     - `EXTRA-VI-C124039` (`134-7_scan103.tex` L31): 1 obscured typed letter beneath cursive handwritten `l` in `latter`.
     - `EXTRA-VI-C124054` (`134-7_scan104.tex` L31, 2 tokens): 1 covered typed letter beneath handwritten `y` followed by 2 blackened `x`-struck letters after `categor`.
     - `EXTRA-VI-C124057` (`134-7_scan104.tex` L34): obscured typed letters beneath heavy handwritten `mpo` in `components`.
     - `EXTRA-VI-C124059` (`134-7_scan104.tex` L42): 1 obscured typed letter beneath bold handwritten `R` in `Rather`.
     - `EXTRA-VI-C124071` (`134-7_scan105.tex` L39): 1 heavily pen-blackened word inside interlinear insertion before `more general`.
     - `EXTRA-VI-C124080` (`134-7_scan106.tex` L24): 1 pen-blackened superscript mark above `k` on `\mathrm{Sym}` (not typed `\xout{*}`).
     - `EXTRA-VI-C124084` (`134-7_scan106.tex` L27): 1 obscured round typed letter beneath bold handwritten `w` in `we`.
     - `EXTRA-VI-C124086` (`134-7_scan106.tex` L33): 1 interlinear word obliterated by dense diagonal pen hatching above `the`.
     - `EXTRA-VI-C124095` (`134-7_scan107.tex` L28): 1 obscured typed letter beneath bold handwritten `o` in `Modules`.
     - `EXTRA-VI-C124130` (`134-7_scan109.tex` L43): 1 final letter lost at physical black right scan edge after `correspondin`.
     - `EXTRA-VI-C124139` (`134-7_scan110.tex` L12): 1 obscured overstruck character between `co-` and `s\overtyped{s}{e}misimplicial`.
     - `EXTRA-VI-C124144` (`134-7_scan110.tex` L45): 2 pen-scratched letters (second letter `w`, not `x`-cancelled `to`).
     - `EXTRA-VI-C124152` (`134-7_scan111.tex` L29): 1 character obscured by lowered `x`-strike immediately after `Module`.
     - `EXTRA-VI-C124156` (`134-7_scan111.tex` L39): 1 superscript sign after `Lie` obliterated by `x`-strike and ink blot.
     - `EXTRA-VI-C124157` (`134-7_scan111.tex` L40): 3 typed characters before `X_*/k` obliterated by `x`-strikes and pen hatching.
   - **3 items carry `confidence = medium`:**
     - `EXTRA-VI-C124028` (`134-7_scan103.tex` L7): `\xout{still re}` (dense `x`-cancellation before `reverting`; `still` and aborted `re` readable through strokes).
     - `EXTRA-VI-C124121` (`134-7_scan109.tex` L23): `\overtyped{to}{as}` (`t` ascender and crossbar clear beneath `a`, `o` loop partially merged with `s`).
     - `EXTRA-VI-C124140` (`134-7_scan110.tex` L28): `first-order` (`e` and `r` jammed on top of each other against the right margin stop).
