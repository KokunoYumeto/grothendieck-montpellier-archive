# Open Decisions — Task 153_VI_F (cote 157-4, scans 342–343, 359–368)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 handwritten pages of *Les Dérivateurs* (cote `157-4`: scans `342–343`, `359–368`; MS pp. `66–67`, `83–92`; archive sheets `341–342`, `358–367`; `170` lines total) were written by Grothendieck in French, with distinct English translations in `base_pages/en/157-4/`.
   - *Decision:* Applied all `70` scan-verified diplomatic corrections in `out/pages/fr/157-4/` and propagated all `68` English-affecting edits into `out/pages/en/157-4/` without altering existing English prose on unchanged lines and preserving exact 1:1 line counts (`28` modified lines in both `fr` and `en`), `$` parity, and brace balance. Two French-only edits leave the corresponding English prose unchanged (`EXTRA-VI-C153012` `scan343` L38 `\overtyped{f}{s}aturé.`, where EN already reads `saturated.`; `EXTRA-VI-C153027` `scan362` L5 `ou encore`, where EN already reads `or again`). All `13` settled `\illegible{checked: ...}` descriptions in `pages/fr/` and `13` in `pages/en/` use strictly French editorial wording in `pages/fr/` and strictly English editorial wording in `pages/en/`. On `scan364` L5 (`EXTRA-VI-C153040`), Grothendieck's colloquial French margin note `Canulé` is kept verbatim in FR and translated as `Canceled` in EN (choosing the English option from base `\unsure{Canulé|Canceled}`).

2. **Major substantive corrections discovered on the scans:**
   - *False deletions from shared `t`-crossbars and uncrossed words (`EXTRA-VI-C153011`, `C153054`, `C153066`):* On `scan343` L38, base `\deleted{\unsure{du}} \unsure{moins|disons}` misread uncrossed cursive `du` followed by `moins` (with a tall initial stroke) as a struck `du` + `moins|disons`. On `scan365` L3, base `\deleted{tout} \unsure{entier},` misread the shared horizontal crossbar of the two `t`'s in `tout` as a cancellation stroke; the ink reads uncrossed `tout entier,`. On `scan367` L5, base `\deleted{\uline{toutes}}` inverted Grothendieck's underlined emphasis into a deletion by mistaking the shared crossbar of the two `t`'s in `toutes` for a cancellation bar; the ink reads `\uline{toutes}`.
   - *Single-slot overwrites replacing false side-by-side deletions (`EXTRA-VI-C153009`, `C153012`, `C153015`, `C153021`, `C153041`, `C153053`, `C153055`, `C153056`, `C153059`, `C153063`):* Verified single-position overwrites on `scan343` L11 (`$\overtyped{\mathrm{C}}{\mathrm{H}}\mathrm{olim}$`), `scan343` L38 (`\overtyped{f}{s}aturé.`), `scan359` L8 (`\overtyped{\illegible{checked: 1--2 chiffres}}{6}.` over tangled `5` or `10`), `scan360` L5 (`j'u\overtyped{f}{t}ilise`), `scan364` L5 (`d'\overtyped{R}{H}om.`, capital `H` over `R`), `scan364` L9 (`l\overtyped{a}{e}` before `` ``polyèdre'' ``, where slanted strokes to the left belong to `entre` in the lower-left margin note), `scan365` L3 (`\overtyped{cat}{sous}-catégorie` and `\overtyped{p}{d}ans`), `scan366` L5 (single uncrossed cursive `du`, no struck `de`), and `scan367` L3 (`J'\overtyped{e}{ai}` with a single capital `J`).
   - *Insertion placement, shorthand, punctuation, and prose corrections (`EXTRA-VI-C153016`, `C153017`, `C153020`, `C153026`, `C153027`, `C153040`, `C153046`, `C153047`, `C153061`, `C153064`, `C153067`):* On `scan359` L8, the underline on the struck heading stops before `$\mathrm{Loc}(10)$` (`\deleted{\uline{L'axiome de descente} $\mathrm{Loc}(10)$}`). On `scan359` L16, the insertion line under `plus général et plus faible,` drops down cleanly after `très voisin,` (not before it). On `scan359` L19, a crisp period ends Lemma 6.2 (`$\mathrm{Asph}_W\subset\mathrm{Asph}_{W'}$.`). On `scan362` L5, the comma after `$\mathrm{Loc}(5,7D_{W_{\omega}},10)$` is struck (`\deleted{,}`), and `ou encor` is standard cursive `ou encore`. On `scan364` L5, rotating the upper-left margin note upright shows `Canulé\inserted{(?)},` (interlinear `(?)` without `!`, above the comma). On `scan364` L7, the preposition at the right margin before `$\mathrm{Hot}_{\widetilde{\mathbb W}_\infty}$` reads `dans`, not `de`. On `scan364` L9, rotating the lower-left margin note upright shows Grothendieck's double-bar shorthand `\ArchiveWord{$=$}{même}` (not `\overline{\mathrm m}`), `\uuline{strict}`, `il y a ici`, `topologique`, and singular `combinatoire`. On `scan366` L5, `p.r` carries no trailing period before `à`. On `scan367` L5, the interlinear insertion above `le` begins with an apostrophe (`\inserted{'exact}`, without a second `l`). On `scan368` L3, the section heading reads `6.5.`, continuing `6.4.` and matching the author's own margin reference `commentaire 6.5 page 92` on `scan364`.

3. **Minor pen self-corrections and unchanged base conventions intentionally left untouched:**
   - `157-4_scan342.tex` L13 (`3bis` double-dotted `i`; small curve beneath `8bis).`), L19 (`i.e si` without trailing period; `$\mathrm{Loc}(6\mathrm a)$$*$` kept matching base math-mode parity).
   - `157-4_scan343.tex` L6 (`supplémentaire` minor initial retracing on `supp`), L9 (rotated margin note confirmed verbatim as `et peut-être, de plus, $\mathrm{Loc}(1\ \mathrm{ter})$ $W$ fortement saturé`).
   - `157-4_scan359.tex` L8 (`D_{W_\omega}` overlaps ascender of struck `L` in `Loc(10)` directly below), L16 (`prop 2.7.` lifted pen between `pro` and `p`), L19 (minor retracing on `sa` of `satisfaisant`).
   - `157-4_scan360.tex` L5 (`tout` minor initial retracing on `t`), L11 (`ensemble` retraced `en`; `f=pi` minor retracing on `p`), L14 (`qu'il` retraced `q`).
   - `157-4_scan361.tex` L5 (`(pour`, `par`, `x` minor pen thickening), L14 (`(Caractérisation de $\mathbb W_\infty$).` bold period), L17 (`Je` minor retracing on `J`).
   - `157-4_scan362.tex` L8 (`$W$-\uline{fibrations}` retraced left stem on `W`), L14 (`l'existence` minor retracing on `l'`).
   - `157-4_scan363.tex` L4 (`1` in `1 ter` thickened foot; stray upper speck above period after `$W^u$.`; `est` minor retracing).
   - `157-4_scan364.tex` L7 (`\margin{non, c'est un invariant plus fin\ldots}` verified upright: `plus` steps slightly around main-text `(` rather than being an insertion; `une` adjusted cleanly from `un`).
   - `157-4_scan365.tex` L5 (faint colon `:` before `(W,\mathrm{Fib}_W)`).
   - `157-4_scan366.tex` L5 (`équivaut` compressed at right edge of writing block; retraced shaft on single-headed arrow `Y'\longrightarrow Y.`).
   - `157-4_scan367.tex` L3 (`satisfont` minor retracing on `sa`; four dots before closing paren matching `\ldots.)`).
   - `157-4_scan368.tex` L3 (`strictement` retains `e` before line-end hyphen), L5 (`\margin{Mais peut-être quand même, -- la question reste ouverte.}` verified upright; minor retracing on `l'existence`, `correspondants`, `mais`, `combinatoirement`, `Donc`).

4. **Authorial slips preserved verbatim (`13` entries in `READING_FLAGS.tsv`, all `his slip`: `12` `sure`, `1` `likely`):**
   - `157-4_scan342.tex` L11 (`$\mathrm{Doc}(7D_{W_\omega})$` written for `$\mathrm{Loc}(7D_{W_\omega})$` in rotated upper-left margin note), L19 (masculine `muni` applied to `Cat` despite feminine `une catégorie`; period `.` ending interrogative sentence `cela implique-t-il ... ainsi).` and unreferenced asterisk on `$\mathrm{Loc}(6\mathrm a)$$*$`).
   - `157-4_scan343.tex` L26 (`X_2\arrow[ur,dash]` drawn without arrowhead), L38 (unmatched closing parenthesis in `p.149).`).
   - `157-4_scan360.tex` L5 (finite verb `supposons` written instead of participle `supposant` before `de prouver`; flat dash without arrowhead on `$f:X\to Y$`).
   - `157-4_scan362.tex` L11 (`\inserted{à l'exception de $D_{W_\omega}$ lui-même,}` writes axiom name `$D_{W_\omega}$` for localizer `$\mathbb W_\infty$`).
   - `157-4_scan364.tex` L5 (unclosed opening quote in `` l'invariant ``cohomologique principal ``; `$K(\mathbb Z(\pi_1))$` omits subscript `1` on Whitehead group `$K_1(\mathbb Z[\pi_1])$`, noted by the author himself in margin).
   - `157-4_scan366.tex` L5 (flat dash without arrowhead on `$f:X\to Y$`).
   - `157-4_scan367.tex` L3 (`ne va être d'un maigre usage.` omits `que` after `ne va être`), L5 (`est le \inserted{'exact}` leaves `e` of `le` uncrossed when inserting `'exact`).

5. **Doubt marks (`3` remaining `\unsure` in FR / `2` in EN; `13` FR / `13` EN settled `\illegible{checked: ...}`; `11` `medium`-confidence items):**
   - **Remaining `\unsure` tags (`3` in FR, `2` in EN — `64 / 67` FR and `65 / 67` EN base `\unsure` tags resolved or converted to settled `\illegible{checked: ...}`):**
     - `EXTRA-VI-C153005` (`157-4_scan343.tex` L6): FR `\inserted{\unsure{i.e.|ici}}` / EN `\inserted{\unsure{i.e.|here}}` — tiny (~45 px wide) cramped interlinear word directly above `prouver,` showing three minimal strokes and a high right dot; genuinely ambiguous between `i.e.` and `ici`.
     - `EXTRA-VI-C153010` (`157-4_scan343.tex` L17): FR `\deleted{\unsure{\int|f}},` / EN `\deleted{\unsure{\int|f}},` — tall vertical integral-like stroke beneath `diagramme` crossed by a second curved stroke; clearly rules out base `\text{Or}` (contrast `Or` on L38), while `\int` vs. `f` remains genuinely ambiguous.
     - `EXTRA-VI-C153019` (`157-4_scan359.tex` L16): FR `\inserted{rappelé \unsure{en|dans}}` / EN `\inserted{recalled in}` — cramped preposition immediately after `rappelé` collides with the descending `p`-stem of `p. 20.` directly above; genuinely ambiguous between `en` and `dans` in French (both translate identically to English `in`).
   - **Settled `\illegible{checked: ...}` items (`13` FR / `13` EN):**
     - `EXTRA-VI-C153006` (`157-4_scan343.tex` L6): `\deleted{\illegible{checked: 1--2 symboles biffés}}` / `\deleted{\illegible{checked: 1--2 struck symbols}}`
     - `EXTRA-VI-C153008` (`157-4_scan343.tex` L11): `\deleted{\illegible{checked: 1 mot biffé}}` / `\deleted{\illegible{checked: 1 struck word}}`
     - `EXTRA-VI-C153015` (`157-4_scan359.tex` L8): `\overtyped{\illegible{checked: 1--2 chiffres}}{6}.` / `\overtyped{\illegible{checked: 1--2 digits}}{6}.`
     - `EXTRA-VI-C153024` (`157-4_scan361.tex` L17): `\deleted{\illegible{checked: 1 lettre biffée}}` / `\deleted{\illegible{checked: 1 struck letter}}`
     - `EXTRA-VI-C153030` (`157-4_scan362.tex` L11): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C153032` (`157-4_scan362.tex` L11): `\deleted{\illegible{checked: 1 mot biffé}}` / `\deleted{\illegible{checked: 1 struck word}}`
     - `EXTRA-VI-C153033` (`157-4_scan362.tex` L11): `\illegible{checked: 1 mot court biffé}` / `\illegible{checked: 1 short struck word}`
     - `EXTRA-VI-C153036` (`157-4_scan363.tex` L4): `\deleted{\illegible{checked: 1--3 lettres biffées}}` / `\deleted{\illegible{checked: 1--3 struck letters}}`
     - `EXTRA-VI-C153042` (`157-4_scan364.tex` L7): `\deleted{espace \inserted{\illegible{checked: 1 mot court biffé}} triang}` / `\deleted{space \inserted{\illegible{checked: 1 short struck word}} triangulation}`
     - `EXTRA-VI-C153058` (`157-4_scan365.tex` L5): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C153062` (`157-4_scan366.tex` L5): `\deleted{\illegible{checked: 1 signe biffé}}` / `\deleted{\illegible{checked: 1 struck mark}}`
     - `EXTRA-VI-C153068` (`157-4_scan368.tex` L5): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C153070` (`157-4_scan368.tex` L5): `\illegible{checked: 1 mot biffé}` / `\illegible{checked: 1 struck word}`
   - **All `11` `medium`-confidence items:**
     - `EXTRA-VI-C153004` (`157-4_scan343.tex` L6): `\deleted{Pourtant}`
     - `EXTRA-VI-C153005` (`157-4_scan343.tex` L6): `\inserted{\unsure{i.e.|ici}}`
     - `EXTRA-VI-C153009` (`157-4_scan343.tex` L11): `$\overtyped{\mathrm{C}}{\mathrm{H}}\mathrm{olim}$`
     - `EXTRA-VI-C153010` (`157-4_scan343.tex` L17): `\deleted{\unsure{\int|f}},`
     - `EXTRA-VI-C153012` (`157-4_scan343.tex` L38): `\overtyped{f}{s}aturé.`
     - `EXTRA-VI-C153018` (`157-4_scan359.tex` L16): `\deleted{p. 12}`
     - `EXTRA-VI-C153019` (`157-4_scan359.tex` L16): `\inserted{rappelé \unsure{en|dans}}`
     - `EXTRA-VI-C153022` (`157-4_scan360.tex` L11): `\deleted{et}`
     - `EXTRA-VI-C153032` (`157-4_scan362.tex` L11): `\deleted{\illegible{checked: 1 mot biffé}}`
     - `EXTRA-VI-C153041` (`157-4_scan364.tex` L5): `d'\overtyped{R}{H}om.`
     - `EXTRA-VI-C153055` (`157-4_scan365.tex` L3): `\overtyped{cat}{sous}-catégorie`
