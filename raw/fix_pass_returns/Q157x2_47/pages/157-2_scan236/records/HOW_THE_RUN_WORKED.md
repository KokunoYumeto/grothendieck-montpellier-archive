# How the run worked: Q157x2_47_157-2_236

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_47_157-2_236

Page: cote 157-2, scan 236. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:55 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=25
2026-12-03 16:03:17 UTC  CROP  P02 P02_c01.jpg scan_box=765,180,939,250 size=700x282
2026-12-03 16:03:17 UTC  CROP  P08 P08_c01.jpg scan_box=1384,644,1575,727 size=700x304
2026-12-03 16:03:18 UTC  CROP  P10 P10_c01.jpg scan_box=1064,930,1414,1022 size=700x184
2026-12-03 16:03:18 UTC  CROP  P14 P14_c01.jpg scan_box=258,1304,378,1389 size=700x496
2026-12-03 16:03:19 UTC  CROP  P19 P19_c01.jpg scan_box=1074,1462,1156,1564 size=563x700
2026-12-03 16:03:19 UTC  CROP  P24 P24_c01.jpg scan_box=1241,1796,1426,1869 size=700x276
2026-12-03 16:03:20 UTC  CROP  X01 X01_c01.jpg scan_box=1451,1175,1514,1224 size=700x544 on=G03
2026-12-03 16:03:20 UTC  CROP  X02 X02_c01.jpg scan_box=684,1399,756,1453 size=700x525 on=G04
2026-12-03 16:03:21 UTC  CROP  X03 X03_c01.jpg scan_box=1365,1579,1476,1740 size=483x700 on=G04
2026-12-03 16:04:49 UTC  READINGS  places=6 letters=6 seen_sha256=b99683a086a14bf2c959f1851a099525f2df1bd46ea8880b238f348d92545a2a
2026-12-03 16:08:28 UTC  APPLY  places=6 changed=8 page_sha256=5e4025fe896287a03ecd20f6716f3279f320fee5eb9beda1cdf2665e634326b8 answers_sha256=76b9cb70b2c400836b308d5199eb17f6dcdf70bb854e81b5d32d821aa2bacc5c unknown_commands=0
2026-12-03 16:08:28 UTC  DONE  all conditions hold
2026-12-03 16:30:52 UTC  DONE  all conditions hold
```
