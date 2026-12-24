# Open Decisions (`151_VI_F`)

1. **`157-4_scan219.tex` L27 (`\inserted{(p.~\unsure{19|18})}`):**
   - *Case:* Enlarged inspection shows a crisp `1` followed by a thick, retraced second digit with a rounded bottom belly and small upper loop compatible with either a heavy `8` or a retraced `9`/`5` (referencing cor. 2 of th. 1, §1).
   - *Options:* Force `18` or `19` from external page numbering, or retain the doubt mark.
   - *Decision:* Retained `(p.~\unsure{19|18})` unchanged because the ink of the second digit does not unambiguously resolve between `18` and `19`.

2. **`157-4_scan220.tex` L5 (`\deleted{\unsure{pour ce}}`):**
   - *Case:* The first struck word reads `pour` (initial vertical stem with tall right loop matching `Pour` on L11), while the second struck word under the single horizontal strikeout bar shows three low x-height curves compatible with `ce`, `ceci`, or `cela` without a distinct `l` ascender or `i` dot.
   - *Options:* Commit to one of `pour ce`, `pour ceci`, `pour cela`, or retain the base doubt mark.
   - *Decision:* Retained `\deleted{\unsure{pour ce}}` unchanged because the second struck word remains genuinely ambiguous under the strikeout bar.

3. **`157-4_scan221.tex` L28 (`(\unsure{7|4}.1.4.)`) & `157-4_scan222.tex` L5 (`\inserted{d'exactitude} (\unsure{7|4}.1.1.)`):**
   - *Case:* On `221` L28, the first digit superimposes a curved `7` arch and horizontal crossbar with a closed triangular `4`-like diagonal (while `7.1.4. a)` is cited two lines later on `222` L5). On `222` L5, the reference `(?.1.1.)` is clearly unstruck beneath the insertion bracket of `d'exactitude` (base falsely marked it `\deleted`), and its first digit shows the same triangular `4`/`7` stroke shape while the middle digit is a slim hooked stroke close to `1` (or `2`, cf. `(7.2.1.)` on MS p. 98).
   - *Options:* Force `7` or `4` in ink, or mark the digit ambiguity explicitly.
   - *Decision:* Kept `(\unsure{7|4}.1.4.)` on `221` L28 and changed `\deleted{(7.1.1.)}\inserted{d'exactitude}` to `\inserted{d'exactitude} (\unsure{7|4}.1.1.)` on `222` L5, faithfully removing the false deletion while preserving the genuine `7|4` ink doubt.

4. **`157-4_scan223.tex` L5 (`(\unsure{faiblement|au sens} : modérément saturé)`):**
   - *Case:* The unstruck parenthetical gloss before `: modérément saturé` consists of ultra-flattened cursive strokes: a short initial token with a tiny descender tick and baseline dot followed by a flattened second word with one curved-left ascender (`d`/`t`/`h`). Neither `faiblement` nor `au sens` nor other candidates (`bien entendu`, `par ex.`) match every stroke unambiguously.
   - *Options:* Replace with an unverified guess or retain the existing doubt mark.
   - *Decision:* Retained `\unsure{faiblement|au sens}` unchanged (not `\illegible{checked: ...}`, since the ink is clean and unstruck, only severely flattened).

5. **FR-only orthographic/slip edits (`221` L7 `il l existe`, `222` L19 `fact. directs.`, `229` L5 `soi\deleted{en}t`):**
   - *Case:* On `221` L7, the unstruck stray `l` in `il l existe` has no distinct English word equivalent (`there therefore exists`); on `222` L19, base EN already translated `fact. directe.` correctly as `direct factors.`; on `229` L5, converting French plural `soient` to singular `soi\deleted{en}t` leaves English `let` invariant (`\unsure{let}` -> `let` is mirrored in `CHANGES_EN.tsv`).
   - *Options:* Introduce artificial distortions in English or leave `221` L7 and `222` L19 unmirrored in `CHANGES_EN.tsv`.
   - *Decision:* Left `EXTRA-VI-C151029` (`221` L7) and `EXTRA-VI-C151040` (`222` L19) FR-only; all semantic, structural, and uncertainty changes across all 12 pages are mirrored 1:1 in EN.
