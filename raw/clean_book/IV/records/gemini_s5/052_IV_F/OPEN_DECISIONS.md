# Open Decisions and Conventions — Packet `052_IV_F`

This file records the editorial and palaeographic judgment calls applied across the 12 pages of packet `052_IV_F` (cote `70`, scans `24, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 36`).

## 1. Relocation of misattached insertion on `70_scan030.tex` (`EXTRA-IV-C052018`, `EXTRA-IV-C052019`)

- In the base transcription, line 43 contained `\inserted{\uline{pour $\unsure{5|i}$, $0\leq i\leq n+1$}}` as a standalone paragraph below equation `(6)`, and line 46 began `Par induction \unsure{(on va prouver}`.
- On the scan, the curved stroke beneath `sur $i$, $0\leq i\leq n+1$` is not an underline nor a left parenthesis `(` before `on va prouver`; it is a single continuous insertion hook carrying `sur $i$, $0\leq i\leq n+1$` down into line 46 right between `Par induction` and `on va prouver`.
- Decision: moved the insertion into line 46 (`Par induction \inserted{sur $i$, $0\leq i\leq n+1$,} on va prouver`, matching EN `By induction \inserted{on $i$, $0\leq i\leq n+1$,} we shall prove`), and replaced line 43 with a TeX comment (`% insertion moved to line 46 ...`) so that exact 1:1 line count with the base file and the blank-line paragraph break at line 44 are both preserved.

## 2. In-place handwritten overwrites encoded with `\overtyped{old}{new}`

Following `archive.sty`, in-place handwritten overwrites where both the underlying and overwriting ink are legible are transcribed with `\overtyped{old}{new}` (never `\over{}`) so reading mode keeps only `new` while full mode displays `\deleted{old}\inserted{new}`:

- `70_scan024.tex` L35 (`EXTRA-IV-C052006`): `=\overtyped{1}{z}`
- `70_scan024.tex` L37 (`EXTRA-IV-C052007`): `\overtyped{\Sigma}{(}`
- `70_scan024.tex` L47 (`EXTRA-IV-C052009`): `\overtyped{z}{x_0}`
- `70_scan025.tex` L5 (`EXTRA-IV-C052010`): `\overtyped{z}{x_0}`
- `70_scan025.tex` L8 (`EXTRA-IV-C052011`): `$\overtyped{D}{\delta}_0:$`
- `70_scan033.tex` L35 (`EXTRA-IV-C052037`): `=\overtyped{x_i}{0}`
- `70_scan035.tex` L6 (`EXTRA-IV-C052046`): `\lambda_1y\overtyped{+}{,}x+`
- `70_scan035.tex` L13 (`EXTRA-IV-C052047`): `\overtyped{\lambda_0-1}{\eta_0}`
- `70_scan035.tex` L58 (`EXTRA-IV-C052050`): `p\overtyped{\nmid}{\mid}n`
- `70_scan036.tex` L64 (`EXTRA-IV-C052059`): `$\overtyped{\delta}{\eta}_1\in k^*$`
- `70_scan036.tex` L68 (`EXTRA-IV-C052060`): `\overtyped{\unsure{non}}{$\ne$} identité,` (EN: `\overtyped{\unsure{not}}{$\ne$} identity,`). Note: the base reading `\unsure{\deleted{non}|$\ne$} identité` dropped the negation completely in reading mode; `\overtyped{\unsure{non}}{$\ne$}` restores `$\ne$ identité` in reading mode while preserving the underlying doubtful word in full mode.

## 3. Cursive `$k$` vs `$h$` across `70_scan030`–`70_scan032`

- On `70_scan030.tex` (L54, L63, L66; `EXTRA-IV-C052020`–`022`) and `70_scan031.tex` (L39, L48, L56; `EXTRA-IV-C052026`–`028`), the index letter has Grothendieck's angular cursive `$k$` hook (identical to `$\sigma_k$` in `(6)` and `$v_{i,k}$` on `70_scan031` L48), and the base transcription had mixed `$h$` and `$k$` within the same sum (`\sum_{0\leq h\leq i+1}v_{i,k}e_h`). All three sums on `70_scan031` L39/48/56 also start at `$1$` (vertical stroke, consistent with `$u_i=(u_{i,1},\ldots,u_{i,i+1})$` and `$e_1,\ldots,e_{n+1}$`), not `$0$`. These were corrected to `$k$` and lower limit `$1$`.
- On `70_scan031.tex` L40 (`1\leq h\leq i+1`) and `70_scan032.tex` (L12, L17, L21), the ink shows a rounded `$h$` uniformly across each formula without a mixed `$k$`, so `$h$` was left unchanged there.

## 4. Genuine ink ambiguities retained and illegible cancellations marked

- **Retained `\unsure{...}` where ink remains genuinely ambiguous**:
  - `70_scan024.tex` L21: `$x_{\unsure{i+2|i+3}}$` (blotted digit).
  - `70_scan024.tex` L28: `$a_{i\deleted{\unsure{j}}}^2$` and `$\unsure{a_j|x_j}$` (blotted/tightly written letters inside cancelled quadratic form).
  - `70_scan026.tex` L51 (`EXTRA-IV-C052016`, medium): `$\unsure{0|i}\leq j\leq i-1$` (wide open cup resembling `$0$` with a dot resting on the horizontal box rule above it; base had plain `$i$`).
  - `70_scan032.tex` L20 (`EXTRA-IV-C052031`, medium): `\text{\deleted{\unsure{si}}}` (struck dotted token resembles `si` rather than `+`, though heavy strike prevents certainty).
  - `70_scan036.tex` L18 (`EXTRA-IV-C052052`, medium): `\sigma_0^p\deleted{=\text{translation}}\ \inserted{\text{\unsure{au pl.|au pt.}}}` (horizontal strike crosses `=` as well; the final letter has an `l`-like loop matching `au pl.` / "at most", which fits the mathematical bound $\mathrm{ord}(\sigma_0^p)\leq p$, so `au pl.` is promoted to first alternative while keeping `au pt.` as second).
  - Other pre-existing genuine `\unsure{...}` marks across the 12 pages that did not warrant forced resolution after inspecting full-res strips were kept untouched.
- **Unreadable heavily cancelled ink marked with `\illegible{checked: ...}`** (French description in FR, English description in EN, zero raw `^`/`_`):
  - `70_scan031.tex` L17 (`EXTRA-IV-C052025`): `\deleted{\illegible{checked: un mot raturé}}` / `\deleted{\illegible{checked: one cancelled word}}`
  - `70_scan031.tex` L56 (`EXTRA-IV-C052028`, medium): `\deleted{\illegible{checked: rature}}` / `\deleted{\illegible{checked: cancellation}}`
  - `70_scan033.tex` L41 (`EXTRA-IV-C052038`, medium): `\deleted{\illegible{checked: un mot raturé}}` / `\deleted{\illegible{checked: one cancelled word}}`
  - `70_scan035.tex` L57 (`EXTRA-IV-C052049`): `\deleted{\illegible{checked: parenthèse raturée}}` / `\deleted{\illegible{checked: cancelled parenthetical}}`
  - `70_scan036.tex` L61 (`EXTRA-IV-C052058`): `\deleted{\illegible{checked: formule encadrée raturée}}` / `\deleted{\illegible{checked: cancelled boxed formula}}`

## 5. Grothendieck's own plain-ink slips

All 16 mathematical, index, or equation-numbering slips where the manuscript ink is plain (`READING_FLAGS.tsv`, all classified `his slip`: 13 `sure`, 3 `likely`) are kept faithful to the ink in both FR and EN transcriptions and are not silently emended. Noteworthy slips include:
- `70_scan024.tex` L48: `$e'_0-e'_1$` missing the factor `$2$` from `$H_0$`.
- `70_scan026.tex` L5 and L11: dotted `$\alpha_i$` twice in `$\sigma_0$` where `$\alpha_0$` is intended.
- `70_scan030.tex` L15 and `70_scan031.tex` L57: duplicate equation numbers `(1)` and `(10)`.
- `70_scan033.tex` L11: columns 5 to `$n+1$` of matrix `(16)` shifted upward by one row.
- `70_scan034.tex` L9 and L14: dropped `$(1-\lambda_i)\mu_i\Sigma_i$` term and expansion error in `$\sigma_i^2(x)$` (partly revisited on `70_scan036` L29).
- `70_scan036.tex` L15–L16: `$\alpha_0=1$`, `$\sigma_0=\mathrm{id}$` and `$\alpha_0\ne 1$` directly below L12 `$\alpha_0=0$`.

## 6. Codicological notes

- `70_scan026.tex`: scanned in landscape orientation (`2363 x 1685` px), right-side-up and legible without rotation.
- `70_scan027.tex`: verso of scan `26`, a reused mimeographed PCF leaflet dated `10 décembre 1977` (providing a terminus post quem for scan `26`). No transcription discrepancies found; page omitted from `out/pages/`.
- `70_scan029.tex`: cover leaf `(8 p)` / `$n$-quasi-polyèdres` / `(vieille rédaction)` introducing the 8-page draft beginning on `70_scan030.tex`.
