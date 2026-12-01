# How the run worked: FIXS09_34_057

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_057

Page: cote 34, scan 57. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| PLAIN | 13 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 28 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 10:33:02 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=0
2026-12-01 10:33:53 UTC  CROP  P01 P01_c01.jpg scan_box=450,72,520,132 size=700x600
2026-12-01 10:33:53 UTC  CROP  P02 P02_c01.jpg scan_box=1075,67,1301,146 size=700x245
2026-12-01 10:33:53 UTC  CROP  P02 P02_c02.jpg scan_box=1289,66,1474,148 size=700x310
2026-12-01 10:33:53 UTC  CROP  P03 P03_c01.jpg scan_box=786,147,1208,214 size=700x111
2026-12-01 10:33:54 UTC  CROP  P04 P04_c01.jpg scan_box=605,464,863,548 size=700x228
2026-12-01 10:33:54 UTC  CROP  P05 P05_c01.jpg scan_box=900,458,994,531 size=700x544
2026-12-01 10:33:54 UTC  CROP  P06 P06_c01.jpg scan_box=602,545,669,610 size=700x679
2026-12-01 10:33:54 UTC  CROP  P07 P07_c01.jpg scan_box=1153,538,1262,599 size=700x392
2026-12-01 10:33:55 UTC  CROP  P08 P08_c01.jpg scan_box=1286,538,1368,595 size=700x487
2026-12-01 10:33:55 UTC  CROP  P09 P09_c01.jpg scan_box=899,606,973,670 size=700x605
2026-12-01 10:33:55 UTC  CROP  P10 P10_c01.jpg scan_box=1166,581,1596,656 size=700x122
2026-12-01 10:33:55 UTC  CROP  P11 P11_c01.jpg scan_box=290,715,488,799 size=700x297 on=G03
2026-12-01 10:33:56 UTC  CROP  P12 P12_c01.jpg scan_box=1232,642,1371,723 size=700x408
2026-12-01 10:33:56 UTC  CROP  P13 P13_c01.jpg scan_box=199,422,431,645 size=700x673
2026-12-01 10:33:56 UTC  CROP  P14 P14_c01.jpg scan_box=1326,748,1414,816 size=700x541
2026-12-01 10:33:56 UTC  CROP  P15 P15_c01.jpg scan_box=722,828,1022,918 size=700x210
2026-12-01 10:33:57 UTC  CROP  P16 P16_c01.jpg scan_box=315,1004,494,1091 size=700x340 on=G04
2026-12-01 10:33:57 UTC  CROP  P16 P16_c02.jpg scan_box=488,998,799,1104 size=700x239 on=G04
2026-12-01 10:33:57 UTC  CROP  P16 P16_c03.jpg scan_box=826,1000,1139,1109 size=700x244 on=G04
2026-12-01 10:33:57 UTC  CROP  P17 P17_c01.jpg scan_box=305,1101,897,1198 size=700x115
2026-12-01 10:33:57 UTC  CROP  P18 P18_c01.jpg scan_box=925,1097,1012,1158 size=700x491
2026-12-01 10:33:58 UTC  CROP  P19 P19_c01.jpg scan_box=473,1170,542,1247 size=627x700
2026-12-01 10:33:58 UTC  CROP  P20 P20_c01.jpg scan_box=907,1157,1230,1245 size=700x191
2026-12-01 10:33:58 UTC  CROP  P21 P21_c01.jpg scan_box=306,1256,653,1340 size=700x169
2026-12-01 10:33:58 UTC  CROP  P22 P22_c01.jpg scan_box=1244,1234,1309,1296 size=700x668
2026-12-01 10:33:59 UTC  CROP  P23 P23_c01.jpg scan_box=527,1373,749,1464 size=700x287
2026-12-01 10:33:59 UTC  CROP  P23 P23_c02.jpg scan_box=749,1357,1082,1473 size=700x244
2026-12-01 10:33:59 UTC  CROP  P24 P24_c01.jpg scan_box=1114,1444,1342,1521 size=700x236
2026-12-01 10:33:59 UTC  CROP  P26 P26_c01.jpg scan_box=455,1657,648,1732 size=700x272
2026-12-01 10:34:00 UTC  CROP  P27 P27_c01.jpg scan_box=873,1615,1122,1713 size=700x276
2026-12-01 10:34:00 UTC  CROP  P28 P28_c01.jpg scan_box=1102,1588,1297,1661 size=700x262
2026-12-01 10:34:01 UTC  CROP  P29 P29_c01.jpg scan_box=718,1716,984,1815 size=700x261
2026-12-01 10:34:01 UTC  CROP  P29 P29_c02.jpg scan_box=989,1713,1280,1812 size=700x238
2026-12-01 10:34:02 UTC  CROP  P29 P29_c03.jpg scan_box=1278,1713,1465,1804 size=700x341
2026-12-01 10:34:03 UTC  CROP  P31 P31_c01.jpg scan_box=1380,1798,1630,1874 size=700x213
2026-12-01 10:34:03 UTC  CROP  P32 P32_c01.jpg scan_box=1219,1845,1492,1909 size=700x164
2026-12-01 10:34:05 UTC  CROP  P32 P32_c02.jpg scan_box=1369,1897,1633,1983 size=700x228
2026-12-01 10:34:06 UTC  CROP  P32 P32_c03.jpg scan_box=208,1980,566,2059 size=700x154
2026-12-01 10:34:07 UTC  CROP  P34 P34_c01.jpg scan_box=1460,1970,1634,2051 size=700x326
2026-12-01 10:35:05 UTC  READINGS  places=36 letters=57 seen_sha256=ea7612eb1ec7b27a111bdc9d7e793fe40c849265f450fad1202cdc0312c893c9
2026-12-01 10:35:52 UTC  CROP  P16 P16_c04.jpg scan_box=749,1016,841,1070 size=700x411 on=G04
2026-12-01 10:35:52 UTC  CROP  P31 P31_c02.jpg scan_box=1347,1814,1637,1903 size=700x215 on=G06
2026-12-01 10:35:53 UTC  CROP  P31 P31_c03.jpg scan_box=1008,1836,1256,1991 size=700x438 on=G06
2026-12-01 10:35:53 UTC  CROP  P36 P36_c01.jpg scan_box=1073,2032,1275,2106 size=700x256
2026-12-01 10:37:19 UTC  APPLY  places=36 changed=10 page_sha256=dc41d921b1323e45e9841e910e32176a3c3b4ab609d8a6577f18389fdbabae4c answers_sha256=3a9b2790912a80194cbcd193ddc9f63dbe3e28c6b055121e44529e33235b6343 unknown_commands=0
2026-12-01 10:37:20 UTC  DONE  all conditions hold
2026-12-01 15:18:06 UTC  DONE  all conditions hold
```
