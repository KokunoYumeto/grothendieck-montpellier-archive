# Open Decisions (`152_VI_F`)

1. **`157-4_scan230.tex` L7 (`Posons \unsure{\S|$\xi$}`):**
   - *Case:* After `Posons`, a standalone vertical-plus-S-curved ink mark appears with no strikeout bar. It does not match Grothendieck's standard colon or his `\S` glyph on scan 232, and could be an aborted brace `{` or section-like flourish.
   - *Options:* Delete speculatively, force `\S` or `:` or `\xi`, or retain the existing doubt mark.
   - *Decision:* Retained `\unsure{\S|$\xi$}` unchanged in FR and EN because the glyph does not resolve unambiguously.

2. **`157-4_scan231.tex` L6 (`$W(1,2,3,\deleted{\unsure{5|4}},6,7,8)$`):**
   - *Case:* A heavy near-vertical cancellation slash runs straight through the spine of the struck numeral between `3,` and `,6`, leaving both `5` and `4` compatible with the remaining top tick and lower curve (the parenthetical on L8 excludes `(4)` while `5` is absent from the surviving list).
   - *Options:* Force `5` or `4` from context, replace with `\illegible`, or keep the narrow two-way doubt mark.
   - *Decision:* Retained `\deleted{\unsure{5|4}}` unchanged in FR and EN.

3. **`157-4_scan231.tex` L15 (`fondamental $W$ \unsure{à l'exc. de|à} $W(4)$.`):**
   - *Case:* Rotating the slanted left-margin note upright resolves `\deleted{et le cor.}`, `du carré cocartésien`, `utile` (ruling out the much longer `mis à contribution`), `seulement`, and `localiseur`, but the short token immediately after `fondamental W` collides directly with horizontal `i.e.` and `A^\wedge` from the main text (suggesting a cramped `sf` or `à` rather than full `à l'exc. de`, without clean separation).
   - *Options:* Force a speculative reading across the collision or keep the existing doubt mark.
   - *Decision:* Retained `\unsure{à l'exc. de|à}` unchanged in FR and EN.

4. **`157-4_scan232.tex` L16 (`transforme \unsure{flèches|éléments} à \unsure{fct adjoint|fonc. adjoints} en flèches`):**
   - *Case:* Rotating the slanted left-margin note upright clearly resolves `d'apparence` and `anodine`, but the two target expressions on line 9 of the margin note collide directly with the descender of `j_A` above and the struck `(8.4.2)` plus `ce qui` from the horizontal main text.
   - *Options:* Force readings across the ink overlap or retain both doubt marks.
   - *Decision:* Retained both `\unsure{...}` marks unchanged in FR and EN.

5. **`157-4_scan233.tex` L35 (FR-only edit `ait un objet final` -> `ait objet final`):**
   - *Case:* The rotated bottom-left margin note plainly reads `ait objet final` without `un` (matching `ayant objet final` on `157-4_scan232.tex` L16). Standard English already translates both as `has a final object` / `having a final object`.
   - *Options:* Introduce ungrammatical English `has final object` or keep `has a final object` unchanged while applying the FR-only fidelity edit.
   - *Decision:* Applied `ait objet final` in FR only (`CHANGES_FR.tsv` has 99 rows; `CHANGES_EN.tsv` has 98 rows).

6. **`157-4_scan235.tex` L20 (`\unsure{Réellement|Brutalement|Décidément},`) & L24 (`je \unsure{puis|peux}`):**
   - *Case:* On L20, the initial capital (`R` vs `B`/`D`) and two crowded middle ascenders before `-ement` remain genuinely ambiguous on enlarged inspection. On L24, the crisp vertical descender of `p` definitively rules out `vais` from base `\unsure{peux|puis|vais}`, while the compressed ending without a clear `i`-dot fits either `puis` or `peux`.
   - *Options:* Force single words or retain/narrow the doubt marks.
   - *Decision:* Retained `\unsure{Réellement|Brutalement|Décidément}` on L20 (FR and EN) and narrowed L24 to `\unsure{puis|peux}` in FR (rendering cleanly as `can` in EN without `\unsure`).

7. **Preserved base readings confirmed on closeups (`157-4_scan233` L32 `sous-\deleted{préfaisceau}`, `157-4_scan340` L12 `\mathrm{HOT}_W`, `157-4_scan341` L19 `\deleted{cela} l'implication`):**
   - *Case:* On `233` L32, a distinct horizontal strikeout line runs across `préfaisceau` (unlike `préfaisceau` on the line below), so `\deleted{préfaisceau}` is kept and flagged in `READING_FLAGS.tsv`. On `340` L12, the prederivator symbol shows capital `H`, small `O`, and serifed capital `T`, confirming `\mathrm{HOT}_W` (distinct from `\mathrm{Hot}_W` for the homotopy category on `232`). On `341` L19, the strikeout through `cela` leaves the tall `l` loop protruding just before `'` and `implication`, so `l'implication` is retained after `\deleted{cela}`.
   - *Decision:* Kept all three readings faithful without speculative changes.
