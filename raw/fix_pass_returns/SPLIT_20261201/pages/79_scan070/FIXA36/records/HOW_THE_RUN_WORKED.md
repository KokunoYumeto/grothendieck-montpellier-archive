# How the run worked: FIXA36_79_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA36_79_070

Page: cote 79, scan 70. Written by tools/done.py from out/progress.log, 2026-12-01 15:40:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:29:04 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 15:29:34 UTC  CROP  P01 P01_c01.jpg scan_box=305,276,481,354 size=700x310 on=G01
2026-12-01 15:29:34 UTC  CROP  P02 P02_c01.jpg scan_box=317,363,394,428 size=700x591 on=G01
2026-12-01 15:29:34 UTC  CROP  P03 P03_c01.jpg scan_box=1273,325,1348,402 size=682x700 on=G01
2026-12-01 15:29:34 UTC  CROP  P04 P04_c01.jpg scan_box=451,447,623,539 size=700x374 on=G01
2026-12-01 15:29:34 UTC  CROP  P04 P04_c02.jpg scan_box=627,443,804,532 size=700x352 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c01.jpg scan_box=276,559,469,660 size=700x366 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c02.jpg scan_box=559,534,768,643 size=700x365 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c03.jpg scan_box=760,545,1029,619 size=700x193 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c04.jpg scan_box=1026,534,1268,617 size=700x240 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c05.jpg scan_box=1253,526,1398,602 size=700x367 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c06.jpg scan_box=584,643,834,726 size=700x232 on=G01
2026-12-01 15:29:34 UTC  CROP  P05 P05_c07.jpg scan_box=992,628,1347,727 size=700x195 on=G01
2026-12-01 15:29:34 UTC  CROP  P06 P06_c01.jpg scan_box=262,878,451,958 size=700x296 on=G02
2026-12-01 15:29:57 UTC  CROP  P07 P07_c01.jpg scan_box=560,978,676,1052 size=700x447 on=G03
2026-12-01 15:29:57 UTC  CROP  P07 P07_c02.jpg scan_box=704,940,882,1069 size=700x507 on=G03
2026-12-01 15:29:57 UTC  CROP  P07 P07_c03.jpg scan_box=691,1027,1049,1118 size=700x178 on=G03
2026-12-01 15:29:57 UTC  CROP  P07 P07_c04.jpg scan_box=993,917,1286,1005 size=700x210 on=G03
2026-12-01 15:29:58 UTC  CROP  P07 P07_c05.jpg scan_box=699,1101,896,1256 size=700x551 on=G03
2026-12-01 15:29:58 UTC  CROP  P07 P07_c06.jpg scan_box=865,1107,1074,1224 size=700x392 on=G03
2026-12-01 15:29:58 UTC  CROP  P07 P07_c07.jpg scan_box=1080,1090,1444,1183 size=700x179 on=G03
2026-12-01 15:29:58 UTC  CROP  P08 P08_c01.jpg scan_box=776,1256,1024,1346 size=700x254 on=G03
2026-12-01 15:29:58 UTC  CROP  P09 P09_c01.jpg scan_box=762,1349,1026,1452 size=700x273 on=G03
2026-12-01 15:29:58 UTC  CROP  P09 P09_c02.jpg scan_box=976,1322,1195,1438 size=700x371 on=G03
2026-12-01 15:29:58 UTC  CROP  P09 P09_c03.jpg scan_box=1160,1347,1445,1417 size=700x172 on=G03
2026-12-01 15:29:58 UTC  CROP  P10 P10_c01.jpg scan_box=582,1491,936,1644 size=700x303 on=G04
2026-12-01 15:29:58 UTC  CROP  P10 P10_c02.jpg scan_box=931,1456,1129,1577 size=700x428 on=G04
2026-12-01 15:29:58 UTC  CROP  P10 P10_c03.jpg scan_box=1099,1445,1399,1584 size=700x324 on=G04
2026-12-01 15:29:58 UTC  CROP  P11 P11_c01.jpg scan_box=1159,1565,1308,1664 size=700x465 on=G04
2026-12-01 15:29:58 UTC  CROP  P12 P12_c01.jpg scan_box=574,1826,704,1942 size=700x625 on=G04
2026-12-01 15:29:58 UTC  CROP  P12 P12_c02.jpg scan_box=715,1794,930,1912 size=700x384 on=G04
2026-12-01 15:29:58 UTC  CROP  P12 P12_c03.jpg scan_box=937,1782,1103,1912 size=700x548 on=G04
2026-12-01 15:29:58 UTC  CROP  P13 P13_c01.jpg scan_box=379,1997,529,2053 size=700x261 on=G04
2026-12-01 15:29:58 UTC  CROP  P14 P14_c01.jpg scan_box=1106,1961,1314,2043 size=700x276 on=G04
2026-12-01 15:29:58 UTC  CROP  P15 P15_c01.jpg scan_box=566,2050,786,2124 size=700x235 on=G05
2026-12-01 15:29:58 UTC  CROP  P15 P15_c02.jpg scan_box=1007,2016,1099,2105 size=700x677 on=G05
2026-12-01 15:29:58 UTC  CROP  P15 P15_c03.jpg scan_box=571,2158,708,2244 size=700x439 on=G05
2026-12-01 15:29:58 UTC  CROP  P15 P15_c04.jpg scan_box=613,2248,734,2319 size=700x411 on=G05
2026-12-01 15:29:58 UTC  CROP  P15 P15_c05.jpg scan_box=1024,2206,1109,2294 size=676x700 on=G05
2026-12-01 15:30:37 UTC  CROP  P14 P14_c02.jpg scan_box=1115,1917,1239,1975 size=700x327 on=G05
2026-12-01 15:30:37 UTC  CROP  P07 P07_c08.jpg scan_box=1240,925,1350,1003 size=700x496 on=G03
2026-12-01 15:30:37 UTC  CROP  P07 P07_c09.jpg scan_box=266,980,386,1066 size=700x502 on=G03
2026-12-01 15:30:37 UTC  CROP  P12 P12_c04.jpg scan_box=248,1855,399,1936 size=700x375 on=G04
2026-12-01 15:30:38 UTC  CROP  P15 P15_c06.jpg scan_box=231,2099,346,2182 size=700x505 on=G05
2026-12-01 15:30:38 UTC  CROP  P08 P08_c02.jpg scan_box=724,1244,1040,1341 size=700x215 on=G03
2026-12-01 15:30:38 UTC  CROP  P09 P09_c04.jpg scan_box=934,1325,1213,1430 size=700x263 on=G03
2026-12-01 15:31:23 UTC  READINGS  places=15 letters=27 seen_sha256=f9234f4ff218714b4333bbbe5e28e83ea3856e0e7f8b8e3c974e51b54bd47f1f
2026-12-01 15:34:06 UTC  APPLY  places=15 changed=10 page_sha256=e53dec2d393789dcfb635339ce3911cce0be49e714edb5b120ec41ba9bb9825d answers_sha256=0adb601ca619dde3989e7404e152865fae1f491e03de9f1e72ffd9c596bccfb9 unknown_commands=0
2026-12-01 15:34:07 UTC  DONE  all conditions hold
2026-12-01 15:40:24 UTC  DONE  all conditions hold
```
