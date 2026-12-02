# How the run worked: Q134x2_15_134-2_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_15_134-2_051

Page: cote 134-2, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 6 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 33 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 4 |
| kept, on a close-up | 28 |
| kept, without a close-up | 2 |

Changed without a close-up: P11 (none (G02 x1.00)), P12 (none (G03 x1.00)), P26 (none (G05 x0.95)), P38 (none (G06 x1.00)).

## The log

```
2026-12-02 08:43:36 UTC  PLACES  places=37 pictures=7 his=0 placed_by_map=39
2026-12-02 08:45:12 UTC  CROP  P02 P02_c01.jpg scan_box=1068,161,1124,218 size=688x700
2026-12-02 08:45:13 UTC  CROP  P03 P03_c01.jpg scan_box=1158,217,1229,300 size=599x700
2026-12-02 08:45:13 UTC  CROP  P04 P04_c01.jpg scan_box=247,359,327,424 size=700x569
2026-12-02 08:45:13 UTC  CROP  P05 P05_c01.jpg scan_box=520,357,584,427 size=640x700
2026-12-02 08:45:14 UTC  CROP  P06 P06_c01.jpg scan_box=1417,358,1494,436 size=691x700
2026-12-02 08:45:14 UTC  CROP  P07 P07_c01.jpg scan_box=694,426,767,497 size=700x681
2026-12-02 08:45:14 UTC  CROP  P08 P08_c01.jpg scan_box=248,494,349,558 size=700x444
2026-12-02 08:45:15 UTC  CROP  P09 P09_c01.jpg scan_box=767,499,849,566 size=700x572
2026-12-02 08:45:15 UTC  CROP  P10 P10_c01.jpg scan_box=855,507,933,556 size=700x440
2026-12-02 08:45:15 UTC  CROP  P13 P13_c01.jpg scan_box=479,777,553,817 size=700x378
2026-12-02 08:45:15 UTC  CROP  P14 P14_c01.jpg scan_box=892,834,972,907 size=700x639
2026-12-02 08:45:16 UTC  CROP  P15 P15_c01.jpg scan_box=945,903,1034,970 size=700x527
2026-12-02 08:45:16 UTC  CROP  P16 P16_c01.jpg scan_box=817,972,900,1035 size=700x531
2026-12-02 08:45:16 UTC  CROP  P18 P18_c01.jpg scan_box=1293,1034,1382,1112 size=700x613
2026-12-02 08:45:16 UTC  CROP  P19 P19_c01.jpg scan_box=606,1177,687,1249 size=700x622
2026-12-02 08:45:16 UTC  CROP  P20 P20_c01.jpg scan_box=324,1314,408,1385 size=700x592
2026-12-02 08:45:17 UTC  CROP  P21 P21_c01.jpg scan_box=473,1303,551,1386 size=658x700
2026-12-02 08:45:17 UTC  CROP  P22 P22_c01.jpg scan_box=428,1393,496,1446 size=700x546
2026-12-02 08:45:17 UTC  CROP  P23 P23_c01.jpg scan_box=562,1388,635,1447 size=700x566
2026-12-02 08:45:17 UTC  CROP  P24 P24_c01.jpg scan_box=699,1378,785,1447 size=700x562
2026-12-02 08:45:18 UTC  CROP  P25 P25_c01.jpg scan_box=838,1453,917,1509 size=700x496
2026-12-02 08:45:18 UTC  CROP  P27 P27_c01.jpg scan_box=505,1513,601,1612 size=679x700
2026-12-02 08:45:18 UTC  CROP  P28 P28_c01.jpg scan_box=977,1524,1066,1595 size=700x558
2026-12-02 08:45:18 UTC  CROP  P29 P29_c01.jpg scan_box=1274,1516,1352,1598 size=666x700
2026-12-02 08:45:18 UTC  CROP  P32 P32_c01.jpg scan_box=1456,1741,1521,1816 size=607x700
2026-12-02 08:45:18 UTC  CROP  P34 P34_c01.jpg scan_box=1194,1815,1254,1869 size=700x630
2026-12-02 08:45:19 UTC  CROP  P35 P35_c01.jpg scan_box=537,1946,589,2007 size=597x700
2026-12-02 08:45:19 UTC  CROP  P37 P37_c01.jpg scan_box=271,2000,391,2073 size=700x426
2026-12-02 08:45:19 UTC  CROP  P39 P39_c01.jpg scan_box=325,2136,546,2186 size=700x158
2026-12-02 08:45:19 UTC  CROP  P40 P40_c01.jpg scan_box=38,1309,211,1447 size=700x558 on=G04
2026-12-02 08:46:40 UTC  READINGS  places=37 letters=74 seen_sha256=53763656a7fafdf5a6355cae495f82e0fe650da2b31a9300d8e56e5f9b7034b6
2026-12-02 08:53:40 UTC  CROP  P30 P30_c01.jpg scan_box=1409,1528,1591,1589 size=700x235
2026-12-02 08:54:43 UTC  CROP  X01 X01_c01.jpg scan_box=1040,1458,1163,1517 size=700x336 on=G05
2026-12-02 08:56:30 UTC  APPLY  places=37 changed=7 page_sha256=443ea74b23dd43c53cd5f7797f75aa3de98315fdfbe6e0dc49a1f4587df34567 answers_sha256=969f0046f3ff0581d321058154af54feda29f1d69acc737301e73638783c84d2 unknown_commands=0
2026-12-02 08:56:31 UTC  DONE  all conditions hold
2026-12-02 09:06:21 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
