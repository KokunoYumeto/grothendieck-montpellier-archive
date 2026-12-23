# Phase C Book III Return — `012_III_F` (`144/17` .. `144/44`)

## Scope
Full line-by-line second reading against full-resolution scans of all **12 pages** in `ITEMS.tsv` (`144_scan017.tex`, `144_scan033.tex`..`144_scan040.tex`, `144_scan042.tex`..`144_scan044.tex`).

## Method
- Every scan was sliced into 4 overlapping horizontal strips and inspected visually strip-by-strip against every line of `base_pages/fr/144/`. Slanted margin notes (`144_scan038` L37, `144_scan039` L52) were rotated level before deciding.
- Every discrepancy, resolved `\unsure`, and verified correction was cropped to an enlarged tight closeup (`out/closeups/EXTRA-III-C012001.jpg` .. `EXTRA-III-C012031.jpg`, max 700 px on the longer side).
- Grothendieck's own slips (and the circular's `Carrefcur` typo on `144_scan044`) were preserved faithfully in the transcription and logged in `READING_FLAGS.tsv` (`his slip`).

## Summary Counts
- Pages read: **12 / 12** (`144_scan035.tex` and `144_scan044.tex` verified unchanged)
- Pages modified: **10** FR, **10** EN (exact 1:1 line counts preserved)
- `EXTRA.tsv` items: **31** (`27` high, `4` medium, `0` low)
- `READING_FLAGS.tsv` rows: **11** (all `his slip`)

## Key Corrections
- `144_scan017`: Removed spurious trailing period on L18 (`plongts(\overline{\mathbb Q},k)`) and translated `plongts` to `embeddings` in EN; logged Grothendieck's slip `R_X/\widehat\Gamma_{g,\nu}^+` (L9).
- `144_scan033`: Updated struck `\widetilde\tau'_{i+1}` (L3).
- `144_scan034`: Restored Grothendieck's actual ink matrix `\tau_0=\begin{pmatrix}-1&0\\-2&-1\end{pmatrix}` (L47, previously silently emended, now logged in `READING_FLAGS.tsv`); fixed `\overtyped{=}{\longrightarrow}` (L8), cancelled `\sigma_{\deleted{\infty}}` (L83), singular `Attention au signe!` / `Attention signe!` (L90, L115), and double underlines `\uuline{-}` (L115, L128).
- `144_scan036`: Restored live insertion `\varepsilon_1\sigma` above struck term (L10), resolved `\deleted{Z}\operatorname{Cent}(H)` (L16), fixed `la seconde` (L28, previously `la deuxième`), added `\uuline{\omega}` (L48), and fixed square brackets (L54).
- `144_scan037`: Fixed `(à suivre!)` (L75, previously `(à revoir!)`), rejected erroneous `premier` in favor of `\deleted{\illegible{checked: court mot biffé}}` (L44), and fixed `\inserted{$\sigma,$} $\rho_1$\deleted{, $\sigma$}` (L46, previously `$\Leftarrow$`).
- `144_scan038`: Resolved slanted margin `Ce cas se réduit à` (L37), `\deleted{\rho_0^{-2}}` (L43), `\deleted{\varepsilon}` (L22), and spurious dot/minus speck (L31).
- `144_scan039`: Fixed slanted margin `\deleted{syst.} types de` (L52, previously `expressions`) and `\uuline{\text{ext.}}` (L6).
- `144_scan040`: Fixed `(pour ...)` and `naturelle` (L48, previously `par` and `matricielle`), resolved `\rho_{\deleted{0}}^{-1}` (L26), and updated struck `\ell_0,\ell_1` (L44).
- `144_scan042`: Replaced English `\illegible` description on FR page with French (L4), resolved figure label `z_1` (L9), marked crossed-out word before `par passage` as `\deleted{\illegible{...}}` (L19), and restored `M_{11}^{an}\deleted{(\mathbb C)}_{\mathrm{conf}}` (L32).
- `144_scan043`: Resolved circled `4` (L47) and reordered `\unsure{on veut|on a}` (L36).
- `144_scan035` & `144_scan044`: Verified unchanged; logged slips on `035` L8 and `044` L32 (`Carrefcur` in printed circular dated Feb 1982).
