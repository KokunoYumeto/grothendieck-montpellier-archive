# How the run worked: FIXS09_34_056

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_056

Page: cote 34, scan 56. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| PLAIN | 6 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:28:30 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=0
2026-12-01 10:29:16 UTC  CROP  P03 P03_c01.jpg scan_box=741,152,977,207 size=700x163
2026-12-01 10:29:16 UTC  CROP  P04 P04_c01.jpg scan_box=1029,214,1154,278 size=700x358
2026-12-01 10:29:16 UTC  CROP  P05 P05_c01.jpg scan_box=1064,288,1185,350 size=700x359
2026-12-01 10:29:16 UTC  CROP  P06 P06_c01.jpg scan_box=15,251,339,556 size=700x659 on=page.jpg
2026-12-01 10:29:17 UTC  CROP  P08 P08_c01.jpg scan_box=605,571,1066,712 size=700x214 on=page.jpg
2026-12-01 10:29:17 UTC  CROP  P08 P08_c02.jpg scan_box=1050,574,1611,712 size=700x172 on=page.jpg
2026-12-01 10:29:17 UTC  CROP  P08 P08_c03.jpg scan_box=19,708,624,818 size=700x127 on=page.jpg
2026-12-01 10:29:17 UTC  CROP  P08 P08_c04.jpg scan_box=578,696,1135,818 size=700x153 on=page.jpg
2026-12-01 10:29:18 UTC  CROP  P08 P08_c05.jpg scan_box=1077,673,1611,796 size=700x161 on=page.jpg
2026-12-01 10:29:18 UTC  CROP  P09 P09_c01.jpg scan_box=1206,702,1452,785 size=700x236
2026-12-01 10:29:18 UTC  CROP  P10 P10_c01.jpg scan_box=603,922,836,1025 size=700x309
2026-12-01 10:29:18 UTC  CROP  P11 P11_c01.jpg scan_box=1002,926,1210,1034 size=700x363
2026-12-01 10:29:18 UTC  CROP  P12 P12_c01.jpg scan_box=1344,894,1645,1012 size=700x274
2026-12-01 10:29:19 UTC  CROP  P12 P12_c02.jpg scan_box=492,987,706,1048 size=700x200
2026-12-01 10:29:19 UTC  CROP  P13 P13_c01.jpg scan_box=497,1068,817,1154 size=700x188
2026-12-01 10:29:19 UTC  CROP  P13 P13_c02.jpg scan_box=803,1063,1239,1132 size=700x111
2026-12-01 10:29:19 UTC  CROP  P13 P13_c03.jpg scan_box=1230,1035,1587,1108 size=700x143
2026-12-01 10:29:20 UTC  CROP  P13 P13_c04.jpg scan_box=282,1115,850,1223 size=700x133 on=G05
2026-12-01 10:29:20 UTC  CROP  P13 P13_c05.jpg scan_box=849,1092,1403,1182 size=700x114 on=G05
2026-12-01 10:29:20 UTC  CROP  P14 P14_c01.jpg scan_box=1189,1200,1414,1283 size=700x258
2026-12-01 10:29:20 UTC  CROP  P15 P15_c01.jpg scan_box=266,1297,837,1473 size=700x216
2026-12-01 10:29:21 UTC  CROP  P15 P15_c02.jpg scan_box=804,1259,1515,1417 size=700x156
2026-12-01 10:29:21 UTC  CROP  P15 P15_c03.jpg scan_box=791,1346,1381,1479 size=700x158
2026-12-01 10:29:21 UTC  CROP  P16 P16_c01.jpg scan_box=776,1408,1177,1485 size=700x134
2026-12-01 10:29:22 UTC  CROP  P17 P17_c01.jpg scan_box=1410,1358,1642,1460 size=700x308
2026-12-01 10:29:22 UTC  CROP  P18 P18_c01.jpg scan_box=277,1502,578,1585 size=700x193
2026-12-01 10:29:22 UTC  CROP  P20 P20_c01.jpg scan_box=816,1554,915,1615 size=700x431
2026-12-01 10:29:23 UTC  CROP  P21 P21_c01.jpg scan_box=911,1544,1022,1630 size=700x542
2026-12-01 10:29:23 UTC  CROP  P22 P22_c01.jpg scan_box=1031,1543,1372,1633 size=700x185
2026-12-01 10:29:23 UTC  CROP  P23 P23_c01.jpg scan_box=1365,1512,1482,1581 size=700x413
2026-12-01 10:29:23 UTC  CROP  P24 P24_c01.jpg scan_box=454,1815,630,1878 size=700x251
2026-12-01 10:29:24 UTC  CROP  P25 P25_c01.jpg scan_box=774,1789,935,1862 size=700x317
2026-12-01 10:29:24 UTC  CROP  P26 P26_c01.jpg scan_box=1049,1757,1370,1825 size=700x148
2026-12-01 10:29:24 UTC  CROP  P26 P26_c02.jpg scan_box=1425,1767,1568,1837 size=700x343
2026-12-01 10:29:25 UTC  CROP  P27 P27_c01.jpg scan_box=274,1994,834,2124 size=700x162 on=page.jpg
2026-12-01 10:29:25 UTC  CROP  P27 P27_c02.jpg scan_box=803,1987,1253,2136 size=700x232 on=page.jpg
2026-12-01 10:29:25 UTC  CROP  P27 P27_c03.jpg scan_box=1226,1975,1660,2132 size=700x253 on=page.jpg
2026-12-01 10:30:11 UTC  CROP  P06 P06_c02.jpg scan_box=144,251,400,552 size=595x700 on=page.jpg
2026-12-01 10:30:11 UTC  CROP  P15 P15_c04.jpg scan_box=834,1254,1249,1372 size=700x199
2026-12-01 10:30:11 UTC  CROP  P15 P15_c05.jpg scan_box=1238,1241,1573,1362 size=700x253
2026-12-01 10:30:11 UTC  CROP  P23 P23_c02.jpg scan_box=1365,1512,1507,1617 size=700x518
2026-12-01 10:30:11 UTC  CROP  P26 P26_c03.jpg scan_box=274,1867,455,1942 size=700x290
2026-12-01 10:30:12 UTC  CROP  P27 P27_c04.jpg scan_box=879,2063,1226,2132 size=700x139 on=page.jpg
2026-12-01 10:30:58 UTC  READINGS  places=27 letters=41 seen_sha256=c44b96df0d19916a9203c68a25d5fc591da1d3de31886d5130e1f30e979cd343
2026-12-01 10:32:56 UTC  APPLY  places=27 changed=12 page_sha256=b2ca8a2dfca02190d49a7649a1b13f83770043df31ea0058873528545d9a17e3 answers_sha256=6c6fe275725b5865473972ecab25f505ba93fd0823b35b93367d4b3b446c4fdc unknown_commands=0
2026-12-01 10:32:56 UTC  DONE  all conditions hold
2026-12-01 15:18:06 UTC  DONE  all conditions hold
```
