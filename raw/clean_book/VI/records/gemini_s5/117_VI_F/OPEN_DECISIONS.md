# Open Decisions — Task 117_VI_F (cote 134-7, scans 17–28)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan017.tex` through `134-7_scan028.tex`, *Pursuing Stacks* Part VI *Schematization*, MS pp. 458–469) were written by Grothendieck in English, and the 12 base `fr/` and `en/` files were byte-identical.
   - *Options:* (a) Keep identical diplomatic English text in both `pages/fr/` and `pages/en/`, while placing French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` descriptions in English in both trees.
   - *Decision:* Applied option (a) across all 9 settled `\illegible{checked: ...}` entries (`EXTRA.tsv` and `CHANGES_FR.tsv` carry the French form; `CHANGES_EN.tsv` carries the English form).

2. **Mechanical lowered-segment re-strikes after shifted capitals `P` and `T`:**
   - *Case:* Grothendieck's typewriter frequently produces a lowered duplicate strike (or upper/lower ghost arcs) on the letter immediately following shifted capitals `P` or `T`: `134-7_scan018.tex` L27 (`Then`, lowered `h`), `134-7_scan019.tex` L42 (`Postnikov`, lowered `o`), `134-7_scan021.tex` L42 (`Postnikiv`, lowered `o`), `134-7_scan021.tex` L44 (`Postnikow`, lowered `o` plus genuine final `v` over `w`), `134-7_scan022.tex` L41 (`Kan-Postnikov`, upper/lower `o` ghost arcs), `134-7_scan023.tex` L27 (`Postnikov`, lowered `o`), `134-7_scan024.tex` L36 (`There`, lowered `h`), and `134-7_scan027.tex` L25 (`Postnikov`, lowered `o`), plus a faint lowered `a` ghost in `134-7_scan028.tex` L11 (`way)`).
   - *Decision:* Treated all such mechanical shift-release re-strikes as plain letters (removing spurious base tags in `134-7_scan021.tex` L42/L44, `134-7_scan022.tex` L41 `\handwritten{\u{o}}`, and `134-7_scan023.tex` L27 `\overtyped{\unsure{a}}{o}`) rather than encoding nonexistent overtypes.

3. **Clogged typewriter eyes, key bounce, and minor stray marks left untouched:**
   - *Case:* Enlarged closeups confirmed no distinct underlying letter in the following ink-clogged `o`/`e` eyes or heavy single-letter strikes: `134-7_scan017.tex` L10 (`over`), L25 (small pen-underline gap under `k-` in `carry k-module structures`); `134-7_scan019.tex` L18 (`follow`), L23 (`tensor`), L26 (`such`, `nentwise`); `134-7_scan020.tex` L10 (`working`), L15 (`follow`), L24 (`complexes`), L31 (`M_0`), L36 (`cohomology`), L43 (`tion.`); `134-7_scan021.tex` L28 (`to`), L37 (stray fleck above `n` in `One`), L39 (`monoids`); `134-7_scan026.tex` L21 (`points`), L27 (`abelianization` heavy `a`); `134-7_scan027.tex` L9 (`construction`), L18 (`of`), L21 (`choosing`), L23 (`too`), L34 (`nilpo-`), L40 (`to`); `134-7_scan028.tex` L15 (`relevant` crowded at right margin), L19 (`X_0` clogged `o` used for subscript `0`), L34 (`two`), L41 (`\deleted{is}` heavy pen dab over `i` with top dot, bottom serif, and struck `s` still visible), L43 (`nilpotent`), L46 (`follows`).
   - *Decision:* Left all of these untouched to avoid inventing overtypes where no distinct underlying letterform exists.

4. **Standard typewriter composite glyphs and false cancellations:**
   - *Composite `\otimes` and thick apostrophe:* Grothendieck routinely forms `\otimes` by typing `O` and `x` in the same column (`134-7_scan025.tex`, `134-7_scan026.tex` L12/L14/L17) — only `134-7_scan026.tex` L7 shows an extra underlying `(` above/below `\otimes` (`\overtyped{(}{\otimes}`). Similarly, his typewriter apostrophe is thick and straight (`134-7_scan027.tex` L22 `(C')`, matching `k'` on `scan026`), so the false `\handwritten` tags on `(` and `)` in `scan027` L22 were removed.
   - *False cancellation:* On `134-7_scan021.tex` L41, the diagonal pen stroke crossing `t` of `to` is the right arm of the insertion caret for typed `ing` (`restrict\inserted[typed]{ing} to`), not a deletion of `to` (`EXTRA-VI-C117057`).
   - *Spurious AI word splits:* On `134-7_scan028.tex` L22 and L23, `invarian ts` in the base was an OCR artifact caused by tight kerning between `a` and `n`; monospaced pitch confirms a single word `invariants` with no space (`EXTRA-VI-C117173`, `EXTRA-VI-C117174`).

5. **Authorial mathematical slips preserved verbatim (logged in `READING_FLAGS.tsv`):**
   - `134-7_scan021.tex` L27: `$\mathrm{Hom}(\underline{Z}^{(x)},\underline{Z}^{(+)}) \simeq \underline{Z}^{P}$` includes `0` in the multiplicative monoid `$\underline{Z}^{(x)}$` (which forces every monoid homomorphism to `$(\underline{Z}, +)$` to vanish) and omits the underline on `P`.
   - `134-7_scan027.tex` L37: `$G^{(n+1)} = [G, G^{(n+1)}]$` repeats `n+1` on the RHS of the lower central series recursion instead of `G^{(n)}` (the `+` on the RHS is handwritten ink over a mistyped `1`, logged at `medium` confidence).
   - `134-7_scan018.tex` L26 (`U(k)` for `U(k)^\bullet`), `134-7_scan026.tex` L14 (`\pi_i(X)` for `\pi_i(X_*)`), and `134-7_scan028.tex` L46 (`X` for `X_*`) omit notation marks plainly absent in ink.

6. **Settled `\illegible{checked: ...}` items (9) and `medium`-confidence readings (13; `0` remaining `\unsure`):**
   - All **34 / 34** base `\unsure` tags were resolved (`0` remaining), and **14 / 15** base `\illegible` tags were decoded.
   - **9 items remain `\illegible{checked: ...}`** where ink blackening, dense overwriting, or heavy pen strikethrough genuinely obliterates the underlying characters:
     - `EXTRA-VI-C117012` (`134-7_scan018.tex` L21): Single blackened mark between k and handwritten closing quotes before in (`FR`: `k\deleted{\illegible{checked: 1 signe noirci}}\handwritten{''}in` / `EN`: `k\deleted{\illegible{checked: 1 blackened mark}}\handwritten{''}in`).
     - `EXTRA-VI-C117016` (`134-7_scan018.tex` L38): Single character immediately after at completely blackened in pen ink (`FR`: `at\deleted{\illegible{checked: 1 caractère noirci}}` / `EN`: `at\deleted{\illegible{checked: 1 blackened character}}`).
     - `EXTRA-VI-C117033` (`134-7_scan020.tex` L18): Parentheses visible around one or two heavily pen-struck characters (`FR`: `Hot\handwritten{$_0$}\deleted{(\illegible{checked: 1--2 caractères biffés})}` / `EN`: `Hot\handwritten{$_0$}\deleted{(\illegible{checked: 1--2 struck characters})}`).
     - `EXTRA-VI-C117040` (`134-7_scan020.tex` L33): Heavy handwritten sm written over two obscured typed letters before comma (`FR`: `isomorphi\overtyped{\illegible{checked: 2 lettres recouvertes}}{\handwritten{sm}}\handwritten{,}` / `EN`: `isomorphi\overtyped{\illegible{checked: 2 covered letters}}{\handwritten{sm}}\handwritten{,}`).
     - `EXTRA-VI-C117098` (`134-7_scan024.tex` L11): Single punctuation mark after rings heavily blackened in pen ink (`FR`: `rings\deleted{\illegible{checked: 1 signe noirci}}` / `EN`: `rings\deleted{\illegible{checked: 1 blackened mark}}`).
     - `EXTRA-VI-C117138` (`134-7_scan026.tex` L31): Blackened mark before pen arrow; A overtyped on L in Ab_k (`FR`: `U(k)\deleted{\illegible{checked: 1 signe noirci}}\handwritten{\longrightarrow} \overtyped{L}{A}b_k` / `EN`: `U(k)\deleted{\illegible{checked: 1 blackened mark}}\handwritten{\longrightarrow} \overtyped{L}{A}b_k`).
     - `EXTRA-VI-C117147` (`134-7_scan027.tex` L11): Single punctuation mark after display heavily struck over in pen ink (`FR`: `\deleted{\illegible{checked: 1 signe biffé}}` / `EN`: `\deleted{\illegible{checked: 1 struck mark}}`).
     - `EXTRA-VI-C117155` (`134-7_scan027.tex` L21): Handwritten and written over three covered typed letters ending in t (`FR`: `\overtyped{\illegible{checked: 3 lettres recouvertes}}{\handwritten{and}}` / `EN`: `\overtyped{\illegible{checked: 3 covered letters}}{\handwritten{and}}`).
     - `EXTRA-VI-C117179` (`134-7_scan028.tex` L45): Heavy handwritten th written over two obscured typed letters in without (`FR`: `wi\overtyped{\illegible{checked: 2 lettres recouvertes}}{\handwritten{th}}out` / `EN`: `wi\overtyped{\illegible{checked: 2 covered letters}}{\handwritten{th}}out`).
   - **13 items carry `confidence = medium`:**
     - `EXTRA-VI-C117017` (`134-7_scan018.tex` L40): `t\overtyped{X}{h}e two` — Diagonal strokes of capital X visible beneath typed h in the.
     - `EXTRA-VI-C117022` (`134-7_scan019.tex` L25): `quasi-isomorphis\overtyped{e}{\handwritten{m}}\handwritten{s}(w)` — Handwritten m over typed e followed by handwritten s before (w).
     - `EXTRA-VI-C117027` (`134-7_scan019.tex` L42): `$U(\overtyped{Z}{\handwritten{k}})$` — Handwritten k written over typed capital Z inside U(k).
     - `EXTRA-VI-C117055` (`134-7_scan021.tex` L37): `yet\overtyped{.}{\handwritten{!}}` — Vertical pen stroke added above typed period forming exclamation mark.
     - `EXTRA-VI-C117058` (`134-7_scan021.tex` L42): `defin\overtyped{t}{i}\xout{e}tely` — Typed i overtyped on t, followed by x-cancelled e in definitely.
     - `EXTRA-VI-C117069` (`134-7_scan022.tex` L17): `section,` — Comma at right margin after section is typed, partially edge-clipped.
     - `EXTRA-VI-C117079` (`134-7_scan023.tex` L9): `\overtyped{x}{s}\overtyped{w}{h}ould` — Typed s-h overtyped over typed x-w at start of should.
     - `EXTRA-VI-C117108` (`134-7_scan025.tex` L20): `\handwritten{.} \overtyped{w}{\handwritten{W}}hereas` — Pen period at margin followed by handwritten capital W over typed w.
     - `EXTRA-VI-C117123` (`134-7_scan026.tex` L9): `\deleted{\xout{$\otimes_k k'$}}` — Second interlinear cancellation reads tensor_k k' under x and pen.
     - `EXTRA-VI-C117157` (`134-7_scan027.tex` L23): `(\overtyped{w}{\handwritten{W}}e` — Bold handwritten W written over typed lowercase w and underlying I.
     - `EXTRA-VI-C117162` (`134-7_scan027.tex` L37): `G^{(n\overtyped{1}{\handwritten{+}}1)}` — Heavy handwritten plus sign inked over typed 1 inside exponent.
     - `EXTRA-VI-C117167` (`134-7_scan028.tex` L8): `homo\overtyped{n}{t}o\xout{t}py` — Typed t overtyped over typed n, followed by o and x-cancelled t.
     - `EXTRA-VI-C117169` (`134-7_scan028.tex` L12): `a\overtyped{q}{s} soon` — Faint descender stem and bowl of typed q visible beneath s.
