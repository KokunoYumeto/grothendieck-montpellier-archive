# How the run worked: Q86_01_86_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_01_86_003

Page: cote 86, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 56 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 30 |
| low | 4 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 31 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:07 UTC  PLACES  places=47 pictures=6 his=0 placed_by_map=67
2026-12-03 08:24:20 UTC  CROP  P01 P01_c01.jpg scan_box=589,113,670,172 size=700x510
2026-12-03 08:24:20 UTC  CROP  P02 P02_c01.jpg scan_box=1002,61,1196,125 size=700x231
2026-12-03 08:24:20 UTC  CROP  P03 P03_c01.jpg scan_box=1428,58,1581,128 size=700x320
2026-12-03 08:24:20 UTC  CROP  P04 P04_c01.jpg scan_box=1402,221,1655,358 size=700x379
2026-12-03 08:24:21 UTC  CROP  P05 P05_c01.jpg scan_box=220,278,541,343 size=700x142
2026-12-03 08:24:21 UTC  CROP  P06 P06_c01.jpg scan_box=686,336,863,421 size=700x336
2026-12-03 08:24:21 UTC  CROP  P08 P08_c01.jpg scan_box=1368,411,1563,482 size=700x255 on=G01
2026-12-03 08:24:21 UTC  CROP  P09 P09_c01.jpg scan_box=434,458,651,544 size=700x277
2026-12-03 08:24:21 UTC  CROP  P12 P12_c01.jpg scan_box=1162,511,1334,581 size=700x285
2026-12-03 08:24:21 UTC  CROP  P13 P13_c01.jpg scan_box=1514,522,1667,587 size=700x297
2026-12-03 08:24:22 UTC  CROP  P14 P14_c01.jpg scan_box=405,701,1022,837 size=700x154
2026-12-03 08:24:22 UTC  CROP  P15 P15_c01.jpg scan_box=313,792,791,961 size=700x247
2026-12-03 08:24:22 UTC  CROP  P16 P16_c01.jpg scan_box=974,847,1452,967 size=700x176
2026-12-03 08:24:22 UTC  CROP  P18 P18_c01.jpg scan_box=708,945,814,1024 size=700x522
2026-12-03 08:24:22 UTC  CROP  P20 P20_c01.jpg scan_box=1298,947,1479,999 size=700x201
2026-12-03 08:24:22 UTC  CROP  P21 P21_c01.jpg scan_box=210,1014,325,1091 size=700x469
2026-12-03 08:24:22 UTC  CROP  P22 P22_c01.jpg scan_box=300,1005,478,1070 size=700x256
2026-12-03 08:24:23 UTC  CROP  P25 P25_c01.jpg scan_box=1019,997,1643,1062 size=700x73
2026-12-03 08:24:23 UTC  CROP  P26 P26_c01.jpg scan_box=687,1060,797,1127 size=700x426
2026-12-03 08:24:23 UTC  CROP  P29 P29_c01.jpg scan_box=169,1226,756,1281 size=700x66
2026-12-03 08:24:23 UTC  CROP  P31 P31_c01.jpg scan_box=746,1211,860,1273 size=700x381
2026-12-03 08:24:59 UTC  CROP  P29 P29_c02.jpg scan_box=213,1191,665,1239 size=700x74 on=G04
2026-12-03 08:24:59 UTC  CROP  P31 P31_c02.jpg scan_box=820,1174,937,1221 size=700x281 on=G04
2026-12-03 08:24:59 UTC  CROP  P32 P32_c01.jpg scan_box=1192,1161,1392,1219 size=700x203
2026-12-03 08:24:59 UTC  CROP  P34 P34_c01.jpg scan_box=690,1216,767,1258 size=700x382
2026-12-03 08:25:00 UTC  CROP  P36 P36_c01.jpg scan_box=987,1210,1096,1258 size=700x308
2026-12-03 08:25:00 UTC  CROP  P37 P37_c01.jpg scan_box=1445,1207,1640,1311 size=700x373
2026-12-03 08:25:00 UTC  CROP  P38 P38_c01.jpg scan_box=355,1315,433,1364 size=700x440
2026-12-03 08:25:00 UTC  CROP  P39 P39_c01.jpg scan_box=805,1309,1068,1364 size=700x146
2026-12-03 08:25:00 UTC  CROP  P40 P40_c01.jpg scan_box=1078,1301,1236,1353 size=700x230
2026-12-03 08:25:00 UTC  CROP  P43 P43_c01.jpg scan_box=353,1504,436,1561 size=700x481
2026-12-03 08:25:01 UTC  CROP  P45 P45_c01.jpg scan_box=765,1495,872,1550 size=700x360
2026-12-03 08:25:01 UTC  CROP  P47 P47_c01.jpg scan_box=406,1577,847,1648 size=700x113
2026-12-03 08:25:01 UTC  CROP  P48 P48_c01.jpg scan_box=643,1568,1033,1696 size=700x230
2026-12-03 08:25:01 UTC  CROP  P49 P49_c01.jpg scan_box=1145,1634,1466,1699 size=700x142
2026-12-03 08:25:01 UTC  CROP  P50 P50_c01.jpg scan_box=817,1650,921,1723 size=700x491
2026-12-03 08:25:01 UTC  CROP  P54 P54_c01.jpg scan_box=330,1753,614,1812 size=700x145
2026-12-03 08:25:02 UTC  CROP  P56 P56_c01.jpg scan_box=1437,1745,1652,1802 size=700x186
2026-12-03 08:25:02 UTC  CROP  P58 P58_c01.jpg scan_box=518,1876,835,1944 size=700x150
2026-12-03 08:25:02 UTC  CROP  P60 P60_c01.jpg scan_box=1294,1961,1521,2017 size=700x173
2026-12-03 08:25:02 UTC  CROP  P61 P61_c01.jpg scan_box=922,2017,1211,2072 size=700x133
2026-12-03 08:25:02 UTC  CROP  P66 P66_c01.jpg scan_box=1177,2242,1548,2308 size=700x125
2026-12-03 08:25:02 UTC  CROP  P68 P68_c01.jpg scan_box=47,91,152,603 size=144x700
2026-12-03 08:25:02 UTC  CROP  P69 P69_c01.jpg scan_box=11,570,184,1030 size=263x700
2026-12-03 08:25:03 UTC  CROP  P70 P70_c01.jpg scan_box=7,1732,344,2291 size=422x700
2026-12-03 08:25:52 UTC  CROP  P06 P06_c02.jpg scan_box=322,331,579,420 size=700x242
2026-12-03 08:25:52 UTC  CROP  P14 P14_c02.jpg scan_box=613,738,772,828 size=700x396
2026-12-03 08:25:53 UTC  CROP  P15 P15_c02.jpg scan_box=620,786,1165,842 size=700x72
2026-12-03 08:25:53 UTC  CROP  P31 P31_c03.jpg scan_box=755,1169,824,1215 size=700x467 on=G04
2026-12-03 08:25:53 UTC  CROP  P68 P68_c02.jpg scan_box=11,83,164,611 size=203x700
2026-12-03 08:25:53 UTC  CROP  P69 P69_c02.jpg scan_box=3,494,220,1034 size=281x700
2026-12-03 08:25:53 UTC  CROP  P70 P70_c02.jpg scan_box=7,1716,336,2044 size=700x698
2026-12-03 08:25:53 UTC  CROP  P70 P70_c03.jpg scan_box=7,1951,352,2291 size=700x690
2026-12-03 08:27:04 UTC  CROP  P16 P16_c02.jpg scan_box=1312,868,1642,952 size=700x178
2026-12-03 08:27:04 UTC  CROP  P29 P29_c03.jpg scan_box=186,1171,778,1236 size=700x77
2026-12-03 08:27:04 UTC  CROP  P23 P23_c01.jpg scan_box=625,1014,714,1066 size=700x409
2026-12-03 08:28:49 UTC  READINGS  places=47 letters=91 seen_sha256=bea73b2ff4c4193e8cbc09dbfe3877665da5c6743a6da87ffbc495a29ee1bb38
2026-12-03 08:31:43 UTC  CROP  P48 P48_c02.jpg scan_box=1017,1561,1101,1614 size=700x442
2026-12-03 08:31:43 UTC  CROP  X01 X01_c01.jpg scan_box=1309,605,1498,673 size=700x252 on=G02
2026-12-03 08:34:09 UTC  APPLY-STOPPED  rows P15 and P16 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:35:39 UTC  APPLY-STOPPED  row P15: the stretch of our text this place replaces ('$\left\{\begin{aligned}
2026-12-03 08:36:39 UTC  APPLY  places=47 changed=14 page_sha256=5fc699044a4bdbbbb7c6acd75f78dd8f25582ac123016fb41682f4a4e34da110 answers_sha256=929fcedccad8de970c070a817818265c42214fc2e67ddfec176a2245356d4a62 unknown_commands=0
2026-12-03 08:36:39 UTC  DONE  all conditions hold
```
