# Open decisions (066_IV_F)

1. **Overwritten characters on handwritten and typed leaves (`82_scan023`, `82_scan025`, `82_scan027`, `83_scan071`, `83_scan072`, `83_scan094`):**
   - *Options:* Record only the final standing glyph, or encode both overwritten layers via `\overtyped{old}{new}`.
   - *Decision:* Where both underlying and overwriting glyphs are legible on the closeup (e.g. `\mathfrak g` overwritten by `E`/`E'`, `u` overwritten by `\sigma`, `couple` overwritten by `paire`, `2` overwritten by `0`, typed `des` overwritten by handwritten `une`, typed `l` overwritten by handwritten `d`), encode with `\overtyped{old}{new}` so full mode retains both layers while reading mode prints the standing text cleanly.

2. **Slanted marginal notes (`83_scan071`, `83_scan072`):**
   - *Options:* Read rotated only or leave unrotated doubts open.
   - *Decision:* Rotated each slanted marginal note upright (`-48` degrees) before deciding (`perm. circ.`, `les deux rel.`, `comp. conn.`) and stored the rotated tight closeup as the `EXTRA` evidence image.

3. **Authorial mathematical and grammatical slips (`82_scan023`, `82_scan024`, `82_scan025`, `83_scan021`, `83_scan071`, `83_scan094`):**
   - *Options:* Silently regularize to the mathematically/grammatically expected reading, or keep plain ink and log in `READING_FLAGS.tsv`.
   - *Decision:* Kept every plain-ink slip untouched in the transcription (`dintéressant`, `la forme ... définis`, unbalanced `(`, `\varphi est associé`, `$2\varphi'(x',x')=2q'(x')$`, `$\rho_1=\omega$`, swapped `$\rho_1(\varepsilon_0)$`/`$\rho_0(\varepsilon_1)$`, `$\varepsilon_0$` for `$\varepsilon_1$`, dittography `qui/que`, uncancelled `la`) and logged all 11 in `READING_FLAGS.tsv` as `his slip`.

4. **FR-only diplomatic adjustments with no semantic EN change (`82_scan023` L6 `dintéressant` and L24 `bil`, `82_scan024` L6 `cela`, `83_scan072` L29 `comp. conn.`):**
   - *Options:* Force dummy EN edits or keep EN unchanged where the English translation already expresses the identical sense.
   - *Decision:* Left EN unchanged for those 4 FR-only orthography/abbreviation fixes and recorded EN changes in `CHANGES_EN.tsv` for all 60 items affecting English wording, math, or markup.
