# How the run worked: Q1_46_1_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_46_1_058

Page: cote 1, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 31 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 12 |
| PAGE | 11 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 34 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 29 |
| kept, without a close-up | 4 |

Changed without a close-up: P37 (none (G05 x1.00)).

## The log

```
2026-12-02 08:16:53 UTC  PLACES  places=43 pictures=6 his=6 placed_by_map=47
2026-12-02 08:17:58 UTC  CROP  P01 P01_c01.jpg scan_box=1042,64,1119,124 size=700x545
2026-12-02 08:17:59 UTC  CROP  P02 P02_c01.jpg scan_box=520,115,613,170 size=700x414
2026-12-02 08:17:59 UTC  CROP  P03 P03_c01.jpg scan_box=1321,128,1428,179 size=700x334
2026-12-02 08:17:59 UTC  CROP  P04 P04_c01.jpg scan_box=1454,126,1660,194 size=700x231
2026-12-02 08:17:59 UTC  CROP  P05 P05_c01.jpg scan_box=221,167,338,239 size=700x431
2026-12-02 08:17:59 UTC  CROP  P06 P06_c01.jpg scan_box=553,231,696,276 size=700x220
2026-12-02 08:17:59 UTC  CROP  P06 P06_c02.jpg scan_box=1030,181,1315,251 size=700x172
2026-12-02 08:18:00 UTC  CROP  P07 P07_c01.jpg scan_box=609,487,767,546 size=700x261
2026-12-02 08:18:00 UTC  CROP  P09 P09_c01.jpg scan_box=500,627,561,681 size=700x620
2026-12-02 08:18:00 UTC  CROP  P10 P10_c01.jpg scan_box=688,628,1000,696 size=700x153
2026-12-02 08:18:00 UTC  CROP  P11 P11_c01.jpg scan_box=1196,608,1292,673 size=700x474
2026-12-02 08:18:00 UTC  CROP  P12 P12_c01.jpg scan_box=1365,611,1626,682 size=700x190
2026-12-02 08:18:00 UTC  CROP  P13 P13_c01.jpg scan_box=993,698,1196,775 size=700x266
2026-12-02 08:18:00 UTC  CROP  P14 P14_c01.jpg scan_box=1373,683,1572,772 size=700x313
2026-12-02 08:18:01 UTC  CROP  P15 P15_c01.jpg scan_box=1149,844,1345,927 size=700x296
2026-12-02 08:18:01 UTC  CROP  P16 P16_c01.jpg scan_box=921,1009,1201,1096 size=700x218
2026-12-02 08:18:01 UTC  CROP  P17 P17_c01.jpg scan_box=1175,1012,1329,1097 size=700x386
2026-12-02 08:18:01 UTC  CROP  P18 P18_c01.jpg scan_box=1351,992,1511,1086 size=700x411
2026-12-02 08:18:01 UTC  CROP  P21 P21_c01.jpg scan_box=1444,1095,1609,1179 size=700x356
2026-12-02 08:18:02 UTC  CROP  P22 P22_c01.jpg scan_box=808,1191,1103,1270 size=700x187
2026-12-02 08:18:02 UTC  CROP  P28 P28_c01.jpg scan_box=322,1388,443,1437 size=700x283
2026-12-02 08:18:02 UTC  CROP  P29 P29_c01.jpg scan_box=955,1364,1122,1433 size=700x289
2026-12-02 08:18:02 UTC  CROP  P30 P30_c01.jpg scan_box=970,1476,1139,1555 size=700x327
2026-12-02 08:18:02 UTC  CROP  P31 P31_c01.jpg scan_box=1234,1540,1466,1617 size=700x232
2026-12-02 08:18:02 UTC  CROP  P33 P33_c01.jpg scan_box=673,1664,924,1720 size=700x156
2026-12-02 08:18:03 UTC  CROP  P34 P34_c01.jpg scan_box=1000,1699,1306,1779 size=700x183
2026-12-02 08:18:03 UTC  CROP  P35 P35_c01.jpg scan_box=1196,1769,1523,1844 size=700x161
2026-12-02 08:18:03 UTC  CROP  P36 P36_c01.jpg scan_box=355,1864,519,1948 size=700x359
2026-12-02 08:18:03 UTC  CROP  P38 P38_c01.jpg scan_box=1187,1833,1619,1918 size=700x138
2026-12-02 08:18:03 UTC  CROP  P40 P40_c01.jpg scan_box=640,1941,821,2022 size=700x313
2026-12-02 08:18:03 UTC  CROP  P41 P41_c01.jpg scan_box=1190,1933,1456,2007 size=700x195
2026-12-02 08:18:03 UTC  CROP  P42 P42_c01.jpg scan_box=333,2037,650,2107 size=700x155
2026-12-02 08:18:04 UTC  CROP  P43 P43_c01.jpg scan_box=1200,2031,1449,2087 size=700x157
2026-12-02 08:18:04 UTC  CROP  P44 P44_c01.jpg scan_box=1439,1992,1597,2074 size=700x363
2026-12-02 08:18:04 UTC  CROP  P45 P45_c01.jpg scan_box=1487,2042,1638,2085 size=700x199
2026-12-02 08:18:04 UTC  CROP  P46 P46_c01.jpg scan_box=357,2094,599,2145 size=700x148
2026-12-02 08:18:04 UTC  CROP  P47 P47_c01.jpg scan_box=649,2088,1199,2145 size=700x73
2026-12-02 08:18:05 UTC  CROP  P48 P48_c01.jpg scan_box=26,239,183,861 size=177x700 on=page.jpg
2026-12-02 08:19:14 UTC  READINGS  places=43 letters=85 seen_sha256=51c0daea95bbafa9832852300be952dfbcf174afa3f1b9b2c00666b665b19f7b
2026-12-02 08:20:21 UTC  CROP  P06 P06_c03.jpg scan_box=1121,184,1188,236 size=700x543
2026-12-02 08:20:21 UTC  CROP  P32 P32_c01.jpg scan_box=1440,1548,1579,1609 size=700x307
2026-12-02 08:20:21 UTC  CROP  P33 P33_c02.jpg scan_box=974,1649,1113,1714 size=700x327
2026-12-02 08:20:22 UTC  CROP  P44 P44_c02.jpg scan_box=1498,1997,1573,2054 size=700x532
2026-12-02 08:20:22 UTC  CROP  P48 P48_c02.jpg scan_box=83,277,179,598 size=209x700 on=page.jpg
2026-12-02 08:20:22 UTC  CROP  X01 X01_c01.jpg scan_box=479,2031,650,2101 size=700x287 on=G05
2026-12-02 08:22:34 UTC  APPLY  places=43 changed=11 page_sha256=6dfefdc4048e7a097ccb49f37c33e2ab25255a7b3f76a59c501e5ab1060c00af answers_sha256=2627c2fdf0f02b4700f60a4d81c166c842a336d28bb82698999fc5c1d1cb1e3d unknown_commands=0
2026-12-02 08:22:34 UTC  DONE  all conditions hold
2026-12-02 08:47:21 UTC  DONE  all conditions hold
```
