At the page break the short hom at the end of scan 58 matches l'hom in G01. Together with the descending q in canonique the phrase reads un hom canonique, continuing across the sheets.
The overbar on T, the arch gathering f_*^{ét}(T) and the long line cancelling the fibre calculation are separate strokes. No separate bars appear above the two low s's or k(s) within that cancellation. P25's heavy underline is retained: its right-hand mate is missing in that equality.
In G04 a short marginal-style qualification opens with a square bracket and closes before et. The possible question mark touching the closing hook stays doubtful. The raised (S) later in the line belongs to base. The following on at the right edge leads directly to conclut.
The mark between la and chose repeats the two-stroke abbreviation for même after la on this page and after de on scan 56. The final formula instead has a wave above a headed arrow, written with the standard LaTeX command \xrightarrow{\sim}.

The supplied apply.py stopped on extra row 1 because the unique context for pour includes two listed neighbours. The interval actually changed is strictly between them. The same issue arises with the bracket, et and the barred m. Keeping the original answers, inputs and all five context-bearing extra rows, I used the packet's manual fallback: resolve each before string uniquely, strip identical context, and run the original brace, overlap and page checks on the actual change. No packet script or generated place coordinates were edited. To reproduce this application in memory, insert the following lines just after e = s + len(before) in the unlisted-extra branch of tools/apply.py, with the same indentation as that assignment.

```python
if any(s < b and a < e for a, b in taken):
    while s < e and after and old[s] == after[0]:
        s += 1
        after = after[1:]
    while s < e and after and old[e-1] == after[-1]:
        e -= 1
        after = after[:-1]
```
