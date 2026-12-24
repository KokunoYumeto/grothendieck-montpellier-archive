# Open Decisions — Task 135_VI_F (cote 157-2, scans 160–162, 173–177, 188–191)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 pages of *Les Dérivateurs* (cote `157-2`) were handwritten by Grothendieck in French.
   - *Decision:* Transcribed Grothendieck's exact diplomatic French in `out/pages/fr/157-2/` and propagated every substantive scan-verified change faithfully into English in `out/pages/en/157-2/` (11 modified pages in both FR and EN; `157-2_scan191.tex` has 0 transcription changes and is omitted from `out/pages/`). Three French-only punctuation/preposition fixes (`EXTRA-VI-C135030` comma `coïncident, On`, `EXTRA-VI-C135043` `dans Der 4 bis` where EN already read `in Der 4 bis`, `EXTRA-VI-C135060` unclosed quote ` ``produit cartésien,`) leave the corresponding English prose unchanged (`70` `CHANGES_FR.tsv` rows vs. `67` `CHANGES_EN.tsv` rows). All 17 settled `\illegible{checked: ...}` items carry French descriptions in `pages/fr/` and English equivalents in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Sentence break across MS pp. 106–107 restored (`EXTRA-VI-C135018`, `157-2_scan161.tex` L17):* Base read `de tout, \deleted{\unsure{de}} \unsure{cela|sla}.`, ending the sentence before lowercase `de l'axiome pertinent d'associativité` on `scan162` L3. Enlarged closeup shows horizontally struck `de` plus a short struck word followed by unstruck `i.e.`, seamlessly bridging `scan161` L17 into `scan162` L3.
   - *Mathematical subscript error in diagram (`EXTRA-VI-C135067`, `157-2_scan190.tex` L8):* Base rendered the top-left pullback node as `\overline{S'}={}_{s'}\!\backslash S'`. The closeup confirms plain `${}_{s}\!\backslash S'` without a prime on `s`, matching the fiber product of `${}_{s}\!\backslash S \to S` along $S' \to S$.
   - *Decoded transition sentence before Corollary 3 (`EXTRA-VI-C135054`, `157-2_scan177.tex` L19):* Base guessed `\unsure{Donc à propos de ce|Donc à nouveau le}`. Closeup clearly reads `Donc énonçons le \deleted{C}` (acute `é`, cedilla `ç`, tall loop `le`, and horizontally struck capital `C` before starting `Corollaire 3` on the next line).
   - *Slanted margin note collision on `scan177` L10 (`EXTRA-VI-C135051`, `C135052`, `C135053`):* Rotating the slanted left margin note separates it from the colliding horizontal main-text words `propre` and `le foncteur`. The phantom `de ce` in `\unsure{de ce qui}` came directly from the horizontal `le` of `le foncteur`; the margin note reads `besoin de rien qui / ne soit déjà connu / ici. Cf th. 4, cor. [smudged digit]) p. 162`.
   - *False cancellations and phantom deletions (`EXTRA-VI-C135011` `scan161` L3; `C135027` `scan173` L7; `C135042` `scan176` L5; `C135058` `scan188` L5):* On `scan161` L3 only a single unstruck `ceux-ci` follows `quand` (no deleted `ceux`); on `scan173` L7 and `scan188` L5 the horizontal crossbar connecting both `t` stems of `tout` was mistaken for a strike-through; on `scan176` L5 `{p_X}_{!}(a_X)` has a single retraced `p` with no separate deleted `p`.
   - *Direct overwrites vs. separate deletions (`EXTRA-VI-C135001`, `C135005`, `C135008` on `scan160`; `C135031` on `scan173`; `C135041` on `scan176`; `C135066` on `scan189`):* Six base `\deleted{\unsure{...}}` pairs are actually single overwritten glyphs (`\overtyped{C}{\mathcal M}_{/S}`, `\overtyped{e}{C}(i_X)`, `\overtyped{C}{X}`, `\underline{\overtyped{\mathrm{Fib}}{\mathrm{Liss}}}\,S`, `\overtyped{X}{Y}/S`, `\overtyped{\xi}{X}'`).
   - *Preposition, word, and English translation corrections (`EXTRA-VI-C135014` `scan161` L7 `dans` for `sur`; `C135015` `scan161` L17 unquoted `identités`; `C135034` `scan174` L15 `\deleted{fonct}` -> EN `\deleted{function}` instead of mistranslated `functor`; `C135038` `scan175` L15 `\deleted{loc}` instead of `con`; `C135039` `scan175` L15, `C135043` `scan176` L7, `C135056` & `C135057` `scan177` L21 `dans` for `de`/`ds`; `C135065` `scan189` L24 `\deleted{dé}présentant`).*

3. **Minor pen self-corrections and ambiguous strokes intentionally left untouched:**
   - `157-2_scan160.tex` L6 (`(x, c)`, `c :`, and `s` slightly overwritten over earlier letters, e.g., `s` over `y`), L23 (heavily inked `1` in `1_{f(x)}` and `1_x`; slight `x -> f` overwrite in second `f(x)`).
   - `157-2_scan161.tex` L3 (small dense ink blot/aborted punctuation after `triviaux`), L5 (slight self-correction on `\beta_X` and `X` in RHS `\mathrm{Ch}(X)`).
   - `157-2_scan162.tex` L1 (`107` retraced `7`), L4 (`de celui` written rapidly as a tight ligature), L25 (`\in W` extended middle bar and vertical retracing on left stem of `W`), L28 (bold retraced `C` in `C(i_X)`).
   - `157-2_scan173.tex` L11 (small stray accent-like tick above `la` before `$W$-équivalence`).
   - `157-2_scan174.tex` L6 (`compatible` slightly retraced initial `c`), L15 (`qu'en` retraced `en`), L19 (fast compressed `-fs` ending on `relatifs`).
   - `157-2_scan175.tex` L2 (`l'` carries a thickened/cancelled `a` stroke from `la -> l'`), L6 (`W` in second `\mathrm{hot}_{W,S'}` compressed to a narrow V-like stroke).
   - `157-2_scan176.tex` L11 (`sur S` slight initial self-correction on `sur`), L25 (`au` initial `a` written over a short false-start stroke).
   - `157-2_scan177.tex` L21 (`X\times_S` dark retraced strokes).
   - `157-2_scan188.tex` L5 (`On` retraced initial `O`), L8 (`p_!` retraced `p`; `=` written directly over aborted `(` retained as `\deleted{(}=`; slight vertical hesitation before `hot(S)`), L23 (`Quand` bold retraced `Q`).
   - `157-2_scan189.tex` L13 (`Je` slight initial stroke), L22 (`et` slightly overwritten on false-start `d`/`de`).
   - `157-2_scan191.tex` L5 (`signifie` slightly retraced `s`), L9 (bold retraced `1` in `Théorème 1`), L22 (`relatifs` minor self-correction on `tif` and slightly elongated final period before new sentence on `scan192`).

4. **Authorial slips preserved verbatim (16 entries in `READING_FLAGS.tsv`, all `his slip`):**
   - `157-2_scan160.tex` L14, L23, L29: missing arrowhead on `f_X(x) \mathrel{\overset{c}{\rule{1.6em}{.4pt}}} s`; shorthand `1_x` for `1_{f(x)}` on both L23 and L29.
   - `157-2_scan161.tex` L17: `\mathrm{Ch}(T)` written instead of `\mathrm{Ch}(X)(T)`.
   - `157-2_scan173.tex` L11 & L13: nonstandard acute accent `rappélant` (for `rappelant`) and comma before capital `On` (`coïncident, On`).
   - `157-2_scan176.tex` L13 (3 slips): `Ceci peut dire` (for `veut dire`), `en $W$-équivalence` (for `$\mathbb D$-équivalence` on an arbitrary derivator $\mathbb D$), and `l'un des trois types` directly before four items `a)`–`d)`.
   - `157-2_scan177.tex` L8: `$W_S^d,W_S^{d'}$` (prime placed on `d'` instead of subscript `S'`).
   - `157-2_scan188.tex` L23: unclosed quotation mark `` ``produit cartésien,``.
   - `157-2_scan189.tex` L24 & L27: `\deleted{dé}présentant` (prefix `re-` omitted after striking `dé`) and stray asterisk on `\mathrm{hot}_{S',W^{*}}(\overtyped{\xi}{X}')`.
   - `157-2_scan191.tex` L5, L15, L18: `est un isom local,` (for `coisom local`), `$(W_S,W_S)$.` (prime omitted on first subscript `S`), and orphaned superscript `l` in `\mathrm{HOT}^{l}_W(S')` from an aborted `lc` (closeup confirmed clear white separation from the `f` descender of `foncteurs` above).

5. **Remaining `\unsure` (1 in FR, 0 in EN), settled `\illegible{checked: ...}` (17 total: 2 pre-existing + 15 new/updated), and `medium`-confidence items (8):**
   - **Remaining `\unsure` (1 in FR, 0 in EN):**
     - `EXTRA-VI-C135051` (`157-2_scan177.tex` L10): `FR`: `\unsure{la voir|le voir} pp. 168--169,` / `EN`: `see it pp. 168--169,` — slanted `l-a`/`l-e` is indistinguishable in fast script and `voir` collides with horizontal `propre`, while `pp. 168--169,` is legible and both gender choices translate to English `see it`.
   - **Pre-existing settled `\illegible{checked: ...}` verified and retained (2):**
     - `157-2_scan160.tex` L23: `\inserted{\illegible{checked: minuscule point et signe en T inversé au-dessus du texte biffé}}` / `\inserted{\illegible{checked: tiny dot and inverted-T mark above struck text}}`.
     - `157-2_scan188.tex` L11: `\mathrm{Hot}^{\illegible{checked: boucle surélevée en sens horaire à queue en bas à gauche}}` / `\mathrm{Hot}^{\illegible{checked: raised clockwise loop with down-left tail}}`.
   - **Newly settled `\illegible{checked: ...}` items (15):**
     - `EXTRA-VI-C135006` (`157-2_scan160.tex` L23): `3--4 caractères biffés` / `3--4 struck characters` (heavy diagonal cross-hatching after `c)`).
     - `EXTRA-VI-C135007` (`157-2_scan160.tex` L24): `1 caractère biffé` / `1 struck character` (single tightly scribbled glyph left of `(x,c)`).
     - `EXTRA-VI-C135014` (`157-2_scan161.tex` L7): `1 caractère biffé` / `1 struck character` (dense scribble before `$X(T)$`).
     - `EXTRA-VI-C135017` (`157-2_scan161.tex` L17): `1 caractère biffé` / `1 struck character` (tall curved letter left of `\alpha_X` crossed by slash).
     - `EXTRA-VI-C135018` (`157-2_scan161.tex` L17): `1 mot court biffé` / `1 short struck word` (short struck word after struck `de` before unstruck `i.e.`).
     - `EXTRA-VI-C135020` (`157-2_scan162.tex` L9): `2--3 caractères biffés` / `2--3 struck characters` (dense scribbled loops after `Ch`).
     - `EXTRA-VI-C135021` (`157-2_scan162.tex` L9): `2 mots courts biffés` / `2 short struck words` (base `\deleted{\illegible{2}}`, second struck word has tall `t`).
     - `EXTRA-VI-C135023` (`157-2_scan162.tex` L23): `1 caractère biffé` / `1 struck character` (vertically scribbled letter between `\circ` and `i_{C(X)}`).
     - `EXTRA-VI-C135024` (`157-2_scan162.tex` L27): `1--2 mots biffés` / `1--2 struck words` (solid horizontal bar under inserted `la`).
     - `EXTRA-VI-C135037` (`157-2_scan175.tex` L2): `1--2 caractères biffés` / `1--2 struck characters` (scribble at end of `Hot-fibrée`, could be `s` or `nt`).
     - `EXTRA-VI-C135044` (`157-2_scan176.tex` L11): `1 symbole biffé` / `1 struck symbol` (heavy X-hatching before `-équivalence`, likely `\mathbb D` rather than `W`).
     - `EXTRA-VI-C135049` (`157-2_scan177.tex` L2): `1 mot court biffé` / `1 short struck word` (solid horizontal bar under inserted `et`).
     - `EXTRA-VI-C135053` (`157-2_scan177.tex` L10): `1 chiffre taché` / `1 smudged digit` (wet-ink smear over corollary digit before `)` in `Cf th. 4, cor. [...] p. 162`).
     - `EXTRA-VI-C135059` (`157-2_scan188.tex` L5): `1 mot court biffé` / `1 short struck word` (overwritten `D`/`O` word `D'où`/`Où` obliterated by thick horizontal strike after `(`).
     - `EXTRA-VI-C135063` (`157-2_scan189.tex` L13): `1--2 mots biffés` / `1--2 struck words` (thick horizontal strike flattens left word before struck `les`).
   - **All 8 `medium`-confidence items:**
     - `EXTRA-VI-C135009` (`157-2_scan161.tex` L3): `n'ait pas seulement`
     - `EXTRA-VI-C135013` (`157-2_scan161.tex` L7): `composer des chemins`
     - `EXTRA-VI-C135022` (`157-2_scan162.tex` L12): `un\deleted{e application}`
     - `EXTRA-VI-C135029` (`157-2_scan173.tex` L11): `rappélant`
     - `EXTRA-VI-C135045` (`157-2_scan176.tex` L11): `\inserted{tout} changement`
     - `EXTRA-VI-C135051` (`157-2_scan177.tex` L10): `\unsure{la voir|le voir} pp. 168--169,`
     - `EXTRA-VI-C135053` (`157-2_scan177.tex` L10): `Cf th.~4, cor.~\illegible{checked: 1 chiffre taché}) p.~162`
     - `EXTRA-VI-C135065` (`157-2_scan189.tex` L24): `\deleted{dé}présentant`
