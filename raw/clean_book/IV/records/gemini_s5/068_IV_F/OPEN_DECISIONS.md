# Open decisions — task `068_IV_F`

1. **Direct overwrites encoded with `\overtyped{old}{new}`.**
   - *Case:* Across notebooks 83 and 84, Grothendieck frequently corrects a single letter or symbol by writing the new glyph directly on top of the old one without a separate strike-through (e.g. $\epsilon$ over $\pi$ on `83_scan172.tex` L34; $\sigma$ over $u$ on `83_scan174.tex` L38; $u$ over $\pi$ and $\epsilon$ over $u$ on `83_scan175.tex` L14–15, L21; $f$ over $\alpha$ and $\alpha$ over $B$ on `84_scan076.tex` L17–18, L24–26, L32; $P$ over $E$ and $f$ over $\alpha$ on `84_scan077.tex` L5, L11). Earlier first-pass pages either omitted the underlying letter or encoded it as `\deleted{old}new` as if the old letter stood before the new one.
   - *Options:* (a) keep `\deleted{old}new`, (b) use `\overtyped{old}{new}`.
   - *Decision:* Applied `\overtyped{old}{new}` uniformly wherever one sign is written directly on top of another, matching `archive.sty` and the task instructions (`\overtyped{old}{new}`, never `\over{}`).

2. **English propagation for purely French orthographic changes.**
   - *Case:* Two French corrections do not alter the corresponding English text: `83_scan175.tex` L19 (`Elle` $\to$ `\overtyped{A}{E}lle`, where English has `It`) and `83_scan197.tex` L32 (`donc ds` $\to$ `donc dans`, where English already has `thus in`).
   - *Options:* (a) introduce artificial English edits, (b) leave those two English lines untouched while carrying all mathematical and lexical changes on the same pages into `out/pages/en/`.
   - *Decision:* Left those two English lines unchanged so the English says faithfully what the French says without fabricating English overwrites; both pages still have all remaining FR edits carried into `out/pages/en/` and logged in `CHANGES_EN.tsv`.

3. **Archivist foliation number `196` on `83_scan197.tex` L45.**
   - *Case:* The base text encoded the bottom-left archivist pencil sheet number `196` as `\margin{196}`, whereas scans `83_scan172`–`177` and `84_scan043`, `074`, `076`, `077` encode the identical archivist foliation hand as `% archive sheet number: N`.
   - *Options:* (a) retain `\margin{196}`, (b) convert to `% archive sheet number: 196`.
   - *Decision:* Converted `\margin{196}` to `% archive sheet number: 196` in both FR and EN (`EXTRA-IV-C068050`), preventing a non-authorial foliation number from typesetting as a Grothendieck marginal note.

4. **Plain-ink authorial slips retained and flagged.**
   - *Case:* Sixteen places show plain, unambiguous ink that cannot hold as mathematics or standard French (e.g. `\pi\epsilon(x))` on `83_scan172.tex` L31; missing superscript `$0$` on `$E$` on `83_scan173.tex` L8, L10; `involution de $F$` on `83_scan174.tex` L26; `d'autre par` on `83_scan175.tex` L24; `une couple` and `f^0(u_1x_1),` on `83_scan176.tex` L18, L28; `$\lambda E_i^0$` on `83_scan177.tex` L22; repeated `$t_{24},t_{24}$` on `83_scan197.tex` L40; `$\psi_1(x_1)\psi_{1}(x_2)$` on `84_scan074.tex` L17; un-updated `$\alpha$` and `$B$` after mid-page renaming on `84_scan076.tex` L17, L18, L24, L30; `$P_1*P_2$` domain on `84_scan077.tex` L5).
   - *Decision:* Kept every plain-ink reading faithfully in the transcription and recorded all 16 in `READING_FLAGS.tsv` as `sure` / `his slip`.

5. **Genuinely ambiguous places kept as `\unsure` or `\illegible{checked: ...}`.**
   - *Case:* `\unsure{mbres|membres}` (`83_scan172.tex` L34), `\unsure{généralt|généralement}` (`83_scan172.tex` L41), `\unsure{mbre|membre}` (`83_scan175.tex` L37), and `\unsure{u_2|x_2}` (`84_scan076.tex` L25) remain open on closeups and were retained; dense black scratch-outs on `83_scan176.tex` L11, L14 and `84_scan077.tex` L7 were marked `\deleted{\illegible{checked: ...}}`.
