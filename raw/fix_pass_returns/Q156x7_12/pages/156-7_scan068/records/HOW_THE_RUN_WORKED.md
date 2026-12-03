# How the run worked: Q156x7_12_156-7_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_12_156-7_068

Page: cote 156-7, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:05:50 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=15
2026-12-03 15:07:02 UTC  CROP  P01 P01_c01.jpg scan_box=584,198,732,309 size=700x525
2026-12-03 15:07:02 UTC  CROP  P01 P01_c02.jpg scan_box=780,193,1026,309 size=700x330
2026-12-03 15:07:02 UTC  CROP  P02 P02_c01.jpg scan_box=696,318,805,421 size=700x661
2026-12-03 15:07:02 UTC  CROP  P03 P03_c01.jpg scan_box=1000,406,1317,487 size=700x179
2026-12-03 15:07:02 UTC  CROP  P04 P04_c01.jpg scan_box=1343,477,1440,576 size=686x700
2026-12-03 15:07:02 UTC  CROP  P05 P05_c01.jpg scan_box=1039,600,1236,698 size=700x348
2026-12-03 15:07:03 UTC  CROP  P07 P07_c01.jpg scan_box=772,926,966,1004 size=700x281
2026-12-03 15:07:03 UTC  CROP  P08 P08_c01.jpg scan_box=1419,893,1494,974 size=648x700
2026-12-03 15:07:03 UTC  CROP  P09 P09_c01.jpg scan_box=1126,1006,1349,1140 size=700x421
2026-12-03 15:07:03 UTC  CROP  P09 P09_c02.jpg scan_box=882,1184,972,1299 size=548x700
2026-12-03 15:07:03 UTC  CROP  P10 P10_c01.jpg scan_box=427,1365,667,1447 size=700x239
2026-12-03 15:07:04 UTC  CROP  P11 P11_c01.jpg scan_box=536,1780,888,1867 size=700x173
2026-12-03 15:07:04 UTC  CROP  P12 P12_c01.jpg scan_box=269,1881,646,1974 size=700x173
2026-12-03 15:07:04 UTC  CROP  P13 P13_c01.jpg scan_box=1302,1852,1607,1945 size=700x213
2026-12-03 15:07:04 UTC  CROP  P14 P14_c01.jpg scan_box=664,1964,904,2035 size=700x207
2026-12-03 15:07:04 UTC  CROP  P15 P15_c01.jpg scan_box=896,2035,1063,2176 size=700x591
2026-12-03 15:07:05 UTC  CROP  P15 P15_c02.jpg scan_box=1112,2029,1230,2123 size=700x558
2026-12-03 15:07:05 UTC  CROP  P15 P15_c03.jpg scan_box=501,2176,1050,2290 size=700x145
2026-12-03 15:07:48 UTC  READINGS  places=14 letters=25 seen_sha256=9881a507c4433063340a10b45962294c62d1a76a68bf4169f1d3e2e8816730d5
2026-12-03 15:08:01 UTC  CROP  X01 X01_c01.jpg scan_box=1189,1532,1421,1772 size=677x700 on=page.jpg
2026-12-03 15:09:37 UTC  APPLY  places=14 changed=9 page_sha256=eeadfff78f49b60307096c9bcdbe353d59816177b35ad0921ff3c4e0eacb647e answers_sha256=15e678b397960a243ee5598592739283f5f41ca2e6e537572f80e3c3d6d7e973 unknown_commands=0
2026-12-03 15:09:37 UTC  DONE  all conditions hold
```
