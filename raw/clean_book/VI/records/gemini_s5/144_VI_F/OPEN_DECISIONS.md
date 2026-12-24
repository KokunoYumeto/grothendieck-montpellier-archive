# Open Decisions — Task 144_VI_F (cote 157-3, scans 277–281, 292–296, 302–303)

1. **French handwritten manuscript -> fluent English translation alignment (`fr != en` on all 12 pages):**
   - *Case:* All 12 pages (`157-3_scan277.tex`..`281`, `292`..`296`, `302`..`303`; *Les Dérivateurs* MS pp. `227`–`231`, `242`–`246`, `252`–`253`) are French handwritten manuscript pages paired with fluent English translations in `base_pages/en/157-3/`.
   - *Decision:* Applied diplomatic ink edits in `out/pages/fr/157-3/` and matching semantic/markup edits in fluent English in `out/pages/en/157-3/`, using French descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English descriptions in `pages/en/`. Four French-only morphological/surface corrections (`157-3_scan277.tex` L10 `carrés` -> `carré`; `157-3_scan279.tex` L11 `de` -> `des`; `157-3_scan294.tex` L18 `rajoutant` -> `ajoutant`; `157-3_scan303.tex` L30 `elle` -> `\overtyped{il}{elle}`) leave the fluent English rendering unchanged (`81` FR changes vs `77` EN changes).

2. **Major decipherments of slanted margin notes and misread phrases:**
   - *`157-3_scan277.tex` L8:* Base `celle de \deleted{\unsure{exhiber}} trouver` was a misreading; enlarged crop shows `celle d'\overtyped{\illegible{checked: 1--2 lettres}}{a}voir` at line end (`avoir une bonne prise sur les W-cofibrations`), with no `exhiber` or `trouver` in ink. In the sideways left margin (rotated 90 degrees clockwise), `b)` opens with `Si` (not `Soit`), and `c)` omits `sont` (`Les imm. ouvertes de Dw. stables par cochangement de base ...`).
   - *`157-3_scan292.tex` L9:* Base `est \unsure{une|un} $Fib_W$` misread the tall initial ascender; ink reads `est dans $Fib_W$`. On L15, `l'objet` overwrites an aborted `Y` (`\overtyped{Y}{l'}objet`).
   - *`157-3_scan293.tex` L28 (slanted NB note, rotated -55 degrees upright):* All 13 base `\unsure` tags were resolved and four base misreadings corrected: `devient` (not `dérive`), `immédiate,` (not `immédiatement`), `si on admet que la cat. à fibrations $(M,W,Fib_W)$` (not `de l'énoncé ... $(M,\overline W,Fib_W)$` — the two strokes over `W` are the word `on` aligned horizontally between `si` and `admet`, not an overbar on `W`), a single overwritten `domaine` (not duplicated `\deleted{domaine} domaine`), and overwritten unstruck `se prouve` (not deleted `se`). On L30, no word `foncteur` exists in ink after `un` (logged as authorial slip); on L37, horizontal `est` sits before `l'inclusion` beneath margin word `du`.
   - *`157-3_scan295.tex` L27 & L31:* Base `\deleted{\unsure{alors}}` on L27 is unstruck `d'où` with apostrophe and grave accent; base `alors` on L31 is unmistakably `donc`.
   - *`157-3_scan296.tex` L23:* Struck abbreviation under `Pour` reads `Coroll.` (with double `ll` and period), not `Consid.`.
   - *`157-3_scan303.tex` L4 & L7:* `gauche` is confirmed both in ink and by Grothendieck's heading *Factorisation gauche* on MS p. `240` (`157-3` scan 290). On L6–L7, the four `leftrightarrow` arrows in `$\Psi$` and `$\Psi^{\sim}$` reflect reversed-arrow corrections where Grothendieck thickened the intended outward arrows without cancelling the original small inward arrowheads; preserved as in base and flagged in `READING_FLAGS.tsv`.

3. **Re-verified pre-existing `\illegible{checked: ...}` (`157-3_scan296.tex` L39):**
   - *Case:* Base `157-3_scan296.tex` L39 contained `ho^{\illegible{checked: zigzag aigu barrant une grande verticale courbe ; parenthèse ouvrante biffée ou exposant possible}}_{S,W,\Phi}\bigg(` (English: `checked: sharp zigzag crossing a tall curved vertical; possibly cancelled opening parenthesis or superscript`).
   - *Decision:* Enlarged inspection confirms a tall curved opening parenthesis between `S,W` and `,\Phi` crossed by a sharp upper zigzag that could also incorporate an aborted `lc` superscript. Retained the existing checked tag unchanged in both FR and EN.

4. **Settled `\illegible{checked: ...}` items (17 new spans across 17 EXTRA rows + 1 pre-existing retained = 18 total; 0 remaining `\unsure`):**
   - All **72 / 72** base `\unsure` tags were resolved on enlarged closeups (`0` remaining in FR or EN). Where dense blackening, heavy zigzag hatching, or obscured underlying overwrite letters prevented non-speculative decipherment, the span was settled conservatively as `\illegible{checked: ...}` (French in `pages/fr/`, English in `pages/en/`):
     - `EXTRA-VI-C144003` (`157-3_scan277.tex` L8): `celle d'\overtyped{\illegible{checked: 1--2 lettres}}{a}voir` — Clear d' plus overwritten avoir at line end; no exhiber or trouver.
     - `EXTRA-VI-C144004` (`157-3_scan277.tex` L8): `prise sur les $\overtyped{\illegible{checked: 1--2 lettres}}{W}$-cofibrations.` — Clear prise sur les; bold W overwrites aborted start before -cofibrations.
     - `EXTRA-VI-C144010` (`157-3_scan277.tex` L10): `pour les $\overtyped{\illegible{checked: 1--2 lettres}}{W}$-cofibrations.` — Bold W overwrites aborted 1-2 letters before -cofibrations at page foot.
     - `EXTRA-VI-C144019` (`157-3_scan279.tex` L31): `p_f&\ \deleted{\illegible{checked: 2--3 mots biffés}}\in W` — Dense sawtooth cancellation obscures struck predicate between p_f and in W.
     - `EXTRA-VI-C144022` (`157-3_scan280.tex` L24): `\underline{\overtyped{\illegible{checked: 2--3 lettres}}{\mathrm{Fib}}}_W S` — Bold underlined Fib overwrites obscured 2-3 letter start before subscript W.
     - `EXTRA-VI-C144025` (`157-3_scan281.tex` L15): `\deleted{\illegible{checked: 1 mot abrégé biffé}}` — Obscured short abbreviated word with period under zigzag; not la or le.
     - `EXTRA-VI-C144028` (`157-3_scan292.tex` L4): `\deleted{\illegible{checked: 1 petit mot biffé}},` — Short word after insertion bracket obliterated by thick horizontal pen bar.
     - `EXTRA-VI-C144035` (`157-3_scan292.tex` L34): `\deleted{\illegible{checked: 1 symbole noirci}=}` — Dense cross-hatching obliterates left symbol before visible struck equals sign.
     - `EXTRA-VI-C144040` (`157-3_scan293.tex` L28): `\deleted{\illegible{checked: 1 mot biffé}} immédiate, et ainsi ses` — Single short struck word before clear immediate, followed by et ainsi ses.
     - `EXTRA-VI-C144042` (`157-3_scan293.tex` L28): `\overtyped{\illegible{checked: 1 mot}}{domaine}` — Single overwritten word domaine between sur le and des; not duplicated.
     - `EXTRA-VI-C144043` (`157-3_scan293.tex` L28): `\overtyped{\illegible{checked: 1--2 lettres}}{se} prouve en effet assez` — Overwritten unstruck se followed by clear prouve en effet assez.
     - `EXTRA-VI-C144047` (`157-3_scan294.tex` L4): `\deleted{\illegible{checked: 1 mot noirci}}` — Loop of l rises above thick black bar obliterating remainder.
     - `EXTRA-VI-C144048` (`157-3_scan294.tex` L6): `Ho^{lc}_{W\deleted{\illegible{checked: 1 signe noirci}}}(S)` — Tiny blackened ink blot sits right beside subscript W.
     - `EXTRA-VI-C144060` (`157-3_scan296.tex` L8): `Ho^{lc}_{W\deleted{\illegible{checked: 1 signe noirci}}}(S)` — Tiny blackened ink blot sits directly after subscript W.
     - `EXTRA-VI-C144066` (`157-3_scan302.tex` L5): `\deleted{\illegible{checked: 1 symbole noirci}}` — Tiny cross-hatched symbol before script F; far too small for script G.
     - `EXTRA-VI-C144074` (`157-3_scan303.tex` L22): `\deleted{\illegible{checked: 1 symbole noirci}}` — Top-right vertex completely obliterated under dense black zigzag cancellation.
     - `EXTRA-VI-C144080` (`157-3_scan303.tex` L30): `\deleted{\illegible{checked: 1 mot noirci} $X$}` — First word solidly blackened out; following struck X plainly legible.

5. **Medium-confidence readings (15 total; 0 low-confidence):**
   - `EXTRA-VI-C144003` (`157-3_scan277.tex` L8): `celle d'\overtyped{\illegible{checked: 1--2 lettres}}{a}voir` — Clear d' plus overwritten avoir at line end; no exhiber or trouver.
   - `EXTRA-VI-C144004` (`157-3_scan277.tex` L8): `prise sur les $\overtyped{\illegible{checked: 1--2 lettres}}{W}$-cofibrations.` — Clear prise sur les; bold W overwrites aborted start before -cofibrations.
   - `EXTRA-VI-C144006` (`157-3_scan277.tex` L8): `jouer \overtyped{le}{un} rôle` — Cursive un written directly over looped l and e before role.
   - `EXTRA-VI-C144010` (`157-3_scan277.tex` L10): `pour les $\overtyped{\illegible{checked: 1--2 lettres}}{W}$-cofibrations.` — Bold W overwrites aborted 1-2 letters before -cofibrations at page foot.
   - `EXTRA-VI-C144013` (`157-3_scan278.tex` L5): `"i_{\overtyped{*}{f}}"'] \& \widetilde{\overtyped{X}{Y}} \arrow[r,"\in W","p_{\overtyped{*}{f}}"']` — Bold Y overwrites X under tilde; f overwrites asterisk subscripts.
   - `EXTRA-VI-C144014` (`157-3_scan278.tex` L7): `\deleted{Et Thomason dans} \deleted{Thom.}` — Clear Et with crossed t, Thomason dans, and boxed Thom. with dot.
   - `EXTRA-VI-C144026` (`157-3_scan281.tex` L17): `\overset{\deleted{\sim}}{S}'_0` — Blackened horizontal wavy bar sits directly over S, not superscript after S.
   - `EXTRA-VI-C144032` (`157-3_scan292.tex` L15): `ou sur $X_2$` — Reads ou with retraced start and no final t of soit.
   - `EXTRA-VI-C144038` (`157-3_scan293.tex` L25): `\overset{\deleted{\sim}}{\xi}` — Blackened wavy tilde bar sits directly above xi, matching tilde-xi above.
   - `EXTRA-VI-C144044` (`157-3_scan293.tex` L28): `(sans pas parler` — Clear p-a-s with p descender between sans and parler.
   - `EXTRA-VI-C144046` (`157-3_scan293.tex` L37): `est l'inclusion, qui est une imm. ouverte),` — Horizontal est sits directly before l'inclusion beneath margin word du.
   - `EXTRA-VI-C144054` (`157-3_scan295.tex` L4): `donne` — Clear initial d-o plus two n strokes and e; not sera.
   - `EXTRA-VI-C144069` (`157-3_scan302.tex` L19): `des lemmes 1 et 2,` — Clear 1 et followed by hasty curved 2 at right edge.
   - `EXTRA-VI-C144070` (`157-3_scan303.tex` L4): `$(M,\overtyped{\text{une}}{W})$` — Bold W and closing parenthesis overwrite aborted une before une categorie.
   - `EXTRA-VI-C144073` (`157-3_scan303.tex` L4): `\overtyped{Soit}{Soient}` — Clear Soit extended directly by -ent with both crossed t stems visible.

6. **Authorial slips preserved verbatim (`27` rows in `READING_FLAGS.tsv`):**
   - Includes missing arrowheads (plain horizontal dashes on `280` L20, `281` L15/L22/L25, `292` L9, `293` L12–13, `295` L25/L29, `296` L29, `303` L17; flat bar head on `302` L13), uncancelled reversed arrowheads (`303` L6–7), notation slips (`277` L17 `W` for `U'`, `278` L7 `i,p` for `i_f,p_f`, `279` L7 `W_\omega` for `W_\infty`, `279` L13 `\mathrm{inj}_2^X` for `\mathrm{inj}_1^X`, `279` L16 `\alpha` for `p_f`, `280` L6 duplicate `\mathrm{inj}_1^X` for `i_1^X`, `280` L24 stray superscript `u`, `281` L25 `X''_0` for `X'_0`), and French prose/punctuation slips (`277` L10 `carré`, `277` L27 omitted `sont`, `279` L3 `d'autre par`, `293` L28 `sans pas parler`, `293` L30 omitted `foncteur`, `293` L35 omitted opening `(où`, `296` L21 missing closing `)`, `303` L4 `\overtyped{Soit}{Soient}`).
