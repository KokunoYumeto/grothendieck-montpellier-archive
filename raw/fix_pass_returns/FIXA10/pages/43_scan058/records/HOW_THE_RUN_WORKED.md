# How the run worked: FIXA10_43_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_058

Page: cote 43, scan 58. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:11:17 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=0
2026-12-01 10:11:44 UTC  CROP  P01 P01_c01.jpg scan_box=155,148,574,309 size=700x269
2026-12-01 10:11:45 UTC  CROP  P01 P01_c02.jpg scan_box=511,241,923,340 size=700x168
2026-12-01 10:11:45 UTC  CROP  P01 P01_c03.jpg scan_box=977,268,1189,346 size=700x258
2026-12-01 10:11:45 UTC  CROP  P01 P01_c04.jpg scan_box=972,353,1292,428 size=700x164
2026-12-01 10:11:45 UTC  CROP  P01 P01_c05.jpg scan_box=1322,375,1643,443 size=700x148
2026-12-01 10:11:45 UTC  CROP  P02 P02_c01.jpg scan_box=1150,543,1334,651 size=700x411 on=page.jpg
2026-12-01 10:11:45 UTC  CROP  P03 P03_c01.jpg scan_box=1345,531,1591,735 size=700x580 on=page.jpg
2026-12-01 10:11:45 UTC  CROP  P04 P04_c01.jpg scan_box=500,635,1120,746 size=700x125 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P04 P04_c02.jpg scan_box=500,742,1025,880 size=700x184 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P04 P04_c03.jpg scan_box=1001,753,1518,907 size=700x209 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P04 P04_c04.jpg scan_box=680,872,1357,972 size=700x103 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P05 P05_c01.jpg scan_box=1082,1021,1331,1144 size=700x346 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P06 P06_c01.jpg scan_box=1307,1017,1617,1156 size=700x314 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P07 P07_c01.jpg scan_box=662,1040,836,1148 size=700x434
2026-12-01 10:11:57 UTC  CROP  P07 P07_c02.jpg scan_box=663,1164,833,1237 size=700x301
2026-12-01 10:11:57 UTC  CROP  P07 P07_c03.jpg scan_box=592,1255,1051,1362 size=700x163 on=page.jpg
2026-12-01 10:11:57 UTC  CROP  P08 P08_c01.jpg scan_box=1043,1143,1419,1230 size=700x162
2026-12-01 10:11:58 UTC  CROP  P08 P08_c02.jpg scan_box=1143,1276,1389,1338 size=700x176
2026-12-01 10:12:12 UTC  CROP  P09 P09_c01.jpg scan_box=567,1417,887,1499 size=700x179
2026-12-01 10:12:12 UTC  CROP  P09 P09_c02.jpg scan_box=1309,1429,1464,1508 size=700x357
2026-12-01 10:12:12 UTC  CROP  P10 P10_c01.jpg scan_box=564,1518,783,1643 size=700x400
2026-12-01 10:12:12 UTC  CROP  P10 P10_c02.jpg scan_box=922,1504,1184,1673 size=700x452
2026-12-01 10:12:13 UTC  CROP  P11 P11_c01.jpg scan_box=481,1690,731,1760 size=700x196 on=G05
2026-12-01 10:12:13 UTC  CROP  P12 P12_c01.jpg scan_box=963,1672,1659,1848 size=700x177 on=page.jpg
2026-12-01 10:12:13 UTC  CROP  P13 P13_c01.jpg scan_box=136,1858,614,1945 size=700x127
2026-12-01 10:12:13 UTC  CROP  P13 P13_c02.jpg scan_box=576,1923,639,1978 size=700x611
2026-12-01 10:12:13 UTC  CROP  P14 P14_c01.jpg scan_box=1305,1885,1595,1979 size=700x227
2026-12-01 10:12:13 UTC  CROP  P15 P15_c01.jpg scan_box=341,1975,451,2053 size=700x496
2026-12-01 10:12:13 UTC  CROP  P16 P16_c01.jpg scan_box=444,1983,979,2070 size=700x114
2026-12-01 10:12:33 UTC  CROP  P01 P01_c06.jpg scan_box=166,335,553,399 size=700x116
2026-12-01 10:12:33 UTC  CROP  P01 P01_c07.jpg scan_box=550,342,673,404 size=700x353
2026-12-01 10:12:33 UTC  CROP  P01 P01_c08.jpg scan_box=144,426,657,499 size=700x100
2026-12-01 10:12:33 UTC  CROP  P03 P03_c02.jpg scan_box=1292,577,1396,658 size=700x545 on=page.jpg
2026-12-01 10:12:33 UTC  CROP  P07 P07_c04.jpg scan_box=266,1074,547,1147 size=700x182
2026-12-01 10:12:33 UTC  CROP  P08 P08_c03.jpg scan_box=1135,1251,1399,1370 size=700x316 on=page.jpg
2026-12-01 10:12:33 UTC  CROP  P14 P14_c02.jpg scan_box=1311,1897,1380,1940 size=700x436
2026-12-01 10:13:07 UTC  READINGS  places=16 letters=31 seen_sha256=1e5e8f16e086423bd789aac9f4e7247b2808e5a75234505d6f5305e1005a5b48
2026-12-01 10:13:41 UTC  CROP  P05 P05_c02.jpg scan_box=298,228,350,276 size=700x646
2026-12-01 10:13:41 UTC  CROP  P06 P06_c02.jpg scan_box=971,734,1285,918 size=700x410 on=page.jpg
2026-12-01 10:13:41 UTC  CROP  P06 P06_c03.jpg scan_box=1261,746,1514,911 size=700x457 on=page.jpg
2026-12-01 10:13:41 UTC  CROP  P10 P10_c03.jpg scan_box=938,1512,999,1604 size=464x700
2026-12-01 10:13:41 UTC  CROP  P08 P08_c04.jpg scan_box=1253,1303,1310,1338 size=700x430
2026-12-01 10:13:49 UTC  CROP  P05 P05_c03.jpg scan_box=668,784,728,833 size=700x572 on=G02
2026-12-01 10:15:11 UTC  APPLY  places=16 changed=8 page_sha256=0c6a18eb95d3c49c2f83d413a716238c91720fd08a46d4020dc27031e1a8118e answers_sha256=583a89b3a2d24911249979fbac61528b56b4c005b9e9dad780ee5abedb7b9840 unknown_commands=0
2026-12-01 10:15:24 UTC  DONE  all conditions hold
2026-12-01 10:52:38 UTC  DONE  all conditions hold
```
