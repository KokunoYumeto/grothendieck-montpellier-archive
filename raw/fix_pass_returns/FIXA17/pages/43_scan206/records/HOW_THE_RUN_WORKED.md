# How the run worked: FIXA17_43_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA17_43_206

Page: cote 43, scan 206. Written by tools/done.py from out/progress.log, 2026-12-01 10:53:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 67 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:25:27 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=0
2026-12-01 10:26:24 UTC  CROP  P01 P01_c01.jpg scan_box=1034,15,1518,78 size=700x91
2026-12-01 10:26:24 UTC  CROP  P02 P02_c01.jpg scan_box=1159,76,1544,154 size=700x142
2026-12-01 10:26:24 UTC  CROP  P02 P02_c02.jpg scan_box=1558,73,1733,162 size=700x356
2026-12-01 10:26:24 UTC  CROP  P03 P03_c01.jpg scan_box=252,160,540,229 size=700x168
2026-12-01 10:26:24 UTC  CROP  P04 P04_c01.jpg scan_box=313,248,473,326 size=700x341
2026-12-01 10:26:24 UTC  CROP  P04 P04_c02.jpg scan_box=528,234,651,360 size=683x700
2026-12-01 10:26:24 UTC  CROP  P04 P04_c03.jpg scan_box=728,242,988,334 size=700x248
2026-12-01 10:26:24 UTC  CROP  P05 P05_c01.jpg scan_box=1386,394,1526,466 size=700x360
2026-12-01 10:26:24 UTC  CROP  P05 P05_c02.jpg scan_box=1527,397,1749,472 size=700x236
2026-12-01 10:26:25 UTC  CROP  P05 P05_c03.jpg scan_box=563,454,961,538 size=700x148
2026-12-01 10:26:25 UTC  CROP  P05 P05_c04.jpg scan_box=1019,466,1232,541 size=700x246
2026-12-01 10:26:25 UTC  CROP  P05 P05_c05.jpg scan_box=1501,464,1599,536 size=700x514
2026-12-01 10:26:25 UTC  CROP  P05 P05_c06.jpg scan_box=432,559,815,635 size=700x139
2026-12-01 10:26:25 UTC  CROP  P05 P05_c07.jpg scan_box=1082,637,1539,760 size=700x188 on=page.jpg
2026-12-01 10:26:25 UTC  CROP  P05 P05_c08.jpg scan_box=566,637,964,756 size=700x209 on=page.jpg
2026-12-01 10:26:25 UTC  CROP  P05 P05_c09.jpg scan_box=602,791,956,886 size=700x188 on=G03
2026-12-01 10:26:25 UTC  CROP  P06 P06_c01.jpg scan_box=62,519,425,775 size=700x494 on=page.jpg
2026-12-01 10:26:25 UTC  CROP  P07 P07_c01.jpg scan_box=449,1003,801,1070 size=700x133
2026-12-01 10:26:25 UTC  CROP  P07 P07_c02.jpg scan_box=816,1010,1084,1081 size=700x185
2026-12-01 10:26:25 UTC  CROP  P07 P07_c03.jpg scan_box=454,1076,655,1173 size=700x338
2026-12-01 10:26:26 UTC  CROP  P07 P07_c04.jpg scan_box=683,1075,1050,1173 size=700x187
2026-12-01 10:26:26 UTC  CROP  P07 P07_c05.jpg scan_box=440,1090,889,1220 size=700x203 on=page.jpg
2026-12-01 10:26:26 UTC  CROP  P07 P07_c06.jpg scan_box=1265,998,1695,1091 size=700x151
2026-12-01 10:26:26 UTC  CROP  P08 P08_c01.jpg scan_box=244,1218,438,1299 size=700x292 on=G05
2026-12-01 10:26:26 UTC  CROP  P09 P09_c01.jpg scan_box=506,1218,700,1328 size=700x397 on=G05
2026-12-01 10:26:26 UTC  CROP  P09 P09_c02.jpg scan_box=981,1223,1107,1319 size=700x533 on=G05
2026-12-01 10:26:26 UTC  CROP  P09 P09_c03.jpg scan_box=1390,1233,1488,1321 size=700x629 on=G05
2026-12-01 10:26:26 UTC  CROP  P09 P09_c04.jpg scan_box=1592,1245,1742,1325 size=700x373 on=G05
2026-12-01 10:26:26 UTC  CROP  P09 P09_c05.jpg scan_box=1012,1322,1224,1417 size=700x314 on=G05
2026-12-01 10:26:26 UTC  CROP  P10 P10_c01.jpg scan_box=645,1432,811,1562 size=700x548 on=page.jpg
2026-12-01 10:26:26 UTC  CROP  P11 P11_c01.jpg scan_box=893,1440,1094,1558 size=700x411 on=page.jpg
2026-12-01 10:26:26 UTC  CROP  P12 P12_c01.jpg scan_box=509,1598,618,1716 size=647x700 on=G06
2026-12-01 10:26:27 UTC  CROP  P12 P12_c02.jpg scan_box=638,1612,849,1744 size=700x438 on=G06
2026-12-01 10:26:27 UTC  CROP  P12 P12_c03.jpg scan_box=639,1726,1028,1827 size=700x182 on=G06
2026-12-01 10:26:27 UTC  CROP  P12 P12_c04.jpg scan_box=1121,1594,1282,1713 size=700x517 on=G06
2026-12-01 10:26:27 UTC  CROP  P13 P13_c01.jpg scan_box=574,1830,761,1912 size=700x307 on=G07
2026-12-01 10:26:27 UTC  CROP  P13 P13_c02.jpg scan_box=1005,1828,1284,1903 size=700x188 on=G07
2026-12-01 10:26:27 UTC  CROP  P13 P13_c03.jpg scan_box=1262,1815,1463,1882 size=700x233 on=G07
2026-12-01 10:26:27 UTC  CROP  P14 P14_c01.jpg scan_box=1545,1807,1620,1873 size=700x616
2026-12-01 10:26:27 UTC  CROP  P15 P15_c01.jpg scan_box=1615,1802,1705,1875 size=700x568
2026-12-01 10:26:27 UTC  CROP  P16 P16_c01.jpg scan_box=1557,1904,1640,1945 size=700x346
2026-12-01 10:26:27 UTC  CROP  P17 P17_c01.jpg scan_box=1668,1921,1749,1987 size=700x570
2026-12-01 10:26:27 UTC  CROP  P18 P18_c01.jpg scan_box=499,1872,753,1997 size=700x344
2026-12-01 10:26:28 UTC  CROP  P18 P18_c02.jpg scan_box=768,1871,943,1987 size=700x464
2026-12-01 10:26:28 UTC  CROP  P18 P18_c03.jpg scan_box=947,1870,1320,1985 size=700x216
2026-12-01 10:26:28 UTC  CROP  P19 P19_c01.jpg scan_box=494,1957,867,2045 size=700x165
2026-12-01 10:26:28 UTC  CROP  P20 P20_c01.jpg scan_box=549,2033,748,2129 size=700x338
2026-12-01 10:26:28 UTC  CROP  P20 P20_c02.jpg scan_box=826,2016,1044,2112 size=700x308
2026-12-01 10:26:28 UTC  CROP  P20 P20_c03.jpg scan_box=1109,2009,1375,2112 size=700x271
2026-12-01 10:26:28 UTC  CROP  P20 P20_c04.jpg scan_box=539,2105,832,2172 size=700x160
2026-12-01 10:26:28 UTC  CROP  P20 P20_c05.jpg scan_box=854,2093,1145,2168 size=700x180
2026-12-01 10:26:28 UTC  CROP  P21 P21_c01.jpg scan_box=86,523,429,775 size=700x514 on=page.jpg
2026-12-01 10:26:28 UTC  CROP  P22 P22_c01.jpg scan_box=1235,979,1724,1102 size=700x176 on=page.jpg
2026-12-01 10:26:28 UTC  CROP  P23 P23_c01.jpg scan_box=594,1719,1082,1834 size=700x165 on=page.jpg
2026-12-01 10:26:28 UTC  CROP  P24 P24_c01.jpg scan_box=535,2070,1141,2184 size=700x132 on=page.jpg
2026-12-01 10:29:56 UTC  CROP  P05 P05_c10.jpg scan_box=1662,390,1745,477 size=668x700
2026-12-01 10:29:56 UTC  CROP  P05 P05_c11.jpg scan_box=1623,395,1745,479 size=700x482
2026-12-01 10:29:56 UTC  CROP  P05 P05_c12.jpg scan_box=314,149,437,311 size=531x700 on=page.jpg
2026-12-01 10:29:57 UTC  CROP  P06 P06_c02.jpg scan_box=94,527,390,610 size=700x196 on=page.jpg
2026-12-01 10:29:57 UTC  CROP  P06 P06_c03.jpg scan_box=90,602,397,673 size=700x162 on=page.jpg
2026-12-01 10:29:57 UTC  CROP  P06 P06_c04.jpg scan_box=90,653,394,752 size=700x228 on=page.jpg
2026-12-01 10:29:57 UTC  CROP  P07 P07_c07.jpg scan_box=912,1117,1055,1204 size=700x426 on=page.jpg
2026-12-01 10:29:57 UTC  CROP  P12 P12_c05.jpg scan_box=639,1740,811,1835 size=700x387 on=G07
2026-12-01 10:29:57 UTC  CROP  P13 P13_c04.jpg scan_box=1189,1811,1443,1896 size=700x234 on=G07
2026-12-01 10:29:57 UTC  CROP  P16 P16_c02.jpg scan_box=1565,1904,1731,1948 size=700x186
2026-12-01 10:29:57 UTC  CROP  P18 P18_c04.jpg scan_box=1097,1889,1405,1976 size=700x198
2026-12-01 10:29:57 UTC  CROP  P20 P20_c06.jpg scan_box=539,2113,829,2168 size=700x133
2026-12-01 10:31:04 UTC  READINGS  places=24 letters=42 seen_sha256=71240579493740c81d15efd01118befc5f8c7d8cebd19e7c04a02d589c37503a
2026-12-01 10:31:52 UTC  CROP  P05 P05_c13.jpg scan_box=1341,540,1548,614 size=700x250
2026-12-01 10:31:52 UTC  CROP  P05 P05_c14.jpg scan_box=145,401,319,508 size=700x430 on=page.jpg
2026-12-01 10:31:52 UTC  CROP  P13 P13_c05.jpg scan_box=1331,1802,1455,1859 size=700x322 on=G07
2026-12-01 10:31:52 UTC  CROP  P17 P17_c02.jpg scan_box=1630,1925,1738,1998 size=700x473
2026-12-01 10:31:52 UTC  CROP  P23 P23_c02.jpg scan_box=1231,1864,1416,1953 size=700x337 on=G07
2026-12-01 10:33:31 UTC  APPLY  places=24 changed=14 page_sha256=3565c464d1baff414ca59736a6e03a3eec007f4345ba45eb93aedbacf8344607 answers_sha256=fccd076a5d0e063376f6d8f1745209accec397847ea485c0383d40167357d15a unknown_commands=0
2026-12-01 10:34:12 UTC  DONE  all conditions hold
2026-12-01 10:53:34 UTC  DONE  all conditions hold
```
