# Open Decisions — Task 131_VI_F (cotes 157-1 & 157-2: scans 157-1/241–245, 256–260, 271 & 157-2/2)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 pages in `131_VI_F` (*Les Dérivateurs*, spanning cotes `157-1` and `157-2`) are handwritten French manuscripts (or French archival cover sheets / letterhead).
   - *Decision:* Transcribed Grothendieck's exact diplomatic French in `out/pages/fr/157-1/` and propagated every substantive scan-verified correction faithfully into English in `out/pages/en/157-1/` (preserving existing English prose on unchanged lines and exact 1:1 line counts). One French-only authorial slip (`EXTRA-VI-C131058`: `topos` -> `topis` on `157-1_scan259.tex` L14, flagged as `his slip` for `topos`) leaves the English translation `expositions` unchanged (`70` `CHANGES_FR.tsv` rows vs. `69` `CHANGES_EN.tsv` rows). Two pages (`157-1_scan244.tex` and `157-2_scan002.tex`) required `0` edits after full visual verification and are accordingly omitted from `out/pages/` while recorded in `FULL_READ.tsv` and `CHECK_EVENTS.tsv`. All `14` settled `\illegible{checked: ...}` descriptions are in French in `pages/fr/` and English in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Systematic Greek-variable misreading $\xi,\eta$ as $\zeta,y$ across MS pp. 10–12 (`EXTRA-VI-C131033`, `C131034`, `C131039`, `C131043`–`C131046`, `C131048`–`C131053`, `C131056`–`C131057`, `C131059`–`C131061`, `C131064`–`C131065`):* `157-1_scan256` (MS p. `9`) explicitly displays all three Greek letters $\xi, \eta, \zeta$ side by side on L18: vertical curly $\xi$, arch-topped sweeping-tail $\eta$, and sharp top-barred $\zeta$. On the consecutive pages `157-1_scan257`–`259` (MS pp. `10–12`), base systematically misread Grothendieck's $\xi$ as $\zeta$ and his $\eta$ as $y$ (note `EXTRA-VI-C131039` on `scan257` L18 where Greek $\eta$ stands right beside cursive `y` in `type`, contrasting starkly). Restored $\xi$ and $\eta$ throughout all 3 pages (including `\overtyped{\eta}{\xi}_{\mathrm{ab}}` on `scan258` L37).
   - *False deletion of derived category $D$ (`EXTRA-VI-C131061`, `157-1_scan259.tex` L23):* Base read `\operatorname{Hom}_{\deleted{\unsure{D}}(k\text{-}M)}`, turning the derived category $D(k\text{-}\mathrm{Mod})$ into $k\text{-}\mathrm{Mod}$. The closeup proves capital `D` is completely clean and uncancelled on the left; the scratched character is a `\mathbb Z` (carried over by inertia from $D(\mathbb Z\text{-}\mathrm{Mod})$ above) overwritten by the opening parenthesis `(`, yielding `\operatorname{Hom}_{D\overtyped{\mathbb Z}{(}k\text{-}M)}(\xi_{\mathrm{ab}}\times M,N)`.
   - *Internal Hom in $\mathrm{HOT}$ vs. set-valued $\mathrm{Hot}$ (`EXTRA-VI-C131040`, `157-1_scan257.tex` L23):* Base read `\operatorname{Hom}_{\mathrm{Hot}}(S^1,-)` under `\Omega\operatorname{Homext}(M,N)`. The closeup shows all-uppercase subscript `HOT` and lowercase `h` overwritten on `H`, yielding `\operatorname{hom}_{\mathrm{HOT}}(S^1,-)` (the homotopy-type internal hom defined on p. `9`).
   - *Idiomatic misreading `en cheville` (`EXTRA-VI-C131047`, `157-1_scan258.tex` L24):* Base guessed `\unsure{droit fil}`. The closeup clearly shows singular `formule` followed by `en cheville` (`c-h-e-v-i-l-l-e`, tall `h`, dotted `i`, twin `l` strokes — French idiom *en cheville avec*, "hand in glove with").
   - *Spurious `double boucle` tags (`EXTRA-VI-C131008`, `C131012` on `157-1_scan242.tex` L52 & L74):* On L52, `0\rightrightarrows 1)` has a slightly retraced `1)` with no double loop; on L74, the stroke immediately after `B_G` is a cancelled closing square bracket `\deleted{]}` before `, ou 0\rightrightarrows 1 ]`.
   - *Other word, symbol, and deletion fixes:*
     - `EXTRA-VI-C131002` (`scan241` L7): single word `\overtyped{que}{par}`, not separate deleted `que` + `par`.
     - `EXTRA-VI-C131003` (`scan241` L10): `\deleted{est` (matching `est` directly below), not `reste`.
     - `EXTRA-VI-C131005` (`scan241` L14): single overwritten `localiseur` with stray margin specks, no separate `\deleted{loc}` or closing quotes.
     - `EXTRA-VI-C131006` (`scan242` L32): omitted `0-` restored (`et X 0-conn.,`).
     - `EXTRA-VI-C131013` (`scan242` L88): `N'est pas stable` (clear `p-a-s`), not `point`.
     - `EXTRA-VI-C131017` (`scan243` L20): single retraced `\uline{ps-filtrante}`, no separate `\deleted{ps-filtratif}`.
     - `EXTRA-VI-C131018` (`scan243` L21): `avec G\ne 1` inside oval, not unaccented `ou G\ne 1`.
     - `EXTRA-VI-C131021` (`scan243` L27): `\deleted{des autres}` before `des cinq autres classes`, not `classe autre`.
     - `EXTRA-VI-C131035` (`scan257` L14): `\deleted{Ça gagne}` (open `C`, `a`, twin `g` descenders), not `On gagne`.
     - `EXTRA-VI-C131055` (`scan258` L49): `\operatorname{homext}(M,N)\simeq\tau_{\leq 0}\bigl(\mathbb R\operatorname{Hom}_k(M,N)\bigr),` (wavy `\simeq`, not `=`).
     - `EXTRA-VI-C131058` (`scan259` L14): plain dotted `i` in `topis` (logged as `his slip` for `topos`).
     - `EXTRA-VI-C131068` (`scan260` L9): mirrored printout confirms wide round letter `O` in `PREDONT` matching `OUTPUT`/`FOR` (distinct from narrow digit `0` in `0000`), across all 32 verified printed lines.

3. **Minor pen self-corrections and layout strokes intentionally left untouched:**
   - `157-1_scan241.tex` L13 (`$S$` is plain capital `S` in ink, referring to the class of morphisms generated under §7.4 a), not a slip for `g`); L14 (`localiseur` has an overwritten initial cluster over an abandoned start, cleanly transcribed as `localiseur`).
   - `157-1_scan242.tex` L5 (retraced `8` in circled `98`), L21 (oval loop drawn around `X` in `X 0-connexe`), L28/L70 (double-stroked blackboard-bold simplex triangle kept as base `\triangle`), L42 (`X'\longrightarrow X` double prime-like strokes above arrow).
   - `157-1_scan243.tex` L27 (`0\rightrightarrows 1` slightly filled `0`; `les` vs `l'` on L16 of `scan257` verified as plain `les` + slanted `i`-dot of `iso.`), L58 (slight retracing on `l` in `loc.`).
   - `157-1_scan256.tex` L10/L18 (`Hom` vs `hom` with `h`/`H` retracing; `\zeta` on L18 overwritten over an illegible single start character), L15 (slight loop on `O` of `HOT`), L21/L36/L44 (fast `D`-like looped `\eta` verified consistent across the page), L44 (`\eta\times(\xi\times_{\mathbb D}M)` missing `\mathbb D` subscript on outer `\times`, harmless shorthand kept verbatim).
   - `157-1_scan257.tex` L9 (`\operatorname{Hom}(\mathrm{ex})(M,N)` shows `(ex)` in parentheses verbatim in ink; `h` overwritten on `H`), L10 (`((\xi\times\eta)\times M,N)` missing `\mathbb D` subscript, kept verbatim).
   - `157-1_scan258.tex` L38 (slightly thickened left bar on first `R` of `\mathbb R\operatorname{Hom}`), L46 (retraced initial `ex` in `existe-t-il`), L49 (boldly overwritten `\leq` in `\tau_{\leq 0}` and double-drawn opening `(`).
   - `157-1_scan271.tex` L9 (`f_*F` has a fast single dot/tick for `*`, kept as standard `f_*F` matching `f^*` above), L15 (`de` before `l'ouvert` has a retraced loop), L18 (`\varphi : K(f) \longrightarrow \mathbb\Delta_1` horizontal arrow stroke).
   - `157-2_scan002.tex` L3 (`localisation` has minor pen retracing on initial lowercase `l`, same height as medial `l`; faint mirror-image CNUSC printout show-through from verso dated `23 NOV 82` is bleed-through rather than recto content).

4. **Authorial slips preserved verbatim (`14` entries in `READING_FLAGS.tsv`, all `his slip`, `sure`):**
   - `157-1_scan242.tex` L48 & L88: `pseudofiltrante` (for `pseudocofiltrante`) and omitted preposition `de` in `ne dépend que $\mathrm{Ord}\,X$ ou de $\mathrm{Esp}(X)$`.
   - `157-1_scan243.tex` L14, L20, L60: three occurrences of `ps-filtrante` / `pseudo-filtrante` without `co-` prefix (corrected to `ps-cofiltrante` / `pseudo-cofiltrante` in the lower schema L39, L52, L56).
   - `157-1_scan245.tex` L9, L11, L16, L20: duplicate digit `1` straddling the down-arrow shaft in `\mathrm{PS}^{*}1\,1`, coslice `{}_{a\backslash}X` written for slice `X_{/a}` in the $\mathrm{PS}^*1$ annotation (contrast `scan242` L54), and missing `co-` in `(comp. conn. filtrantes)` and `(comp. conn. ps. filtrantes)`.
   - `157-1_scan258.tex` L31: omitted preposition `à` in `qui se réduisent :`.
   - `157-1_scan259.tex` L14, L23, L36 (x2): `topis` (with crisp dotted `i`, for `topos`), `\xi_{\mathrm{ab}}\times M` (shorthand for `\xi_{\mathrm{ab}}\overset{\mathbb L}{\otimes}_{\mathbb Z}M`), `\xi_{\mathrm{ab}}\times_{\mathbb D}M` (blending LHS and RHS of formula `(15)`), and omitted `ne` in `on devrait avoir de la coh. qu'en degré -1`.

5. **Remaining `\unsure` (`0`), settled `\illegible{checked: ...}` (`14`), and `medium`-confidence items (`11`):**
   - **Remaining `\unsure`:** `0` (`57 / 57` base `\unsure` tags resolved).
   - **Settled `\illegible{checked: ...}` items (`14`, bilingual FR / EN):**
     - `EXTRA-VI-C131007` (`157-1_scan242.tex` L44): `FR`: `\deleted{\text{\illegible{checked: 1 mot court biffé}}}` / `EN`: `\deleted{\text{\illegible{checked: 1 short struck word}}}`
     - `EXTRA-VI-C131008` (`157-1_scan242.tex` L52): `FR`: `\deleted{\text{\illegible{checked: 1 mot court biffé}}}` / `EN`: `\deleted{\text{\illegible{checked: 1 short struck word}}}`
     - `EXTRA-VI-C131009` (`157-1_scan242.tex` L52): `FR`: `\deleted{\text{\illegible{checked: 1 mot biffé}}}` / `EN`: `\deleted{\text{\illegible{checked: 1 struck word}}}`
     - `EXTRA-VI-C131011` (`157-1_scan242.tex` L71): `FR`: `\deleted{\text{\illegible{checked: 1 mot court biffé}}}` / `EN`: `\deleted{\text{\illegible{checked: 1 short struck word}}}`
     - `EXTRA-VI-C131014` (`157-1_scan242.tex` L121): `FR`: `\deleted{\illegible{checked: 3 essais de plume biffés}}` / `EN`: `\deleted{\illegible{checked: 3 struck pen trials}}`
     - `EXTRA-VI-C131015` (`157-1_scan242.tex` L132, two vertices): `FR`: `\text{\illegible{checked: 1 caractère}}` (x2) / `EN`: `\text{\illegible{checked: 1 character}}` (x2)
     - `EXTRA-VI-C131016` (`157-1_scan243.tex` L13): `FR`: `\deleted{\illegible{checked: 1 caractère biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck character}}`
     - `EXTRA-VI-C131019` (`157-1_scan243.tex` L21): `FR`: `\deleted{\text{\illegible{checked: 2 lignes biffées}}}` / `EN`: `\deleted{\text{\illegible{checked: 2 struck lines}}}`
     - `EXTRA-VI-C131023` (`157-1_scan245.tex` L10): `FR`: `\overtyped{\text{\illegible{checked: 1 mot}}}{\mathrm{PS}^{*}1'}` / `EN`: `\overtyped{\text{\illegible{checked: 1 word}}}{\mathrm{PS}^{*}1'}`
     - `EXTRA-VI-C131031` (`157-1_scan256.tex` L36): `FR`: `\deleted{\text{\illegible{checked: 1 symbole biffé}}}` / `EN`: `\deleted{\text{\illegible{checked: 1 struck symbol}}}`
     - `EXTRA-VI-C131038` (`157-1_scan257.tex` L16): `FR`: `\deleted{\illegible{checked: 1 mot court biffé}}` / `EN`: `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C131056` (`157-1_scan259.tex` L10): `FR`: `\deleted{\text{\illegible{checked: 1 expression biffée}}}` / `EN`: `\deleted{\text{\illegible{checked: 1 struck expression}}}`
     - `EXTRA-VI-C131065` (`157-1_scan259.tex` L36): `FR`: `\deleted{\illegible{checked: 1 mot court biffé}}` / `EN`: `\deleted{\illegible{checked: 1 short struck word}}`
   - **All `11` `medium`-confidence items:**
     - `EXTRA-VI-C131010` (`157-1_scan242.tex` L65): `\deleted{\text{et}}` (short struck word directly above rewritten `\uline{et}`)
     - `EXTRA-VI-C131012` (`157-1_scan242.tex` L74): `B_G\deleted{]},\ \text{ou}` (looped stroke canceling closing bracket `]` before `, ou`)
     - `EXTRA-VI-C131018` (`157-1_scan243.tex` L21): `\text{avec }G\ne 1` (fast flat script `a-v-e-c` inside oval)
     - `EXTRA-VI-C131021` (`157-1_scan243.tex` L27): `\deleted{des autres}` (middle strokes covered by horizontal strike, initial `d` and medial `t` match continuation)
     - `EXTRA-VI-C131023` (`157-1_scan245.tex` L10): `\overtyped{\text{\illegible{checked: 1 mot}}}{\mathrm{PS}^{*}1'}` (underlying word extending right of `1'` is overwritten and illegible)
     - `EXTRA-VI-C131024` (`157-1_scan245.tex` L38): `terminologie directe, sauf` (ink favors `directe,` with leftward `i`-dot, sharp `r`-valley, and trailing comma; semantically both `directe` and `décente` fit)
     - `EXTRA-VI-C131030` (`157-1_scan256.tex` L33): `à valeur dans les trois membres,` (`dans` is high-confidence; singular `valeur` vs. `valeurs` rests on flat trailing `r`)
     - `EXTRA-VI-C131035` (`157-1_scan257.tex` L14): `\deleted{Ça gagne}` (open `C`, `a`, twin `g` descenders under strike; `a` and final `e` partially obscured)
     - `EXTRA-VI-C131036` (`157-1_scan257.tex` L16): `de (1)` (curved opening `(` tightly tucked between `de` and slanted `1)`)
     - `EXTRA-VI-C131043` (`157-1_scan258.tex` L6): `\xi\in\deleted{\mathrm{Ob}}\mathrm{Hot}` (`\xi` is high-confidence; struck `Ob` has moderately dense slash/zigzag)
     - `EXTRA-VI-C131061` (`157-1_scan259.tex` L23): `\operatorname{Hom}_{D\overtyped{\mathbb Z}{(}k\text{-}M)}(\xi_{\mathrm{ab}}\times M,N)` (uncancelled `D` and curly `\xi_{\mathrm{ab}}` are high-confidence; underlying crossed letter beneath `(` is `Z` / `\mathbb Z`)
