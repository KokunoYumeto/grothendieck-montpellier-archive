# Open Decisions — Task 150_VI_F (cote 157-4, scans 123–128, 154–158, 183)

1. **French diplomatic transcription (`pages/fr/`) vs. English translation (`pages/en/`):**
   - *Case:* All 12 handwritten French manuscript pages of *Les Dérivateurs* (cote `157-4`: scans `123–128`, `154–158`, `183`; archive sheets `122–127`, `153–157`, `182`; MS pp. `7–8` of section XIV, cover and TOC of section XV, and MS pp. `1–2`, `28–32`, `57` of section XV; `431` lines total) have distinct English translations in `base_pages/en/157-4/`.
   - *Decision:* Applied all `99` scan-verified diplomatic corrections in `out/pages/fr/157-4/` (`67` modified lines across all `12` pages) and propagated all `94` English-affecting changes into `out/pages/en/157-4/` (`65` modified lines across all `12` pages) while preserving fluent English prose on unchanged lines, exact 1:1 line counts, `$` parity, and brace balance. Five French-only diplomatic edits intentionally leave the corresponding English prose unchanged:
     - `EXTRA-VI-C150005` (`scan123` L8): doubled French article `sont des des propriétés` (logged as `his slip`; EN has no article in `are well-known`).
     - `EXTRA-VI-C150011` (`scan124` L8): omitted opening parenthesis in `\inserted{cf $\underline{\overline{\mathrm{XIII}}}$, p. 51)}` (logged as `his slip`; EN preserves balanced `(cf ...)`).
     - `EXTRA-VI-C150016` (`scan126` L11): French spelling correction `localisateurs` $\to$ `localiseurs` (EN already reads `localizers`).
     - `EXTRA-VI-C150061` (`scan155` L12): omitted French reflexive pronoun `se` in rotated slanted margin note `que $j$ puisse mettre sous` (logged as `his slip`; EN keeps fluent `can be put`).
     - `EXTRA-VI-C150063` (`scan156` L5): initial overwrite `\overtyped{q}{d}ont` (EN already reads `of which`).
   - All `19` settled `\illegible{checked: ...}` descriptions in `pages/fr/` (`18` newly settled plus `1` base-settled on `scan183` L16) and `17` in `pages/en/` (`16` newly settled plus `1` base-settled on `scan183` L16; the two extra FR occurrences are `\overtyped{\illegible{checked: 1 mot}}{pour}` on `scan126` L9 and `\overtyped{\illegible{checked: 1 mot}}{quatre}` on `scan156` L5, which map to clean EN `for` and `four`) use strictly French editorial text in `pages/fr/` and strictly English editorial text in `pages/en/`.

2. **Remaining genuinely ambiguous `\unsure{...}` tags (`3` in FR, `3` in EN):**
   - *Case:* Out of `75` base `\unsure{...}` tags across the 12 pages, `72` were resolved against high-resolution scans and enlarged/rotated closeups (either to definite text/overwrites or to settled `\illegible{checked: ...}` where heavy hatching obliterates the ink). Three remain genuinely ambiguous after 5x visual inspection:
     - `157-4_scan126.tex` L11: `$116-\unsure{133|123|128}$` — the terminal page number of the section on revised axioms of fundamental localizers was overwritten multiple times on top of itself (`1` + `2`/`3` + `3`/`8`/`0`), making the final reading genuinely undecidable from ink alone.
     - `157-4_scan156.tex` L21 and L24: `($\unsure{a|\alpha}$)` — both the left-margin diagram label and its prose back-reference show a compact closed loop inside parentheses without a clear crossing tail of $\alpha$ on L21 and with an ink blot inside the loop on L24, leaving `a` vs. `\alpha` genuinely ambiguous in ink.
   - *Decision:* Retained all `3` tags verbatim rather than forcing a guess.

3. **Unchecked cross-page continuation on `157-4_scan158.tex` L61–62:**
   - *Case:* At the bottom right of MS p. 32 (`157-4_scan158.tex` L61–62), the parenthetical remark `(donc \inserted{par (4.3.2.)} W=TF\circ TC si W est stable / par composition` ends without a closing `)` on this page.
   - *Decision:* Because MS p. 33 (`157-4_scan159.tex`) is outside this packet (`150_VI_F`), it was not checked whether p. 33 opens with a closing parenthesis or continuation; therefore this unclosed `(` at page bottom was not flagged as an authorial slip.

4. **Systematic `\Sigma_\alpha` $\to$ `X_\alpha` / `i_\alpha` and `F_\alpha` $\to$ `\Phi_\alpha` overwrites (`scan127`–`scan128`):**
   - *Case:* Throughout MS pp. 1–2 of section XV (`157-4_scan127.tex` and `157-4_scan128.tex`), Grothendieck converted an earlier notation using $\Sigma_\alpha$ and $F_\alpha$ into $X_\alpha$, $i_\alpha$, and $\Phi_\alpha$ by writing the new symbols directly on top of the original letters (leaving subscripts $\alpha$ untouched), rather than striking out the old letter beside a new one. Base pages had transcribed these as `\deleted{\Sigma_\alpha}X_\alpha`, `\deleted{\Sigma_\alpha}i_\alpha`, and `\deleted{\unsure{F|P}}\Phi_\alpha`, and had misread `au lieu de` on `scan128` L40 as `i_\alpha` where the ink overwrites $\Sigma$ with $X$.
   - *Decision:* Transcribed every verified direct overwrite faithfully with `\overtyped{\Sigma}{X}_\alpha`, `\overtyped{\Sigma}{i}_\alpha`, and `\overtyped{F}{\Phi}_\alpha` (removing a false deletion on `scan127` L17 where only the curly brace tail touches $X_\alpha$, adding the omitted trailing `etc` on `scan128` L37, and logging the author's missed update of $\Sigma_\alpha^{C_0}$ on `scan128` L36 as `his slip`).

5. **Phantom right-margin note on `157-4_scan154.tex` L28:**
   - *Case:* Base L28 transcribed `\margin{\unsure{i.e.|.2.}}`. High-resolution 5x inspection of the right margin (`EXTRA-VI-C150058.jpg`) shows only three tiny ink specks/paper blots and no handwriting.
   - *Decision:* Replaced L28 with a TeX comment (`% (no margin note; stray ink specks on right edge)`) in both `pages/fr/` and `pages/en/` to remove the phantom text while preserving exact 1:1 line count.
