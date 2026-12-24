# Open Decisions — Task 133_VI_F (cote 157-2, scans 61–62, 103–112)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 pages of *Les Dérivateurs* (cote `157-2`) were handwritten by Grothendieck in French.
   - *Decision:* Transcribed Grothendieck's exact diplomatic French in `out/pages/fr/157-2/` and propagated every substantive scan-verified change faithfully into English in `out/pages/en/157-2/`. Three FR-only orthographic or pen-correction edits (`EXTRA-VI-C133015` omitted `de` in `les foncteurs chgt. de base`, `EXTRA-VI-C133060` `$W$-\overtyped{é}{f}lèche,`, `EXTRA-VI-C133077` `\overtyped{P}{p}our`) leave the corresponding English prose unchanged (`96` `CHANGES_FR.tsv` rows vs. `93` `CHANGES_EN.tsv` rows). All 13 settled `\illegible{checked: ...}` descriptions (2 pre-settled + 11 newly settled) are in French in `pages/fr/` and English in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Catastrophic localization exponent misreading `^{+1}` $\to$ `^{-1}` (`EXTRA-VI-C133042`, `C133043` on `157-2_scan105.tex` L22, L24):* Base read `(W^d_S)_{\deleted{\unsure{-1}}}^{+1}` and `(W^g_S)_{\deleted{\unsure{g|-1}}}^{+1}`. Tight 3.5x closeups show Grothendieck originally wrote `W_S^{-1}` with subscript `d`/`g`, then inserted `)` across the original `-` and rewrote `-1` to the right so the new `-` crossed the old `1` (creating the illusion of `+1`), while cancelling the subscripts `d` and `g` below `)`. Corrected both to `(W^d_S)_{\deleted{d}}^{-1}` and `(W^g_S)_{\deleted{g}}^{-1}`.
   - *Swapped base-change/cobase-change arrows (`EXTRA-VI-C133017`, `157-2_scan062.tex` L16):* Base had `u^*:X_t\mathrel{\to}X_s` and `u_*:X_s\mathrel{-}X_t`. On the scan, the first arrow is a plain bar without arrowhead (`u^*:X_t\mathrel{-}X_s`, logged as `his slip`) while the second has a clear arrowhead (`u_*:X_s\mathrel{\to}X_t`).
   - *Fabricated deleted clauses and phantom words decoded from ink (`EXTRA-VI-C133023`, `C133026`, `C133027` on `scan103`; `C133033`, `C133035`, `C133037`, `C133040`, `C133041` on `scan104`):*
     - `scan103` L4 struck text reads `\deleted{soit à indice $0$, soit}` (not `soit à l'intérieur, soit`), and L22 reads `\deleted{quatre notions,}` (4, not 14) and `un localisé` (masculine, not `une localisé`).
     - `scan104` L5 struck text reads `\deleted{trois sur $\mathrm{Cat}_{/S}$,}` followed by `\deleted{deux}` above `1°)` (not `Précision Cat_{/S}` and `donc`), and L7 reads `\deleted{commun}` (not `correspondant`).
     - `scan104` L14 reads `\deleted{\inserted{et où elle} i.e. dans ... ne coïncide}` (not `i.e. dans lesquelles ... où coïncide`).
   - *Main-text / slanted-margin collisions producing phantom readings (`EXTRA-VI-C133062`, `C133066`, `C133067` on `157-2_scan108.tex` L7):* Rotating the slanted top-left margin note upright separates main-text `paraît` from marginal `prendre, des foncteurs` (eliminating phantom `\unsure{pareils|nouveaux}`), separates main-text `P` of `Par contre` from `\underline{\mathrm{Cofibsc}}_0\,S` (eliminating bogus subscript `0/S`), and confirms blank margin between `\underline{\mathrm{Cofibsc}}_0\,S` and `\Phi_0` (eliminating phantom `\unsure{via|avec}`, logged as authorial omission).
   - *False deletions and false underlines (`C133025`, `C133029`, `C133030` on `scan103` L22; `C133036` on `scan104` L7; `C133058` on `scan107` L24; `C133094` on `scan112` L46; `C133007` on `scan061` L26; `C133024` on `scan103` L19):*
     - Restored uncancelled `avec` (no duplicate), `il y en a`, `au diagramme`, `marchent` (not `marche\deleted{nt}` / `works\deleted{nt}`), and `aux deux premiers diagrammes`.
     - Removed false underline on `grossière.` (`scan104` L7, actually the top border of the `\boxed{\mathrm{HOT}^{\mathrm{lc}}_W(S)}` box below), false `\underline` on `\mathrm{Cofib}_W(S)` (`scan061` L26), and over-extended underline on `\underline{\mathrm{Cofib}}\,S` (`scan103` L19).
   - *Diagram direction and interlinear insertion fixes (`C133008`, `C133009` on `scan061` L29, L31; `C133087` on `scan110` L36; `C133090` on `scan111` L12):* Restored `\deleted{\to\underline{\mathrm{Liss}}(S)\leftarrow}` and `\deleted{\to\underline{\mathrm{Prop}}(S)\leftarrow}` (fixing wrong arrow direction in base), restored the visible rightward arrow in `$<local>)\to}s\longrightarrow p_X(x)$`, and restored the omitted interlinear `et \Phi` on `scan111` L12 (`\overtyped{p}{\pi}\inserted{:\underline{\mathrm{Fibsc}}\,S\longrightarrow\mathrm{Cat}_{/S}\text{ et }\Ph<local>,\varphi}`).

3. **Minor pen self-corrections and codicological features intentionally left untouched:**
   - `157-2_scan061.tex`: Subscripts `W` on `Fibsc_W`, `Cofibsc_W`, `Fib_W`, `Cofib_W` show traces of original `0` overwritten to `W` on p. `5` only, whereas p. `6` L10 and pp. `47–57` retain `_0`; preserved `W` on p. `5` and `0` on pp. `6`, `47–57` verbatim.
   - `157-2_scan105.tex` L10 (`la` overwritten over `ce`), L18 (`Si`, `des` minor letter overwrites), L34 (`W` retraced).
   - `157-2_scan106.tex` L16 (`\inserted{$W$-}`: tiny `W` inserted above `de types` without visible hyphen; retained base macro), L24 (`S` heavily retraced in `\mathrm{HOT}^o_W(S)`).
   - `157-2_scan107.tex` L8 (`la W-` overwritten on `l'équiv`), L10 (`ici à` slightly run together; base retained).
   - `157-2_scan110.tex` & `157-2_scan111.tex`: Verified Edition-7 `\sigma -> \gamma` corrections across all occurrences (`scan110` L13, L16, L25, L28, L30, L33, L39; `scan111` L4, L7); on `scan111` L15, L18, L24–25 kept existing `\deleted{\varphi}\Phi` / `\deleted{p}\pi` syntax where no `\unsure` existed.
   - `157-2_scan112.tex` L18 (`\mu` retraced over `\lambda`), L46 (`relatives` slight `f -> v` overwrite).

4. **Authorial slips preserved verbatim (19 entries in `READING_FLAGS.tsv`, all `his slip`):**
   - `157-2_scan062.tex` L13 & L16: omitted `de` in `les foncteurs chgt. de base`, and missing arrowhead on `u^*:X_t\mathrel{-}X_s`.
   - `157-2_scan103.tex` L22: `en mettant les fibrations à droite, ou à gauche.` (ink matches `ou` on `scan105` L13 rather than `non` on `scan105` L18, though `non à gauche` was likely meant since fibrations are already on the left on MS p. `5`).
   - `157-2_scan105.tex` L13: outer `^o` left uncancelled on `\mathrm{HOT}_W(S^o)^o` despite cancellations on L24 and `scan106` L7, L13, L24.
   - `157-2_scan106.tex` L10: missing arrowhead on `$f:X\mathbin{-}Y$`.
   - `157-2_scan107.tex` L13, L19, L24 (x2): slice slash `/` omitted three times in `\mathrm{Cat}\,S`; `\Phi_0 r\circ C` and `\Psi_0 r\circ C` written in plain ink where `C` already maps into the domain `\underline{\mathrm{Parf}}\,S` of `\Phi_0,\Psi_0`; plural `des` before singular category names `\underline{\mathrm{Fibsc}}_0\,S` resp. `\underline{\mathrm{Cofibsc}}_0\,S`.
   - `157-2_scan108.tex` L7 (x2), L16: omitted preposition between `\underline{\mathrm{Cofibsc}}_0\,S` and `\Phi_0`; subscript `0` omitted on `\pi` right after `\pi_0\Phi_0` and `\Phi_0\pi_0`; `sc` omitted in `\underline{\mathrm{Cofib}}_0\,S` among the four split categories.
   - `157-2_scan109.tex` L28 & L34: missing arrowheads on `\mathrm{id}\mathbin{-}p_0\varphi_0,` and `\varphi p\mathbin{-}\mathrm{id},`.
   - `157-2_scan110.tex` L7, L16, L28: missing arrowhead on `\varphi_0p_0\mathbin{-}\mathrm{id},`; `fibrée scindée sur $X$` (for `sur $S$`); mismatched bracket `[NB. ... comme on le veut)`.
   - `157-2_scan111.tex` L10 & L25: masculine `celui-ci est fonctoriel` referring to feminine `une flèche cartésienne $\gamma_X$`; unupdated subscript `\mathrm{id}_{\underline{\mathrm{Fib}}}` after overwriting `p,\varphi` with `\pi,\Phi`.

5. **Remaining `\unsure` (0), settled `\illegible{checked: ...}` (13 total: 2 pre-settled + 11 newly settled), and `medium`-confidence items (13):**
   - **Remaining `\unsure`:** `0` (`81 / 81` base `\unsure` tags resolved).
   - **Pre-settled `\illegible{checked: ...}` verified and retained (2):**
     - `157-2_scan062.tex` L10: `FR`: `\deleted{\illegible{checked: boucle o ou traits superposés}}` / `EN`: `\deleted{\illegible{checked: o-like loop or overlaid strokes}}`
     - `157-2_scan108.tex` L22: `FR`: `{\illegible{checked: minuscule trait anguleux à gauche de la flèche}}` / `EN`: `{\illegible{checked: tiny angled pen mark left of arrow}}`
   - **Newly settled `\illegible{checked: ...}` items (11):**
     - `EXTRA-VI-C133003` (`157-2_scan061.tex` L11): `FR`: `\deleted{\illegible{checked: 1 caractère biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck character}}` — looped letter heavily obscured by horizontal strikes; not clearly `$S$`.
     - `EXTRA-VI-C133011` (`157-2_scan061.tex` L39): `FR`: `\deleted{\illegible{checked: 1--2 caractères biffés}}` / `EN`: `\deleted{\illegible{checked: 1--2 struck characters}}` — tightly scribbled 1–2 character deletion after `\underline{\mathrm{Liss}}`; not cleanly `$S$`.
     - `EXTRA-VI-C133027` (`157-2_scan103.tex` L22): `FR`: `\illegible{checked: 1 mot biffé se terminant par -ble}` / `EN`: `\illegible{checked: 1 struck word ending in -ble}` — final struck adjective after `un localisé` clearly ends `-ble` (ruling out `distincte`), but the blotted first half is genuinely ambiguous.
     - `EXTRA-VI-C133034` (`157-2_scan104.tex` L5): `FR`: `\inserted{\illegible{checked: 2 mots courts}}` / `EN`: `\inserted{\illegible{checked: 2 short words}}` — cramped 2-word insertion above `\deleted{trois sur $\mathrm{Cat}_{/S}$,}` begins with `D` and contains a tall `f` (ruling out `Précisons mieux` / `Précision première`), but remains genuinely ambiguous.
     - `EXTRA-VI-C133051` (`157-2_scan106.tex` L21): `FR`: `{i\ (\deleted{\illegible{checked: 1--2 mots biffés}})}` / `EN`: `{i\ (\deleted{\illegible{checked: 1--2 struck words}})}` — uncancelled parentheses enclose densely blackened text with a mid-word descender and final dot; not `adj.`.
     - `EXTRA-VI-C133052` (`157-2_scan106.tex` L21): `FR`: `{j\ \deleted{\illegible{checked: trait ou mot biffé}}}` / `EN`: `{j\ \deleted{\illegible{checked: struck stroke or word}}}` — wide arched scribble between `i` and `j` is completely obliterated; not `adj.`.
     - `EXTRA-VI-C133065` (`157-2_scan108.tex` L7): `FR`: `\deleted{\illegible{checked: 1 mot court biffé}}` / `EN`: `\deleted{\illegible{checked: 1 short struck word}}` — short struck word between `\underline{\mathrm{Fibsc}}_0\,S` and clear `à` collides with main-text `comme`; not `etc.`.
     - `EXTRA-VI-C133068` (`157-2_scan108.tex` L7): `FR`: `\mathrm{id}\deleted{\illegible{checked: 1 caractère biffé}}` / `EN`: `\mathrm{id}\deleted{\illegible{checked: 1 struck character}}` — densely blackened single character before `\xrightarrow{W}`; not clearly `*`.
     - `EXTRA-VI-C133075` (`157-2_scan109.tex` L8): `FR`: `\deleted{\illegible{checked: expression biffée}}` / `EN`: `\deleted{\illegible{checked: struck expression}}` — wide hatched multi-character label above bottom arrow; far longer than `u^*`.
     - `EXTRA-VI-C133076` (`157-2_scan109.tex` L17): `FR`: `\deleted{\illegible{checked: 1 mot court biffé}}` / `EN`: `\deleted{\illegible{checked: 1 short struck word}}` — settles base unchecked `\illegible{1}`; short word starting `d` obliterated by thick horizontal stroke after `S.`.
     - `EXTRA-VI-C133088` (`157-2_scan111.tex` L4): `FR`: `\deleted{\illegible{checked: 1 mot biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck word}}` — thick cancellation bar obscures middle of word starting with a tall loop; rules out `tout`.
   - **All 13 `medium`-confidence items:**
     - `EXTRA-VI-C133003` (`157-2_scan061.tex` L11): `\deleted{\illegible{checked: 1 caractère biffé}}`
     - `EXTRA-VI-C133011` (`157-2_scan061.tex` L39): `\deleted{\illegible{checked: 1--2 caractères biffés}}`
     - `EXTRA-VI-C133022` (`157-2_scan103.tex` L4): `\inserted{\deleted{4} 6}`
     - `EXTRA-VI-C133027` (`157-2_scan103.tex` L22): `\deleted{de $W$-équivalences qui y donne un localisé \illegible{checked: 1 mot biffé se terminant par -ble}.}`
     - `EXTRA-VI-C133034` (`157-2_scan104.tex` L5): `\inserted{\illegible{checked: 2 mots courts}}`
     - `EXTRA-VI-C133039` (`157-2_scan104.tex` L12): `Ce doute n'est pas fondé -- tout va s'élucider parfaitement !`
     - `EXTRA-VI-C133040` (`157-2_scan104.tex` L14): `\inserted{et où elle} i.e. dans`
     - `EXTRA-VI-C133054` (`157-2_scan106.tex` L34): `isom`
     - `EXTRA-VI-C133055` (`157-2_scan106.tex` L34): `(unique)`
     - `EXTRA-VI-C133065` (`157-2_scan108.tex` L7): `\deleted{\illegible{checked: 1 mot court biffé}} à`
     - `EXTRA-VI-C133069` (`157-2_scan108.tex` L13): `\deleted{fait}`
     - `EXTRA-VI-C133078` (`157-2_scan109.tex` L25): `étant les sous-catégories`
     - `EXTRA-VI-C133092` (`157-2_scan111.tex` L28): `\deleted{p}`
