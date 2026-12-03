# How the run worked: Q29_23_29_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_23_29_158

Page: cote 29, scan 158. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 45 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

45 places listed.

| by choice | places |
|---|---|
| a letter | 35 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 10 |
| SKELETON | 8 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 32 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 34 |
| kept, without a close-up | 4 |

Changed without a close-up: P34 (none (G06 x1.00)).

## The log

```
2026-12-03 08:55:53 UTC  PLACES  places=45 pictures=7 his=5 placed_by_map=45
2026-12-03 08:57:48 UTC  CROP  P01 P01_c01.jpg scan_box=1190,265,1504,348 size=700x185
2026-12-03 08:57:48 UTC  CROP  P02 P02_c01.jpg scan_box=972,354,1693,430 size=700x74
2026-12-03 08:57:48 UTC  CROP  P04 P04_c01.jpg scan_box=746,496,1033,582 size=700x210
2026-12-03 08:57:48 UTC  CROP  P05 P05_c01.jpg scan_box=1112,500,1376,565 size=700x172
2026-12-03 08:57:48 UTC  CROP  P07 P07_c01.jpg scan_box=1472,557,1657,618 size=700x231
2026-12-03 08:57:48 UTC  CROP  P08 P08_c01.jpg scan_box=629,573,785,638 size=700x292
2026-12-03 08:57:49 UTC  CROP  P09 P09_c01.jpg scan_box=949,568,1345,697 size=700x228
2026-12-03 08:57:49 UTC  CROP  P10 P10_c01.jpg scan_box=1346,611,1432,674 size=700x513
2026-12-03 08:57:49 UTC  CROP  P11 P11_c01.jpg scan_box=672,672,965,746 size=700x177
2026-12-03 08:57:49 UTC  CROP  P12 P12_c01.jpg scan_box=994,668,1193,748 size=700x281
2026-12-03 08:57:49 UTC  CROP  P15 P15_c01.jpg scan_box=1425,811,1556,890 size=700x422
2026-12-03 08:57:49 UTC  CROP  P17 P17_c01.jpg scan_box=1080,877,1358,979 size=700x257
2026-12-03 08:57:50 UTC  CROP  P20 P20_c01.jpg scan_box=1187,980,1504,1075 size=700x210
2026-12-03 08:57:50 UTC  CROP  P21 P21_c01.jpg scan_box=782,1054,962,1136 size=700x319
2026-12-03 08:57:50 UTC  CROP  P23 P23_c01.jpg scan_box=866,1146,1102,1224 size=700x231
2026-12-03 08:57:50 UTC  CROP  P24 P24_c01.jpg scan_box=1331,1202,1564,1277 size=700x225
2026-12-03 08:57:50 UTC  CROP  P25 P25_c01.jpg scan_box=1556,1204,1656,1283 size=700x553
2026-12-03 08:57:50 UTC  CROP  P26 P26_c01.jpg scan_box=605,1290,733,1367 size=700x421
2026-12-03 08:57:50 UTC  CROP  P27 P27_c01.jpg scan_box=734,1295,837,1366 size=700x483
2026-12-03 08:57:51 UTC  CROP  P29 P29_c01.jpg scan_box=1199,1293,1268,1374 size=596x700
2026-12-03 08:57:51 UTC  CROP  P30 P30_c01.jpg scan_box=573,1373,681,1462 size=700x577
2026-12-03 08:57:51 UTC  CROP  P31 P31_c01.jpg scan_box=795,1337,1056,1456 size=700x319
2026-12-03 08:57:51 UTC  CROP  P32 P32_c01.jpg scan_box=594,1462,720,1531 size=700x383
2026-12-03 08:57:51 UTC  CROP  P33 P33_c01.jpg scan_box=1312,1494,1447,1574 size=700x415
2026-12-03 08:57:51 UTC  CROP  P35 P35_c01.jpg scan_box=1330,1562,1563,1664 size=700x306
2026-12-03 08:57:51 UTC  CROP  P36 P36_c01.jpg scan_box=831,1646,1116,1727 size=700x199
2026-12-03 08:57:52 UTC  CROP  P37 P37_c01.jpg scan_box=1630,1879,1697,1955 size=617x700
2026-12-03 08:57:52 UTC  CROP  P40 P40_c01.jpg scan_box=1552,1975,1662,2034 size=700x375
2026-12-03 08:57:52 UTC  CROP  P41 P41_c01.jpg scan_box=612,2029,754,2099 size=700x345
2026-12-03 08:57:52 UTC  CROP  P42 P42_c01.jpg scan_box=108,2098,700,2157 size=700x70
2026-12-03 08:57:52 UTC  CROP  P43 P43_c01.jpg scan_box=956,2098,1162,2166 size=700x231
2026-12-03 08:57:52 UTC  CROP  P45 P45_c01.jpg scan_box=734,2139,1192,2210 size=700x109
2026-12-03 08:58:16 UTC  CROP  P46 P46_c01.jpg scan_box=1190,153,1720,291 size=700x182 on=page.jpg
2026-12-03 08:58:16 UTC  CROP  P47 P47_c01.jpg scan_box=684,224,1217,303 size=700x104 on=G01
2026-12-03 08:58:16 UTC  CROP  P48 P48_c01.jpg scan_box=1226,232,1711,325 size=700x134 on=G01
2026-12-03 08:58:16 UTC  CROP  P49 P49_c01.jpg scan_box=31,1183,196,1746 size=205x700 on=page.jpg
2026-12-03 08:58:16 UTC  CROP  P50 P50_c01.jpg scan_box=39,751,228,1247 size=267x700 on=page.jpg
2026-12-03 08:58:17 UTC  CROP  P51 P51_c01.jpg scan_box=66,436,247,787 size=361x700 on=page.jpg
2026-12-03 09:00:17 UTC  READINGS  places=45 letters=89 seen_sha256=b437e15a2ee2dea9e7a876ce9a82a5703d5e5697d806bbaf9c07413331f0bdf9
2026-12-03 09:02:15 UTC  CROP  P46 P46_c02.jpg scan_box=1329,273,1690,319 size=700x89 on=G01
2026-12-03 09:02:15 UTC  CROP  P46 P46_c03.jpg scan_box=1211,248,1690,288 size=700x58 on=G01
2026-12-03 09:02:15 UTC  CROP  P47 P47_c02.jpg scan_box=74,444,240,779 size=347x700 on=page.jpg
2026-12-03 09:02:15 UTC  CROP  P18 P18_c01.jpg scan_box=1465,899,1542,970 size=700x645 on=G03
2026-12-03 09:03:28 UTC  CROP  P09 P09_c02.jpg scan_box=948,596,1025,664 size=700x618
2026-12-03 09:03:28 UTC  CROP  P46 P46_c04.jpg scan_box=1353,290,1635,319 size=700x72 on=G01
2026-12-03 09:03:29 UTC  CROP  X01 X01_c01.jpg scan_box=1402,1870,1700,1951 size=700x190 on=G07
2026-12-03 09:06:06 UTC  APPLY  places=45 changed=7 page_sha256=6c8e0cbf783e1ccca35280bf5fb0e68191f4de549322ecbd68cb6b803cddd8a9 answers_sha256=9eda4902ba9f7cfd4e3cc82219f4e7101a0c71daf063e1c3f7e823164cf25aa5 unknown_commands=0
2026-12-03 09:06:06 UTC  DONE  all conditions hold
```
