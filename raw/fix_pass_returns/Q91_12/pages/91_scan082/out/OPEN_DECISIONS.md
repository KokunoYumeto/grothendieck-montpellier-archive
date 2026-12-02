P01 and P21. Each continuous gathering stroke is rendered once as an insertion. P01 has one open balloon contour and P21 has one hooked baseline returning to its insertion point.
P07. The two short parallel strokes after la have no left upright or distinct wave like the barred m on scan 79. Their role in the phrase is même. The transcription retains the two strokes.
P22. The alternatives were to infer a closing square bracket from the opening one or transcribe the single curved closing stroke. Only one stroke is present.
X01. The rule extends under the end of soit. The letters there share one pen movement. The boundary before it is the nearest letter boundary to the start of the rule.
X03, hand resolution of an overlapping locator. The unique locator in extra.tsv shares qu. cpt and tt with P25 and P26. The edit itself affects only et. Removing the shared context from the TSV makes its locator ambiguous. For this row the script located the full unaltered phrase as usual, then applied the substitution only to et. The overlap, brace, and whole-page checks ran on that narrower span. To repeat that step with the supplied apply.py, insert these four lines immediately after e = s + len(before), at the same indentation as that assignment, for this page only.

```python
if n == 3 and before == "qu. cpt, et tt" and after == r"qu. cpt, \uuline{et} tt":
    s += len("qu. cpt, ")
    e, after = s + 2, r"\uuline{et}"
    assert old[s:e] == "et"
```
