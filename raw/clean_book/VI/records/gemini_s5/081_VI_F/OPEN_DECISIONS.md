# Open Decisions — Task 081_VI_F (cote 134-3, scans 023–034)

Each editorial boundary met during the line-by-line visual verification of `134-3_scan023.tex` through `134-3_scan034.tex` (*Pursuing Stacks*, manuscript pages 22–33) is recorded below with options, decision, reason, and uniform scope.

## 1. Typewriter and pen strikeovers (`\overtyped{old}{new}`)
- **Case:** Numerous single-letter and two-letter transposed typewriter corrections (e.g., AZERTY adjacent-key errors such as `(` to `'`, `é` to `a`, `è` to `-`, transposed pairs `la`/`al`, `ev`/`ve`, `ni`/`in`, `ts`/`st`, `lf`/`fl`, `tp`/`pt`, `ot`/`to`) and pen-over-type corrections appear across all 12 pages without being recorded in the first-pass transcription. Conversely, faint sticky-key ghost doubles of `h`/`H` (`The` on scans 025, 027, 031, 033; `the` on scan 032) and illegible smudges do not show an unmistakable intentional substitution.
- **Options:** (a) Leave all unrecorded strikeovers as plain text; (b) record every visible smudge as `\overtyped`; (c) record `\overtyped{old}{new}` uniformly wherever tight enlarged closeups show both `old` and `new` unmistakably as a deliberate correction, and leave faint mechanical key-bounce ghosts untouched.
- **Decision:** Option (c).
- **Reason:** Matches the diplomatic transcription standard (`\overtyped{old}{new}`), preserves exact reading-edition output (`new`), and avoids fabricating under-letters on faint mechanical bounces.

## 2. Word-boundary spacing around `\inserted{...}` and `\deleted{...}`
- **Case:** In several base lines (`scan023` L6, L25, L28; `scan027` L38; `scan030` L43; `scan034` L10, L23), no space separates an adjacent word from `\inserted{...}` or `\deleted{...}` (e.g., `is\inserted{not}`, `an\inserted{extremely}stringent`, `adjoint\inserted{$j_{p,q}$},`, `model\xout{\unsure{s}}preser-%`). Because `archive.sty` expands `\inserted{x}` directly to `x` and `\deleted{x}` to empty in reading mode, omitting the space glues distinct words together (`isnot`, `anextremelystringent`, `modelpreser-`).
- **Options:** (a) Keep glued markup literally; (b) place normal word spaces outside `\inserted{...}` / `\deleted{...}` wherever the ink clearly shows distinct words.
- **Decision:** Option (b).
- **Reason:** Reflects the actual word separation intended by Grothendieck's insertion arrows and cancellations, and prevents broken glued words in the reading edition.

## 3. Non-text vertical forked pointer stroke (`134-3_scan029.tex` L35–L36)
- **Case:** Between `$B \to M$)` on L35 and `\underline{B} ,` on L36, a single continuous handwritten downward stroke with a small forked lower tip points from the right of `M)` to the space after `,`. The first pass transcribed the upper half as `\handwritten{/}` on L35 and the lower fork as `\handwritten{$\wedge$}` on L36.
- **Options:** (a) Keep `/` and `$\wedge$` as literal symbols; (b) remove both spurious symbols because neither is mathematical notation or text, recording the single visual pointer mark here.
- **Decision:** Option (b) (`EXTRA-VI-C081075`, `EXTRA-VI-C081076`).
- **Reason:** Retaining `/` and `$\wedge$` injects nonexistent mathematical operators into both the diplomatic and reading editions; the closeup confirms it is a single continuous ink stroke.

## 4. Pale grey pencil/highlighter shading over slanted marginal notes
- **Case:** Slanted marginal notes on `scan025` L50 (`(22) * For a proper map...`) and `scan028` L10, L22, and L28 are overlaid with pale grey diagonal strokes, unlike Grothendieck's dark black pen cancellations (e.g., `scan027` L35 margin note). All corresponding footnote references in the main text remain live and uncancelled.
- **Options:** (a) Wrap those margin notes in `\deleted{...}`; (b) keep them live as in the base transcription.
- **Decision:** Option (b).
- **Reason:** The pale grey diagonal shading is not a text deletion (the notes are still cited in the text), whereas genuine pen deletions (`scan027` L35 margin, `scan026` L24 left-margin mark, `scan028` L28 `\deleted{for}` inside the margin note) use dark ink strokes through the words.

## 5. Genuinely ambiguous heavy ink under section number `29.` (`134-3_scan034.tex` L13)
- **Case:** Base L13 reads `\overtyped{\unsure{26}}{29}.`. On a tight enlarged closeup, the second digit `9` is heavily inked over an earlier digit whose loop/stroke is genuinely ambiguous among `6`, `8`, or a retraced `9`.
- **Options:** (a) Force a definite underlying digit; (b) retain `\overtyped{\unsure{26}}{29}.` unchanged.
- **Decision:** Option (b).
- **Reason:** The ink does not settle the underlying digit; keeping the existing doubt mark is strictly more faithful than guessing.

## 6. Authorial English orthography versus mechanical slips (`READING_FLAGS.tsv`)
- **Case:** These 12 pages of *Pursuing Stacks* were typed by Grothendieck in English (base FR and EN files are identical; all fixes are mirrored identically to FR and EN). They contain both recurring French-influenced English spellings (`standart`, `analoguous`, `caract...`, `facettes`, `aspheric`, `homoto` without trailing hyphen on `scan024` L26) and isolated mechanical/mathematical slips (`\Delta(N)` for `\Delta[N]`, unbalanced `(`, `he` for `be`, `tranformed`, `Tt`, `$\underline{M}$`, `flarring`, `it's`, `(\Delta)^p \times (\Delta)^q`, `(xxx)` for `(***)`).
- **Options:** (a) Silently correct slips; (b) flag every French-English spelling; (c) keep all plain ink verbatim, log only genuine mechanical typos and mathematical slips in `READING_FLAGS.tsv` as `his slip`, and leave recurring authorial orthography unflagged.
- **Decision:** Option (c).
- **Reason:** Preserves Grothendieck's voice and diplomatic accuracy while alerting downstream readers and editors to all genuine slips.

## 7. Slashed `l` in `Fl` (`scan031` L46; `scan034` L18–L19) and existing `\illegible{checked: ...}` (`scan033` L45)
- **Case:** On `scan031` L46 and `scan034` L18–L19, Grothendieck drew a diagonal pen stroke across typed `l` in `Fl` (disambiguating the shared French typewriter `1`/`l` key); base already encodes this cleanly (`\mathrm{F}\!\not{\mathrm{l}}` on `scan034`, `\mathrm{Fl}` on `scan031` where ink is a slight serif/pen touch). On `scan033` L45, base already contains `\xout{\illegible{checked: possible hat under a typewritten cancellation}}`, matching the smudged cancelled cell on the scan.
- **Decision:** Leave both untouched rather than churning already-valid diplomatic encodings.
