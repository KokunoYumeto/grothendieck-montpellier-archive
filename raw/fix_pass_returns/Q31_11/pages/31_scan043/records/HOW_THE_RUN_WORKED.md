# How the run worked: Q31_11_31_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_11_31_043

Page: cote 31, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 08:32:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: P02 (none (G01 x0.95)).

## The log

```
2026-12-03 08:25:02 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=47
2026-12-03 08:26:32 UTC  CROP  P06 P06_c01.jpg scan_box=345,187,565,257 size=700x223
2026-12-03 08:26:32 UTC  CROP  P07 P07_c01.jpg scan_box=354,261,576,347 size=700x271
2026-12-03 08:26:32 UTC  CROP  P08 P08_c01.jpg scan_box=1137,288,1260,387 size=700x563
2026-12-03 08:26:32 UTC  CROP  P08 P08_c02.jpg scan_box=1364,324,1433,406 size=589x700
2026-12-03 08:26:32 UTC  CROP  P09 P09_c01.jpg scan_box=1499,311,1656,414 size=700x459
2026-12-03 08:26:33 UTC  CROP  P11 P11_c01.jpg scan_box=995,402,1180,492 size=700x341
2026-12-03 08:26:33 UTC  CROP  P12 P12_c01.jpg scan_box=1030,396,1230,456 size=700x210
2026-12-03 08:26:33 UTC  CROP  P13 P13_c01.jpg scan_box=1508,396,1679,488 size=700x377
2026-12-03 08:26:33 UTC  CROP  P14 P14_c01.jpg scan_box=296,511,393,641 size=522x700
2026-12-03 08:26:33 UTC  CROP  P15 P15_c01.jpg scan_box=189,674,432,745 size=700x205
2026-12-03 08:26:33 UTC  CROP  P17 P17_c01.jpg scan_box=940,646,1330,712 size=700x118
2026-12-03 08:26:33 UTC  CROP  P22 P22_c01.jpg scan_box=1014,816,1211,876 size=700x213
2026-12-03 08:26:34 UTC  CROP  P24 P24_c01.jpg scan_box=791,933,950,1004 size=700x313
2026-12-03 08:26:34 UTC  CROP  P25 P25_c01.jpg scan_box=1011,925,1187,1001 size=700x302
2026-12-03 08:26:34 UTC  CROP  P29 P29_c01.jpg scan_box=1152,1012,1362,1097 size=700x283
2026-12-03 08:26:34 UTC  CROP  P31 P31_c01.jpg scan_box=1111,1073,1443,1191 size=700x249
2026-12-03 08:26:34 UTC  CROP  P32 P32_c01.jpg scan_box=1451,1104,1542,1167 size=700x485
2026-12-03 08:26:34 UTC  CROP  P34 P34_c01.jpg scan_box=330,1308,626,1390 size=700x194
2026-12-03 08:26:34 UTC  CROP  P36 P36_c01.jpg scan_box=624,1390,796,1458 size=700x277
2026-12-03 08:26:35 UTC  CROP  P38 P38_c01.jpg scan_box=406,1460,710,1537 size=700x177
2026-12-03 08:26:35 UTC  CROP  P39 P39_c01.jpg scan_box=495,1526,819,1609 size=700x179
2026-12-03 08:26:35 UTC  CROP  P39 P39_c02.jpg scan_box=490,1607,651,1696 size=700x387
2026-12-03 08:26:35 UTC  CROP  P40 P40_c01.jpg scan_box=591,1699,740,1775 size=700x357
2026-12-03 08:26:35 UTC  CROP  P42 P42_c01.jpg scan_box=854,1750,1183,1850 size=700x213
2026-12-03 08:26:35 UTC  CROP  P44 P44_c01.jpg scan_box=1387,1854,1577,1919 size=700x239
2026-12-03 08:26:36 UTC  CROP  P45 P45_c01.jpg scan_box=1415,1896,1598,1972 size=700x291
2026-12-03 08:26:36 UTC  CROP  P46 P46_c01.jpg scan_box=856,1985,1303,2035 size=700x78
2026-12-03 08:26:36 UTC  CROP  P47 P47_c01.jpg scan_box=354,2070,957,2136 size=700x77
2026-12-03 08:26:36 UTC  CROP  P48 P48_c01.jpg scan_box=968,2050,1273,2137 size=700x200
2026-12-03 08:26:36 UTC  CROP  P48 P48_c02.jpg scan_box=1263,2040,1480,2126 size=700x277
2026-12-03 08:26:36 UTC  CROP  P49 P49_c01.jpg scan_box=22,565,405,1189 size=430x700 on=page.jpg
2026-12-03 08:26:37 UTC  CROP  P49 P49_c02.jpg scan_box=19,1143,409,1762 size=441x700 on=page.jpg
2026-12-03 08:26:37 UTC  CROP  P50 P50_c01.jpg scan_box=9,1784,363,2123 size=700x670 on=G05
2026-12-03 08:28:24 UTC  READINGS  places=31 letters=60 seen_sha256=4cd2277f050186a8ca04fe1002cccb860dd517428c7d233ecfbac44e35dfa312
2026-12-03 08:30:24 UTC  CROP  P39 P39_c03.jpg scan_box=1220,1591,1559,1678 size=700x180
2026-12-03 08:30:24 UTC  CROP  X01 X01_c01.jpg scan_box=431,1912,849,1993 size=700x136 on=G06
2026-12-03 08:32:52 UTC  APPLY  places=31 changed=17 page_sha256=5e38a67e2ebc5ce2a83f8d1f91b8900ddfc564dc6d8ba665373a44e15b314a80 answers_sha256=fef4063903d6bb77736dcb12c6ce09b29fda7fcb3b7a56f2580f72ddb958d7b8 unknown_commands=0
2026-12-03 08:32:53 UTC  DONE  all conditions hold
```
