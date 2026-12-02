# How the run worked: Q131_05_131_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_05_131_002

Page: cote 131, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 53 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 17 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 34 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 32 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:39 UTC  PLACES  places=47 pictures=9 his=0 placed_by_map=48
2026-12-02 09:09:21 UTC  CROP  P01 P01_c01.jpg scan_box=187,71,250,132 size=700x678
2026-12-02 09:09:21 UTC  CROP  P02 P02_c01.jpg scan_box=815,82,942,175 size=700x513
2026-12-02 09:09:21 UTC  CROP  P03 P03_c01.jpg scan_box=198,157,264,224 size=690x700
2026-12-02 09:09:21 UTC  CROP  P04 P04_c01.jpg scan_box=196,258,265,324 size=700x670
2026-12-02 09:09:21 UTC  CROP  P05 P05_c01.jpg scan_box=199,381,268,449 size=700x690
2026-12-02 09:09:21 UTC  CROP  P06 P06_c01.jpg scan_box=1321,371,1412,456 size=700x654
2026-12-02 09:09:22 UTC  CROP  P07 P07_c01.jpg scan_box=806,459,926,542 size=700x484
2026-12-02 09:09:22 UTC  CROP  P08 P08_c01.jpg scan_box=1236,461,1514,540 size=700x199
2026-12-02 09:09:22 UTC  CROP  P10 P10_c01.jpg scan_box=460,713,995,787 size=700x97
2026-12-02 09:09:22 UTC  CROP  P11 P11_c01.jpg scan_box=1146,709,1273,788 size=700x435
2026-12-02 09:09:22 UTC  CROP  P12 P12_c01.jpg scan_box=1292,705,1420,787 size=700x448
2026-12-02 09:09:22 UTC  CROP  P13 P13_c01.jpg scan_box=1007,755,1299,822 size=700x161
2026-12-02 09:09:22 UTC  CROP  P14 P14_c01.jpg scan_box=746,859,1245,933 size=700x104
2026-12-02 09:09:23 UTC  CROP  P15 P15_c01.jpg scan_box=208,981,273,1046 size=700x700 on=M01
2026-12-02 09:09:23 UTC  CROP  P16 P16_c01.jpg scan_box=387,991,595,1069 size=700x262
2026-12-02 09:09:23 UTC  CROP  P17 P17_c01.jpg scan_box=1089,931,1587,1056 size=700x176
2026-12-02 09:09:23 UTC  CROP  P18 P18_c01.jpg scan_box=718,1067,822,1146 size=700x532
2026-12-02 09:09:23 UTC  CROP  P19 P19_c01.jpg scan_box=1327,1035,1415,1112 size=700x612
2026-12-02 09:09:23 UTC  CROP  P20 P20_c01.jpg scan_box=412,1162,723,1248 size=700x194
2026-12-02 09:09:24 UTC  CROP  P21 P21_c01.jpg scan_box=780,1154,861,1239 size=667x700
2026-12-02 09:09:24 UTC  CROP  P22 P22_c01.jpg scan_box=1384,1095,1459,1193 size=536x700
2026-12-02 09:09:24 UTC  CROP  P23 P23_c01.jpg scan_box=179,1290,218,1367 size=355x700 on=page.jpg
2026-12-02 09:09:24 UTC  CROP  P24 P24_c01.jpg scan_box=597,1350,1026,1417 size=700x109
2026-12-02 09:09:24 UTC  CROP  P25 P25_c01.jpg scan_box=213,1436,294,1528 size=616x700 on=page.jpg
2026-12-02 09:09:24 UTC  CROP  P27 P27_c01.jpg scan_box=1348,1352,1482,1454 size=700x533
2026-12-02 09:09:24 UTC  CROP  P28 P28_c01.jpg scan_box=860,1506,1064,1568 size=700x213
2026-12-02 09:09:25 UTC  CROP  P29 P29_c01.jpg scan_box=1048,1465,1190,1569 size=700x513
2026-12-02 09:09:25 UTC  CROP  P30 P30_c01.jpg scan_box=1562,1464,1631,1520 size=700x568
2026-12-02 09:09:25 UTC  CROP  P31 P31_c01.jpg scan_box=1024,1558,1303,1653 size=700x238
2026-12-02 09:09:25 UTC  CROP  P32 P32_c01.jpg scan_box=1338,1530,1583,1608 size=700x223
2026-12-02 09:09:25 UTC  CROP  P33 P33_c01.jpg scan_box=1026,1644,1365,1712 size=700x140
2026-12-02 09:09:25 UTC  CROP  P35 P35_c01.jpg scan_box=1305,1694,1385,1760 size=700x578
2026-12-02 09:09:26 UTC  CROP  P36 P36_c01.jpg scan_box=588,1746,1141,1850 size=700x132
2026-12-02 09:09:26 UTC  CROP  P37 P37_c01.jpg scan_box=448,1688,744,1788 size=700x236 on=G06
2026-12-02 09:09:26 UTC  CROP  P37 P37_c02.jpg scan_box=428,1561,734,1727 size=700x380 on=G06
2026-12-02 09:09:26 UTC  CROP  P38 P38_c01.jpg scan_box=252,1913,336,2020 size=550x700 on=page.jpg
2026-12-02 09:09:26 UTC  CROP  P40 P40_c01.jpg scan_box=1497,1873,1669,1939 size=700x269
2026-12-02 09:09:26 UTC  CROP  P41 P41_c01.jpg scan_box=1460,1795,1681,1909 size=700x361
2026-12-02 09:09:26 UTC  CROP  P43 P43_c01.jpg scan_box=758,1969,1074,2045 size=700x168
2026-12-02 09:09:27 UTC  CROP  P44 P44_c01.jpg scan_box=1335,1959,1416,2037 size=700x674
2026-12-02 09:09:27 UTC  CROP  P45 P45_c01.jpg scan_box=1493,1938,1685,2013 size=700x273
2026-12-02 09:09:27 UTC  CROP  P47 P47_c01.jpg scan_box=1098,2087,1179,2145 size=700x501
2026-12-02 09:09:27 UTC  CROP  P48 P48_c01.jpg scan_box=1225,2069,1485,2136 size=700x180
2026-12-02 09:09:27 UTC  CROP  P49 P49_c01.jpg scan_box=1559,11,1678,95 size=700x494 on=page.jpg
2026-12-02 09:09:27 UTC  CROP  P50 P50_c01.jpg scan_box=14,150,172,331 size=611x700 on=G01
2026-12-02 09:09:27 UTC  CROP  P52 P52_c01.jpg scan_box=1021,30,1656,172 size=700x157 on=G01
2026-12-02 09:09:28 UTC  CROP  P55 P55_c01.jpg scan_box=287,932,681,1136 size=700x362 on=G04
2026-12-02 09:09:28 UTC  CROP  P60 P60_c01.jpg scan_box=20,1677,331,1987 size=700x698
2026-12-02 09:10:23 UTC  CROP  P07 P07_c02.jpg scan_box=539,463,710,546 size=700x340
2026-12-02 09:10:23 UTC  CROP  P23 P23_c02.jpg scan_box=217,1290,310,1383 size=700x700 on=page.jpg
2026-12-02 09:10:24 UTC  CROP  P35 P35_c02.jpg scan_box=1447,1696,1528,1767 size=700x614
2026-12-02 09:10:24 UTC  CROP  P52 P52_c02.jpg scan_box=1320,84,1681,176 size=700x178 on=G01
2026-12-02 09:10:24 UTC  CROP  P55 P55_c02.jpg scan_box=0,897,596,1260 size=700x426 on=page.jpg
2026-12-02 09:11:55 UTC  READINGS  places=47 letters=89 seen_sha256=d327f8f033aea7d5000861887cefd0505666ba177ede104f84dbb2a6dc4dc8bf
2026-12-02 09:16:32 UTC  CROP  X01 X01_c01.jpg scan_box=724,2016,1247,2105 size=700x119 on=G07
2026-12-02 09:21:13 UTC  APPLY  places=47 changed=32 page_sha256=c9466784826de4ae86f29dadfd45f67b10455e87e8dde2a177fc4500cab6e705 answers_sha256=31240b154ea5273d7b478cd2417b4011647ee8a5d056d738a115e1cab87876f7 unknown_commands=0
2026-12-02 09:21:13 UTC  DONE  all conditions hold
2026-12-02 09:42:18 UTC  APPLY  places=47 changed=32 page_sha256=c9466784826de4ae86f29dadfd45f67b10455e87e8dde2a177fc4500cab6e705 answers_sha256=35e377b4550c510b33f50a28bda93465bc520a01b1e8c371d5d2a31d311c12ee unknown_commands=0
2026-12-02 09:42:18 UTC  DONE  all conditions hold
2026-12-02 09:43:19 UTC  DONE  all conditions hold
```
