# How the run worked: Q105_06_105_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_06_105_051

Page: cote 105, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:50 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=28
2026-12-02 09:05:08 UTC  CROP  P01 P01_c01.jpg scan_box=479,112,783,268 size=700x359
2026-12-02 09:05:08 UTC  CROP  P01 P01_c02.jpg scan_box=569,273,898,396 size=700x262
2026-12-02 09:05:08 UTC  CROP  P02 P02_c01.jpg scan_box=207,440,396,548 size=700x400 on=page.jpg
2026-12-02 09:05:08 UTC  CROP  P03 P03_c01.jpg scan_box=575,427,866,500 size=700x176
2026-12-02 09:05:08 UTC  CROP  P03 P03_c02.jpg scan_box=422,498,877,588 size=700x138 on=G02
2026-12-02 09:05:08 UTC  CROP  P04 P04_c01.jpg scan_box=484,796,645,884 size=700x383
2026-12-02 09:05:09 UTC  CROP  P05 P05_c01.jpg scan_box=692,775,1411,860 size=700x83
2026-12-02 09:05:09 UTC  CROP  P06 P06_c01.jpg scan_box=439,905,903,998 size=700x140
2026-12-02 09:05:09 UTC  CROP  P07 P07_c01.jpg scan_box=1065,824,1424,1046 size=700x433
2026-12-02 09:05:09 UTC  CROP  P08 P08_c01.jpg scan_box=825,1029,1152,1127 size=700x210
2026-12-02 09:05:09 UTC  CROP  P11 P11_c01.jpg scan_box=1373,1219,1434,1333 size=375x700
2026-12-02 09:05:09 UTC  CROP  P12 P12_c01.jpg scan_box=418,1302,798,1446 size=700x265
2026-12-02 09:05:10 UTC  CROP  P13 P13_c01.jpg scan_box=801,1278,1017,1391 size=700x366
2026-12-02 09:05:10 UTC  CROP  P15 P15_c01.jpg scan_box=1049,1401,1335,1493 size=700x225
2026-12-02 09:05:10 UTC  CROP  P16 P16_c01.jpg scan_box=1270,1350,1431,1475 size=700x543
2026-12-02 09:05:10 UTC  CROP  P19 P19_c01.jpg scan_box=597,1690,1042,1819 size=700x203
2026-12-02 09:05:10 UTC  CROP  P21 P21_c01.jpg scan_box=1041,1765,1416,1861 size=700x179
2026-12-02 09:05:10 UTC  CROP  P22 P22_c01.jpg scan_box=1037,1844,1370,1924 size=700x168
2026-12-02 09:05:10 UTC  CROP  P23 P23_c01.jpg scan_box=1049,1878,1217,1989 size=700x463
2026-12-02 09:05:11 UTC  CROP  P26 P26_c01.jpg scan_box=455,2131,556,2180 size=700x340
2026-12-02 09:05:11 UTC  CROP  P27 P27_c01.jpg scan_box=589,2089,1190,2190 size=700x118
2026-12-02 09:05:11 UTC  CROP  P29 P29_c01.jpg scan_box=1079,102,1448,410 size=700x584 on=G01
2026-12-02 09:05:11 UTC  CROP  P29 P29_c02.jpg scan_box=1088,405,1449,499 size=700x182 on=G01
2026-12-02 09:05:11 UTC  CROP  P30 P30_c01.jpg scan_box=21,1433,143,2151 size=119x700 on=G03
2026-12-02 09:06:13 UTC  CROP  P05 P05_c02.jpg scan_box=692,779,1131,870 size=700x145
2026-12-02 09:06:13 UTC  CROP  P19 P19_c02.jpg scan_box=708,1703,832,1805 size=700x576
2026-12-02 09:06:13 UTC  CROP  X01 X01_c01.jpg scan_box=1201,1169,1459,1289 size=700x326 on=G03
2026-12-02 09:06:14 UTC  CROP  P27 P27_c02.jpg scan_box=641,2117,822,2183 size=700x255
2026-12-02 09:07:19 UTC  READINGS  places=23 letters=44 seen_sha256=65fb6ecc090ee91ed6e45672db853d69b0eb2ba4d5213ffd318a30c1e4a16303
2026-12-02 09:08:21 UTC  CROP  P27 P27_c03.jpg scan_box=911,2076,1026,2162 size=700x523
2026-12-02 09:11:06 UTC  APPLY  places=23 changed=17 page_sha256=af45dee7ea0e73c49503816da4c13841405b8f821b424f33cc5a6860be060790 answers_sha256=13afdfc44e347af7a88f7272a3a787b34fef93755f699503269948b6db111141 unknown_commands=0
2026-12-02 09:11:06 UTC  DONE  all conditions hold
2026-12-02 09:32:07 UTC  DONE  all conditions hold
```
