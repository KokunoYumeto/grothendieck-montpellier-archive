# How the run worked: Q157x3_25_157-3_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_25_157-3_126

Page: cote 157-3, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 17:41:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: P18 (none (G03 x0.62)), P20 (none (G03 x0.62)).

## The log

```
2026-12-03 17:18:28 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=28
2026-12-03 17:21:37 UTC  CROP  P08 P08_c01.jpg scan_box=1284,344,1506,523 size=700x564
2026-12-03 17:21:37 UTC  CROP  P14 P14_c01.jpg scan_box=546,867,721,971 size=700x416
2026-12-03 17:21:37 UTC  CROP  P16 P16_c01.jpg scan_box=1154,844,1331,943 size=700x392
2026-12-03 17:21:37 UTC  CROP  P17 P17_c01.jpg scan_box=219,1048,347,1129 size=700x443
2026-12-03 17:21:37 UTC  CROP  P19 P19_c01.jpg scan_box=1164,1381,1288,1457 size=700x429
2026-12-03 17:21:38 UTC  CROP  P21 P21_c01.jpg scan_box=674,1517,830,1599 size=700x368
2026-12-03 17:21:38 UTC  CROP  P22 P22_c01.jpg scan_box=589,1581,1073,1686 size=700x152
2026-12-03 17:21:38 UTC  CROP  P24 P24_c01.jpg scan_box=744,1804,969,1878 size=700x230
2026-12-03 17:21:38 UTC  CROP  P28 P28_c01.jpg scan_box=253,2238,455,2325 size=700x301
2026-12-03 17:21:38 UTC  CROP  P29 P29_c01.jpg scan_box=7,529,287,1116 size=334x700
2026-12-03 17:21:38 UTC  CROP  P29 P29_c02.jpg scan_box=7,3,275,574 size=329x700
2026-12-03 17:21:39 UTC  CROP  P29 P29_c03.jpg scan_box=11,1681,287,2275 size=325x700
2026-12-03 17:21:39 UTC  CROP  P29 P29_c04.jpg scan_box=7,1095,295,1737 size=314x700
2026-12-03 17:21:39 UTC  CROP  P30 P30_c01.jpg scan_box=450,924,1073,1076 size=700x171
2026-12-03 17:21:39 UTC  CROP  P30 P30_c02.jpg scan_box=1041,896,1668,1064 size=700x188
2026-12-03 17:25:51 UTC  READINGS  places=13 letters=13 seen_sha256=310c40f55cfd35ec293055844ded1db3e830d429b732911d5757b431b5379097
2026-12-03 17:31:15 UTC  CROP  X01 X01_c01.jpg scan_box=307,2012,468,2117 size=700x457 on=G03
2026-12-03 17:34:39 UTC  APPLY  places=13 changed=11 page_sha256=3cfc11adc4de472bd007fded48c85281fe355a6c6815724327a0a5667047e2ec answers_sha256=2148e273c7fdfa7bca7cafc5ff6e88f872e44d63414603e9951152e2a3ac8a14 unknown_commands=0
2026-12-03 17:34:39 UTC  DONE  all conditions hold
2026-12-03 17:41:49 UTC  DONE  all conditions hold
```
