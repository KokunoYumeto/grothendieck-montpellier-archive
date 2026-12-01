# How the run worked: FIXW01_34_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_073

Page: cote 34, scan 73. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-11-30 13:11:36 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=24
2026-11-30 13:11:57 UTC  CROP  P02 P02_c01.jpg scan_box=580,153,755,220 size=700x268
2026-11-30 13:11:58 UTC  CROP  P03 P03_c01.jpg scan_box=843,223,914,301 size=637x700
2026-11-30 13:11:58 UTC  CROP  P04 P04_c01.jpg scan_box=549,308,651,373 size=700x446
2026-11-30 13:11:58 UTC  CROP  P05 P05_c01.jpg scan_box=1080,299,1241,370 size=700x309
2026-11-30 13:11:58 UTC  CROP  P06 P06_c01.jpg scan_box=598,488,876,588 size=700x252
2026-11-30 13:11:58 UTC  CROP  P06 P06_c02.jpg scan_box=879,488,1142,581 size=700x248
2026-11-30 13:11:58 UTC  CROP  P06 P06_c03.jpg scan_box=1145,499,1388,610 size=700x320
2026-11-30 13:11:58 UTC  CROP  P06 P06_c04.jpg scan_box=1392,501,1676,706 size=700x505
2026-11-30 13:12:13 UTC  CROP  P07 P07_c01.jpg scan_box=284,667,970,806 size=700x142
2026-11-30 13:12:13 UTC  CROP  P08 P08_c01.jpg scan_box=1548,706,1620,784 size=646x700
2026-11-30 13:12:13 UTC  CROP  P09 P09_c01.jpg scan_box=298,775,791,864 size=700x126
2026-11-30 13:12:13 UTC  CROP  P10 P10_c01.jpg scan_box=651,931,1150,1032 size=700x142
2026-11-30 13:12:13 UTC  CROP  P10 P10_c02.jpg scan_box=1186,913,1556,1029 size=700x219
2026-11-30 13:12:13 UTC  CROP  P12 P12_c01.jpg scan_box=676,1123,889,1197 size=700x243
2026-11-30 13:12:13 UTC  CROP  P12 P12_c02.jpg scan_box=903,1095,1094,1188 size=700x341
2026-11-30 13:12:14 UTC  CROP  P12 P12_c03.jpg scan_box=1167,1099,1556,1220 size=700x218
2026-11-30 13:12:26 UTC  CROP  P13 P13_c01.jpg scan_box=1378,1225,1679,1302 size=700x179
2026-11-30 13:12:26 UTC  CROP  P14 P14_c01.jpg scan_box=657,1327,1144,1403 size=700x109
2026-11-30 13:12:26 UTC  CROP  P15 P15_c01.jpg scan_box=1118,1513,1209,1579 size=700x508
2026-11-30 13:12:26 UTC  CROP  P17 P17_c01.jpg scan_box=839,1691,1042,1762 size=700x245
2026-11-30 13:12:26 UTC  CROP  P18 P18_c01.jpg scan_box=1201,1752,1306,1832 size=700x533
2026-11-30 13:12:26 UTC  CROP  P19 P19_c01.jpg scan_box=326,1870,558,1942 size=700x217
2026-11-30 13:12:26 UTC  CROP  P20 P20_c01.jpg scan_box=1197,1827,1387,1905 size=700x287
2026-11-30 13:12:26 UTC  CROP  P21 P21_c01.jpg scan_box=325,1949,579,2023 size=700x204
2026-11-30 13:12:38 UTC  CROP  P22 P22_c01.jpg scan_box=1210,1930,1303,2002 size=700x542
2026-11-30 13:12:38 UTC  CROP  P23 P23_c01.jpg scan_box=1435,1926,1569,1991 size=700x340
2026-11-30 13:12:38 UTC  CROP  P24 P24_c01.jpg scan_box=920,1983,1077,2076 size=700x415
2026-11-30 13:12:38 UTC  CROP  P04 P04_c02.jpg scan_box=716,307,904,372 size=700x242
2026-11-30 13:12:38 UTC  CROP  P14 P14_c02.jpg scan_box=934,1334,1001,1395 size=700x637
2026-11-30 13:12:39 UTC  CROP  P06 P06_c05.jpg scan_box=1190,557,1302,604 size=700x294
2026-11-30 13:12:39 UTC  CROP  P06 P06_c06.jpg scan_box=596,519,627,560 size=529x700
2026-11-30 13:13:17 UTC  READINGS  places=24 letters=38 seen_sha256=ba1217a07a34551b171affe9c09a2b0e43fb7774cf30b54cfe48511014e45e7b
2026-11-30 13:13:25 UTC  CROP  P12 P12_c04.jpg scan_box=1443,1099,1559,1176 size=700x465
2026-11-30 13:13:25 UTC  CROP  P14 P14_c03.jpg scan_box=937,1340,998,1394 size=700x620
2026-11-30 13:13:25 UTC  CROP  P20 P20_c02.jpg scan_box=1266,1825,1377,1899 size=700x467
2026-11-30 13:13:26 UTC  CROP  P13 P13_c02.jpg scan_box=1397,1232,1520,1297 size=700x370
2026-11-30 13:13:26 UTC  CROP  P17 P17_c02.jpg scan_box=845,1700,1027,1762 size=700x238
2026-11-30 13:13:57 UTC  APPLY  places=24 changed=9 page_sha256=ae6eb2dd89c8e2529d47552180378cd5d642419825ad43ab0df3c30680527a3e answers_sha256=25c2f7541222b777f9fac46c58a74bd3fc90abb51a58a549480f9bb876e19d2f unknown_commands=0
2026-11-30 13:13:57 UTC  DONE  all conditions hold
2026-11-30 13:14:10 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
