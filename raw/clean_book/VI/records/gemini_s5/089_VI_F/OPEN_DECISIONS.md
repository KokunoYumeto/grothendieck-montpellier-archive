# Open Decisions and Remaining Ambiguities (`089_VI_F`, cote `134-4`, scans 36--47)

## 1. Remaining open `\unsure{...}` readings kept after closeup inspection

1. **`134-4_scan040.tex`, line 16 (`EXTRA-VI-C089040`)**: `\overtyped{\unsure{su|bi}}{\handwritten{in}}\handwritten{j}ective`.
   - **Options**: underlying typed prefix `su` (from mistyped `sujective`, two x-height cells before retraced `j`) vs `bi` (`bijective`).
   - **Decision**: keep `\unsure{su|bi}` with `su` first (cells are x-height with no tall `b` ascender visible, matching the mathematical swap between surjective and injective on lines 16--17), while removing the base transcription's impossible 3-letter guess `sur`.

2. **`134-4_scan040.tex`, line 37 (`EXTRA-VI-C089049`)**: `$\overline{G} \handwritten{\to} \overtyped{\unsure{1G|1}}{\handwritten{G'}}$`.
   - **Options**: underlying `1G` vs `1` alone.
   - **Decision**: the first typed character is plainly `1` (with left-pointing top serif, not capital `I`), resolving the base text's `\unsure{I}`. A second obscured typed shape sits under the right side of handwritten `$G'$`, resembling `G`; kept as `\unsure{1G|1}` (`medium` confidence).

3. **`134-4_scan043.tex`, line 48 (unchanged from base)**: `\unsure{on|in}` in `homotopy structure \unsure{on|in} M`.
   - **Options**: `\overtyped{on}{in}` vs `\overtyped{in}{on}` vs retaining `\unsure{on|in}`.
   - **Decision**: tight closeup confirms both typed `o` and typed `i` occupy the first cell before `n`. Because mechanical typewriter strike darkness does not reliably establish strike order (narrow `i` naturally prints darker than `o`) and Grothendieck uses both `structure in M` (line 14) and `structure on M` (lines 37--38) on the same page, `\unsure{on|in}` is retained unchanged.

4. **`134-4_scan045.tex`, line 42 (`EXTRA-VI-C089098`)**: `\deleted{\xout{take for M \unsure{th|to} (M,W) the modelizer of all Kan com-}}`.
   - **Options**: `th` vs `to` in the two cancelled cells between `M` and `(M,W)`.
   - **Decision**: `t` is clear in the third cell; the fourth cell overlaps the `a` of the interlinear insertion above, leaving `h` vs `o` open. Kept `\unsure{th|to}` (`medium` confidence).

5. **`134-4_scan047.tex`, line 37 (`EXTRA-VI-C089121`)**: `\overtyped{\unsure{t|f}}{\handwritten{c}}an`.
   - **Options**: underlying `t` vs `f` under heavy handwritten `c`.
   - **Decision**: a tall vertical stem and top hook project above `c`, compatible with typed `t` or `f`; kept as `\unsure{t|f}` (`medium` confidence) to replace the unchecked `\illegible{1}`.

## 2. Checked indecipherable cancellations (`\illegible{checked: ...}`)

After enlarged closeup inspection, nine cancelled or overwritten spots remain genuinely illegible under heavy overwriting, typed `x`, or pen blotting and are recorded with `\illegible{checked: ...}` (French in `pages/fr/`, English in `pages/en/`):
- `134-4_scan039.tex` L23 (`EXTRA-VI-C089031`): single typed letter obscured beneath heavy handwritten `W`.
- `134-4_scan039.tex` L40 (`EXTRA-VI-C089034`): single character cell after `Q` under typed `x` and vertical pen stroke (not two-character `'s`).
- `134-4_scan040.tex` L33 (`EXTRA-VI-C089045`): single typed character after `general,` under `x` and pen slash.
- `134-4_scan041.tex` L15 (`EXTRA-VI-C089052`): lowered subscript after `q` under `x` and black pen blot (not `\ell`).
- `134-4_scan041.tex` L43 (`EXTRA-VI-C089062`): two x-ed and pen-struck characters at the abandoned start of the diagram (`probably Q(`, `medium` confidence).
- `134-4_scan044.tex` L24 (`EXTRA-VI-C089080`): round typed letter obscured beneath heavy handwritten `h`.
- `134-4_scan044.tex` L32 (`EXTRA-VI-C089081`): four typed letters under `x` and horizontal pen strike beneath the interlinear insertion.
- `134-4_scan045.tex` L15 (`EXTRA-VI-C089090`): heavily blotted word before `discussion` in the left marginal note `* 11.4.`.
- `134-4_scan046.tex` L19 (`EXTRA-VI-C089104`): two obscured x-ed signs immediately preceding struck `$\overline{W}_h$`.

Additionally, the previously checked mark on `134-4_scan043.tex` L45 (`\illegible{checked: upright with dark foot, possible canceled mark}`) was verified on a closeup and left untouched.

## 3. Editorial conventions applied consistently across the packet

- **English-written typescript mirroring**: Grothendieck typed *Pursuing Stacks* in English; every FR correction is mirrored verbatim into `pages/en/`, except on `134-4_scan042.tex` L17 (French marginal instruction `déployer` / English `spread out`) and the French/English descriptions inside newly checked `\illegible{checked: ...}` notes.
- **French Z-shaped paragraph break mark**: On `134-4_scan041.tex` L37--38, the base transcription misread Grothendieck's Z-shaped paragraph-break mark as underlines (`\uline{sums in M,}` and `\uline{reflection.}`) plus `$|$`. It is harmonized to match `134-4_scan044.tex` L26, removing the two false underlines and using `\handwritten{$\Vert$}` (`EXTRA-VI-C089060`, `EXTRA-VI-C089061`).
- **Spaces cancelled by typed `x`**: Where the base transcription wrote literal `x` for cancelled spaces inside `\xout{...}` (`134-4_scan045.tex` L7, L10, L42--43; `134-4_scan047.tex` L19), spaces are restored inside `\xout{...}` so the underlying words read faithfully without artificial `x` characters.
- **Typewriter shift-bounce (`The`, `One`)**: Mechanical shift-release bounce printing partial uppercase `H`/`N` over lowercase `h`/`n` (`134-4_scan038.tex` L6, L9; `134-4_scan042.tex` L36) is resolved to plain `One`/`The` rather than kept under `\unsure{...}`.
- **Author's plain-ink slips**: All 18 verified mathematical and typing slips (e.g., `u(f)` for `i(f)` on scan 39 L22, `of N` for `of M` on scan 44 L16, `R and L` for `R and W` on scan 41 L10, `u(\underline{h})` for `u(\underline{I})` on scan 47 L46, `convehient` on scan 43 L8) are kept verbatim in the transcription and recorded in `READING_FLAGS.tsv`.
