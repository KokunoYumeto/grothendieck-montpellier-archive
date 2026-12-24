# Open Decisions — Task 123_VI_F (cote 134-7, scans 89–100)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan089.tex` through `134-7_scan100.tex`, *Pursuing Stacks* typescript pp. 530–541) were written by Grothendieck in English; all 12 base files were byte-identical between `base_pages/fr/134-7/` and `base_pages/en/134-7/`.
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/`, placing French editorial `\illegible{checked: ...}` descriptions in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` descriptions in a single language in both.
   - *Decision:* Applied option (a) across all 20 `\illegible{checked: ...}` entries (French in `pages/fr/`, `EXTRA.tsv`, and `CHANGES_FR.tsv`; English in `pages/en/` and `CHANGES_EN.tsv`).

2. **Composite typewriter mathematical glyphs (`*`, `\otimes`, `\Gamma`):**
   - *Case:* Grothendieck's typewriter lacks dedicated `*`, `\otimes`, and `\Gamma` keys. He routinely constructs `*` by overstriking `x` and `-` (e.g., `(*)` on `134-7_scan094.tex` L17 and `134-7_scan099.tex` L11, subscripts `X_*`, `p_*`, `p^*` throughout scans `95`–`100`), constructs `\otimes` by overstriking `O` and `x` (`134-7_scan097.tex` L43), and constructs `\Gamma` in `A = \Gamma(S, ...)` (`134-7_scan099.tex` L19) by adding a pen top bar over a typed `I`.
   - *Decision:* Preserved these intentional composite notations as `*`, `\otimes`, and `\Gamma` without encoding them as typing errors (`\overtyped`). By contrast, purely pen-drawn symbols (`\handwritten{\underline{\Pi}}`, `\handwritten{\longrightarrow}`, `\handwritten{\hookrightarrow}`, `\handwritten{\to}`, `\handwritten{\mapsto}`, `\handwritten{\simeq}`, `\handwritten{\in}`, `\handwritten{\leqslant}`, `\handwritten{\geqslant}`, `\handwritten{>}`) were tagged consistently with `\handwritten{...}`.

3. **Typewriter overtypes vs mechanical key bounce, platen-shift ghosts, and ambiguous dark strikes:**
   - *Case:* Unmistakable overtypes with clear underlying letterforms were recorded with `\overtyped{old}{new}` (including handwritten overtypes `\overtyped{old}{\handwritten{new}}`), while the following inspected marks were left untouched rather than fabricated:
     - Platen-shift / basket-drop ghost impressions of the same letter: `134-7_scan089.tex` L7 (`Despite`, clipped stray marks above/below), `134-7_scan096.tex` L21 (`Our`, clipped stray marks above/below `u`) and L22 (`abelian`, lowered stray `i` below `b`), `134-7_scan099.tex` L41 (`One`, lowered ghost `n` beneath `n`), `134-7_scan100.tex` L29 (`The`, lowered ghost `h` beneath `h`), L30 and L32 (`Postnikov`, lowered ghost `o` beneath `o` right after Shift-`P`).
     - Tightly squeezed / margin-lock characters: `134-7_scan092.tex` L19 (`ingredient`, `g` squeezed in half-space overlapping `r`), `134-7_scan098.tex` L13 (`objec\handwritten{ts}`, handwritten `ts` reinforcing jammed margin-lock strokes), `134-7_scan099.tex` L21 (`structure.`, heavy ink period below `e` at right edge).
     - Double-struck hyphen touching neighboring letter: `134-7_scan100.tex` L9 (`V\overtyped{(}{-}bundles`, where the overtyped hyphen also lightly repeats across `b`).
     - Ambiguous heavy strikes or tiny specks with no identifiable distinct underlying letter: `134-7_scan090.tex` L7 (`sum`), L13 (`dwell`), L30 (`a`); `134-7_scan091.tex` L31 (`characterization`); `134-7_scan092.tex` L30 (`therefore`), L34 (`in`); `134-7_scan093.tex` L12 (`inclusions`), L37 (`Hot_o(k)`); `134-7_scan096.tex` L38 (`(compare`); `134-7_scan099.tex` L28 (`or`).
     - In `134-7_scan100.tex` L26, `The\xout{n}` is heavily inked under the `x` (possibly double-struck `x` over `n`); kept base `The\xout{n}` as consistent with the vertical side strokes and syntax.

4. **Settled `\illegible{checked: ...}` items and medium-confidence decodes (0 remaining `\unsure`):**
   - All **44 / 44** base `\unsure` tags were resolved on enlarged closeups (**0** remaining `\unsure`).
   - **20 items remain `\illegible{checked: ...}`** where dense ink blackening, heavy pen overwriting, or dense `x`-overstrikes genuinely obliterate the underlying characters:
     - `EXTRA-VI-C123012` (`134-7_scan089.tex` L15): Pen zigzag blacks out single mark after period, no typed x.
     - `EXTRA-VI-C123013` (`134-7_scan089.tex` L16): Four dense x-overstrikes plus pen stroke obliterate word before respect.
     - `EXTRA-VI-C123028` (`134-7_scan090.tex` L29): Three x-struck letters obscured by heavy ink, only middle i-dot shows.
     - `EXTRA-VI-C123035` (`134-7_scan090.tex` L40): Two heavily x-struck letters lack t ascender, underlying letters illegible.
     - `EXTRA-VI-C123072` (`134-7_scan093.tex` L9): Bold handwritten equals overwrites obscured typed character inside parentheses.
     - `EXTRA-VI-C123125` (`134-7_scan095.tex` L34): Three x-struck letters begin with s, not tau; middle obscured.
     - `EXTRA-VI-C123126` (`134-7_scan095.tex` L35): Single mark after category blackened out in pen ink, no x.
     - `EXTRA-VI-C123146` (`134-7_scan096.tex` L24): Handwritten u overwrites obscured typed letter in turns.
     - `EXTRA-VI-C123167` (`134-7_scan097.tex` L34): Handwritten u overwrites faint obscured typed character in modules.
     - `EXTRA-VI-C123169` (`134-7_scan097.tex` L37): Bold handwritten k overwrites obscured typed letter inside U_V(k).
     - `EXTRA-VI-C123174` (`134-7_scan098.tex` L24): Typed o overwrites short vertical typed letter in over.
     - `EXTRA-VI-C123184` (`134-7_scan098.tex` L36): Bold handwritten S overwrites obscured typed subscript under O.
     - `EXTRA-VI-C123189` (`134-7_scan099.tex` L8): Two x-struck and blackened cells precede k-module, not single k.
     - `EXTRA-VI-C123190` (`134-7_scan099.tex` L8): Single cell between such and that blackened in pen, no x.
     - `EXTRA-VI-C123195` (`134-7_scan099.tex` L12): Two heavily x-struck letters at line end are obscured by ink.
     - `EXTRA-VI-C123196` (`134-7_scan099.tex` L14): Two baseline cells above O_k obliterated by x-strikes and pen ink.
     - `EXTRA-VI-C123208` (`134-7_scan099.tex` L42): Single letter between i and e obliterated by pen scribble, no x.
     - `EXTRA-VI-C123209` (`134-7_scan099.tex` L42): Handwritten cursive e overwrites blackened typed letter in line-end we.
     - `EXTRA-VI-C123217` (`134-7_scan100.tex` L24): Handwritten w overwrites typed g; blackened x-struck letter after k.
     - `EXTRA-VI-C123224` (`134-7_scan100.tex` L37): Cell after neighbourhood obliterated by x-strike and pen blot.
   - **5 items carry `confidence = medium`:**
     - `EXTRA-VI-C123025` (`134-7_scan090.tex` L24): `applies` — Squeezed final s at margin lock with zero ascender, present tense.
     - `EXTRA-VI-C123124` (`134-7_scan095.tex` L34): `\xout{i}` — Dot visible above x before there with no t ascender.
     - `EXTRA-VI-C123152` (`134-7_scan096.tex` L37): `\xout{\handwritten{$^1$}}` — Handwritten superscript numeral 1 cancelled by raised typed x.
     - `EXTRA-VI-C123180` (`134-7_scan098.tex` L35): `\overtyped{N}{X} into` — Vertical side stems with open notches of capital N under X.
     - `EXTRA-VI-C123216` (`134-7_scan100.tex` L22): `\margin{\handwritten{.}}` — Small solid dark dot in left margin aligned with paragraph start.
