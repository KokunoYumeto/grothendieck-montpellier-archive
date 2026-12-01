# How the run worked: P79_15_79_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_15_79_193

Page: cote 79, scan 193. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:34:10 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=35
2026-12-01 18:35:14 UTC  CROP  P02 P02_c01.jpg scan_box=573,163,659,221 size=700x472
2026-12-01 18:35:14 UTC  CROP  P03 P03_c01.jpg scan_box=1016,153,1322,211 size=700x133
2026-12-01 18:35:15 UTC  CROP  P05 P05_c01.jpg scan_box=806,237,912,350 size=657x700
2026-12-01 18:35:15 UTC  CROP  P05 P05_c02.jpg scan_box=921,235,1032,319 size=700x530
2026-12-01 18:35:15 UTC  CROP  P07 P07_c01.jpg scan_box=607,456,729,536 size=700x459
2026-12-01 18:35:15 UTC  CROP  P07 P07_c02.jpg scan_box=846,436,979,496 size=700x316
2026-12-01 18:35:16 UTC  CROP  P08 P08_c01.jpg scan_box=883,623,1071,698 size=700x279
2026-12-01 18:35:17 UTC  CROP  P14 P14_c01.jpg scan_box=1262,744,1646,863 size=700x217
2026-12-01 18:35:17 UTC  CROP  P15 P15_c01.jpg scan_box=480,936,566,1015 size=700x643
2026-12-01 18:35:17 UTC  CROP  P16 P16_c01.jpg scan_box=1306,856,1555,937 size=700x228
2026-12-01 18:35:18 UTC  CROP  P18 P18_c01.jpg scan_box=792,984,999,1065 size=700x274
2026-12-01 18:35:18 UTC  CROP  P20 P20_c01.jpg scan_box=722,1072,787,1135 size=700x678
2026-12-01 18:35:19 UTC  CROP  P21 P21_c01.jpg scan_box=1096,1150,1309,1253 size=700x338
2026-12-01 18:35:19 UTC  CROP  P21 P21_c02.jpg scan_box=1307,1143,1510,1223 size=700x276
2026-12-01 18:35:20 UTC  CROP  P22 P22_c01.jpg scan_box=507,1433,714,1523 size=700x304
2026-12-01 18:35:21 UTC  CROP  P27 P27_c01.jpg scan_box=1096,1535,1389,1639 size=700x248
2026-12-01 18:35:22 UTC  CROP  P31 P31_c01.jpg scan_box=1132,1668,1331,1758 size=700x317
2026-12-01 18:35:23 UTC  CROP  P35 P35_c01.jpg scan_box=359,2064,594,2148 size=700x250
2026-12-01 18:35:24 UTC  CROP  P36 P36_c01.jpg scan_box=1096,2052,1226,2153 size=700x544
2026-12-01 18:35:24 UTC  CROP  P36 P36_c02.jpg scan_box=708,2171,838,2255 size=700x452
2026-12-01 18:36:13 UTC  READINGS  places=23 letters=45 seen_sha256=40464d772defc51b55a68b6c5d5135e9af01ea111945ee66880eaf135d34d9f7
2026-12-01 18:37:01 UTC  CROP  P27 P27_c02.jpg scan_box=1376,1534,1610,1609 size=700x224
2026-12-01 18:37:02 UTC  CROP  P36 P36_c03.jpg scan_box=1434,2043,1626,2119 size=700x277
2026-12-01 18:37:04 UTC  CROP  P34 P34_c01.jpg scan_box=333,1956,557,2054 size=700x306
2026-12-01 18:37:06 UTC  CROP  P31 P31_c02.jpg scan_box=1190,1677,1255,1738 size=700x657
2026-12-01 18:37:09 UTC  CROP  P01 P01_c01.jpg scan_box=588,70,697,138 size=700x437
2026-12-01 18:37:13 UTC  CROP  P36 P36_c04.jpg scan_box=357,2233,941,2311 size=700x93
2026-12-01 18:39:01 UTC  APPLY  places=23 changed=6 page_sha256=1e2807bb21ed1b55d7bca837efa9841f2821bff16cc764b5680da51c37f0575a answers_sha256=06d42d1b17263fc88099eb79cb5503cf0d60025d403b032e90a25e59d7d7f873 unknown_commands=0
2026-12-01 18:39:01 UTC  DONE  all conditions hold
```
