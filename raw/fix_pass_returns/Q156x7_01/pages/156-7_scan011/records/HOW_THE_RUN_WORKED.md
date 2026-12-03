# How the run worked: Q156x7_01_156-7_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_01_156-7_011

Page: cote 156-7, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 08:55:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 54 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 54 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

54 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 17 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 12 |
| SKELETON | 10 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 44 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 32 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:46:05 UTC  PLACES  places=54 pictures=6 his=0 placed_by_map=55
2026-12-03 08:48:05 UTC  CROP  P01 P01_c01.jpg scan_box=584,74,802,202 size=700x411
2026-12-03 08:48:05 UTC  CROP  P02 P02_c01.jpg scan_box=728,216,1059,293 size=700x163
2026-12-03 08:48:05 UTC  CROP  P03 P03_c01.jpg scan_box=1468,214,1610,280 size=700x325
2026-12-03 08:48:05 UTC  CROP  P04 P04_c01.jpg scan_box=1365,283,1579,394 size=700x363
2026-12-03 08:48:06 UTC  CROP  P05 P05_c01.jpg scan_box=1010,369,1268,444 size=700x203
2026-12-03 08:48:06 UTC  CROP  P06 P06_c01.jpg scan_box=278,460,471,524 size=700x232
2026-12-03 08:48:06 UTC  CROP  P07 P07_c01.jpg scan_box=504,450,688,526 size=700x289
2026-12-03 08:48:06 UTC  CROP  P08 P08_c01.jpg scan_box=829,443,1014,512 size=700x261
2026-12-03 08:48:06 UTC  CROP  P09 P09_c01.jpg scan_box=1029,437,1219,513 size=700x280
2026-12-03 08:48:06 UTC  CROP  P10 P10_c01.jpg scan_box=275,528,460,635 size=700x405
2026-12-03 08:48:06 UTC  CROP  P11 P11_c01.jpg scan_box=1170,583,1546,702 size=700x222
2026-12-03 08:48:07 UTC  CROP  P13 P13_c01.jpg scan_box=685,720,1078,798 size=700x139
2026-12-03 08:48:07 UTC  CROP  P14 P14_c01.jpg scan_box=259,804,619,901 size=700x189
2026-12-03 08:48:07 UTC  CROP  P15 P15_c01.jpg scan_box=983,767,1498,861 size=700x128
2026-12-03 08:48:07 UTC  CROP  P16 P16_c01.jpg scan_box=1250,860,1647,937 size=700x136
2026-12-03 08:48:07 UTC  CROP  P17 P17_c01.jpg scan_box=625,966,727,1025 size=700x405
2026-12-03 08:48:07 UTC  CROP  P18 P18_c01.jpg scan_box=745,962,888,1024 size=700x303
2026-12-03 08:48:07 UTC  CROP  P19 P19_c01.jpg scan_box=1081,912,1580,1021 size=700x153
2026-12-03 08:48:08 UTC  CROP  P20 P20_c01.jpg scan_box=288,1037,395,1112 size=700x491
2026-12-03 08:48:08 UTC  CROP  P21 P21_c01.jpg scan_box=830,1003,1217,1075 size=700x130
2026-12-03 08:48:08 UTC  CROP  P22 P22_c01.jpg scan_box=1054,1030,1351,1106 size=700x179
2026-12-03 08:48:08 UTC  CROP  P23 P23_c01.jpg scan_box=1359,1024,1460,1087 size=700x437
2026-12-03 08:48:08 UTC  CROP  P24 P24_c01.jpg scan_box=447,1214,603,1285 size=700x319
2026-12-03 08:48:08 UTC  CROP  P25 P25_c01.jpg scan_box=508,1288,578,1346 size=700x580
2026-12-03 08:48:09 UTC  CROP  P26 P26_c01.jpg scan_box=795,1266,1043,1353 size=700x246
2026-12-03 08:48:09 UTC  CROP  P27 P27_c01.jpg scan_box=1299,1262,1497,1382 size=700x424
2026-12-03 08:48:09 UTC  CROP  P28 P28_c01.jpg scan_box=815,1368,1111,1441 size=700x173
2026-12-03 08:48:54 UTC  CROP  P29 P29_c01.jpg scan_box=1141,1370,1310,1448 size=700x323
2026-12-03 08:48:54 UTC  CROP  P30 P30_c01.jpg scan_box=1310,1371,1467,1459 size=700x392
2026-12-03 08:48:54 UTC  CROP  P31 P31_c01.jpg scan_box=1479,1365,1625,1444 size=700x379
2026-12-03 08:48:54 UTC  CROP  P32 P32_c01.jpg scan_box=305,1463,487,1544 size=700x312
2026-12-03 08:48:54 UTC  CROP  P33 P33_c01.jpg scan_box=787,1442,973,1512 size=700x263
2026-12-03 08:48:54 UTC  CROP  P34 P34_c01.jpg scan_box=1012,1436,1384,1510 size=700x139
2026-12-03 08:48:55 UTC  CROP  P35 P35_c01.jpg scan_box=326,1512,704,1592 size=700x148
2026-12-03 08:48:55 UTC  CROP  P37 P37_c01.jpg scan_box=1065,1482,1177,1570 size=700x550
2026-12-03 08:48:55 UTC  CROP  P38 P38_c01.jpg scan_box=1207,1494,1311,1547 size=700x357
2026-12-03 08:48:55 UTC  CROP  P39 P39_c01.jpg scan_box=1395,1469,1504,1545 size=700x488
2026-12-03 08:48:55 UTC  CROP  P40 P40_c01.jpg scan_box=412,1567,894,1721 size=700x224
2026-12-03 08:48:55 UTC  CROP  P41 P41_c01.jpg scan_box=429,1711,578,1784 size=700x343
2026-12-03 08:48:56 UTC  CROP  P42 P42_c01.jpg scan_box=1165,1674,1273,1734 size=700x389
2026-12-03 08:48:56 UTC  CROP  P43 P43_c01.jpg scan_box=302,1770,633,1838 size=700x144
2026-12-03 08:48:56 UTC  CROP  P46 P46_c01.jpg scan_box=385,1883,766,1972 size=700x164 on=G06
2026-12-03 08:48:56 UTC  CROP  P47 P47_c01.jpg scan_box=404,1996,782,2078 size=700x152
2026-12-03 08:48:57 UTC  CROP  P48 P48_c01.jpg scan_box=1287,1999,1368,2060 size=700x527
2026-12-03 08:48:57 UTC  CROP  P49 P49_c01.jpg scan_box=345,2058,984,2149 size=700x100
2026-12-03 08:48:57 UTC  CROP  P50 P50_c01.jpg scan_box=958,2023,1593,2136 size=700x125
2026-12-03 08:48:57 UTC  CROP  P51 P51_c01.jpg scan_box=320,2220,499,2277 size=700x223
2026-12-03 08:48:58 UTC  CROP  P52 P52_c01.jpg scan_box=1206,2179,1421,2245 size=700x215
2026-12-03 08:48:58 UTC  CROP  P53 P53_c01.jpg scan_box=531,2241,751,2331 size=700x286
2026-12-03 08:48:58 UTC  CROP  P54 P54_c01.jpg scan_box=762,2235,1097,2320 size=700x178
2026-12-03 08:48:58 UTC  CROP  P56 P56_c01.jpg scan_box=32,223,276,574 size=487x700 on=G01
2026-12-03 08:48:58 UTC  CROP  P57 P57_c01.jpg scan_box=45,1157,454,1583 size=672x700 on=G04
2026-12-03 08:48:59 UTC  CROP  P58 P58_c01.jpg scan_box=14,1911,404,2349 size=623x700 on=G06
2026-12-03 08:48:59 UTC  CROP  P59 P59_c01.jpg scan_box=415,1850,775,2048 size=700x385 on=G06
2026-12-03 08:50:50 UTC  READINGS  places=54 letters=105 seen_sha256=962bb7ce8286fe01d26f2f9a44282d541786126a139c880c168468e11affbf5d
2026-12-03 08:51:46 UTC  CROP  P47 P47_c02.jpg scan_box=900,2004,1264,2083 size=700x152 on=G06
2026-12-03 08:51:47 UTC  CROP  P50 P50_c02.jpg scan_box=966,2079,1411,2164 size=700x134 on=G06
2026-12-03 08:51:47 UTC  CROP  P58 P58_c02.jpg scan_box=133,1871,734,2309 size=700x510 on=G06
2026-12-03 08:53:31 UTC  CROP  X01 X01_c01.jpg scan_box=176,2006,803,2094 size=700x98 on=G06
2026-12-03 08:53:31 UTC  CROP  X02 X02_c01.jpg scan_box=778,2183,1182,2276 size=700x161 on=G06
2026-12-03 08:55:37 UTC  APPLY  places=54 changed=24 page_sha256=17d7630042439df02c56128eddab0031c85344f8bcacdad5a6790c98bc3cb1ba answers_sha256=d2b2fec02b64ab568adaefb45a76dd8ff59b7e05c3dde63eaa212bd8bbf9597d unknown_commands=0
2026-12-03 08:55:37 UTC  DONE  all conditions hold
```
