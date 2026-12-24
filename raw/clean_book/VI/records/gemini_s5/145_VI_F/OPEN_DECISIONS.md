# Open Decisions — Task 145_VI_F (cote 157-3, scans 304–306, 317–321, 333, 335, 337, 339)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 handwritten pages of *Les Dérivateurs* (cote `157-3`: scans `304–306`, `317–321`, `333`, `335`, `337`, `339`; MS pp. `254–256`, `267–271`, annex pp. `4–7`; `409` lines total) were written by Grothendieck in French, with distinct English translations in `base_pages/en/157-3/`.
   - *Decision:* Applied all `86` scan-verified diplomatic corrections in `out/pages/fr/157-3/` and propagated all `85` English-affecting changes into `out/pages/en/157-3/` without modifying unchanged English lines and preserving exact 1:1 line counts (`53` modified lines in both `fr` and `en`), `$` parity, and brace balance. One French-only edit (`EXTRA-VI-C145040`, `scan319` L16 singular `W-asphérique,`) leaves the corresponding invariable English prose (`W-aspheric,`) unchanged. All settled `\illegible{checked: ...}` descriptions (`18` in `pages/fr/`, `17` in `pages/en/`, since `EXTRA-VI-C145076` FR `\overtyped{\illegible{checked: 1 lettre}}{d}ans $U'^\wedge$` maps cleanly to EN `in $U'^\wedge$`) use strictly French wording in `pages/fr/` and strictly English wording in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Resolved base `\illegible` passage (`EXTRA-VI-C145029`, `scan318` L8):* All three base `\illegible{checked: ...}` blocks after `cofibres $W$-homotopiques,` are cleanly legible in the scan as `qu'il me faudra bien écrire !` (EN: `which I will really have to write down!`).
   - *Substantive mathematical and prose misreadings (`EXTRA-VI-C145010`, `C145022`, `C145042`, `C145062`, `C145072`, `C145075`, `C145079`, `C145081`, `C145082`):*
     - On `scan305` L33, the final words before Corollary 1 read uncrossed flat cursive `on a ceci :` (introducing Cor. 1 on the next page), not `\deleted{\unsure{on}} \unsure{c'est-|ceci|ce qui}\unsure{=|-}`.
     - On `scan317` L34, base `donnent lieu aux implications` actually reads `donnent lieu aux indications` (dotted `i`, looped `d`, dotted `i`, with no `p`/`l`; logged as an authorial slip).
     - On `scan319` L25, base `diagr. cartésien` actually reads `diagr. cocartésien` (doubled `c-o-c`, matching `W-cocartésien` above).
     - On `scan333` L57, the bottom-edge verb after `peut-être $X$` clearly reads `voudra` (`v-o-u-d-r-a`, idiomatic French `voudra bien être`).
     - On `scan335` L31, base `(\deleted{\unsure{non}} propre)` misreads uncrossed `(donc propre)` (every cofibered functor is proper; the flat tail of `donc` was mistaken for a strikeout).
     - On `scan337` L10, base `\uline{dans} \unsure{de|des|du} ce diagramme` actually reads `$\varinjlim$ des ce diagramme` (`lim` with arrow beneath, matching `\varprojlim` on `scan305`, followed by authorial slip `des` before `ce`).
     - On `scan337` L22, base `page \unsure{153|W3} (prop. \unsure{10|W})` actually reads `page 103 (prop. 10)` (connected `10` in both `103` and `10`, confirmed by Proposition 10 appearing on MS p. `103` in `157-3_scan154.tex`).
     - On `scan339` L15–16, base `(sans \deleted{\unsure{préf.}}\unsure{rapport|rapports|préf.} / avec le préfaisceau / final e_{U''})` actually reads `(sous préf. / non le préfaisceau / final e_{U''})` (identifying $p'_!(e_{U'})=U'$ as a subpresheaf, not the final presheaf $e_{U''}$; the descender of `j` in `objet` above crosses `p` of `préf.`).
   - *False deletions and single-position overwrites (`EXTRA-VI-C145002`, `C145007`, `C145011`, `C145012`, `C145014`, `C145015`, `C145017`, `C145018`, `C145019`, `C145021`, `C145023`, `C145025`, `C145030`, `C145034`, `C145035`, `C145037`, `C145039`, `C145048`, `C145051`, `C145055`, `C145058`, `C145059`, `C145063`, `C145065`, `C145067`, `C145076`, `C145077`):*
     - Uncrossed words misread as deletions in base: `scan306` L30 (`résulteront de l'existence`, no duplicate `de`), `scan318` L8 (`\inserted{pour $(\mathrm{Cat},W)$}`, where the vertical line is the `f`-descender of `faudra` above), `scan319` L16 (`\overtyped{Z}{la} cofibre`, restoring the definite article `la`), `scan333` L49 and `scan335` L4 (`tot.`, where the horizontal line is the shared crossbar of the two `t`'s), `scan335` L4 (`substantiellement` as a single uncrossed word), `scan335` L15 (`de $\overtyped{\illegible{checked: 1 lettre}}{X}$`, uncrossed `de` and overwritten `X`), `scan337` L16 (`qu\overtyped{il}{e}`, uncrossed initial `q` with `l` crossed into `e`, preserving `que`).
     - Single-position overwrites replacing false deletion pairs: `scan304` L20 (`\overtyped{\varphi}{\varnothing}`), `scan305` L14 (`\overtyped{i}{\varepsilon}_3^*`), `scan306` L12 (`\overtyped{S}{X}`), L16 (`\overtyped{un}{le}` and `\overtyped{\varepsilon}{i}_*`), `scan317` L7 (`\overline{\overtyped{Z}{g}}`), L13 (`\overtyped{\alpha}{f}_i` and `\overtyped{\illegible{checked: 1 lettre}}{W}`), L28 (`\overtyped{\illegible{checked: 1 lettre}}{W}`), L46 (`7\overtyped{6}{7}`), `scan318` L6 (`\overtyped{cub}{diag}ramme`), `scan319` L8 (`X_{\overtyped{3}{2}}`), L10 (`\overtyped{\overline T}{T}'`), L16 (`\overtyped{\illegible{checked: 1 symbole}}{\lambda}`), `scan321` L2 (`\overtyped{270}{271}`), L8 (`\overtyped{\illegible{checked: 1 lettre}}{p}_0`), `scan333` L14 (`\overtyped{T}{X}`), L41 (`\overtyped{\mathscr D}{\Psi}`), `scan337` L10 (`\overtyped{b}{a})` and `\overtyped{\illegible{checked: 1 lettre}}{d}ans`).
   - *Diagram arrows, labels, and punctuation (`EXTRA-VI-C145004`, `C145036`, `C145044`, `C145047`, `C145052`, `C145066`, `C145083`):* Added `dash` on headless shafts (`scan305` L5 `X_1->S`, `scan319` L11 `Y_1->S'`, `scan320` L15 `i_2`, `scan339` L23 `p''=p'p` and `q''`), moved `p_2` to the left side of its vertical shaft (`scan321` L9), removed duplicate outer comma on `scan320` L49, and restored the closing comma after diagram `(\alpha)` on `scan335` L13.

3. **Minor pen self-corrections and unchanged base conventions intentionally left untouched:**
   - `157-3_scan304.tex` L13 (`\mathrm{Fib}_W` slight pen retrace on `F`), L20 (`i_!` slight hesitation on initial stroke before `!`).
   - `157-3_scan305.tex` L12 (`interpréter` slight pen hesitation on `nt`), L19 (`e` in `e\simeq\{3\}` slightly heavy loop).
   - `157-3_scan306.tex` L18 (smudged ink around `\colon` between `i_*` and `\mathrm{Ho}_W(\Psi)`), L27 & L30 (retraced `p` and blotted `\Psi`).
   - `157-3_scan317.tex` L20 (`Z_3` slightly retraced `Z`).
   - `157-3_scan319.tex` L16 (`$Y$` after `\ArchiveWord{$=$}{même}` slightly retraced).
   - `157-3_scan320.tex` L7 (small pen blot midway along top-left arrow `e->e`), L24 (`A` in `\mathrm{Asph}_W` retraced), L44 (`Factorisant` retraced `F`).
   - `157-3_scan335.tex` L22 & L25 (rotated slanted marginal notes verified verbatim against base), L31 (`opposée` slight retrace on `o`).
   - `157-3_scan337.tex` L16 (`l'` in `l'unique` and `1` in `1-connexe` slightly retraced; `\inserted{groupe des}` has compressed cursive `-oupe`).
   - `157-3_scan339.tex` L30 (rotated slanted margin note `pas encore démontré !` verified verbatim against base), L34 (`i.e.` slight initial hesitation stroke), L38 (filled-in cursive `a` vertex).

4. **Authorial slips preserved verbatim (`32` entries in `READING_FLAGS.tsv`, all `his slip`: `28` `sure`, `4` `likely`):**
   - *Prose, grammar, and mathematical variable slips:* `scan304` L20 (`Cet foncteur` before consonant); `scan305` L8 (`\varphi` for initial object after overwriting to `\varnothing` on p. 254), L18 (bidirectional arrow `1\leftrightarrow 3` in `\Psi^\sim`); `scan317` L34 (`indications` for `implications`); `scan318` L6 (`les faces ... W-cocartésiens`); `scan319` L12 (reversed arrow `Z_3\to Z_1`), L16 (singular `U,U' sont W-asphérique,`); `scan320` L34 (`Je dis que alors`); `scan333` L37 (`sss` for `ssi` and `lé groupe` for `le groupe`); `scan335` L33 (`B_\Pi` paired with endomorphism monoid `R`); `scan337` L10 (`des ce diagramme` for `de ce diagramme`); `scan339` L7 (stray `k` beneath `U'`), L27 (`W` without `\infty` subscript in `$i,p''$ sont dans $W$`).
   - *Missing arrowheads on diagrams and display maps:* `scan304` L5; `scan305` L5, L26; `scan306` L23; `scan317` L20; `scan319` L8, L9, L11, L13; `scan320` L15, L47, L48; `scan321` L9; `scan333` L23, L25; `scan335` L11, L18; `scan339` L7, L23.

5. **Doubt marks (`0` remaining `\unsure`, `18` FR / `17` EN settled `\illegible{checked: ...}`, `21` `medium`-confidence items):**
   - **Remaining `\unsure`:** `0` (`79 / 79` base `\unsure` tags and `3 / 3` base `\illegible` tags resolved or converted to settled `\illegible{checked: ...}` after high-resolution closeup inspection).
   - **Settled `\illegible{checked: ...}` items (`18` FR / `17` EN):**
     - `EXTRA-VI-C145009` (`157-3_scan305.tex` L33): `\deleted{\illegible{checked: 1 mot biffé}}` / `\deleted{\illegible{checked: 1 struck word}}`
     - `EXTRA-VI-C145016` (`157-3_scan317.tex` L7): `\deleted{\illegible{checked: 1 symbole biffé}}g` / `\deleted{\illegible{checked: 1 struck symbol}}g`
     - `EXTRA-VI-C145019` (`157-3_scan317.tex` L13): `\overtyped{\illegible{checked: 1 lettre}}{W}\text{-asph.}` / `\overtyped{\illegible{checked: 1 letter}}{W}\text{-aspheric}`
     - `EXTRA-VI-C145021` (`157-3_scan317.tex` L28): `\overtyped{\illegible{checked: 1 lettre}}{W}\text{-asph.}` / `\overtyped{\illegible{checked: 1 letter}}{W}\text{-aspheric}`
     - `EXTRA-VI-C145028` (`157-3_scan318.tex` L8): `relatif \deleted{\illegible{checked: 1 mot court biffé}} à` / `relative \deleted{\illegible{checked: 1 short struck word}} to`
     - `EXTRA-VI-C145037` (`157-3_scan319.tex` L16): `par $\overtyped{\illegible{checked: 1 symbole}}{\lambda}\in W$` / `by $\overtyped{\illegible{checked: 1 symbol}}{\lambda}\in W$`
     - `EXTRA-VI-C145038` (`157-3_scan319.tex` L16): `$U\deleted{\illegible{checked: 1 symbole biffé}}\in\mathrm{Asph}_W$` / `$U\deleted{\illegible{checked: 1 struck symbol}}\in\mathrm{Asph}_W$`
     - `EXTRA-VI-C145041` (`157-3_scan319.tex` L20): `\deleted{\illegible{checked: 1 symbole biffé}}` / `\deleted{\illegible{checked: 1 struck symbol}}`
     - `EXTRA-VI-C145049` (`157-3_scan321.tex` L4): `\inserted{\deleted{\illegible{checked: 1 mot biffé}}}` / `\inserted{\deleted{\illegible{checked: 1 struck word}}}`
     - `EXTRA-VI-C145051` (`157-3_scan321.tex` L8): `{\overtyped{\illegible{checked: 1 lettre}}{p}_0}` / `{\overtyped{\illegible{checked: 1 letter}}{p}_0}`
     - `EXTRA-VI-C145061` (`157-3_scan333.tex` L57): `\deleted{\illegible{checked: 1 mot biffé}}` / `\deleted{\illegible{checked: 1 struck word}}`
     - `EXTRA-VI-C145067` (`157-3_scan335.tex` L15): `de $\overtyped{\illegible{checked: 1 lettre}}{X}$` / `of $\overtyped{\illegible{checked: 1 letter}}{X}$`
     - `EXTRA-VI-C145068` (`157-3_scan335.tex` L15): `\deleted{\illegible{checked: 1 symbole biffé}}` / `\deleted{\illegible{checked: 1 struck symbol}}`
     - `EXTRA-VI-C145073` (`157-3_scan335.tex` L33): `Le foncteur \illegible{checked: 1 signe isolé}` / `The functor \illegible{checked: 1 isolated mark}`
     - `EXTRA-VI-C145076` (`157-3_scan337.tex` L10): `\overtyped{\illegible{checked: 1 lettre}}{d}ans $U'^\wedge$` / `in $U'^\wedge$`
     - `EXTRA-VI-C145078` (`157-3_scan337.tex` L16): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C145084` (`157-3_scan339.tex` L27): `qu'il \deleted{\illegible{checked: 1 mot court biffé}}` / `for it \deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C145086` (`157-3_scan339.tex` L27): `\inserted{$i''$ soit \illegible{checked: 1 abréviation indistincte} asph., i.e.}` / `\inserted{$i''$ be \illegible{checked: 1 indistinct abbreviation} aspheric, i.e.}`
   - **All `21` `medium`-confidence items:**
     - `EXTRA-VI-C145007` (`157-3_scan305.tex` L14): `\overtyped{i}{\varepsilon}_3^*`
     - `EXTRA-VI-C145008` (`157-3_scan305.tex` L33): `\deleted{plus précisé}`
     - `EXTRA-VI-C145010` (`157-3_scan305.tex` L33): `on a ceci :`
     - `EXTRA-VI-C145014` (`157-3_scan306.tex` L16): `\varepsilon_3^*\overtyped{\varepsilon}{i}_*`
     - `EXTRA-VI-C145018` (`157-3_scan317.tex` L13): `\overtyped{\alpha}{f}_i`
     - `EXTRA-VI-C145019` (`157-3_scan317.tex` L13): `\overtyped{\illegible{checked: 1 lettre}}{W}\text{-asph.}`
     - `EXTRA-VI-C145020` (`157-3_scan317.tex` L16): `\deleted{corolla}`
     - `EXTRA-VI-C145021` (`157-3_scan317.tex` L28): `\overtyped{\illegible{checked: 1 lettre}}{W}\text{-asph.}`
     - `EXTRA-VI-C145025` (`157-3_scan318.tex` L6): `\overtyped{cub}{diag}ramme`
     - `EXTRA-VI-C145034` (`157-3_scan319.tex` L8): `X_{\overtyped{3}{2}}`
     - `EXTRA-VI-C145035` (`157-3_scan319.tex` L10): `\overtyped{\overline T}{T}'`
     - `EXTRA-VI-C145037` (`157-3_scan319.tex` L16): `par $\overtyped{\illegible{checked: 1 symbole}}{\lambda}\in W$`
     - `EXTRA-VI-C145043` (`157-3_scan320.tex` L12): `\deleted{Si}`
     - `EXTRA-VI-C145056` (`157-3_scan333.tex` L37): `sss`
     - `EXTRA-VI-C145058` (`157-3_scan333.tex` L41): `$\overtyped{\mathscr D}{\Psi}={}$`
     - `EXTRA-VI-C145070` (`157-3_scan335.tex` L31): `\deleted{dont}`
     - `EXTRA-VI-C145073` (`157-3_scan335.tex` L33): `Le foncteur \illegible{checked: 1 signe isolé}`
     - `EXTRA-VI-C145075` (`157-3_scan337.tex` L10): `$\varinjlim$ des ce`
     - `EXTRA-VI-C145077` (`157-3_scan337.tex` L16): `Il s'ensuit qu\overtyped{il}{e} ds`
     - `EXTRA-VI-C145081` (`157-3_scan339.tex` L15): `\text{dans }U''^\wedge\ \text{(sous préf.}`
     - `EXTRA-VI-C145082` (`157-3_scan339.tex` L16): `\text{non le préfaisceau}`
