# Open decisions — packet 050_IV_F

1. **161-6_scan002.tex (line 6): `\unsure{paradratiques|paraboliques}`**
   - *Case*: The ink strokes after `formes` trace `p-a-r-a-d-r-a-t-i-q-u-e-s` (`p`, `a`, `r`, `a`, left-bowled `d` matching `Laborde` below, cup `r`/`u`, oval `a`, tall stem `t` matching `Notes`/`prêtées`, dotted `i`, `q-u-e-s`), ruling out the base alternative `paradoxiques` (no `x`, tall ascender before `iques`). Historically, O. Laborde at Montpellier worked on *formes quadratiques*.
   - *Options*: (a) keep `\unsure{paraboliques|paradoxiques}`; (b) write `quadratiques` from mathematical sense; (c) record `\unsure{paradratiques|paraboliques}` and log a reading flag for likely authorial blend/slip for `quadratiques`.
   - *Decision*: Option (c), keeping the literal ink shape first and flagging `quadratiques` separately in `READING_FLAGS.tsv`.

2. **45_scan078.tex (line 16): hasty marginal phrase after `gros`**
   - *Case*: Base text had `\unsure{quasi par définition...}`, but the ink clearly reads capital `Si`, then `gros` (`g-r-o-s`), followed by two hasty words (`p`/`f`+`o`+`...`+`t`+dot, then `s`+`i`-dot+flat wave+`...`, lacking the ascenders of `définition`).
   - *Options*: (a) leave the wrong guess `quasi par définition...`; (b) replace entirely with `\illegible`; (c) record `gros \unsure{point sinon|\illegible{checked: deux mots}}...`.
   - *Decision*: Option (c), preserving the plain word `gros` and marking the two uncertain words honestly at medium confidence.

3. **69_scan085.tex and 69_scan088.tex: uniform `\unsure{\zeta|\xi}` ordering**
   - *Case*: Across the 27-lines diagrams of cote 69, the same single-hook Greek letter was written `\unsure{\zeta|\xi}` in most nodes, `\unsure{\xi|\zeta}` in 5 nodes (`69_scan085` L81, L116; `69_scan088` L97, L99, L136), and Latin `z` in 7 struck nodes (`69_scan088` L136, L146--L151).
   - *Decision*: Standardized all flipped nodes to `\unsure{\zeta|\xi}` (so the reading projection consistently prints $\zeta$) and corrected the misread Latin `z` to Greek $\zeta$ in the struck nodes of `69_scan088.tex`.

4. **69_scan099.tex (line 51): cancelled `$\mathscr S_0$` before uncancelled `$\cup$`**
   - *Case*: The first symbol on line 51 is wide script `$\mathscr S_0$` (not Fraktur `$\mathfrak S_0$`), crossed out by a dark diagonal zigzag while `$\cup$` remains uncancelled.
   - *Decision*: Transcribed literally as `\deleted{\mathscr S_0}\cup W.(-\tfrac12,-\tfrac12,\tfrac12,\tfrac12)` and recorded an authorial-revision flag in `READING_FLAGS.tsv`.

5. **FR-only orthographic/accent corrections (`45_scan077.tex` L15, `69_scan085.tex` L255/259/274, `70_scan002.tex` L3)**
   - *Case*: French ink corrections (`en tout cas` -> `en tous cas`, `carroussels` -> `caroussels`, `polyêdres` -> `polyèdres`, Frenchifying a checked `\illegible` note) do not alter the English wording.
   - *Decision*: Applied only to the FR `.tex` files; unchanged EN pages (`45_scan077.tex`, `70_scan002.tex`) are not copied to `out/pages/en/`.
