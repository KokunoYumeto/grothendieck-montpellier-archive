# How the run worked: Q156x7_10_156-7_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_10_156-7_056

Page: cote 156-7, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 09:03:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:49:56 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=32
2026-12-03 08:51:26 UTC  CROP  P01 P01_c01.jpg scan_box=523,173,729,265 size=700x313
2026-12-03 08:51:26 UTC  CROP  P02 P02_c01.jpg scan_box=291,269,905,368 size=700x113
2026-12-03 08:51:26 UTC  CROP  P03 P03_c01.jpg scan_box=1236,232,1620,313 size=700x148
2026-12-03 08:51:26 UTC  CROP  P04 P04_c01.jpg scan_box=394,348,542,414 size=700x312
2026-12-03 08:51:27 UTC  CROP  P06 P06_c01.jpg scan_box=299,433,573,529 size=700x245
2026-12-03 08:51:27 UTC  CROP  P07 P07_c01.jpg scan_box=932,415,1160,501 size=700x264
2026-12-03 08:51:27 UTC  CROP  P08 P08_c01.jpg scan_box=1006,551,1211,638 size=700x297
2026-12-03 08:51:27 UTC  CROP  P09 P09_c01.jpg scan_box=427,757,603,835 size=700x310
2026-12-03 08:51:27 UTC  CROP  P12 P12_c01.jpg scan_box=600,934,715,1020 size=700x523
2026-12-03 08:51:28 UTC  CROP  P13 P13_c01.jpg scan_box=732,935,869,1005 size=700x358
2026-12-03 08:51:28 UTC  CROP  P14 P14_c01.jpg scan_box=880,936,1021,1005 size=700x343
2026-12-03 08:51:28 UTC  CROP  P16 P16_c01.jpg scan_box=1045,1030,1200,1140 size=700x497
2026-12-03 08:51:28 UTC  CROP  P17 P17_c01.jpg scan_box=927,1086,1251,1177 size=700x197
2026-12-03 08:51:28 UTC  CROP  P18 P18_c01.jpg scan_box=603,1202,977,1282 size=700x150
2026-12-03 08:51:28 UTC  CROP  P19 P19_c01.jpg scan_box=684,1375,788,1439 size=700x431
2026-12-03 08:51:29 UTC  CROP  P20 P20_c01.jpg scan_box=1170,1350,1313,1430 size=700x392
2026-12-03 08:51:29 UTC  CROP  P21 P21_c01.jpg scan_box=495,1460,699,1547 size=700x299
2026-12-03 08:51:29 UTC  CROP  P22 P22_c01.jpg scan_box=502,1558,677,1657 size=700x396
2026-12-03 08:51:29 UTC  CROP  P23 P23_c01.jpg scan_box=1173,1575,1379,1631 size=700x190
2026-12-03 08:51:29 UTC  CROP  P24 P24_c01.jpg scan_box=672,1700,994,1775 size=700x163
2026-12-03 08:51:29 UTC  CROP  P25 P25_c01.jpg scan_box=986,1635,1472,1754 size=700x171
2026-12-03 08:51:30 UTC  CROP  P26 P26_c01.jpg scan_box=316,1792,461,1880 size=700x425
2026-12-03 08:51:30 UTC  CROP  P27 P27_c01.jpg scan_box=1143,1755,1538,1828 size=700x129
2026-12-03 08:51:30 UTC  CROP  P28 P28_c01.jpg scan_box=505,1932,669,2031 size=700x423
2026-12-03 08:51:30 UTC  CROP  P28 P28_c02.jpg scan_box=1325,1894,1630,1982 size=700x202
2026-12-03 08:51:30 UTC  CROP  P30 P30_c01.jpg scan_box=841,2017,918,2086 size=700x627
2026-12-03 08:51:30 UTC  CROP  P31 P31_c01.jpg scan_box=781,2088,935,2158 size=700x318
2026-12-03 08:51:31 UTC  CROP  P31 P31_c02.jpg scan_box=1491,2078,1652,2162 size=700x365
2026-12-03 08:51:31 UTC  CROP  P33 P33_c01.jpg scan_box=23,1990,317,2317 size=629x700 on=G05
2026-12-03 08:59:29 UTC  READINGS  places=29 letters=54 seen_sha256=4cabb8c000c292ed0695ae13ad24c78f4aebf107e7c055a9987d1a7fb4b188ed
2026-12-03 09:01:11 UTC  CROP  P31 P31_c03.jpg scan_box=929,2078,1109,2171 size=700x362
2026-12-03 09:01:11 UTC  CROP  P31 P31_c04.jpg scan_box=1355,2084,1497,2156 size=700x355
2026-12-03 09:01:11 UTC  CROP  P33 P33_c02.jpg scan_box=202,2029,314,2142 size=694x700 on=G05
2026-12-03 09:01:11 UTC  CROP  X01 X01_c01.jpg scan_box=690,2198,824,2256 size=700x303 on=G05
2026-12-03 09:03:02 UTC  APPLY  places=29 changed=19 page_sha256=0cbda3f28b8e430c158af32e253f21e2abedb0d1cd8cc18624e667ead9238b96 answers_sha256=5ef969e368b2b173acab2b5d241f145ba5792b2ee4ab960aadd73bfb3345032e unknown_commands=0
2026-12-03 09:03:02 UTC  DONE  all conditions hold
```
