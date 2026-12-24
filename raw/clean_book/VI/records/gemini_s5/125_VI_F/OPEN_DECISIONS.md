# Open Decisions — Task 125_VI_F (cotes 134-7/113 and 134-8/2, 6–15)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan113.tex`, `134-8_scan002.tex`, and `134-8_scan006.tex`–`134-8_scan015.tex`, *Pursuing Stacks* typescript pp. 554, 555, and 559–568) were written by Grothendieck in English; all 12 base `fr/` and `en/` files were byte-identical.
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/`, placing French editorial `\illegible{checked: ...}` descriptions in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` descriptions in English in both.
   - *Decision:* Applied option (a) across all 16 `EXTRA.tsv` entries containing `\illegible{checked: ...}` (17 total spans, including `EXTRA-VI-C125026` which replaced an English description in base `fr/`, and `EXTRA-VI-C125112` which carries two spans on the same display line).

2. **Redacted Montpellier archive leaf (`134-8_scan002.tex`, MS p. 555, folio 1):**
   - *Case:* The body of MS p. 555 below the date `22.10.` is covered by a solid white archival redaction rectangle in the Montpellier PDF; only `555`, `22.10.`, a small dark dash-like tick at the left edge of the redaction box, and folio `1` at bottom left are visible.
   - *Decision:* Base `134-8_scan002.tex` already records every visible element and the `% NOTE` describing the marginal tick verbatim. Left unchanged (not written to `out/pages/`), logged as `read = yes` in `FULL_READ.tsv` and recorded in `CHECK_EVENTS.tsv`.

3. **Mechanical shift-release dropped duplicate letters vs genuine overtypes:**
   - *Case:* Several capital-initial words exhibit a faint, vertically lowered duplicate of their second lowercase letter caused by mechanical typewriter shift-release bounce rather than deliberate overtyping or handwriting: `134-8_scan007.tex` L7 and L19 (`The`, previously mistagged `T\handwritten{h}e`), `134-8_scan011.tex` L20 (`The`, previously `T\unsure{h}e`), and `134-8_scan013.tex` L7 (`The`), L17 (`One`), L41 (`The`, all three previously `T\overtyped{h}{h}e` / `O\overtyped{n}{n}e`). Similar bounce appears on `134-8_scan006.tex` L7 (`arrow`), `134-8_scan007.tex` L14 (`(Ab)`), `134-8_scan009.tex` L29 (`But`), and `134-8_scan014.tex` L15 (`The`).
   - *Decision:* Removed the spurious `\handwritten`, `\unsure`, and self-overtype `\overtyped{h}{h}`/`\overtyped{n}{n}` tags (`EXTRA-VI-C125031`, `C125035`, `C125080`, `C125091`, `C125097`, `C125101`), while keeping genuine raised-capital shift-slip overtypes (`EXTRA-VI-C125011`: `T\overtyped{H}{h}e` on `134-7_scan113.tex` L39).

4. **Ink-clogged `o` bowls, slashed `l`, and ambiguous dark strikes left unedited:**
   - *Case:* Numerous lowercase `o` glyphs show solid black ink-filled centers due to a dirty typebar (e.g., `134-8_scan006.tex` L39 `object,`, `134-8_scan007.tex` L10 `follows`, `134-8_scan010.tex` L21 `Hot_A`, `134-8_scan012.tex` L11 `localizer`, L19 `followed`, L30 `or`, L31 `opposite`, `134-8_scan013.tex` L6 `composition`, L21 `those`, L34 `Porter`, L44 `modelizer`, `134-8_scan015.tex` L14 `common`). Likewise, `134-7_scan113.tex` L7 (`co-homotopy`), `134-8_scan009.tex` L12 (`to`), L36 (`statement`), `134-8_scan011.tex` L29 (`things`), `134-8_scan014.tex` L37 (`as`), and `134-8_scan015.tex` L14 (`between`) show heavy/tight strikes or stray blots without an identifiable distinct underlying character, and `134-8_scan006.tex` L40 (`\mathrm{Fl}(`) uses Grothendieck's routine slashed lowercase `l` to disambiguate `l` from `1`. On `134-8_scan015.tex` L40 (`algebrai`), the final letter is clipped/blackened at the physical right scan border (existing `% NOTE` retained).
   - *Decision:* Inspected on enlarged crops and left untouched rather than fabricating overtypes.

5. **Double-stroked hemisphere category symbol and authorial mathematical/orthographic slips:**
   - *Case:* On `134-8_scan006.tex` L17, the base file encoded `\handwritten{\unsure{$\bigcirc$}}`. Visual inspection shows Grothendieck's double-stroked blackboard-bold oval for the category of hemispheres, already encoded as `\handwritten{$\mathbb{O}$}` earlier in *Pursuing Stacks* (`134-7_scan094.tex` L40).
   - *Decision:* Resolved to `\handwritten{$\mathbb{O}$}` (`EXTRA-VI-C125021`). All 36 genuine authorial typos and mathematical slips (including `134-8_scan008.tex` L37 `$u^{\handwritten{*}}(F')$` for `$f^*(F')$`, `134-8_scan012.tex` L28 `page 569` and `134-8_scan013.tex` L8 `p. 569` for `p. 369`, `134-8_scan014.tex` L39 `interbal`, L41 `interhal`, L44 `\uline{$Rf_{*}$}` corrected marginally to `$Rf_!$`, and `134-8_scan015.tex` L29 `adjoiht`) are preserved verbatim in the diplomatic text and logged in `READING_FLAGS.tsv` (`slip_or_misreading = his slip`).

6. **Settled `\illegible{checked: ...}` items (17 spans across 16 `EXTRA` rows) and `medium`-confidence decodes (7 rows; 0 remaining `\unsure`):**
   - All **38 / 38** base `\unsure` tags were resolved on enlarged closeups (`0` remaining `\unsure`).
   - **5 / 7** base `\illegible` tags were decoded (`EXTRA-VI-C125030`, `C125049`, `C125053`, `C125055`, `C125074`); the other **2 / 7** (`C125026`, `C125127`) remain settled as `\illegible{checked: ...}`, joined by **15** newly marked genuinely obliterated/covered ink spans across 14 `EXTRA` rows (**17** total settled spans):
     - `EXTRA-VI-C125001` (`134-7_scan113.tex` L8): 1 obscured letter under `x` after `so`.
     - `EXTRA-VI-C125003` (`134-7_scan113.tex` L19): 1 typed letter completely covered by bold handwritten `f` in `for`.
     - `EXTRA-VI-C125009` (`134-7_scan113.tex` L35): 1 five-letter word obliterated under six `x`s and heavy pen line.
     - `EXTRA-VI-C125012` (`134-7_scan113.tex` L42): 1 blackened final letter after `wrong-quadrant`.
     - `EXTRA-VI-C125026` (`134-8_scan006.tex` L29): 1 pen-blackened symbol after `H_i(A,F)` (replaced English base `\illegible`).
     - `EXTRA-VI-C125046` (`134-8_scan008.tex` L20): 1 blackened mark after `machinery`.
     - `EXTRA-VI-C125048` (`134-8_scan008.tex` L21): 1 blackened mark after `picture`.
     - `EXTRA-VI-C125058` (`134-8_scan009.tex` L14): 1 scribbled-out superscript above `A'` inside `L(p_{A'})`.
     - `EXTRA-VI-C125084` (`134-8_scan012.tex` L18): 1 lowered `x`-struck character after `approach`.
     - `EXTRA-VI-C125085` (`134-8_scan012.tex` L21): 1 typed letter covered by bold handwritten `i` in `uneasiness` (likely `y`).
     - `EXTRA-VI-C125090` (`134-8_scan012.tex` L37): 1 typed letter covered by bold handwritten `h` in `c[h]eek`.
     - `EXTRA-VI-C125093` (`134-8_scan013.tex` L12): 1 blackened mark below-left of bold handwritten dash.
     - `EXTRA-VI-C125104` (`134-8_scan014.tex` L11): 2 obscured letters under `x`s and pen scribble after `sweat!`.
     - `EXTRA-VI-C125112` (`134-8_scan014.tex` L29): 2 spans — 1 struck superscript above baseline dot on `D_{.}(Ab)` and 1 covered character beneath handwritten `(` before `Ab_{k}`.
     - `EXTRA-VI-C125114` (`134-8_scan014.tex` L35): 1 blackened letter preceding handwritten `a` inside interlinear insertion.
     - `EXTRA-VI-C125127` (`134-8_scan015.tex` L25): very faint erased pencil note in left margin (partially suggestive of `Rf_! ...`, largely unreadable).
   - **7 items carry `confidence = medium`:** `EXTRA-VI-C125002` (`134-7_scan113.tex` L15, `n-sp\overtyped{hh}{\handwritten{he}}re`), `EXTRA-VI-C125020` (`134-8_scan006.tex` L15, `of \overtyped{she}{\handwritten{the}}`), `EXTRA-VI-C125040` (`134-8_scan007.tex` L39, `(na\overtyped{em}{m\handwritten{e}}ly`), `EXTRA-VI-C125055` (`134-8_scan009.tex` L10, `\xout{p_{A!}^{ab} \quad p_A \quad p_{A!}}` with a curved stroke above the third `p`), `EXTRA-VI-C125070` (`134-8_scan010.tex` L34, `\deleted{\text{$f_X$ or}}f`), `EXTRA-VI-C125082` (`134-8_scan011.tex` L28, `one\overtyped{,}{\handwritten{.}}`), and `EXTRA-VI-C125099` (`134-8_scan013.tex` L25, `th\overtyped{e}{\handwritten{ose}}`).
