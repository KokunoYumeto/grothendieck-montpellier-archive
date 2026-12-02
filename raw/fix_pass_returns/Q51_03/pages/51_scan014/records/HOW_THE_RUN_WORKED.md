# How the run worked: Q51_03_51_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_03_51_014

Page: cote 51, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:46 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=29
2026-12-02 11:34:54 UTC  CROP  P01 P01_c01.jpg scan_box=857,91,1102,174 size=700x237
2026-12-02 11:34:54 UTC  CROP  P02 P02_c01.jpg scan_box=1279,105,1410,188 size=700x444
2026-12-02 11:34:54 UTC  CROP  P03 P03_c01.jpg scan_box=567,173,663,257 size=700x612
2026-12-02 11:34:54 UTC  CROP  P04 P04_c01.jpg scan_box=897,160,1099,259 size=700x343
2026-12-02 11:34:54 UTC  CROP  P07 P07_c01.jpg scan_box=439,284,707,357 size=700x191
2026-12-02 11:34:54 UTC  CROP  P08 P08_c01.jpg scan_box=926,296,1047,366 size=700x405
2026-12-02 11:34:54 UTC  CROP  P09 P09_c01.jpg scan_box=1277,370,1531,439 size=700x190
2026-12-02 11:34:55 UTC  CROP  P10 P10_c01.jpg scan_box=1181,429,1373,559 size=700x474 on=G02
2026-12-02 11:34:55 UTC  CROP  P12 P12_c01.jpg scan_box=375,694,672,785 size=700x214
2026-12-02 11:34:55 UTC  CROP  P13 P13_c01.jpg scan_box=903,680,1259,799 size=700x234
2026-12-02 11:34:55 UTC  CROP  P14 P14_c01.jpg scan_box=1345,647,1664,725 size=700x171
2026-12-02 11:34:55 UTC  CROP  P15 P15_c01.jpg scan_box=505,814,672,901 size=700x365
2026-12-02 11:34:55 UTC  CROP  P16 P16_c01.jpg scan_box=721,804,789,890 size=553x700
2026-12-02 11:34:56 UTC  CROP  P17 P17_c01.jpg scan_box=1313,830,1447,909 size=700x413
2026-12-02 11:34:56 UTC  CROP  P18 P18_c01.jpg scan_box=772,907,875,1007 size=700x680
2026-12-02 11:34:56 UTC  CROP  P19 P19_c01.jpg scan_box=1272,931,1468,1019 size=700x314
2026-12-02 11:34:56 UTC  CROP  P21 P21_c01.jpg scan_box=1403,1036,1544,1109 size=700x362
2026-12-02 11:34:56 UTC  CROP  P22 P22_c01.jpg scan_box=915,1103,1365,1188 size=700x132
2026-12-02 11:34:56 UTC  CROP  P23 P23_c01.jpg scan_box=791,1178,1351,1299 size=700x151
2026-12-02 11:34:57 UTC  CROP  P24 P24_c01.jpg scan_box=406,1387,1027,1491 size=700x117
2026-12-02 11:34:57 UTC  CROP  P25 P25_c01.jpg scan_box=961,1400,1170,1490 size=700x301
2026-12-02 11:34:57 UTC  CROP  P26 P26_c01.jpg scan_box=1416,1380,1514,1486 size=647x700
2026-12-02 11:34:57 UTC  CROP  P27 P27_c01.jpg scan_box=1154,1467,1486,1585 size=700x249
2026-12-02 11:34:57 UTC  CROP  P28 P28_c01.jpg scan_box=625,1564,999,1694 size=700x243
2026-12-02 11:34:57 UTC  CROP  P29 P29_c01.jpg scan_box=653,1794,859,1864 size=700x238
2026-12-02 11:36:29 UTC  READINGS  places=25 letters=48 seen_sha256=7d01a2856e0381393266e1029657151c7163a84b908dca4fe4c20aa7ddb391d3
2026-12-02 11:37:17 UTC  CROP  P24 P24_c02.jpg scan_box=1298,1279,1509,1379 size=700x332
2026-12-02 11:37:17 UTC  CROP  P26 P26_c02.jpg scan_box=1064,1378,1375,1490 size=700x252
2026-12-02 11:37:18 UTC  CROP  P28 P28_c02.jpg scan_box=953,1561,1142,1691 size=700x481
2026-12-02 11:39:58 UTC  APPLY  places=25 changed=14 page_sha256=e7c34614608c87b6866f1de66efe0aab256fb29f9455399dc62b8cc2cdc2cfb9 answers_sha256=543c0f922952b0bb666a33b25e8ea85510aa972848afcab6c4e4620b9443a9e0 unknown_commands=0
2026-12-02 11:39:58 UTC  DONE  all conditions hold
2026-12-02 12:05:25 UTC  DONE  all conditions hold
```
