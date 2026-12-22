# Editorial decisions for `055_VI_P`

This return covers the 22 undecided Tier-2 mathematical places (`VI-001976` through `VI-001997`) on 10 scans of cote `157-3` (scans 167--171, 177, 180--183).

1. **Cancelled false start adjacent to a resolved doubt mark (`VI-001984`, scan 168 line 29).**
   - *Case:* The 3x crop of `$\unsure{{}_y\backslash X_i}$` shows a clear zigzag-cancelled single character immediately preceding plain `{}_y\backslash X_i`.
   - *Options:* Either drop the cancelled sign and write only `{}_y\backslash X_i`, or record the cancelled unreadable sign diplomatically alongside `{}_y\backslash X_i`.
   - *Decision:* Recorded `\deleted{\illegible{1}}{}_y\backslash X_i` in both FR and EN (matching existing `\deleted{\illegible{1}}` usage in cote `157-3` and Cheatsheet `05.6`), because diplomatic transcription preserves struck layers even when the cancelled letter underneath is unreadable.

2. **Plain authorial slips retained and logged (`VI-001990`, scan 180 line 20; `VI-001994`, scan 182 line 15).**
   - *Case:* On scan 180 line 20, the ink cleanly shows a single vertical prime `\(u'\)` (with zero star arms, contrasting with clear multi-stroke stars in `\(u^*\)` on lines 10 and 18). On scan 182 line 15, the subscript on `\(i\)` cleanly shows a lowercase `\(p\)` with closed right bowl (`\(\varphi i_p=f_1\)`), contrasting with the straight digit `\(1\)` in `\(f_1\)` beside it.
   - *Decision:* Per `READING_KNOWLEDGE.md` section 3, both plain ink forms (`\(u'\)` and `\(p\)`) are preserved verbatim in the page texts, and the mathematically intended readings (`\(u^*\)` and `\(1\)`) are logged in `READING_FLAGS.tsv` as `his slip`.

3. **Hasty arrow and limit-arrow strokes (`VI-001983`, scan 168 line 29; `VI-001985`, scan 169 line 7).**
   - *Case:* Both horizontal strokes show only minimal right-end thickening or a tiny upward tick rather than a full barbed arrowhead, whereas a plain dash or `\(\underline{\lim}\)` cannot stand mathematically at these places.
   - *Decision:* Following Cheatsheet `01.3` and `13.1`, both are transcribed as `\(\to\)` and `\(\varinjlim\)` with status `inferred`, `decided_by` starting with `SENSE`, and `confidence` set to `medium`.

4. **Scope discipline on neighbouring unmarked signs.**
   - *Case:* On scan 168 line 29, two additional morphism strokes (`\({}_y\backslash X-X\)`) appear unmarked outside `ITEMS.tsv`.
   - *Decision:* Only the 22 assigned `ITEMS.tsv` places were edited; unmarked neighbouring tokens were left untouched to respect the targeted `P`-packet contract.
