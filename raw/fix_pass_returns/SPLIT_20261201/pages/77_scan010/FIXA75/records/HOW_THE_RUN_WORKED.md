# How the run worked: FIXA75_77_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_010

Page: cote 77, scan 10. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:25:21 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=13
2026-12-01 15:25:59 UTC  CROP  P02 P02_c01.jpg scan_box=1213,435,1400,533 size=700x367
2026-12-01 15:25:59 UTC  CROP  P03 P03_c01.jpg scan_box=290,528,465,620 size=700x368
2026-12-01 15:25:59 UTC  CROP  P04 P04_c01.jpg scan_box=300,617,591,716 size=700x238
2026-12-01 15:25:59 UTC  CROP  P05 P05_c01.jpg scan_box=1183,617,1320,710 size=700x475
2026-12-01 15:26:00 UTC  CROP  P06 P06_c01.jpg scan_box=1421,622,1572,716 size=700x436
2026-12-01 15:26:00 UTC  CROP  P07 P07_c01.jpg scan_box=1254,751,1550,815 size=700x151
2026-12-01 15:26:00 UTC  CROP  P09 P09_c01.jpg scan_box=474,1083,692,1158 size=700x241
2026-12-01 15:26:00 UTC  CROP  P10 P10_c01.jpg scan_box=527,1095,690,1159 size=700x275
2026-12-01 15:26:00 UTC  CROP  P13 P13_c01.jpg scan_box=1188,1291,1442,1353 size=700x171
2026-12-01 15:26:00 UTC  CROP  P14 P14_c01.jpg scan_box=1433,1417,1533,1509 size=700x644 on=page.jpg
2026-12-01 15:26:00 UTC  CROP  P15 P15_c01.jpg scan_box=1285,1409,1378,1497 size=700x662 on=page.jpg
2026-12-01 15:26:00 UTC  CROP  P16 P16_c01.jpg scan_box=1289,1533,1386,1625 size=700x664 on=page.jpg
2026-12-01 15:26:00 UTC  CROP  P17 P17_c01.jpg scan_box=1409,1529,1513,1629 size=700x673 on=page.jpg
2026-12-01 15:26:00 UTC  CROP  P18 P18_c01.jpg scan_box=533,1705,725,1798 size=700x339
2026-12-01 15:26:00 UTC  CROP  P18 P18_c02.jpg scan_box=690,1658,989,1737 size=700x185
2026-12-01 15:26:00 UTC  CROP  P20 P20_c01.jpg scan_box=1170,1772,1471,1837 size=700x151
2026-12-01 15:26:00 UTC  CROP  P21 P21_c01.jpg scan_box=287,1821,850,1916 size=700x118
2026-12-01 15:26:00 UTC  CROP  P21 P21_c02.jpg scan_box=809,1805,1388,1914 size=700x132
2026-12-01 15:26:00 UTC  CROP  P22 P22_c01.jpg scan_box=1128,1922,1252,1991 size=700x390
2026-12-01 15:26:00 UTC  CROP  P25 P25_c01.jpg scan_box=23,1517,291,1613 size=700x251 on=page.jpg
2026-12-01 15:26:32 UTC  CROP  P07 P07_c02.jpg scan_box=1030,740,1659,840 size=700x111
2026-12-01 15:26:32 UTC  CROP  P10 P10_c02.jpg scan_box=465,1075,960,1169 size=700x133
2026-12-01 15:26:32 UTC  CROP  P13 P13_c02.jpg scan_box=900,1277,1526,1359 size=700x92
2026-12-01 15:26:32 UTC  CROP  P21 P21_c03.jpg scan_box=287,1805,1383,1915 size=700x70
2026-12-01 15:26:32 UTC  CROP  P22 P22_c02.jpg scan_box=1014,1913,1310,1997 size=700x199
2026-12-01 15:26:32 UTC  CROP  P02 P02_c02.jpg scan_box=1028,431,1426,531 size=700x176
2026-12-01 15:26:32 UTC  CROP  P03 P03_c02.jpg scan_box=286,524,925,620 size=700x105
2026-12-01 15:26:32 UTC  CROP  P18 P18_c03.jpg scan_box=1197,1585,1509,1881 size=700x664 on=page.jpg
2026-12-01 15:27:20 UTC  READINGS  places=18 letters=26 seen_sha256=e396b5d5b0d8bf651cde5c22e1c0637aebff93d212fe866aaafa3050ce836d2f
2026-12-01 15:28:14 UTC  CROP  P14 P14_c02.jpg scan_box=1293,1417,1398,1497 size=700x533 on=page.jpg
2026-12-01 15:28:14 UTC  CROP  P15 P15_c02.jpg scan_box=1413,1421,1529,1513 size=700x555 on=page.jpg
2026-12-01 15:28:14 UTC  CROP  P02 P02_c03.jpg scan_box=1313,456,1397,513 size=700x475
2026-12-01 15:28:14 UTC  CROP  P03 P03_c03.jpg scan_box=342,546,464,610 size=700x367
2026-12-01 15:28:14 UTC  CROP  P07 P07_c03.jpg scan_box=1251,742,1539,839 size=700x236
2026-12-01 15:28:14 UTC  CROP  P09 P09_c02.jpg scan_box=474,1085,694,1160 size=700x239
2026-12-01 15:28:14 UTC  CROP  P10 P10_c03.jpg scan_box=589,1106,701,1160 size=700x338
2026-12-01 15:28:14 UTC  CROP  P13 P13_c03.jpg scan_box=1193,1280,1427,1365 size=700x254
2026-12-01 15:28:15 UTC  CROP  P21 P21_c04.jpg scan_box=1297,1812,1663,1919 size=700x205
2026-12-01 15:28:15 UTC  CROP  P21 P21_c05.jpg scan_box=1233,2268,1641,2356 size=700x151 on=page.jpg
2026-12-01 15:28:15 UTC  CROP  P22 P22_c03.jpg scan_box=898,1876,1398,2009 size=700x186 on=page.jpg
2026-12-01 15:30:08 UTC  APPLY  places=18 changed=5 page_sha256=d138fd63e511c213016b35bbae391bbca1f7269a66bc1374cec4b2b507f474f9 answers_sha256=bd725d92908cefeb1b63b77a9a9ec6c834685776e0f5cb69fd528cfe3449365f unknown_commands=0
2026-12-01 15:30:09 UTC  DONE  all conditions hold
2026-12-01 15:48:20 UTC  DONE  all conditions hold
```
