# How the run worked: FIXA18_161-2_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA18_161-2_011

Page: cote 161-2, scan 11. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 11:07:17 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=30
2026-12-01 11:07:44 UTC  CROP  P02 P02_c01.jpg scan_box=901,364,964,416 size=700x578
2026-12-01 11:07:45 UTC  CROP  P03 P03_c01.jpg scan_box=1350,324,1500,409 size=700x397
2026-12-01 11:07:45 UTC  CROP  P04 P04_c01.jpg scan_box=1102,427,1331,487 size=700x183
2026-12-01 11:07:45 UTC  CROP  P05 P05_c01.jpg scan_box=607,575,689,642 size=700x572
2026-12-01 11:07:46 UTC  CROP  P06 P06_c01.jpg scan_box=1188,587,1463,637 size=700x127
2026-12-01 11:07:46 UTC  CROP  P07 P07_c01.jpg scan_box=742,646,908,713 size=700x283
2026-12-01 11:07:47 UTC  CROP  P08 P08_c01.jpg scan_box=938,647,1135,723 size=700x270
2026-12-01 11:07:47 UTC  CROP  P08 P08_c02.jpg scan_box=1183,646,1418,739 size=700x277
2026-12-01 11:07:47 UTC  CROP  P14 P14_c01.jpg scan_box=1273,1199,1387,1263 size=700x393
2026-12-01 11:07:48 UTC  CROP  P17 P17_c01.jpg scan_box=1298,1347,1579,1454 size=700x267
2026-12-01 11:08:02 UTC  CROP  P09 P09_c01.jpg scan_box=1007,823,1095,882 size=700x469
2026-12-01 11:08:02 UTC  CROP  P10 P10_c01.jpg scan_box=1026,894,1377,953 size=700x118
2026-12-01 11:08:03 UTC  CROP  P13 P13_c01.jpg scan_box=1192,1202,1259,1254 size=700x543
2026-12-01 11:08:03 UTC  CROP  P15 P15_c01.jpg scan_box=971,1287,1054,1340 size=700x447
2026-12-01 11:08:04 UTC  CROP  P16 P16_c01.jpg scan_box=406,1341,612,1428 size=700x296
2026-12-01 11:08:04 UTC  CROP  P18 P18_c01.jpg scan_box=1168,1492,1512,1566 size=700x151
2026-12-01 11:08:04 UTC  CROP  P19 P19_c01.jpg scan_box=556,1581,911,1642 size=700x120
2026-12-01 11:08:05 UTC  CROP  P20 P20_c01.jpg scan_box=1020,1561,1137,1645 size=700x503
2026-12-01 11:08:05 UTC  CROP  P21 P21_c01.jpg scan_box=1299,1565,1470,1630 size=700x266
2026-12-01 11:08:06 UTC  CROP  P22 P22_c01.jpg scan_box=891,1638,1059,1709 size=700x296
2026-12-01 11:08:06 UTC  CROP  P23 P23_c01.jpg scan_box=1115,1667,1218,1720 size=700x360
2026-12-01 11:08:23 UTC  CROP  P17 P17_c02.jpg scan_box=831,1352,1305,1440 size=700x130
2026-12-01 11:08:24 UTC  CROP  P24 P24_c01.jpg scan_box=754,1721,1072,1806 size=700x187
2026-12-01 11:08:24 UTC  CROP  P25 P25_c01.jpg scan_box=1090,1734,1275,1802 size=700x257
2026-12-01 11:08:25 UTC  CROP  P26 P26_c01.jpg scan_box=899,1815,1079,1884 size=700x268
2026-12-01 11:08:25 UTC  CROP  P27 P27_c01.jpg scan_box=1188,1813,1257,1872 size=700x599
2026-12-01 11:08:25 UTC  CROP  P28 P28_c01.jpg scan_box=436,1889,679,1967 size=700x225
2026-12-01 11:08:26 UTC  CROP  P29 P29_c01.jpg scan_box=1042,1907,1238,1958 size=700x182
2026-12-01 11:08:26 UTC  CROP  P30 P30_c01.jpg scan_box=696,1950,1027,2031 size=700x171
2026-12-01 11:08:27 UTC  CROP  P30 P30_c02.jpg scan_box=1163,1967,1308,2023 size=700x270
2026-12-01 11:08:27 UTC  CROP  P30 P30_c03.jpg scan_box=728,2059,989,2143 size=700x225
2026-12-01 11:08:27 UTC  CROP  P30 P30_c04.jpg scan_box=1075,2061,1325,2145 size=700x235
2026-12-01 11:08:46 UTC  CROP  P31 P31_c01.jpg scan_box=23,322,199,506 size=670x700 on=G02
2026-12-01 11:08:47 UTC  CROP  P32 P32_c01.jpg scan_box=131,520,253,758 size=359x700 on=G02
2026-12-01 11:08:47 UTC  CROP  P33 P33_c01.jpg scan_box=21,814,177,990 size=620x700 on=G03
2026-12-01 11:08:47 UTC  CROP  P34 P34_c01.jpg scan_box=12,1590,259,1806 size=700x612 on=G05
2026-12-01 11:08:48 UTC  CROP  P34 P34_c02.jpg scan_box=27,1344,327,1738 size=533x700 on=page.jpg
2026-12-01 11:08:48 UTC  CROP  P30 P30_c05.jpg scan_box=962,1956,1023,2005 size=700x562 on=G06
2026-12-01 11:09:32 UTC  READINGS  places=34 letters=59 seen_sha256=9a7651bc135b33f8e5d180ab72455e43fd8fec7506caf30a5185f7f76501bd7c
2026-12-01 11:09:50 UTC  CROP  P10 P10_c02.jpg scan_box=1123,903,1339,945 size=700x136
2026-12-01 11:09:50 UTC  CROP  P18 P18_c02.jpg scan_box=1235,1503,1342,1560 size=700x373
2026-12-01 11:09:51 UTC  CROP  P24 P24_c02.jpg scan_box=753,1745,872,1796 size=700x300
2026-12-01 11:09:51 UTC  CROP  P25 P25_c02.jpg scan_box=1210,1738,1281,1791 size=700x523
2026-12-01 11:09:51 UTC  CROP  P30 P30_c06.jpg scan_box=823,1969,889,2022 size=700x562 on=G06
2026-12-01 11:09:52 UTC  CROP  P30 P30_c07.jpg scan_box=1160,1970,1258,2022 size=700x371 on=G06
2026-12-01 11:09:52 UTC  CROP  P30 P30_c08.jpg scan_box=1098,2080,1215,2146 size=700x395 on=G06
2026-12-01 11:09:52 UTC  CROP  P23 P23_c02.jpg scan_box=1048,1660,1286,1709 size=700x144
2026-12-01 11:09:53 UTC  CROP  P32 P32_c02.jpg scan_box=228,483,283,763 size=138x700 on=page.jpg
2026-12-01 11:11:03 UTC  APPLY  places=34 changed=10 page_sha256=477fc7fdd22e8c7824a8f7ebd9ffbdbda4233a44b317e95d4d6b210d72748baa answers_sha256=832ddca995e35b34eb37bc52d78425358f35c0243724f2f8d7722010ac5a05c9 unknown_commands=0
2026-12-01 11:11:11 UTC  CROP  P16 P16_c02.jpg scan_box=710,1359,936,1419 size=700x186
2026-12-01 11:11:12 UTC  CROP  P17 P17_c03.jpg scan_box=818,1357,1050,1418 size=700x184
2026-12-01 11:11:31 UTC  DONE  all conditions hold
2026-12-01 11:34:26 UTC  DONE  all conditions hold
2026-12-01 11:35:14 UTC  DONE  all conditions hold
```
