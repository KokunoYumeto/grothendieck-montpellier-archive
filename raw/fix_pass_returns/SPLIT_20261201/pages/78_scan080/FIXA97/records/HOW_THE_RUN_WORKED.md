# How the run worked: FIXA97_78_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_080

Page: cote 78, scan 80. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 14 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:23:45 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=23
2026-12-01 15:24:18 UTC  CROP  P01 P01_c01.jpg scan_box=492,62,799,140 size=700x178
2026-12-01 15:24:18 UTC  CROP  P01 P01_c02.jpg scan_box=800,74,1157,182 size=700x212
2026-12-01 15:24:19 UTC  CROP  P01 P01_c03.jpg scan_box=1171,54,1412,151 size=700x282
2026-12-01 15:24:19 UTC  CROP  P01 P01_c04.jpg scan_box=1406,72,1680,170 size=700x250
2026-12-01 15:24:20 UTC  CROP  P06 P06_c01.jpg scan_box=629,586,780,665 size=700x366
2026-12-01 15:24:20 UTC  CROP  P07 P07_c01.jpg scan_box=1126,571,1383,654 size=700x226
2026-12-01 15:24:21 UTC  CROP  P07 P07_c02.jpg scan_box=1375,569,1643,652 size=700x217
2026-12-01 15:24:21 UTC  CROP  P08 P08_c01.jpg scan_box=480,807,623,881 size=700x362
2026-12-01 15:24:21 UTC  CROP  P09 P09_c01.jpg scan_box=743,805,827,875 size=700x583
2026-12-01 15:24:22 UTC  CROP  P11 P11_c01.jpg scan_box=943,935,1018,1027 size=571x700
2026-12-01 15:24:22 UTC  CROP  P12 P12_c01.jpg scan_box=1132,933,1230,1024 size=700x650
2026-12-01 15:24:23 UTC  CROP  P13 P13_c01.jpg scan_box=1241,1169,1419,1227 size=700x228
2026-12-01 15:24:24 UTC  CROP  P15 P15_c01.jpg scan_box=496,1396,666,1457 size=700x251
2026-12-01 15:24:24 UTC  CROP  P16 P16_c01.jpg scan_box=952,1395,1016,1451 size=700x612
2026-12-01 15:24:26 UTC  CROP  P18 P18_c01.jpg scan_box=1508,1390,1576,1459 size=690x700
2026-12-01 15:24:27 UTC  CROP  P20 P20_c01.jpg scan_box=1618,1404,1678,1465 size=689x700
2026-12-01 15:24:28 UTC  CROP  P21 P21_c01.jpg scan_box=1111,1485,1229,1555 size=700x415
2026-12-01 15:24:29 UTC  CROP  P22 P22_c01.jpg scan_box=1446,1483,1518,1572 size=566x700
2026-12-01 15:24:30 UTC  CROP  P23 P23_c01.jpg scan_box=511,1671,973,1765 size=700x142
2026-12-01 15:24:31 UTC  CROP  P24 P24_c01.jpg scan_box=318,1813,814,1882 size=700x97
2026-12-01 15:24:33 UTC  CROP  P25 P25_c01.jpg scan_box=686,1877,1094,1955 size=700x134
2026-12-01 15:24:34 UTC  CROP  P26 P26_c01.jpg scan_box=498,2009,674,2085 size=700x302
2026-12-01 15:24:35 UTC  CROP  P27 P27_c01.jpg scan_box=1041,1982,1330,2081 size=700x240
2026-12-01 15:24:37 UTC  CROP  P29 P29_c01.jpg scan_box=557,2128,957,2203 size=700x131
2026-12-01 15:24:38 UTC  CROP  P31 P31_c01.jpg scan_box=696,2206,875,2283 size=700x301
2026-12-01 15:24:40 UTC  CROP  P31 P31_c02.jpg scan_box=1006,2200,1491,2290 size=700x130
2026-12-01 15:24:41 UTC  CROP  P32 P32_c01.jpg scan_box=871,2268,1101,2344 size=700x231
2026-12-01 15:24:42 UTC  CROP  P33 P33_c01.jpg scan_box=1510,2271,1664,2341 size=700x318
2026-12-01 15:25:22 UTC  READINGS  places=23 letters=33 seen_sha256=35942fb9584e895fb4bee7d1f0c9a9ea9e4ab9fe48682fcb6a229575bd7974f8
2026-12-01 15:25:56 UTC  CROP  P07 P07_c03.jpg scan_box=1335,675,1621,764 size=700x218
2026-12-01 15:25:57 UTC  CROP  P07 P07_c04.jpg scan_box=1465,577,1543,644 size=700x601
2026-12-01 15:25:57 UTC  CROP  P24 P24_c02.jpg scan_box=1387,1684,1609,1753 size=700x218
2026-12-01 15:25:58 UTC  CROP  P24 P24_c03.jpg scan_box=319,1813,499,1883 size=700x272
2026-12-01 15:25:59 UTC  CROP  P25 P25_c02.jpg scan_box=307,1878,435,1982 size=700x569
2026-12-01 15:25:59 UTC  CROP  P27 P27_c02.jpg scan_box=963,1960,1359,2092 size=700x233
2026-12-01 15:26:00 UTC  CROP  P31 P31_c03.jpg scan_box=997,2221,1265,2284 size=700x165
2026-12-01 15:26:01 UTC  CROP  P31 P31_c04.jpg scan_box=703,2217,815,2285 size=700x425
2026-12-01 15:26:03 UTC  CROP  P32 P32_c02.jpg scan_box=1015,2273,1087,2335 size=700x603
2026-12-01 15:26:04 UTC  CROP  P33 P33_c02.jpg scan_box=1507,2269,1566,2333 size=645x700
2026-12-01 15:26:05 UTC  CROP  P01 P01_c05.jpg scan_box=1181,58,1245,145 size=515x700
2026-12-01 15:26:22 UTC  CROP  P07 P07_c05.jpg scan_box=769,683,1200,767 size=700x136
2026-12-01 15:26:22 UTC  CROP  P13 P13_c02.jpg scan_box=1244,1161,1404,1237 size=700x332
2026-12-01 15:26:23 UTC  CROP  P33 P33_c03.jpg scan_box=1474,2259,1664,2349 size=700x332
2026-12-01 15:27:41 UTC  APPLY  places=23 changed=6 page_sha256=9f46f7167ed43b2d906a0eb88e5d70c03c493331e0f5be603fe3acf23d2008c5 answers_sha256=92e39a519445aa1e24e39887f6ac4fedb0213adb7e44213f928c4b40404c532c unknown_commands=0
2026-12-01 15:27:42 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
```
