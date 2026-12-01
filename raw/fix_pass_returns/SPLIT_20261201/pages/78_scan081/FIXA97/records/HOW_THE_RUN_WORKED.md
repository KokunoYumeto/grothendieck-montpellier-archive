# How the run worked: FIXA97_78_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_081

Page: cote 78, scan 81. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:27:45 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=24
2026-12-01 15:28:07 UTC  CROP  P01 P01_c01.jpg scan_box=404,74,477,121 size=700x451
2026-12-01 15:28:08 UTC  CROP  P02 P02_c01.jpg scan_box=964,67,1033,125 size=700x588
2026-12-01 15:28:08 UTC  CROP  P03 P03_c01.jpg scan_box=1113,67,1173,127 size=700x700
2026-12-01 15:28:08 UTC  CROP  P04 P04_c01.jpg scan_box=601,141,693,197 size=700x426
2026-12-01 15:28:09 UTC  CROP  P05 P05_c01.jpg scan_box=882,150,960,224 size=700x664
2026-12-01 15:28:09 UTC  CROP  P06 P06_c01.jpg scan_box=368,246,433,293 size=700x506
2026-12-01 15:28:09 UTC  CROP  P08 P08_c01.jpg scan_box=338,469,645,579 size=700x251
2026-12-01 15:28:10 UTC  CROP  P09 P09_c01.jpg scan_box=667,492,734,559 size=700x700
2026-12-01 15:28:10 UTC  CROP  P10 P10_c01.jpg scan_box=1303,485,1428,558 size=700x409
2026-12-01 15:28:10 UTC  CROP  P11 P11_c01.jpg scan_box=1487,480,1565,555 size=700x673
2026-12-01 15:28:11 UTC  CROP  P12 P12_c01.jpg scan_box=1534,597,1635,688 size=700x631
2026-12-01 15:28:11 UTC  CROP  P13 P13_c01.jpg scan_box=245,845,523,945 size=700x252
2026-12-01 15:28:11 UTC  CROP  P14 P14_c01.jpg scan_box=596,907,1013,1072 size=700x277
2026-12-01 15:28:12 UTC  CROP  P15 P15_c01.jpg scan_box=419,1179,680,1269 size=700x241
2026-12-01 15:28:12 UTC  CROP  P16 P16_c01.jpg scan_box=414,1285,652,1352 size=700x197
2026-12-01 15:28:12 UTC  CROP  P17 P17_c01.jpg scan_box=756,1250,947,1329 size=700x290
2026-12-01 15:28:13 UTC  CROP  P18 P18_c01.jpg scan_box=458,1365,737,1425 size=700x151
2026-12-01 15:28:13 UTC  CROP  P19 P19_c01.jpg scan_box=848,1320,1098,1424 size=700x291
2026-12-01 15:28:13 UTC  CROP  P20 P20_c01.jpg scan_box=701,1520,972,1635 size=700x297
2026-12-01 15:28:14 UTC  CROP  P20 P20_c02.jpg scan_box=957,1519,1312,1635 size=700x229
2026-12-01 15:28:14 UTC  CROP  P21 P21_c01.jpg scan_box=609,1715,925,1828 size=700x250
2026-12-01 15:28:15 UTC  CROP  P21 P21_c02.jpg scan_box=965,1712,1283,1813 size=700x222
2026-12-01 15:28:15 UTC  CROP  P22 P22_c01.jpg scan_box=456,1839,528,1944 size=480x700
2026-12-01 15:28:16 UTC  CROP  P23 P23_c01.jpg scan_box=621,1837,710,1950 size=551x700
2026-12-01 15:28:16 UTC  CROP  P25 P25_c01.jpg scan_box=676,1885,1223,2036 size=700x193
2026-12-01 15:28:17 UTC  CROP  P25 P25_c02.jpg scan_box=682,2028,1283,2111 size=700x97
2026-12-01 15:28:17 UTC  CROP  P25 P25_c03.jpg scan_box=1290,1944,1665,2110 size=700x310
2026-12-01 15:28:18 UTC  CROP  P26 P26_c01.jpg scan_box=703,2190,927,2256 size=700x206
2026-12-01 15:28:50 UTC  READINGS  places=24 letters=37 seen_sha256=0b58b494c4eaae1755e588ce96f9d033dadfa3354b33d8aecd9ea72e4ae3775e
2026-12-01 15:29:08 UTC  CROP  P20 P20_c03.jpg scan_box=1007,1541,1111,1606 size=700x438
2026-12-01 15:29:09 UTC  CROP  P20 P20_c04.jpg scan_box=1183,1522,1306,1609 size=700x495
2026-12-01 15:29:11 UTC  CROP  P11 P11_c02.jpg scan_box=1477,465,1644,558 size=700x390
2026-12-01 15:29:12 UTC  CROP  P08 P08_c02.jpg scan_box=338,496,472,581 size=700x444
2026-12-01 15:29:13 UTC  CROP  P19 P19_c02.jpg scan_box=914,1312,991,1375 size=700x573
2026-12-01 15:29:14 UTC  CROP  P21 P21_c03.jpg scan_box=291,1741,420,1838 size=700x526
2026-12-01 15:29:14 UTC  CROP  P25 P25_c04.jpg scan_box=314,1945,441,2115 size=523x700
2026-12-01 15:29:14 UTC  CROP  P14 P14_c02.jpg scan_box=247,993,336,1066 size=700x574
2026-12-01 15:30:38 UTC  APPLY  places=24 changed=7 page_sha256=a88d8c1e763ed211d6e25efcce0f8518ad9f3bd17ca4d451cda2626f4f91edc6 answers_sha256=d9ddaee5244a26d60a482db86ab344e5ef3af919742005cc68c765e36580ab0d unknown_commands=0
2026-12-01 15:30:41 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
```
