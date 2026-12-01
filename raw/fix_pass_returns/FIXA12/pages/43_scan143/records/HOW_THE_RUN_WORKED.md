# How the run worked: FIXA12_43_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_143

Page: cote 43, scan 143. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 26 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:29:33 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=0
2026-12-01 10:30:01 UTC  CROP  P01 P01_c01.jpg scan_box=1458,183,1523,242 size=700x635
2026-12-01 10:30:01 UTC  CROP  P02 P02_c01.jpg scan_box=1163,249,1230,319 size=670x700
2026-12-01 10:30:02 UTC  CROP  P03 P03_c01.jpg scan_box=256,284,308,347 size=578x700
2026-12-01 10:30:02 UTC  CROP  P04 P04_c01.jpg scan_box=1443,321,1511,389 size=700x700
2026-12-01 10:30:03 UTC  CROP  P05 P05_c01.jpg scan_box=1289,428,1366,497 size=700x627
2026-12-01 10:30:03 UTC  CROP  P06 P06_c01.jpg scan_box=194,459,465,533 size=700x191
2026-12-01 10:30:04 UTC  CROP  P07 P07_c01.jpg scan_box=1538,493,1608,565 size=681x700
2026-12-01 10:30:11 UTC  CROP  P08 P08_c01.jpg scan_box=298,589,488,661 size=700x265
2026-12-01 10:30:12 UTC  CROP  P08 P08_c02.jpg scan_box=539,592,739,688 size=700x336
2026-12-01 10:30:12 UTC  CROP  P08 P08_c03.jpg scan_box=779,589,1028,713 size=700x349
2026-12-01 10:30:13 UTC  CROP  P09 P09_c01.jpg scan_box=880,747,949,816 size=700x700 on=G02
2026-12-01 10:30:13 UTC  CROP  P10 P10_c01.jpg scan_box=277,852,486,921 size=700x231
2026-12-01 10:30:14 UTC  CROP  P10 P10_c02.jpg scan_box=510,857,724,938 size=700x265
2026-12-01 10:30:14 UTC  CROP  P11 P11_c01.jpg scan_box=370,1037,518,1108 size=700x336
2026-12-01 10:30:15 UTC  CROP  P11 P11_c02.jpg scan_box=501,1044,781,1117 size=700x182
2026-12-01 10:30:24 UTC  CROP  P12 P12_c01.jpg scan_box=1388,1044,1489,1110 size=700x457
2026-12-01 10:30:24 UTC  CROP  P13 P13_c01.jpg scan_box=864,1103,954,1176 size=700x568
2026-12-01 10:30:25 UTC  CROP  P14 P14_c01.jpg scan_box=366,1203,469,1278 size=700x510
2026-12-01 10:30:25 UTC  CROP  P15 P15_c01.jpg scan_box=650,1223,884,1308 size=700x254
2026-12-01 10:30:26 UTC  CROP  P16 P16_c01.jpg scan_box=1383,1323,1527,1387 size=700x311
2026-12-01 10:30:26 UTC  CROP  P17 P17_c01.jpg scan_box=1262,1429,1470,1498 size=700x232
2026-12-01 10:30:27 UTC  CROP  P17 P17_c02.jpg scan_box=1450,1435,1645,1495 size=700x215
2026-12-01 10:30:42 UTC  CROP  P18 P18_c01.jpg scan_box=1329,1498,1397,1553 size=700x566
2026-12-01 10:30:43 UTC  CROP  P19 P19_c01.jpg scan_box=1385,1490,1514,1550 size=700x326
2026-12-01 10:30:43 UTC  CROP  P19 P19_c02.jpg scan_box=1500,1493,1642,1552 size=700x291
2026-12-01 10:30:44 UTC  CROP  P20 P20_c01.jpg scan_box=493,1518,678,1592 size=700x280
2026-12-01 10:30:44 UTC  CROP  P20 P20_c02.jpg scan_box=706,1530,916,1597 size=700x223
2026-12-01 10:30:45 UTC  CROP  P20 P20_c03.jpg scan_box=919,1550,1114,1607 size=700x205
2026-12-01 10:30:45 UTC  CROP  P21 P21_c01.jpg scan_box=686,1663,845,1726 size=700x277
2026-12-01 10:30:46 UTC  CROP  P22 P22_c01.jpg scan_box=1230,1665,1434,1742 size=700x264
2026-12-01 10:30:46 UTC  CROP  P22 P22_c02.jpg scan_box=1434,1628,1650,1740 size=700x363
2026-12-01 10:31:00 UTC  CROP  P23 P23_c01.jpg scan_box=603,1739,676,1811 size=700x690
2026-12-01 10:31:00 UTC  CROP  P24 P24_c01.jpg scan_box=1383,1744,1603,1817 size=700x232
2026-12-01 10:31:01 UTC  CROP  P25 P25_c01.jpg scan_box=324,1916,604,1999 size=700x208
2026-12-01 10:31:01 UTC  CROP  P25 P25_c02.jpg scan_box=621,1912,884,1993 size=700x216
2026-12-01 10:31:02 UTC  CROP  P25 P25_c03.jpg scan_box=881,1917,1137,2001 size=700x230
2026-12-01 10:31:02 UTC  CROP  P25 P25_c04.jpg scan_box=757,1983,1005,2054 size=700x200 on=G07
2026-12-01 10:31:03 UTC  CROP  P25 P25_c05.jpg scan_box=1181,1962,1510,2054 size=700x196 on=G07
2026-12-01 10:31:03 UTC  CROP  P26 P26_c01.jpg scan_box=1037,2052,1135,2125 size=700x521
2026-12-01 10:31:04 UTC  CROP  P27 P27_c01.jpg scan_box=1304,2048,1471,2120 size=700x302
2026-12-01 10:31:32 UTC  READINGS  places=27 letters=27 seen_sha256=2d0b77fc166c96c225a632886aa08a75dc5d0aa3e15f8e0659de5fca5f7225e0
2026-12-01 10:32:08 UTC  APPLY  places=27 changed=3 page_sha256=ecba9713f0a3b73d25103db7df6f9cf21cde4339db80edd119cd18a8049f2f27 answers_sha256=1468456006fdf5295bd4c4d40b7dc88c86db07187e223a618f2af9dac525ac82 unknown_commands=0
2026-12-01 10:32:19 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
