# Open Decisions — Task 147_VI_F (cote 157-4, scans 026, 072–082)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 handwritten pages of *Les Dérivateurs* (cote `157-4`: scans `026` and `072–082`; MS pp. `20`, `65–75`; archive sheets `25`, `71–81`; `266` lines total) were written by Grothendieck in French, with distinct English translations in `base_pages/en/157-4/`.
   - *Decision:* Applied all `95` scan-verified diplomatic corrections in `out/pages/fr/157-4/` and propagated all `90` English-affecting changes into `out/pages/en/157-4/` without overwriting existing English prose on unchanged lines and preserving exact 1:1 line counts (`56` modified lines in `fr` and `55` modified lines in `en`), `$` parity, and brace balance. Five French-only edits leave the corresponding English prose unchanged: `EXTRA-VI-C147018` (`scan073` L4 `il y aurait`, where EN already reads `there would be`), `EXTRA-VI-C147053` (`scan078` L4 `d'équivalence définie`, where EN already reads `equivalence relations defined`), `EXTRA-VI-C147063` (`scan079` L16 `l'existence de $u_*^W$`, where EN already reads `the existence of $u_*^W$`), `EXTRA-VI-C147069` (`scan080` L16 feminine `est telle que`, where EN already reads `is such that`), and `EXTRA-VI-C147093` (`scan082` L26 indicative `est accessible`, where EN already reads `is accessible`). On `EXTRA-VI-C147083` (`scan082` L10), French preserves Grothendieck's omitted verb `sont` diplomatically while English keeps fluent prose (`are ``accessible''`). All `20` settled `\illegible{checked: ...}` descriptions in `pages/fr/` and `20` in `pages/en/` use strictly French wording in `pages/fr/` and strictly English wording in `pages/en/`.

2. **Major substantive corrections discovered on the scans:**
   - *Misread French prose, dropped words, and grammar (`EXTRA-VI-C147011`, `C147013`, `C147018`, `C147028`, `C147031`, `C147053`, `C147055–C147056`, `C147062`, `C147063`, `C147065`, `C147069`, `C147073`, `C147077`, `C147078`, `C147081–C147083`, `C147088`, `C147091`, `C147093–C147095`):*
     - On `scan072` L20, base `qu'une partie \unsure{dont|donc|seult}, viz. que` misread plain ink `qu'un petit bout, p. ex. que`; later on the same line `impliquer dès que` reads `impliquer donc que` (no grave accent, matching `donc` on p. 75 and supplying the direct object clause for `impliquer`).
     - On `scan073` L4, `il y en aurait $I_2\subset I_1$` has no `en` (`il y aurait $I_2\subset I_1$`), adds the clear comma `$I_1\ne I_0$, tel que`, drops the absent period in `etc ---`, and restores the in-place overwrite `\overtyped{$I$}{de} $I$,`.
     - On `scan074` L4, base `des \unsure{dits} fermés,` misread singular `du dit fermé,` (referring to the single closed subset $(I'_{/s})^\circ$), and `partie $1^\circ$.` actually has a closing parenthesis `partie $1^\circ)$.`; on L14, `\unsure{comp.|comp} aux` reads `comp avec`.
     - On `scan078` L19–20, base `\margin{\unsure{quand l'argument|Quel allonge\uline{ment}}}` is not a margin note at all: it is the inline/interlinear insertion `\inserted{(quand l'argument}` (`(quand l'argu-` at the end of L18 continuing `ment` directly above `$G'$`) running straight into `$G'$ est pris fibrant)` (where the curve left of `G'` sweeps upward as the insertion hook under `ment`), and `l'hom $(\alpha\ \text{bis})$ page 69` actually reads `l'hom $(\alpha\alpha)$ page 69` (an authorial cross-reference slip).
     - On `scan079` L8 and L12, both `$C'$` occurrences are Grothendieck's cursive capital `$G'$` (consistent with `$G'$` on L10 and `scan075` L15), with no trailing comma after `$M(I')_f$` on L8; on L16, the heading is plural `\uline{Commentaires.}`, the preposition is `l'existence de $u_*^W$`, and base skipped `tests` in `Les cas tests les plus importants`; on L18, the insertion hook places `$I$` before `Catégorie` (`a) \inserted{$I$} Catégorie discrète`), matching `b) $I$ catégorie` on `scan080` L4.
     - On `scan080` L16, `est tel que` is feminine `est telle que`; on L18, `pour \deleted{toute} catégorie` omits the clearly written unstruck article `la` (`pour \deleted{toute} la catégorie`), and a short struck word sits directly beneath `\inserted{pour $\mathbb{N}$},`.
     - On `scan081` L8, base `changer \unsure{des notations|des $+$ et des $-$}.` misread unmistakable `changer de tactique.`, and `pour $W$. Ce qui` actually reads `pour $W$ (ce qui` (matching the closing parenthesis after `envisagé),`).
     - On `scan082` L10, rotating the slanted right-margin note upright shows `On dit donc que $C,\mathrm{TC}$ (en tant que parties closes à droite) ``accessibles''` (not `On dit des`, not `coaccessibles`, no period). On L26, base `à voir pour` is `à voir que`, `\deleted{\unsure{soit}}` is `\deleted{sont}`, base `\deleted{\unsure{on doit prouver|on suppose}}` is actually the completely unstruck verb `satisfont` (governing `à $\Psi(I)=\Phi(I)_\ast$`), and `soit accessible` is indicative `est accessible`. On L28, base omitted `donc` before `l'` and omitted the unstruck insertion `\inserted{existence}` written directly above struck `admissibilité` (continuing `de $u_!$ ...` at the top of p. 76).
   - *False cancellations, overwrites, and symbol/diagram fixes (`EXTRA-VI-C147003`, `C147005`, `C147007`, `C147009`, `C147020`, `C147029`, `C147032`, `C147038`, `C147039`, `C147040`, `C147041`, `C147046`, `C147047`, `C147049`, `C147052`, `C147067`, `C147070`, `C147084`, `C147085`):*
     - False deletions removed on `scan026` L35 (`\deleted{temps}` -> `temps`) and `scan076` L18 (`\deleted{\text{tout}}` -> `\text{tout}`): in both places the horizontal bar is merely the `t` crossbar.
     - On `scan026` L12, the looped symbol in `$\unsure{\Phi|\underline{\varphi}|\underline{\mathcal{Q}}|\underline{\mathcal{D}}}$` is Grothendieck's calligraphic `$\Phi$` (identical to `$\Phi$` paired with `$\Psi$` on `scan082` L26); on L15, `(resp. \Phi_0\subset W)` carries no `*`; on L36, the sentence ends with a period `.`, not `;`.
     - Single-position overwrites restored on `scan073` L4 (`\overtyped{$I$}{de}`), `scan075` L6 (`\overtyped{\illegible{checked: 1--2 lettres}}{\mathrm{HO}}_W(I')`), `scan077` L2 (`\mspage{7\overtyped{8}{0}}`), `scan078` L2 (`\mspage{7\overtyped{9}{1}}`), and `scan080` L16 (`\overtyped{\illegible{checked: 1 lettre}}{X}_\infty`).
     - On `scan074` L9 (`u_*^f`) and `scan080` L7 (`0 \to 1`), `no head` was added where the ink shows plain lines with zero arrowhead; on `scan077` L4, `$(\alpha)$ p. 68),` and `\deleted{comme} \inserted{de la} \deleted{façon suivante}:` restore the exact layers; on `scan077` L21, `"adj."` sits above the bottom arrow; on `scan077` L26, `\xrightarrow{\sim}` is actually `\simeq`; on `scan082` L13 and L20, spurious trailing commas on the first lines of the two aligned displays were removed.

3. **Minor pen self-corrections and unchanged base conventions intentionally left untouched:**
   - `157-4_scan026.tex` L17 (slanted left margin note rotated upright and verified verbatim), L19 (bold retraced `C` in `\textcircled{2} Si C, C'`), L27 (`M.` period thickened over comma; retraced `I` in `Il`).
   - `157-4_scan072.tex` L4 (`De` with normal trailing stroke matching `scan073` L4), L20 (slightly thickened subscript `1` in `$p_1^Y$`), L24 (`veut` slightly thickened `t`), L27 (minor retracing on `$I$` and `$I'$`).
   - `157-4_scan074.tex` L4 (bold retraced `$I$` in `s\in I` and `Or I`), L9–10 (minor pen skip on bottom-left hook arrow and retraced `I'`, `I` in diagram).
   - `157-4_scan075.tex` L7 (retraced `u_W^*`), L15 (retraced `F` and `est` in `Comme F est dans M(I)_c,`).
   - `157-4_scan076.tex` L10 (slight initial self-correction on `la` and `passage`), L13 (`(\alpha\ \text{bis})` overwritten over `(\alpha\alpha)`), L29 (slanted left margin note rotated upright and verified verbatim).
   - `157-4_scan077.tex` L11 (retraced `TC` in `i'\in\mathrm{TC}`), L21 (bottom-right `F` in `\operatorname{Hom}(F,u_*G')` retraced over `u^*`), L24 (retraced `u^*F`), L28 (light ink smudge on paper immediately before `s'ensuit`).
   - `157-4_scan079.tex` L4 (`l'` amended to `le` with insertion curve for `foncteur`), L6 (minimal upward tip on `M(I')_f\longrightarrow M(I'_{/s})_f,`).
   - `157-4_scan080.tex` L4 (minor initial correction on `catégorie`), L16 (retraced subscript `i` in `\varprojlim f_i`), L18 (initial retracing on `aussitôt`).
   - `157-4_scan081.tex` L6 (minor pen loop on `gn` in `signale`).
   - `157-4_scan082.tex` L13 (retraced `Ob` in `Ob I`), L26 (retraced initial `a` in `accessible`).

4. **Authorial slips preserved verbatim (`30` entries in `READING_FLAGS.tsv`, all `his slip`, all `sure`):**
   - *Notable mathematical slips:* `scan026` L15 (`\Phi_0\subset W` omitting subscript `*`), L27 (`partie de $M$` for `partie de $\mathrm{Fl}\,M$`); `scan073` L6 (`$I_1^\circ$, $I_2$` omitting `^\circ` on `$I_2$`); `scan075` L6–7 (`M(I')_f` and `M(I)_f` omitting `W(I')_f^{-1}`, `W(I)_f^{-1}`, and bottom-left dashed arrow pointing left at right end near `HO_W(I)`); `scan076` L18 (`u^*u_*G\to G` omitting primes on `G'`); `scan078` L18 (`cet adjoint à gauche` for right adjoint `u_*^W`, contradicting `adjoint à D.` one line above) and L20 (`$(\alpha\alpha)$ page 69` for `$(\alpha\ \text{bis})$ page 69`); `scan079` L18 (`dans $F$` for fibrant objects `dans $M_f$`); `scan081` L10 (`\mathrm{TF}=F\cap C,` for `\mathrm{TF}=F\cap W,`); `scan082` L10 (`closes à droite` for `$C,\mathrm{TC}$` instead of `closes à gauche`) and L26 (`$f\in F$` and `$f\in\mathrm{TF}$` instead of `$p\in F$` and `$p\in\mathrm{TF}$` in `$f=pi$`).
   - *Grammar, parentheses, uncancelled insertion, and missing arrowheads:* `scan026` L29 (`en terme de $W$`); `scan076` L15 (left plural `variables`, `et $\mathrm{HO}_W(I')$ respectivement)` and unmatched `)` after deleting `G'`); `scan077` L4 (missing outer `(` in `$(\alpha)$ p. 68),`, and uncancelled superscript `\inserted{de la}` above struck `comme` / `façon suivante`); `scan078` L4 (singular `définie` after plural `les relations`); `scan082` L10 (omitted `sont` in margin note); missing arrowheads on `scan074` L9 (`u_*^f`), `scan076` L24 (`\longmapsto`), `scan077` L20 (both `\mapsto` arrows), `scan078` L6, L10, L12, L16 (`\longrightarrow`, `\mapsto`, `\longmapsto`), `scan079` L4 (`\longrightarrow`) and L18 (both `\to` arrows), `scan080` L7 (`0\to 1`) and L18 (`\varinjlim`), `scan081` L4 (`\varinjlim`).

5. **Doubt marks (`2` remaining narrowed `\unsure`, `20` FR / `20` EN settled `\illegible{checked: ...}`, `23` `medium`-confidence items):**
   - **Remaining `\unsure` (`2` in FR and `2` in EN, out of `63` base doubt marks; `61 / 63` fully resolved or settled):**
     - `EXTRA-VI-C147044` (`157-4_scan077.tex` L11): `comme \unsure{supposé|on sait}` / `as \unsure{assumed|we know}` (`comme` is certain; the cramped second word inside the right margin has a clear middle descender and upright final stroke that remain genuinely ambiguous even at 3x enlargement).
     - `EXTRA-VI-C147064` (`157-4_scan079.tex` L16): `\unsure{tâché|trouvé}` / `\unsure{tried|found}` (initial crossed `t` and absence of a `y`-descender rule out base `essayé`, while quick cursive `tâché` vs. `trouvé` remains genuinely ambiguous).
   - **Settled `\illegible{checked: ...}` items (`20` FR / `20` EN):**
     - `EXTRA-VI-C147002` (`157-4_scan026.tex` L10): `\deleted{\illegible{checked: 1 mot biffé}}` / `\deleted{\illegible{checked: 1 struck word}}`
     - `EXTRA-VI-C147006` (`157-4_scan026.tex` L22): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C147010` (`157-4_scan072.tex` L4): `\deleted{\illegible{checked: 1 mot biffé}}` / `\deleted{\illegible{checked: 1 struck word}}`
     - `EXTRA-VI-C147012` (`157-4_scan072.tex` L20): `assure\deleted{\illegible{checked: 1--2 lettres biffées}}` / `ensures\deleted{\illegible{checked: 1--2 struck letters}}`
     - `EXTRA-VI-C147016` (`157-4_scan072.tex` L29): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C147023` (`157-4_scan073.tex` L6): `\deleted{\illegible{checked: 1 signe biffé}} et` / `\deleted{\illegible{checked: 1 struck mark}} and`
     - `EXTRA-VI-C147032` (`157-4_scan075.tex` L6): `\overtyped{\illegible{checked: 1--2 lettres}}{\mathrm{HO}}_W(I')` / `\overtyped{\illegible{checked: 1--2 letters}}{\mathrm{HO}}_W(I')`
     - `EXTRA-VI-C147033` (`157-4_scan075.tex` L7): `\mathrm{HO}^{\deleted{\illegible{checked: 1 exposant biffé}}}_W(I)` / `\mathrm{HO}^{\deleted{\illegible{checked: 1 struck superscript}}}_W(I)`
     - `EXTRA-VI-C147034` (`157-4_scan075.tex` L10): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C147037` (`157-4_scan076.tex` L15): `\deleted{\illegible{checked: 1--2 symboles biffés}}` / `\deleted{\illegible{checked: 1--2 struck symbols}}`
     - `EXTRA-VI-C147045` (`157-4_scan077.tex` L13): `\illegible{checked: 1 mot court biffé}` / `\illegible{checked: 1 short struck word}`
     - `EXTRA-VI-C147058` (`157-4_scan079.tex` L4): `\deleted{\illegible{checked: 1 expression biffée}} $\deleted{s\backslash}I'_{/s}\longrightarrow I'$` / `\deleted{\illegible{checked: 1 struck expression}} $\deleted{s\backslash}I'_{/s}\longrightarrow I'$`
     - `EXTRA-VI-C147059` (`157-4_scan079.tex` L4): `\deleted{d'une \illegible{checked: 1 mot court biffé}}` / `\deleted{of a \illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C147068` (`157-4_scan080.tex` L10): `\deleted{\illegible{checked: 1 mot court biffé}}` / `\deleted{\illegible{checked: 1 short struck word}}`
     - `EXTRA-VI-C147070` (`157-4_scan080.tex` L16): `\overtyped{\illegible{checked: 1 lettre}}{X}_\infty\to Y_\infty` / `\overtyped{\illegible{checked: 1 letter}}{X}_\infty\to Y_\infty`
     - `EXTRA-VI-C147071` (`157-4_scan080.tex` L18): `Si \deleted{\illegible{checked: 1 mot court biffé}} la réponse` / `If \deleted{\illegible{checked: 1 short struck word}} the answer`
     - `EXTRA-VI-C147072` (`157-4_scan080.tex` L18): `affirmative \deleted{\illegible{checked: 1 mot court biffé}} \inserted{pour $\mathbb{N}$},` / `affirmative \deleted{\illegible{checked: 1 short struck word}} \inserted{for $\mathbb{N}$},`
     - `EXTRA-VI-C147086` (`157-4_scan082.tex` L24): `$\mathrm{Cat}$\deleted{\illegible{checked: 1 lettre biffée}}` / `$\mathrm{Cat}$\deleted{\illegible{checked: 1 struck letter}}`
     - `EXTRA-VI-C147090` (`157-4_scan082.tex` L26): `\deleted{\illegible{checked: 2 mots courts biffés}}` / `\deleted{\illegible{checked: 2 short struck words}}`
     - `EXTRA-VI-C147092` (`157-4_scan082.tex` L26): `$\Psi(I)=\Phi(I)_{\ast}$\deleted{\illegible{checked: 1 signe biffé}}` / `$\Psi(I)=\Phi(I)_{\ast}$\deleted{\illegible{checked: 1 struck mark}}`
   - **All `23` `medium`-confidence items:**
     - `EXTRA-VI-C147006` (`157-4_scan026.tex` L22): `\deleted{\illegible{checked: 1 mot court biffé}}`
     - `EXTRA-VI-C147010` (`157-4_scan072.tex` L4): `\deleted{\illegible{checked: 1 mot biffé}}`
     - `EXTRA-VI-C147012` (`157-4_scan072.tex` L20): `assure\deleted{\illegible{checked: 1--2 lettres biffées}}`
     - `EXTRA-VI-C147013` (`157-4_scan072.tex` L20): `impliquer donc que`
     - `EXTRA-VI-C147015` (`157-4_scan072.tex` L29): `Ceci`
     - `EXTRA-VI-C147016` (`157-4_scan072.tex` L29): `\deleted{\illegible{checked: 1 mot court biffé}}`
     - `EXTRA-VI-C147025` (`157-4_scan074.tex` L4): `$\deleted{s\backslash}I'_{/s}$`
     - `EXTRA-VI-C147027` (`157-4_scan074.tex` L4): `$\deleted{s\backslash}I_{/s}$`
     - `EXTRA-VI-C147032` (`157-4_scan075.tex` L6): `\overtyped{\illegible{checked: 1--2 lettres}}{\mathrm{HO}}_W(I')`
     - `EXTRA-VI-C147033` (`157-4_scan075.tex` L7): `\mathrm{HO}^{\deleted{\illegible{checked: 1 exposant biffé}}}_W(I)`
     - `EXTRA-VI-C147034` (`157-4_scan075.tex` L10): `\deleted{\illegible{checked: 1 mot court biffé}}`
     - `EXTRA-VI-C147037` (`157-4_scan076.tex` L15): `\deleted{\illegible{checked: 1--2 symboles biffés}}`
     - `EXTRA-VI-C147044` (`157-4_scan077.tex` L11): `comme \unsure{supposé|on sait}`
     - `EXTRA-VI-C147045` (`157-4_scan077.tex` L13): `\illegible{checked: 1 mot court biffé}`
     - `EXTRA-VI-C147058` (`157-4_scan079.tex` L4): `\deleted{\illegible{checked: 1 expression biffée}} $\deleted{s\backslash}I'_{/s}\longrightarrow I'$`
     - `EXTRA-VI-C147059` (`157-4_scan079.tex` L4): `\deleted{d'une \illegible{checked: 1 mot court biffé}}`
     - `EXTRA-VI-C147064` (`157-4_scan079.tex` L16): `\unsure{tâché|trouvé}`
     - `EXTRA-VI-C147070` (`157-4_scan080.tex` L16): `\overtyped{\illegible{checked: 1 lettre}}{X}_\infty\to Y_\infty`
     - `EXTRA-VI-C147072` (`157-4_scan080.tex` L18): `affirmative \deleted{\illegible{checked: 1 mot court biffé}} \inserted{pour $\mathbb{N}$},`
     - `EXTRA-VI-C147086` (`157-4_scan082.tex` L24): `$\mathrm{Cat}$\deleted{\illegible{checked: 1 lettre biffée}}`
     - `EXTRA-VI-C147090` (`157-4_scan082.tex` L26): `\deleted{\illegible{checked: 2 mots courts biffés}}`
     - `EXTRA-VI-C147092` (`157-4_scan082.tex` L26): `$\Psi(I)=\Phi(I)_{\ast}$\deleted{\illegible{checked: 1 signe biffé}}`
     - `EXTRA-VI-C147095` (`157-4_scan082.tex` L28): `\deleted{admissibilité}\inserted{existence}`
