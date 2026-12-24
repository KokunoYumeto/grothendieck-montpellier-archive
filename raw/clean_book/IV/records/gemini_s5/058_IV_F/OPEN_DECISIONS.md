# Open Decisions — 058_IV_F

1. **Redacted administrative verso (`74_scan012.tex`):**
   - *Case:* The full scan shows an upside-down mimeographed university union/administrative meeting sheet crossed out diagonally with no Grothendieck mathematical writing on this face. Base FR and EN files contain the redaction notice `[Redacted: a private administrative document on the back of this sheet, not mathematics.]`.
   - *Decision:* Keep the redaction intact with 0 changes after visually verifying all four full-resolution strips for any hidden mathematical notes.

2. **Removing a non-existent line while preserving 1:1 line count (`77_scan007.tex` L4):**
   - *Case:* Line 4 of `77_scan007.tex` had `\mspage{\unsure{1}}`, which does not appear anywhere on the scan (confirmed on contrast-stretched crops of all margins and corners).
   - *Options:* Delete line 4 (breaking 1:1 line count) or replace line 4 with a TeX no-op comment `%`.
   - *Decision:* Replace line 4 with `%` in both FR and EN so no phantom page number is printed while preserving exact 5-line 1:1 correspondence.

3. **Struck hyphen doubt retained (`76_scan044.tex` L3):**
   - *Case:* On `76_scan044.tex` L3 (`\deleted{\unsure{\(2\)-cartes|\(2\) cartes} cellulaires}`), the horizontal cancellation stroke passes right across the gap between `2` and `cartes`, leaving a faint diagonal mark underneath that does not decisively settle whether a hyphen was written.
   - *Decision:* Retain the doubt mark inside struck text per editorial rule (resolve inside struck text only when every sign is plain on a tight crop).

4. **French orthographic typo without English lexical change (`74_scan037.tex` L40):**
   - *Case:* `derrière` -> `dérrière` fixes a silently normalized typing error in French only; English remains `behind` (while L40 in EN is still updated for `\handwritten{8}` and `\overtyped{E}{R}esearch`).
   - *Decision:* Record the French spelling correction in `EXTRA.tsv`, `CHANGES_FR.tsv`, and `READING_FLAGS.tsv` (`his slip`), without distorting English `behind`.
