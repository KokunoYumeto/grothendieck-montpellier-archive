# How the run worked: N34_10_34_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_130

Page: cote 34, scan 130. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:54:18 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-01 17:54:39 UTC  CROP  P01 P01_c01.jpg scan_box=519,36,970,128 size=700x143
2026-12-01 17:54:39 UTC  CROP  P06 P06_c01.jpg scan_box=64,731,690,976 size=700x274 on=page.jpg
2026-12-01 17:54:39 UTC  CROP  P06 P06_c02.jpg scan_box=148,929,702,1216 size=700x363 on=page.jpg
2026-12-01 17:54:39 UTC  CROP  P06 P06_c03.jpg scan_box=267,1078,618,1200 size=700x243 on=page.jpg
2026-12-01 17:55:09 UTC  READINGS  places=2 letters=4 seen_sha256=6868293aa45dc2d16c641d16309cd8b82f20fd31092058776e6526ea85b48c9e
2026-12-01 17:56:07 UTC  APPLY  places=2 changed=1 page_sha256=542d13244c327701d57634e910e13fdd6a71142453e00e465e8ece5cf3318f8b answers_sha256=81ef66c115e8c1ff364e531aa2607b8ccb25382a97ba2822021d6fd787145fae unknown_commands=0
2026-12-01 17:56:07 UTC  DONE  all conditions hold
2026-12-01 18:06:01 UTC  DONE  all conditions hold
```
