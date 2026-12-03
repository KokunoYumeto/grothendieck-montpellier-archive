# How the run worked: Q157x3_28_157-3_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_28_157-3_141

Page: cote 157-3, scan 141. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:46 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=10
2026-12-03 20:43:54 UTC  CROP  P02 P02_c01.jpg scan_box=1123,178,1494,308 size=700x245
2026-12-03 20:43:54 UTC  CROP  P04 P04_c01.jpg scan_box=692,375,962,486 size=700x288
2026-12-03 20:43:54 UTC  CROP  P06 P06_c01.jpg scan_box=839,1091,1195,1202 size=700x218
2026-12-03 20:43:54 UTC  CROP  P08 P08_c01.jpg scan_box=608,1445,1075,1613 size=700x252
2026-12-03 20:43:54 UTC  CROP  P08 P08_c02.jpg scan_box=518,1662,683,1805 size=700x607
2026-12-03 20:43:55 UTC  CROP  P08 P08_c03.jpg scan_box=593,1845,840,1987 size=700x402
2026-12-03 20:43:55 UTC  CROP  P08 P08_c04.jpg scan_box=811,1839,1153,1964 size=700x256
2026-12-03 20:44:07 UTC  READINGS  places=4 letters=4 seen_sha256=548cfbfb8ea3cfa090e911335da53958bcde8cc3e1dedff93fc777a3fc207fca
2026-12-03 20:44:23 UTC  APPLY  places=4 changed=3 page_sha256=cff1cccf655830cccf843081b363775b64ebb94fe2ec61a0aed1e05197070315 answers_sha256=8258c7eda515b21c9c190b34c838197982d7f9f4cefa35b694dcca9bf56e5a8c unknown_commands=0
2026-12-03 20:44:23 UTC  DONE  all conditions hold
2026-12-03 20:44:38 UTC  DONE  all conditions hold
```
