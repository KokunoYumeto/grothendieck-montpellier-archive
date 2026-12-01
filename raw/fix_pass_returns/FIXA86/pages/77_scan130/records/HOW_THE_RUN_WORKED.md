# How the run worked: FIXA86_77_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA86_77_130

Page: cote 77, scan 130. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 63 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:05:55 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=0
2026-12-01 11:06:23 UTC  CROP  P01 P01_c01.jpg scan_box=379,63,485,112 size=700x324
2026-12-01 11:06:23 UTC  CROP  P01 P01_c02.jpg scan_box=499,37,602,114 size=700x523
2026-12-01 11:06:24 UTC  CROP  P02 P02_c01.jpg scan_box=1100,54,1223,139 size=700x484
2026-12-01 11:06:24 UTC  CROP  P03 P03_c01.jpg scan_box=1324,69,1603,180 size=700x278
2026-12-01 11:06:25 UTC  CROP  P05 P05_c01.jpg scan_box=488,237,595,328 size=700x595
2026-12-01 11:06:25 UTC  CROP  P05 P05_c02.jpg scan_box=657,270,757,346 size=700x532
2026-12-01 11:06:25 UTC  CROP  P05 P05_c03.jpg scan_box=764,332,908,380 size=700x233
2026-12-01 11:06:26 UTC  CROP  P05 P05_c04.jpg scan_box=734,366,969,429 size=700x188
2026-12-01 11:06:26 UTC  CROP  P05 P05_c05.jpg scan_box=961,252,1071,336 size=700x535
2026-12-01 11:06:36 UTC  CROP  P06 P06_c01.jpg scan_box=297,507,416,576 size=700x406
2026-12-01 11:06:37 UTC  CROP  P07 P07_c01.jpg scan_box=1116,567,1536,676 size=700x182
2026-12-01 11:06:37 UTC  CROP  P08 P08_c01.jpg scan_box=313,722,629,840 size=700x261
2026-12-01 11:06:37 UTC  CROP  P09 P09_c01.jpg scan_box=1103,717,1303,777 size=700x210
2026-12-01 11:06:38 UTC  CROP  P10 P10_c01.jpg scan_box=328,833,455,923 size=700x496
2026-12-01 11:06:38 UTC  CROP  P10 P10_c02.jpg scan_box=451,838,612,924 size=700x374
2026-12-01 11:06:39 UTC  CROP  P11 P11_c01.jpg scan_box=905,824,1151,920 size=700x273
2026-12-01 11:06:39 UTC  CROP  P12 P12_c01.jpg scan_box=539,923,685,1025 size=700x489
2026-12-01 11:06:39 UTC  CROP  P13 P13_c01.jpg scan_box=319,1091,1059,1283 size=700x182 on=page.jpg
2026-12-01 11:06:51 UTC  CROP  P07 P07_c02.jpg scan_box=987,563,1663,676 size=700x117 on=page.jpg
2026-12-01 11:06:51 UTC  CROP  P13 P13_c02.jpg scan_box=619,1123,812,1211 size=700x319 on=page.jpg
2026-12-01 11:06:52 UTC  CROP  P13 P13_c03.jpg scan_box=363,1207,692,1287 size=700x170 on=page.jpg
2026-12-01 11:06:52 UTC  CROP  P13 P13_c04.jpg scan_box=671,1191,919,1283 size=700x260 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P13 P13_c05.jpg scan_box=1011,1195,1307,1287 size=700x218 on=page.jpg
2026-12-01 11:06:53 UTC  CROP  P14 P14_c01.jpg scan_box=332,1432,608,1517 size=700x216
2026-12-01 11:06:53 UTC  CROP  P14 P14_c02.jpg scan_box=413,1397,522,1449 size=700x334
2026-12-01 11:06:54 UTC  CROP  P14 P14_c03.jpg scan_box=627,1445,714,1511 size=700x531
2026-12-01 11:06:54 UTC  CROP  P14 P14_c04.jpg scan_box=849,1442,943,1499 size=700x424
2026-12-01 11:06:54 UTC  CROP  P14 P14_c05.jpg scan_box=960,1454,1120,1530 size=700x332
2026-12-01 11:07:11 UTC  CROP  P14 P14_c06.jpg scan_box=1106,1444,1299,1518 size=700x268
2026-12-01 11:07:11 UTC  CROP  P14 P14_c07.jpg scan_box=1326,1443,1527,1512 size=700x240
2026-12-01 11:07:12 UTC  CROP  P14 P14_c08.jpg scan_box=1531,1444,1663,1519 size=700x398
2026-12-01 11:07:12 UTC  CROP  P15 P15_c01.jpg scan_box=414,1513,548,1567 size=700x282
2026-12-01 11:07:13 UTC  CROP  P15 P15_c02.jpg scan_box=598,1501,733,1566 size=700x337
2026-12-01 11:07:13 UTC  CROP  P15 P15_c03.jpg scan_box=794,1505,908,1569 size=700x393
2026-12-01 11:07:13 UTC  CROP  P15 P15_c04.jpg scan_box=931,1509,1010,1570 size=700x541
2026-12-01 11:07:14 UTC  CROP  P15 P15_c05.jpg scan_box=1084,1514,1196,1571 size=700x356
2026-12-01 11:07:14 UTC  CROP  P15 P15_c06.jpg scan_box=1249,1516,1347,1585 size=700x493
2026-12-01 11:07:15 UTC  CROP  P16 P16_c01.jpg scan_box=344,1578,473,1664 size=700x467
2026-12-01 11:07:28 UTC  CROP  P16 P16_c02.jpg scan_box=501,1580,701,1650 size=700x245
2026-12-01 11:07:28 UTC  CROP  P17 P17_c01.jpg scan_box=496,1666,729,1755 size=700x267
2026-12-01 11:07:29 UTC  CROP  P17 P17_c02.jpg scan_box=723,1644,889,1730 size=700x363
2026-12-01 11:07:29 UTC  CROP  P17 P17_c03.jpg scan_box=915,1636,1294,1717 size=700x150
2026-12-01 11:07:29 UTC  CROP  P17 P17_c04.jpg scan_box=1255,1633,1631,1715 size=700x153
2026-12-01 11:07:30 UTC  CROP  P17 P17_c05.jpg scan_box=529,1743,999,1819 size=700x113
2026-12-01 11:07:30 UTC  CROP  P17 P17_c06.jpg scan_box=734,1814,1066,1883 size=700x145
2026-12-01 11:07:31 UTC  CROP  P17 P17_c07.jpg scan_box=1169,1799,1495,1871 size=700x155
2026-12-01 11:07:31 UTC  CROP  P17 P17_c08.jpg scan_box=491,1875,1027,1971 size=700x125 on=page.jpg
2026-12-01 11:07:31 UTC  CROP  P17 P17_c09.jpg scan_box=963,1851,1447,1971 size=700x174 on=page.jpg
2026-12-01 11:07:45 UTC  CROP  P18 P18_c01.jpg scan_box=28,189,291,513 size=568x700 on=G02
2026-12-01 11:07:45 UTC  CROP  P19 P19_c01.jpg scan_box=111,695,288,1028 size=372x700 on=page.jpg
2026-12-01 11:07:46 UTC  CROP  P19 P19_c02.jpg scan_box=123,983,288,1271 size=401x700 on=page.jpg
2026-12-01 11:07:46 UTC  CROP  P20 P20_c01.jpg scan_box=1300,1116,1665,1211 size=700x182 on=G05
2026-12-01 11:07:46 UTC  CROP  P20 P20_c02.jpg scan_box=1380,1201,1661,1291 size=700x224 on=G05
2026-12-01 11:07:47 UTC  CROP  P21 P21_c01.jpg scan_box=1371,1483,1659,1627 size=700x350 on=page.jpg
2026-12-01 11:07:47 UTC  CROP  P17 P17_c10.jpg scan_box=635,1855,828,1951 size=700x348 on=page.jpg
2026-12-01 11:07:48 UTC  CROP  P17 P17_c11.jpg scan_box=1066,1691,1299,1749 size=700x174
2026-12-01 11:08:11 UTC  CROP  P18 P18_c02.jpg scan_box=28,233,263,355 size=700x363 on=G02
2026-12-01 11:08:11 UTC  CROP  P18 P18_c03.jpg scan_box=33,332,252,490 size=700x505 on=G02
2026-12-01 11:08:12 UTC  CROP  P20 P20_c03.jpg scan_box=31,1431,236,1527 size=700x328 on=page.jpg
2026-12-01 11:08:12 UTC  CROP  P21 P21_c02.jpg scan_box=1451,1859,1647,1959 size=700x357 on=page.jpg
2026-12-01 11:08:12 UTC  CROP  P17 P17_c12.jpg scan_box=603,1855,748,1955 size=700x483 on=page.jpg
2026-12-01 11:08:13 UTC  CROP  P13 P13_c06.jpg scan_box=671,1199,784,1283 size=700x520 on=page.jpg
2026-12-01 11:08:13 UTC  CROP  P17 P17_c13.jpg scan_box=994,1796,1064,1853 size=700x570
2026-12-01 11:08:48 UTC  READINGS  places=21 letters=33 seen_sha256=794acb6365b15f85a652f455be924c298e354e041de1b408ace5520551ebe6e9
2026-12-01 11:10:14 UTC  APPLY  places=21 changed=10 page_sha256=7a4cddb4023d1f96f8e0094f283ed562206e9db71e0ded92ab227afa1c29895c answers_sha256=46bf2fc6a2b21e61fe735381ec6c8f9b46b3f03bcfbf11227507445241ba4a4c unknown_commands=0
2026-12-01 11:10:33 UTC  DONE  all conditions hold
2026-12-01 11:25:16 UTC  DONE  all conditions hold
```
