# Open Decisions — Task 130_VI_F (cote 157-1, scans 34–36, 67–71, 107, 109–111)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 pages of *Les Dérivateurs* (cote `157-1`) were handwritten by Grothendieck in French.
   - *Decision:* Transcribed Grothendieck's exact diplomatic French in `out/pages/fr/157-1/` and propagated every substantive scan-verified change faithfully into English in `out/pages/en/157-1/`. Six French-only orthography, abbreviation, or punctuation fixes (`EXTRA-VI-C130025` `l'une,`, `EXTRA-VI-C130041` `généralmt`, `EXTRA-VI-C130053` omitted `des`, `EXTRA-VI-C130072` `\overtyped{q}{e}ncore`, `EXTRA-VI-C130080` `sss`, `EXTRA-VI-C130092` haplography `On alors`) leave the corresponding English prose unchanged (`92` `CHANGES_FR.tsv` rows vs. `86` `CHANGES_EN.tsv` rows). All 6 settled `\illegible{checked: ...}` descriptions are in French in `pages/fr/` and English in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Blackened tautological superscript (`EXTRA-VI-C130027`, `157-1_scan067.tex` L31):* Base read the tautology `$\Phi(X^\circ) = \Phi(X^\circ)$`. The closeup shows Grothendieck filled in the RHS `^\circ` solid black in pen ink to cancel it, yielding `$\Phi(X^\circ) = \Phi(X^{\deleted{\circ}})$` (i.e., $\Phi(X^\circ) = \Phi(X)$).
   - *Erroneous double-headed arrow (`EXTRA-VI-C130043`, `157-1_scan069.tex` L28):* Base rendered `\Phi(f)` as `\leftrightarrow`. The closeup shows Grothendieck crossed out an accidental left arrowhead at $\Phi(X)$ with vertical pen strokes, leaving the single covariant rightward arrow `\arrow[rr,"{\Phi(f)}"]`.
   - *False cancellations and spurious underline (`EXTRA-VI-C130060`, `C130061`, `C130062` on `157-1_scan071.tex` L13; `C130091` on `157-1_scan111.tex` L26):* On `scan071` L13, the apparent underline under `lo` in `cohomo\uline{lo}giques` is the leftward descender tail of `g`; `qui \deleted{\unsure{est}}` is an uncancelled overwrite `qui \overtyped{soit}{est}` (restoring the required verb); and `par \deleted{\unsure{tout}}` is uncancelled `tout` with a long crossbar. On `scan111` L26, `\deleted{\unsure{en}} mais` is a single uncancelled `mais` with no preceding deletion.
   - *Margin-note collision producing a phantom word (`EXTRA-VI-C130018`, `157-1_scan035.tex` L25):* The base reading `On \unsure{la supposera|suppose}` resulted from the slanted margin word `les` crossing the space after `On`; the horizontal main line reads plainly `On suppose`.
   - *Word misreadings and page reference (`EXTRA-VI-C130009`, `C130054`, `C130069`):* `157-1_scan034.tex` L17 reads `contractile, donc` (not `alors`); `157-1_scan070.tex` L16 unambiguously reads `page 97,` (closed-loop `9` and European crossed `7`, not `47`); `157-1_scan107.tex` L34 interlinear insertion clearly reads `\inserted{donc}`.
   - *Prop. renumbering overwrites (`EXTRA-VI-C130079` on `scan110` L20, `C130084` on `scan111` L5):* Interlinear insertion of `Prop. 3` on p. `116` caused Grothendieck to overwrite `3 -> 4` on `scan110` L20 and `4 -> 5` on `scan111` L5, explaining why `Définition 3` at the bottom of `scan111` L43 still says `de la prop. 4` (logged as `his slip`).

3. **Minor pen self-corrections and ambiguous strokes intentionally left untouched:**
   - `157-1_scan034.tex` L3 (`Dér 4`, bold retraced `4`), L23 (`(resp f_!)`, retraced closing parenthesis).
   - `157-1_scan036.tex` L6 (`\mathcal M \in \text{Catégorie}`, dark retraced `\in`), L10/L26/L33 (`PREDER` repeated pen self-corrections on `P`/`R` over `D`/`E`), L23 (small stray or aborted colon/mark beneath final `r` of `foncteur`), L40 (`\mathbb D_{\mathcal M(I),\Sigma(I)}` slight `(` retracing under `\mathcal M`).
   - `157-1_scan067.tex` L14 (`{\Phi(X^\circ){}^{-}}`, retained dash mark right of closing parenthesis), L22 (`v_1` down-arrow heavily thickened over an earlier upward arrowhead, faithfully rendered by `very thick`), L46 (dark initial stroke on `W` in second `$W$-asph`).
   - `157-1_scan068.tex` L19 (`\Phi(Z)` slightly overwritten underlying letter inside `\Phi`), L25 (bold retraced `$o$`).
   - `157-1_scan111.tex` L36 (inner implication arrows from `a` heavily retraced/inked; base `tikzcd` geometry preserved).
   - Fast-script `de` vs. `dans` before `\mathrm{Diag}`/`Y` on `scan107`–`111` left untouched where indistinguishable; changed only on `scan068` L27 where `dans \Phi(T)` visibly contrasts with `de \Phi(T)` directly above it.

4. **Authorial slips preserved verbatim (14 entries in `READING_FLAGS.tsv`, all `his slip`):**
   - `157-1_scan034.tex` L17: `i.e. le foncteur` written before the adjunction morphism `$f_!f^* \to \mathrm{id}_{\mathbb D(J)}$` (likely `le morphisme d'adjonction`, matching L13).
   - `157-1_scan036.tex` L19: `les dérivateurs induits` on a page defining prederivators (`les prédérivateurs induits`).
   - `157-1_scan067.tex` L8: semicolon `v_0 ; y_0 \to y'_0,` instead of colon matching `v_1 : y'_1 \to y_1`.
   - `157-1_scan068.tex` L19 & L23: left-slice notation `${}_{z_0\backslash}\Phi(Z)$` written when invoking the L8 formula `$\Phi(X)_{/x^\circ} \simeq \Phi({}_{x\backslash}X)$` for `$q_Z : \Phi(Z) \to Z^\circ$`.
   - `157-1_scan070.tex` L26: `$f_*(M_X)_x$` written with subscript `x` instead of `y` matching `$H^\bullet_{\mathbb D}(X_y,M)$`.
   - `157-1_scan071.tex` L13 & L17: unamended elision `ce n'\deleted{est pas une} sont pas` (for `ce ne sont pas`) and mid-sentence period `sur $\Delta_1$. revient`.
   - `157-1_scan107.tex` L10 & L16: pullback written `$f^{\cdot}F$` with a dot/tick identical to `$H^{\cdot}$` instead of `$f^*F$` (contrast explicit `$f^*$` on L22).
   - `157-1_scan110.tex` L9: singular `changement` across line break paired with plural `lisses`.
   - `157-1_scan111.tex` L26, L32, L43: doubled `2` in `$a^{2}_2)$`, haplography `On alors le diagramme` (missing `a`), and unupdated reference `de la prop. 4` in `Définition 3` after renumbering Prop. 4 $\to$ 5 at L5.

5. **Remaining `\unsure` (1), settled `\illegible{checked: ...}` (6), and `medium`-confidence items (16):**
   - **Remaining `\unsure` (1):**
     - `EXTRA-VI-C130040` (`157-1_scan069.tex` L11): `FR`: `(Cela \unsure{en sera|aussi} $\mathbb D$-équiv.` / `EN`: `(These \unsure{will be|also} strict $\mathbb D$-equivalences` — capital `C` and tall `l` firmly rule out base `donc`, while the compressed cursive strokes between `Cela` and `$\mathbb D$` remain genuinely ambiguous between `en sera` and `aussi`.
   - **Settled `\illegible{checked: ...}` items (6):**
     - `EXTRA-VI-C130001` (`157-1_scan034.tex` L3): `FR`: `\inserted{$f_*$ \deleted{\illegible{checked: 1 mot biffé}}}` / `EN`: `\inserted{$f_*$ \deleted{\illegible{checked: 1 struck word}}}` — double horizontal cancellation obscures word after `$f_*$` (starts with hooked vertical stem, ruling out base `rel.`).
     - `EXTRA-VI-C130003` (`157-1_scan034.tex` L12): `FR`: `Version \illegible{checked: 1 mot court (3--4 lettres)}` / `EN`: `Version \illegible{checked: 1 short word (3--4 letters)}` — short word immediately below the margin box border begins with a distinctly crossed `t` (ruling out clean `hom`/`hot`), followed by 2–3 genuinely ambiguous cursive strokes.
     - `EXTRA-VI-C130011` (`157-1_scan034.tex` L21): `FR`: `est \deleted{\illegible{checked: 1--2 caractères biffés}} un iso.` / `EN`: `is \deleted{\illegible{checked: 1--2 struck characters}} an isomorphism.` — tightly scribbled short deletion between clear `est` and `un iso.`.
     - `EXTRA-VI-C130045` (`157-1_scan070.tex` L8): `FR`: `$y_1^{\deleted{\illegible{checked: 1 exposant biffé}}}\longrightarrow y_0$` / `EN`: `$y_1^{\deleted{\illegible{checked: 1 struck superscript}}}\longrightarrow y_0$` — small closed looped dab above `$y_1$`, plainly not an asterisk `*`.
     - `EXTRA-VI-C130056` (`157-1_scan070.tex` L20): `FR`: `\deleted{\illegible{checked: 2 mots courts biffés}}` / `EN`: `\deleted{\illegible{checked: 2 short struck words}}` — thick horizontal bar obliterates two short words after `$\mathrm{Ob}\,A,$` (ruling out base `en tant`).
     - `EXTRA-VI-C130089` (`157-1_scan111.tex` L24): `FR`: `mais \deleted{\illegible{checked: 1--2 caractères biffés}} en supposant` / `EN`: `but \deleted{\illegible{checked: 1--2 struck characters}} supposing` — uncancelled `mais` follows `Comme a),`, followed by a tightly scratched short mark colliding with `$Y''$` from deleted `a'')` above, then `en supposant`.
   - **All 16 `medium`-confidence items:**
     - `EXTRA-VI-C130003` (`157-1_scan034.tex` L12): `Version \illegible{checked: 1 mot court (3--4 lettres)}`
     - `EXTRA-VI-C130015` (`157-1_scan035.tex` L24): `\deleted{coeff}\inserted{\uline{indices}}`
     - `EXTRA-VI-C130016` (`157-1_scan035.tex` L24): `de coeffts pour $\mathbb D$,`
     - `EXTRA-VI-C130017` (`157-1_scan035.tex` L24): `des ``coeff sur $I$''`
     - `EXTRA-VI-C130021` (`157-1_scan036.tex` L19): `\inserted{Pour $\mathbb D$ donné,} \overtyped{O}{o}n définit`
     - `EXTRA-VI-C130037` (`157-1_scan068.tex` L27): `$x\longrightarrow y$ dans $\Phi(T)$,`
     - `EXTRA-VI-C130040` (`157-1_scan069.tex` L11): `(Cela \unsure{en sera|aussi} $\mathbb D$-équiv.`
     - `EXTRA-VI-C130044` (`157-1_scan070.tex` L8): `Pour \deleted{$y\longrightarrow y'$} tout`
     - `EXTRA-VI-C130051` (`157-1_scan070.tex` L16): `dans $\overtyped{X}{Y}$, $C_{y'}`
     - `EXTRA-VI-C130061` (`157-1_scan071.tex` L13): `qui \overtyped{soit}{est} un iso local.`
     - `EXTRA-VI-C130064` (`157-1_scan071.tex` L13): `Mais la notion`
     - `EXTRA-VI-C130067` (`157-1_scan107.tex` L10): `\deleted{F}\quad H^{\cdot}_{\mathbb D}`
     - `EXTRA-VI-C130072` (`157-1_scan109.tex` L12): `condition \overtyped{q}{e}ncore plus faible`
     - `EXTRA-VI-C130074` (`157-1_scan109.tex` L18): `$X_{/y'}\to \overtyped{Y}{X}_{/y}$`
     - `EXTRA-VI-C130076` (`157-1_scan110.tex` L11): `\deleted{on ait une}\inserted{$f$ est une}`
     - `EXTRA-VI-C130089` (`157-1_scan111.tex` L24): `mais \deleted{\illegible{checked: 1--2 caractères biffés}} en supposant`
