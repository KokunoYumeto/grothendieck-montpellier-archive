# How the run worked: Q156x8_01_156-8_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_01_156-8_004

Page: cote 156-8, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 6 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 27 |
| low | 1 |
| medium | 14 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 22 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:56:29 UTC  PLACES  places=42 pictures=7 his=0 placed_by_map=58
2026-12-03 11:57:34 UTC  CROP  P01 P01_c01.jpg scan_box=159,32,645,110 size=700x112
2026-12-03 11:57:34 UTC  CROP  P02 P02_c01.jpg scan_box=695,39,1197,126 size=700x121
2026-12-03 11:57:34 UTC  CROP  P03 P03_c01.jpg scan_box=789,123,1079,177 size=700x130
2026-12-03 11:57:34 UTC  CROP  P04 P04_c01.jpg scan_box=1316,155,1544,238 size=700x255
2026-12-03 11:57:34 UTC  CROP  P04 P04_c02.jpg scan_box=1091,146,1313,240 size=700x296
2026-12-03 11:57:34 UTC  CROP  P06 P06_c01.jpg scan_box=511,325,593,403 size=700x666
2026-12-03 11:57:35 UTC  CROP  P07 P07_c01.jpg scan_box=1563,345,1649,402 size=700x464
2026-12-03 11:57:35 UTC  CROP  P08 P08_c01.jpg scan_box=500,415,874,476 size=700x114
2026-12-03 11:57:35 UTC  CROP  P08 P08_c02.jpg scan_box=988,414,1371,486 size=700x132
2026-12-03 11:57:35 UTC  CROP  P09 P09_c01.jpg scan_box=1240,517,1634,590 size=700x130
2026-12-03 11:57:35 UTC  CROP  P10 P10_c01.jpg scan_box=191,600,1656,713 size=700x54
2026-12-03 11:57:35 UTC  CROP  P11 P11_c01.jpg scan_box=336,783,412,854 size=700x654
2026-12-03 11:57:36 UTC  CROP  P17 P17_c01.jpg scan_box=479,1039,599,1121 size=700x478
2026-12-03 11:57:36 UTC  CROP  P18 P18_c01.jpg scan_box=733,1036,1247,1124 size=700x120
2026-12-03 11:57:36 UTC  CROP  P19 P19_c01.jpg scan_box=1260,1024,1490,1138 size=700x347
2026-12-03 11:57:36 UTC  CROP  P20 P20_c01.jpg scan_box=387,1119,861,1198 size=700x117
2026-12-03 11:58:21 UTC  CROP  P22 P22_c01.jpg scan_box=275,1289,373,1363 size=700x529
2026-12-03 11:58:21 UTC  CROP  P24 P24_c01.jpg scan_box=1006,1362,1411,1440 size=700x135
2026-12-03 11:58:22 UTC  CROP  P26 P26_c01.jpg scan_box=1463,1320,1654,1442 size=700x447
2026-12-03 11:58:22 UTC  CROP  P27 P27_c01.jpg scan_box=717,1444,906,1523 size=700x293
2026-12-03 11:58:22 UTC  CROP  P28 P28_c01.jpg scan_box=1016,1445,1220,1531 size=700x295
2026-12-03 11:58:22 UTC  CROP  P29 P29_c01.jpg scan_box=1246,1452,1453,1533 size=700x274
2026-12-03 11:58:22 UTC  CROP  P31 P31_c01.jpg scan_box=719,1521,914,1603 size=700x294
2026-12-03 11:58:22 UTC  CROP  P33 P33_c01.jpg scan_box=849,1597,945,1676 size=700x576
2026-12-03 11:58:23 UTC  CROP  P34 P34_c01.jpg scan_box=965,1596,1146,1676 size=700x309
2026-12-03 11:58:23 UTC  CROP  P35 P35_c01.jpg scan_box=1163,1596,1337,1675 size=700x318
2026-12-03 11:58:23 UTC  CROP  P40 P40_c01.jpg scan_box=696,1777,783,1861 size=700x676
2026-12-03 11:58:23 UTC  CROP  P41 P41_c01.jpg scan_box=980,1860,1075,1937 size=700x567
2026-12-03 11:58:23 UTC  CROP  P42 P42_c01.jpg scan_box=1260,1842,1560,1930 size=700x205
2026-12-03 11:58:23 UTC  CROP  P43 P43_c01.jpg scan_box=897,1942,984,2003 size=700x491
2026-12-03 11:58:24 UTC  CROP  P44 P44_c01.jpg scan_box=1245,1925,1586,2009 size=700x172
2026-12-03 11:58:24 UTC  CROP  P45 P45_c01.jpg scan_box=1405,2006,1600,2087 size=700x291
2026-12-03 11:58:48 UTC  CROP  P47 P47_c01.jpg scan_box=947,2063,1117,2132 size=700x284
2026-12-03 11:58:49 UTC  CROP  P48 P48_c01.jpg scan_box=1120,2056,1359,2132 size=700x223
2026-12-03 11:58:49 UTC  CROP  P50 P50_c01.jpg scan_box=626,2134,1203,2212 size=700x95
2026-12-03 11:58:49 UTC  CROP  P51 P51_c01.jpg scan_box=1350,2109,1662,2219 size=700x247
2026-12-03 11:58:49 UTC  CROP  P52 P52_c01.jpg scan_box=1546,2134,1664,2209 size=700x445
2026-12-03 11:58:49 UTC  CROP  P54 P54_c01.jpg scan_box=1443,2194,1521,2245 size=700x458
2026-12-03 11:58:49 UTC  CROP  P59 P59_c01.jpg scan_box=3,391,287,842 size=441x700 on=page.jpg
2026-12-03 11:58:49 UTC  CROP  P60 P60_c01.jpg scan_box=1437,974,1651,1206 size=646x700 on=G03
2026-12-03 11:58:50 UTC  CROP  P40 P40_c02.jpg scan_box=975,1779,1330,1855 size=700x150
2026-12-03 11:58:50 UTC  CROP  P32 P32_c01.jpg scan_box=217,1593,487,1687 size=700x244
2026-12-03 11:58:50 UTC  CROP  P49 P49_c01.jpg scan_box=260,2147,495,2246 size=700x295
2026-12-03 11:59:38 UTC  CROP  P59 P59_c02.jpg scan_box=3,606,323,930 size=691x700 on=page.jpg
2026-12-03 11:59:38 UTC  CROP  P60 P60_c02.jpg scan_box=1261,997,1668,1174 size=700x304 on=page.jpg
2026-12-03 11:59:38 UTC  CROP  P43 P43_c02.jpg scan_box=889,1941,977,1995 size=700x430 on=G06
2026-12-03 12:01:02 UTC  READINGS  places=42 letters=81 seen_sha256=4c65f774462dc58a6f121b97bbdf2abef97b3ed781fab96d6e9e33c0a8a4abbb
2026-12-03 12:02:02 UTC  CROP  X01 X01_c01.jpg scan_box=1098,1782,1219,1852 size=700x405 on=G05
2026-12-03 12:02:29 UTC  CROP  X02 X02_c01.jpg scan_box=234,2070,631,2148 size=700x138 on=G06
2026-12-03 12:06:11 UTC  APPLY  places=42 changed=20 page_sha256=97a15140ecb23a9583f6e7f5b15b5ade59e894a82e6421423d892832c4341df4 answers_sha256=f669f95254d273eb027c2275e0aec79eb02fb18622c2470b54a37582d21d4aa6 unknown_commands=0
2026-12-03 12:06:11 UTC  DONE  all conditions hold
2026-12-03 12:25:34 UTC  DONE  all conditions hold
2026-12-03 12:26:41 UTC  APPLY  places=42 changed=20 page_sha256=e6122c978ae9e65640a2cb64f3983186a8439c0e120dc71f83d94bc07f4751bf answers_sha256=0ebfee72b91d5d17326a6befea69733e8fe5a6036fc6478f20f17446a0cd607a unknown_commands=0
2026-12-03 12:26:41 UTC  DONE  all conditions hold
2026-12-03 12:29:02 UTC  DONE  all conditions hold
```
