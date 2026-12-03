# How the run worked: Q157x5_04_157-5_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_04_157-5_020

Page: cote 157-5, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:49 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 15:26:47 UTC  CROP  P01 P01_c01.jpg scan_box=449,179,689,423 size=689x700
2026-12-03 15:26:47 UTC  CROP  P01 P01_c02.jpg scan_box=690,252,793,419 size=432x700
2026-12-03 15:26:47 UTC  CROP  P04 P04_c01.jpg scan_box=687,965,874,1067 size=700x382
2026-12-03 15:26:48 UTC  CROP  P06 P06_c01.jpg scan_box=327,1333,495,1438 size=700x438
2026-12-03 15:26:48 UTC  CROP  P07 P07_c01.jpg scan_box=925,1248,1232,1319 size=700x162
2026-12-03 15:26:48 UTC  CROP  P09 P09_c01.jpg scan_box=882,1425,1265,1530 size=700x192
2026-12-03 15:26:48 UTC  CROP  P09 P09_c02.jpg scan_box=1228,1340,1661,1497 size=700x254
2026-12-03 15:26:49 UTC  CROP  P10 P10_c01.jpg scan_box=927,1591,1159,1678 size=700x262
2026-12-03 15:26:49 UTC  CROP  P12 P12_c01.jpg scan_box=615,1711,835,1804 size=700x296
2026-12-03 15:26:49 UTC  CROP  P14 P14_c01.jpg scan_box=1387,1647,1596,1734 size=700x291
2026-12-03 15:26:50 UTC  CROP  P18 P18_c01.jpg scan_box=579,2233,1040,2358 size=700x190
2026-12-03 15:26:50 UTC  CROP  P18 P18_c02.jpg scan_box=1020,2218,1376,2355 size=700x269
2026-12-03 15:26:50 UTC  CROP  P19 P19_c01.jpg scan_box=29,1448,499,2049 size=547x700 on=G04
2026-12-03 15:28:10 UTC  READINGS  places=10 letters=10 seen_sha256=bd41b17f43c55246876eb16ee3131eda47bc5d67cabde8e3236c97f288922cc7
2026-12-03 15:30:22 UTC  APPLY  places=10 changed=10 page_sha256=d71db75fce2226a9dc0ca1a96024c6bd3b783abf7af74ce6e11e806ec504db1a answers_sha256=178cf241c97c3d396e1abf5cac9fc5e8824e2ec8e7161e738a3b1e59daa43d74 unknown_commands=0
2026-12-03 15:30:22 UTC  DONE  all conditions hold
```
