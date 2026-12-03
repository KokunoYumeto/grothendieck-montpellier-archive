# How the run worked: Q57_06_57_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_06_57_053

Page: cote 57, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 14:48:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:32:56 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=52
2026-12-03 14:36:04 UTC  CROP  P03 P03_c01.jpg scan_box=961,197,1303,315 size=700x242
2026-12-03 14:36:04 UTC  CROP  P08 P08_c01.jpg scan_box=1309,413,1476,506 size=700x390
2026-12-03 14:36:05 UTC  CROP  P09 P09_c01.jpg scan_box=1353,439,1637,532 size=700x229
2026-12-03 14:36:05 UTC  CROP  P10 P10_c01.jpg scan_box=1310,542,1595,640 size=700x241
2026-12-03 14:36:05 UTC  CROP  P13 P13_c01.jpg scan_box=233,734,456,842 size=700x339
2026-12-03 14:36:05 UTC  CROP  P14 P14_c01.jpg scan_box=497,737,849,825 size=700x175
2026-12-03 14:36:05 UTC  CROP  P15 P15_c01.jpg scan_box=844,707,1124,811 size=700x260
2026-12-03 14:36:05 UTC  CROP  P19 P19_c01.jpg scan_box=991,796,1337,942 size=700x295
2026-12-03 14:36:05 UTC  CROP  P22 P22_c01.jpg scan_box=797,910,1000,1017 size=700x369
2026-12-03 14:36:06 UTC  CROP  P23 P23_c01.jpg scan_box=417,987,565,1074 size=700x411
2026-12-03 14:36:06 UTC  CROP  P24 P24_c01.jpg scan_box=628,991,719,1067 size=700x585
2026-12-03 14:36:06 UTC  CROP  P25 P25_c01.jpg scan_box=1081,964,1501,1047 size=700x138
2026-12-03 14:36:06 UTC  CROP  P26 P26_c01.jpg scan_box=79,1037,325,1244 size=700x589
2026-12-03 14:36:06 UTC  CROP  P28 P28_c01.jpg scan_box=1226,1042,1574,1136 size=700x189
2026-12-03 14:36:06 UTC  CROP  P32 P32_c01.jpg scan_box=416,1543,500,1617 size=700x617
2026-12-03 14:36:07 UTC  CROP  P33 P33_c01.jpg scan_box=491,1546,552,1613 size=637x700
2026-12-03 14:36:07 UTC  CROP  P35 P35_c01.jpg scan_box=925,1560,1154,1658 size=700x300
2026-12-03 14:36:07 UTC  CROP  P36 P36_c01.jpg scan_box=983,1598,1526,1671 size=700x94
2026-12-03 14:36:07 UTC  CROP  P37 P37_c01.jpg scan_box=680,1701,979,1794 size=700x218
2026-12-03 14:36:07 UTC  CROP  P38 P38_c01.jpg scan_box=1328,1645,1522,1752 size=700x386
2026-12-03 14:36:07 UTC  CROP  P39 P39_c01.jpg scan_box=513,1798,1226,1901 size=700x101
2026-12-03 14:36:08 UTC  CROP  P40 P40_c01.jpg scan_box=796,1836,1449,1976 size=700x150
2026-12-03 14:36:08 UTC  CROP  P44 P44_c01.jpg scan_box=403,2034,650,2115 size=700x230
2026-12-03 14:36:08 UTC  CROP  P45 P45_c01.jpg scan_box=705,2028,805,2099 size=700x497
2026-12-03 14:36:08 UTC  CROP  P47 P47_c01.jpg scan_box=880,2020,1047,2095 size=700x314
2026-12-03 14:36:08 UTC  CROP  P49 P49_c01.jpg scan_box=1300,2015,1412,2090 size=700x469
2026-12-03 14:36:08 UTC  CROP  P51 P51_c01.jpg scan_box=1327,2068,1522,2144 size=700x273
2026-12-03 14:36:09 UTC  CROP  P52 P52_c01.jpg scan_box=1301,2101,1498,2157 size=700x199
2026-12-03 14:36:09 UTC  CROP  P54 P54_c01.jpg scan_box=16,780,357,1204 size=563x700 on=G02
2026-12-03 14:36:09 UTC  CROP  P55 P55_c01.jpg scan_box=50,1801,334,2038 size=700x584 on=G04
2026-12-03 14:39:41 UTC  CROP  P44 P44_c02.jpg scan_box=1487,1966,1662,2045 size=700x316
2026-12-03 14:39:41 UTC  CROP  X01 X01_c01.jpg scan_box=1000,934,1115,1016 size=700x499 on=G02
2026-12-03 14:39:41 UTC  CROP  X02 X02_c01.jpg scan_box=550,1541,623,1605 size=700x614 on=G03
2026-12-03 14:40:36 UTC  READINGS  places=31 letters=61 seen_sha256=235abfe82635b52b3768ea6906dbddf8d0909298033649aa8217e112347e48ee
2026-12-03 14:44:55 UTC  CROP  X03 X03_c01.jpg scan_box=1264,1442,1383,1533 size=700x535 on=G03
2026-12-03 14:48:21 UTC  APPLY  places=31 changed=21 page_sha256=14fa016b99aface6907dddc5bda10d12fd6832293a42b38b482c4ccc0dac18b4 answers_sha256=3e6133be19528b052965798cf96cc90af1350d4aa338e231a48700455f4c5e8b unknown_commands=0
2026-12-03 14:48:21 UTC  DONE  all conditions hold
```
