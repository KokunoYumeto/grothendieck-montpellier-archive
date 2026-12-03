# Original checker exceptions

The supplied checker was run without modification. Every residual flagged page is documented below. A tool limitation is distinguished from malformed source TeX; no correct mathematics was changed merely to silence the checker.


## review_147_129

# Original checker exceptions: 147 and 129

All 300 assigned pages have exact source line counts. The original checker flags 12 pages, all accounted for below. Exact paired line text is in CHECKER_EXCEPTIONS.tsv. No source mathematics is corrected.

- **147_scan038, lines 19, 21:** Barred m and plural =_{\mathrm s} are verbal même/mêmes; translated as same. SIGN does not cover every typographical form.
- **147_scan044, lines 10:** Plural verbal =_{\mathrm s} -> same; no mathematical equality changes.
- **147_scan060, lines 18:** Half word sign inside the semidirect-product label -> semi-. It shares a larger displayed span.
- **147_scan094, lines 3:** Expand ordinary superscript necessarily and verbal = meaning same. The checker treats the word span as $#^{#}$.
- **147_scan115, lines 37:** Within the displayed verbal definition, = before codimension means même; English expands the same.
- **147_scan123, lines 25:** Moving local before immersion changes text/unsure command order only; all drawing geometry and mathematical labels remain identical.
- **147_scan136, lines 11:** Ordinary ordinal 2^{ième} -> second with no residual superscript.
- **147_scan150, lines 4, 20, 24:** Half signs -> semi-; illegible{indice} -> illegible{index}. The mask omits illegible. The independent real comma discrepancy at9 was repaired.
- **147_scan155, lines 6, 10:** Ordinary ordinal 2^{ième} -> second; half word sign -> semi-.
- **147_scan170, lines 33, 45:** Diagram node coc. -> cocartesian. Plain node text inside the hbox/display is not masked.
- **129_scan047, lines 12, 20, 36, 48, 49:** The regex treats the second backslash of \\[-0.4ex] as display opener \[ and absorbs translated prose after the drawing.
- **129_scan102, lines 14:** Verbal = shares a math span with the uncertain rg/rang abbreviation. English gives the same plus rank/rank; notation is unchanged.

## Source syntax requiring edition-only repair

- 147_scan026 L5: undefined spacing command `\qquadM`; separate spacing and M.
- 147_scan137 L37: nested rotated TikZ picture in arrow label; use equivalent rotatebox.
- 147_scan152 L37: ordinary underlined générisation/generization arrow label is in math context; wrap the label in text mode so both French accented letters are present.
- 129_scan100 L27: existing arrow targets blank cell; explicitly instantiate the empty cell.
- 129_scan106 L5–7,18–20: remove redundant math-array wrappers outside math around complete TikZ diagrams.
- 129_scan110 L4: undefined `\longrightarrowG`; separate arrow and G. Lines35–37 also place a math array and left brace outside math; supply explicit delimiters.
- 129_scan115 L3,5,13: math-only Roman heading outside math; add delimiters.

These repairs are recorded in presentation patch JSON; raw French and English retain the source forms.


## review_algebra

# Structural checker exceptions

The unmodified source/tools/check_pages.py was applied to all 190 allocated pairs through finalize_review.py. STRUCTURAL_CHECK.tsv preserves every result. Page marks, transcription-mark counts, relative brace balances, physical line counts, and newline counts all pass. Four residual flags were inspected:

## 63_scan033:5,7 — nested math in text boxes

The flat dollar-math regex pairs dollars from different nested mbox/hbox constructions. It consequently captures handwritten prose such as le diviseur de and est lisse sur as mathematics. The English the divisor of and is smooth over are necessary translations. Mathematical expressions and drawing code are unchanged.

## 16_scan027:23 — quoted arrow text

The diagram skeleton removes braced text but does not mask the unbraced quoted TikZ arrow label. The source épim is expanded to epimorphism. Only the text label changes; endpoints, direction, arrows, and mathematical nodes agree.

## 49_scan009:11,19 — prose signs written in math syntax

The source chang$^{\mathrm{mt}}$ becomes change, and $\overline{\mathrm m}$ becomes same. Both are required prose expansions. Word masking turns the superscript into $^{#}$ and normalizes the roman-m braces in a form the SIGN regex misses. No mathematical expression was removed.

## 97_scan014:23–24 — table spacing mistaken for display math

The source row break \\[1ex] is read as an opening display delimiter beginning at its second backslash. The regex then captures prose, so de sorte que l'on a simplement / so that one simply has is falsely reported as a formula difference. The table and mathematical expressions agree.

## Corrected actual English defect

49_scan006:16 lacked the closing brace of uline{Corollary}; it is repaired. Nine missing final blank lines are restored. All 35 already-English pages are byte-identical to their source. None of these exceptions authorizes changing a French or mathematical reading.

Compilation and rendered-page results are separate from this structural review and are complete in LAYOUT_QA.md and BOOK_QA.tsv. All 16 editions have current two-pass build receipts, no overfull boxes above 2 pt, no missing characters, and no ink outside the sheet at the 0.01 pt measurement tolerance. All planned repaired-page and distributed samples have recorded actual image views. The four checker limitations above remain documented rather than altering faithful source readings.


## review_topology

# Original checker exceptions

All168 pages retain exact source line counts. The unchanged original checker reports148 OK and20 formula failures. Each of the20 is a lexical false positive described below, not evidence that the French is malformed. The instruction to retain correct word-sign translations conflicts with requiring this checker to report zero; correct translations are retained and all failures disclosed. No formula is corrected to make the checker pass.

Run `python deliverable/review_topology/checker_repro.py PAGE` from the task root to reproduce a specific failure and inspect the exact masked spans. The original checker itself is unchanged.

## 150_scan012, line(s)30

Superscript word ending p$^{\mathrm{ts}}$ is masked as $^{#}$, which SIGN does not accept.

## 150_scan037, line(s)15

Word-sign \(=\) (même) is translated even; SIGN only recognizes dollar-delimited signs.

## 150_scan039, line(s)6;71

MATH starts a false display at the second slash of \\[-.2ex], swallowing translated prose; also fails to recognize word-sign \(=\).

## 150_scan041, line(s)40

The abbreviation loc.\(^{t}\) is expanded locally; SIGN does not strip the parenthesis delimiters.

## 150_scan044, line(s)14;18

False display matches start at the second slash of \\[-.8ex] and \\[-.5ex], swallowing ordinary translated prose.

## 150_scan055, line(s)9

The word prefix $\tfrac12$ becomes semi-; SIGN recognizes frac12 but not tfrac12.

## 150_scan058, line(s)57

The second slash of \\[-.1cm] starts a false display match through later translated prose.

## 150_scan066, line(s)8;28

Superscript word endings \({}^t\) become mutually/strictly; SIGN does not recognize parenthesis-delimited word endings.

## 150_scan070, line(s)53

Ordinary French prose inside hbox is translated, but hbox is absent from WORDY.

## 150_scan071, line(s)6;7

Ordinary French prose inside hbox is translated, but hbox is absent from WORDY.

## 150_scan074, line(s)41

Ordinary French prose inside hbox is translated, but hbox is absent from WORDY.

## 150_scan083, line(s)41

The second slash of \\[-.4ex] starts a false display match through subsequent translated prose.

## 145_scan013, line(s)12

The second slash of \\[4pt] starts a false display match, which reaches translated prose.

## 143_scan005, line(s)28–49

Ordinary TikZ node prose lies inside an outer display; the checker does not mask node-text content.

## 143_scan016, line(s)18

The second slash of \\[-.3ex] starts a false display match, which reaches translated prose.

## 143_scan022, line(s)3

The mixed word-sign $=T$ means the same T. Correct English drops only the word-sign and retains $T$; the checker rejects the resulting new span.

## 120_scan003, line(s)35;37;42;50

Barred m written with mathrm and superscript word endings masked to # are not recognized by SIGN.

## 120_scan016, line(s)6;10

Word-ending mathrm loc/resp superscript t is masked before SIGN is tested, so the accepted-abbreviation pattern cannot match.

## 120_scan017, line(s)5

Word-ending mathrm loc superscript t is masked before SIGN is tested.

## 120_scan020, line(s)4

Word-ending mathrm loc superscript t is masked before SIGN is tested.

