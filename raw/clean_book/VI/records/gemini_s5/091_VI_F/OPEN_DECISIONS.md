# Open Decisions — Task 091_VI_F (`134-4/60..71`)

All 12 pages in this task belong to *Pursuing Stacks* (typescript pages 147--158, written in English by Grothendieck). Consistent conventions applied across every page of the packet:

1. **Mechanical typewriter Shift-release bounce (`The`, `These`, `One`)**:
   - *Observation*: On `134-4_scan060` L24 (`The`), `scan061` L16 and L45 (`The`), `scan063` L31 (`These`), `scan064` L15 (`One`), and `scan070` L11, releasing the Shift key right after an initial capital leaves faint high upper serifs above the second letter (`h`/`n`).
   - *Decision*: Treated as a mechanical typewriter artifact and not marked as an overtype, except on `scan062` L7 (`T\overtyped{H}{h}e`), where a full shifted capital `H` was typed and then explicitly backspaced and overtyped with lowercase `h` (correcting base's inverted `T\overtyped{h}{H}e`).

2. **Hand-slashed `l` in `Fl(...)`**:
   - *Observation*: Grothendieck routinely types `Fl(...)` and draws a diagonal pen stroke through `l` (`scan061` L17, `scan062` L26 and L42, `scan063` L34, `scan064` L11, L38, L45, `scan067` L43, `scan068` L34, L38, L41, L45, `scan069` L28, `scan071` L7). On `scan064` L37 he typed plain `Fl(A^)` without the slash, which the base misread as digit `F1`.
   - *Decision*: Kept the existing `Fl` / `F\overtyped{l}{\ell}` notation where accurate, resolved `scan062` L42 `F\unsure{l}` to `Fl`, and corrected `scan064` L37 `\mathrm{F1}` to `\mathrm{Fl}`.

3. **Typewriter `O-connected` vs `0-connected`**:
   - *Observation*: Grothendieck's typewriter uses capital `O` for zero; the base uses `0-connected` on `scan060`, `scan061`, `scan063` and `O-connected` on `scan062`.
   - *Decision*: Preserved the base choice per page without churning `O` vs `0` as EXTRA edits, since the glyph is identical on this typewriter.

4. **FR/EN mirroring on English-written pages**:
   - *Observation*: Base FR and EN files are identical on 11 of 12 pages (`060`, `061`, `063`--`071`) and differ only in `scan062` L42 (`\margin{\unsure{cf. lemme} p.268}` in FR vs `\margin{\unsure{cf. lemma} p.268}` in EN).
   - *Decision*: Mirrored every text and mathematical ink correction verbatim into both `out/pages/fr/` and `out/pages/en/`, while writing new `\illegible{checked: ...}` descriptions in French in FR pages and in English in EN pages, and keeping the `lemme|lemma` vs `lemma|lemme` language ordering in `scan062` L42.

5. **Plain-ink authorial slips and recurring English spellings**:
   - *Observation*: Genuine mathematical slips (`h_M` for $h_{\mathcal{A}}$ on `scan062` L44 and `scan063` L9; `target` for `source` on `scan064` L42; missing opening parenthesis in `Fl(Cat))` on `scan064` L45; `AxC -> A` for $A \times C \to C$ on `scan066` L32; `$f_Y$` for $u_Y$ on `scan068` L16; `$i_W$` for $i_A$ on `scan070` L9; `diagram (12)` for $(11)$ on `scan070` L15; `condition b)` for `a)` on `scan070` L20) and garbled mechanical typos (`by terms of`, `dourse`, `satifies`, `isomorphims`, `néeded`, `isomorphismefor`) appear in plain ink.
   - *Decision*: Kept the ink verbatim in the transcription and recorded all 15 in `READING_FLAGS.tsv` as `his slip`. Grothendieck's recurring idiosyncratic spellings (`standart`, `does'nt`, `hav'nt`, `developped`, `caracterization`, `embarassment`, `unadequate`, `richess`) were left untouched without flagging.

6. **Remaining genuinely illegible / open characters (medium confidence)**:
   - All 12 medium-confidence EXTRA rows mark characters that remain genuinely obscured under dense pen zigzags, double x-cancellations, or heavy overtypes (`scan061` L32, `scan062` L42 final vowel of `lemme|lemma`, `scan065` L41, `scan066` L19 end, `scan067` L7 and L22, `scan068` L10, `scan069` L14, `scan070` L37 and L47, `scan071` L9 both positions). None was guessed beyond what the pixels support.
