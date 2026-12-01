# How the run worked: FIXA19_161-2_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA19_161-2_018

Page: cote 161-2, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 11:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 32 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 29 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:00:13 UTC  PLACES  places=39 pictures=7 his=0 placed_by_map=35
2026-12-01 11:00:45 UTC  CROP  P02 P02_c01.jpg scan_box=246,326,352,384 size=700x383
2026-12-01 11:00:45 UTC  CROP  P02 P02_c02.jpg scan_box=548,328,670,387 size=700x339
2026-12-01 11:00:45 UTC  CROP  P03 P03_c01.jpg scan_box=254,394,342,465 size=700x565
2026-12-01 11:00:46 UTC  CROP  P04 P04_c01.jpg scan_box=731,392,827,457 size=700x474
2026-12-01 11:00:46 UTC  CROP  P05 P05_c01.jpg scan_box=849,369,1078,458 size=700x272
2026-12-01 11:00:46 UTC  CROP  P06 P06_c01.jpg scan_box=1339,396,1551,460 size=700x211
2026-12-01 11:00:46 UTC  CROP  P07 P07_c01.jpg scan_box=254,461,354,530 size=700x483 on=G02
2026-12-01 11:00:46 UTC  CROP  P08 P08_c01.jpg scan_box=612,468,967,561 size=700x183
2026-12-01 11:00:46 UTC  CROP  P08 P08_c02.jpg scan_box=1391,474,1526,537 size=700x327
2026-12-01 11:00:46 UTC  CROP  P10 P10_c01.jpg scan_box=350,625,704,715 size=700x178
2026-12-01 11:00:46 UTC  CROP  P10 P10_c02.jpg scan_box=785,612,1089,693 size=700x187
2026-12-01 11:00:46 UTC  CROP  P10 P10_c03.jpg scan_box=1183,599,1266,715 size=501x700
2026-12-01 11:00:46 UTC  CROP  P10 P10_c04.jpg scan_box=1364,606,1610,698 size=700x262
2026-12-01 11:00:47 UTC  CROP  P11 P11_c01.jpg scan_box=372,700,788,786 size=700x145
2026-12-01 11:00:47 UTC  CROP  P12 P12_c01.jpg scan_box=863,726,1105,784 size=700x168
2026-12-01 11:00:47 UTC  CROP  P13 P13_c01.jpg scan_box=225,822,374,916 size=700x442
2026-12-01 11:00:47 UTC  CROP  P13 P13_c02.jpg scan_box=611,840,730,916 size=700x447
2026-12-01 11:00:47 UTC  CROP  P14 P14_c01.jpg scan_box=564,942,658,1001 size=700x439
2026-12-01 11:00:47 UTC  CROP  P15 P15_c01.jpg scan_box=929,938,1142,1030 size=700x302
2026-12-01 11:00:47 UTC  CROP  P15 P15_c02.jpg scan_box=1254,929,1456,1007 size=700x270
2026-12-01 11:00:47 UTC  CROP  P17 P17_c01.jpg scan_box=863,1095,969,1168 size=700x482
2026-12-01 11:00:47 UTC  CROP  P20 P20_c01.jpg scan_box=883,1169,992,1243 size=700x475
2026-12-01 11:03:13 UTC  CROP  P22 P22_c01.jpg scan_box=725,1315,897,1380 size=700x265
2026-12-01 11:03:13 UTC  CROP  P23 P23_c01.jpg scan_box=1163,1318,1327,1389 size=700x303
2026-12-01 11:03:13 UTC  CROP  P24 P24_c01.jpg scan_box=1458,1284,1597,1383 size=700x499
2026-12-01 11:03:13 UTC  CROP  P27 P27_c01.jpg scan_box=478,1704,773,1787 size=700x197
2026-12-01 11:03:13 UTC  CROP  P29 P29_c01.jpg scan_box=1571,1785,1644,1838 size=700x508
2026-12-01 11:03:14 UTC  CROP  P30 P30_c01.jpg scan_box=601,1853,745,1923 size=700x340
2026-12-01 11:03:14 UTC  CROP  P31 P31_c01.jpg scan_box=1005,1841,1164,1937 size=700x423
2026-12-01 11:03:22 UTC  CROP  P32 P32_c01.jpg scan_box=682,1970,778,2028 size=700x423
2026-12-01 11:03:22 UTC  CROP  P32 P32_c02.jpg scan_box=921,1940,1177,2022 size=700x224
2026-12-01 11:03:23 UTC  CROP  P33 P33_c01.jpg scan_box=622,2016,708,2078 size=700x505
2026-12-01 11:03:23 UTC  CROP  P34 P34_c01.jpg scan_box=1281,2077,1437,2150 size=700x328
2026-12-01 11:03:23 UTC  CROP  P36 P36_c01.jpg scan_box=1005,31,1724,244 size=700x207 on=page.jpg
2026-12-01 11:03:23 UTC  CROP  P37 P37_c01.jpg scan_box=23,1344,79,2005 size=59x700 on=page.jpg
2026-12-01 11:03:23 UTC  CROP  P37 P37_c02.jpg scan_box=23,868,79,1356 size=80x700 on=page.jpg
2026-12-01 11:03:30 UTC  CROP  P37 P37_c03.jpg scan_box=19,1360,137,2017 size=126x700 on=page.jpg
2026-12-01 11:03:31 UTC  CROP  P37 P37_c04.jpg scan_box=19,868,141,1360 size=174x700 on=page.jpg
2026-12-01 11:03:31 UTC  CROP  P38 P38_c01.jpg scan_box=121,1352,177,2013 size=59x700 on=page.jpg
2026-12-01 11:03:31 UTC  CROP  P38 P38_c02.jpg scan_box=121,868,177,1356 size=80x700 on=page.jpg
2026-12-01 11:03:31 UTC  CROP  P39 P39_c01.jpg scan_box=161,1360,216,2017 size=59x700 on=page.jpg
2026-12-01 11:03:49 UTC  CROP  P37 P37_c05.jpg scan_box=23,841,141,1211 size=223x700 on=page.jpg
2026-12-01 11:03:49 UTC  CROP  P39 P39_c02.jpg scan_box=145,1010,200,1427 size=92x700 on=page.jpg
2026-12-01 11:03:50 UTC  CROP  P11 P11_c02.jpg scan_box=383,738,785,783 size=700x78
2026-12-01 11:03:50 UTC  CROP  P16 P16_c01.jpg scan_box=276,1101,591,1168 size=700x149 on=G05
2026-12-01 11:04:35 UTC  READINGS  places=39 letters=64 seen_sha256=880c7427942fb61cab6e6a84c8d56c9ddaf403fbff074e4b6ad751ba0dd290bf
2026-12-01 11:04:44 UTC  CROP  P10 P10_c05.jpg scan_box=744,619,881,698 size=700x404
2026-12-01 11:04:44 UTC  CROP  P11 P11_c03.jpg scan_box=460,723,776,778 size=700x122
2026-12-01 11:04:44 UTC  CROP  P25 P25_c01.jpg scan_box=788,1422,1221,1482 size=700x97
2026-12-01 11:04:44 UTC  CROP  P37 P37_c06.jpg scan_box=31,1505,122,1820 size=202x700 on=page.jpg
2026-12-01 11:04:44 UTC  CROP  P37 P37_c07.jpg scan_box=31,1257,130,1521 size=262x700 on=page.jpg
2026-12-01 11:04:44 UTC  CROP  P18 P18_c01.jpg scan_box=1439,1093,1554,1158 size=700x396 on=G04
2026-12-01 11:05:53 UTC  APPLY  places=39 changed=7 page_sha256=dafe44377f7ae79dd4f25227e4d04673f7c3bfe71ef8e61ad709f3db43ac54cf answers_sha256=50cf9033b3b786438d8c53702b258ff92e006cd626f45ed5f227b6ebd373ea72 unknown_commands=0
2026-12-01 11:06:07 UTC  DONE  all conditions hold
2026-12-01 11:53:04 UTC  DONE  all conditions hold
2026-12-01 11:58:13 UTC  DONE  all conditions hold
```
