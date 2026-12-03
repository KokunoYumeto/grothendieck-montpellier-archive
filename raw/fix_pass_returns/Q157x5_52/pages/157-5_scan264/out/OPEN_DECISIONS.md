X01, X02 and X04. Each lower stroke has a hook or wave below a straighter bar. I used $\overline{\mathrm m}$ for the manuscript abbreviation of même in these three phrases. The cardinal equations elsewhere on the page have two plain bars.
P11 (X03). I kept the second, low π because its cap and leg remain distinct from the upper π. The closing parenthesis meets it without a separate cancellation stroke. On scan 261 the corresponding cancelled subscripts have an additional zigzag.
The checkpoint interval and the instruction mentioning a checkpoint in the final call would conflict before 45 minutes. I apply the explicit 45-minute cadence and run the checkpoint command in the final call only if a checkpoint is due. The final ZIP is verified and copied by finish.py.
X01 needs the following formula as a locator because “la $=$ condition pour” occurs twice and the first occurrence begins a line. The stock application rejected the unchanged locator because P02 decides that formula. I kept the exact, unique before text in extra.tsv, located the full match, and trimmed the identical formula suffix from both sides of the actual edit. This kept the two decisions disjoint. The one-off adjustment to the extra matching branch, immediately after computing e, was:

```python
if n == 1:
    context = r"$(\mathcal F^{\unsure{\pi}})$"
    assert before.endswith(context) and after.endswith(context)
    e -= len(context)
    after = after[:-len(context)]
```
