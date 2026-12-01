# How the run worked: FIXA63_83_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_063

Page: cote 83, scan 63. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 15 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:34:28 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=21
2026-12-01 15:34:45 UTC  CROP  P02 P02_c01.jpg scan_box=888,144,1042,250 size=700x482
2026-12-01 15:34:45 UTC  CROP  P03 P03_c01.jpg scan_box=551,265,1236,375 size=700x112
2026-12-01 15:34:45 UTC  CROP  P03 P03_c02.jpg scan_box=898,270,1047,380 size=700x517
2026-12-01 15:34:45 UTC  CROP  P05 P05_c01.jpg scan_box=252,609,798,750 size=700x181
2026-12-01 15:34:45 UTC  CROP  P06 P06_c01.jpg scan_box=1227,571,1412,671 size=700x378
2026-12-01 15:34:45 UTC  CROP  P07 P07_c01.jpg scan_box=1346,561,1497,659 size=700x454
2026-12-01 15:34:45 UTC  CROP  P08 P08_c01.jpg scan_box=526,735,657,840 size=700x561
2026-12-01 15:34:45 UTC  CROP  P09 P09_c01.jpg scan_box=640,732,831,850 size=700x432
2026-12-01 15:34:45 UTC  CROP  P11 P11_c01.jpg scan_box=1220,859,1550,962 size=700x218
2026-12-01 15:34:45 UTC  CROP  P12 P12_c01.jpg scan_box=1408,1012,1668,1130 size=700x318
2026-12-01 15:34:45 UTC  CROP  P13 P13_c01.jpg scan_box=388,1261,596,1376 size=700x387
2026-12-01 15:34:45 UTC  CROP  P16 P16_c01.jpg scan_box=257,1487,610,1615 size=700x254
2026-12-01 15:34:46 UTC  CROP  P17 P17_c01.jpg scan_box=676,1474,793,1589 size=700x688
2026-12-01 15:34:46 UTC  CROP  P18 P18_c01.jpg scan_box=947,1458,1052,1564 size=693x700
2026-12-01 15:34:46 UTC  CROP  P19 P19_c01.jpg scan_box=664,1373,1217,1485 size=700x142
2026-12-01 15:34:46 UTC  CROP  P20 P20_c01.jpg scan_box=616,1613,723,1729 size=646x700
2026-12-01 15:34:46 UTC  CROP  P21 P21_c01.jpg scan_box=1294,1558,1482,1665 size=700x398
2026-12-01 15:34:46 UTC  CROP  P22 P22_c01.jpg scan_box=1464,1531,1672,1651 size=700x404
2026-12-01 15:34:46 UTC  CROP  P24 P24_c01.jpg scan_box=169,1868,612,1974 size=700x167
2026-12-01 15:34:46 UTC  CROP  P25 P25_c01.jpg scan_box=622,1817,962,1946 size=700x266
2026-12-01 15:34:46 UTC  CROP  P26 P26_c01.jpg scan_box=493,1917,1119,2106 size=700x211
2026-12-01 15:34:46 UTC  CROP  P27 P27_c01.jpg scan_box=510,2105,890,2223 size=700x217
2026-12-01 15:34:46 UTC  CROP  P27 P27_c02.jpg scan_box=1004,2089,1497,2195 size=700x151
2026-12-01 15:34:46 UTC  CROP  P27 P27_c03.jpg scan_box=516,2207,1003,2322 size=700x165
2026-12-01 15:34:46 UTC  CROP  P28 P28_c01.jpg scan_box=7,477,560,967 size=700x620
2026-12-01 15:34:46 UTC  CROP  P28 P28_c02.jpg scan_box=7,935,556,1466 size=700x677
2026-12-01 15:35:15 UTC  CROP  P28 P28_c03.jpg scan_box=31,191,984,1324 size=589x700 on=page.jpg
2026-12-01 15:35:15 UTC  CROP  P28 P28_c04.jpg scan_box=31,358,857,837 size=700x406 on=page.jpg
2026-12-01 15:35:15 UTC  CROP  P28 P28_c05.jpg scan_box=31,625,813,1112 size=700x436 on=page.jpg
2026-12-01 15:35:15 UTC  CROP  P28 P28_c06.jpg scan_box=35,849,717,1288 size=700x451 on=page.jpg
2026-12-01 15:35:15 UTC  CROP  P05 P05_c02.jpg scan_box=252,582,1255,755 size=700x121
2026-12-01 15:35:15 UTC  CROP  P19 P19_c02.jpg scan_box=851,1374,1180,1478 size=700x221
2026-12-01 15:35:15 UTC  CROP  P26 P26_c02.jpg scan_box=533,1940,715,2018 size=700x300
2026-12-01 15:35:15 UTC  CROP  P27 P27_c04.jpg scan_box=706,2103,801,2208 size=633x700
2026-12-01 15:35:15 UTC  CROP  P13 P13_c02.jpg scan_box=245,1264,614,1387 size=700x233
2026-12-01 15:35:15 UTC  CROP  P03 P03_c03.jpg scan_box=1099,273,1241,365 size=700x454
2026-12-01 15:35:56 UTC  CROP  P28 P28_c07.jpg scan_box=11,111,889,1487 size=447x700 on=page.jpg
2026-12-01 15:35:56 UTC  CROP  P28 P28_c08.jpg scan_box=7,1072,331,1591 size=437x700 on=page.jpg
2026-12-01 15:35:56 UTC  CROP  P28 P28_c09.jpg scan_box=7,825,462,1375 size=579x700 on=page.jpg
2026-12-01 15:35:56 UTC  CROP  P05 P05_c03.jpg scan_box=767,602,1227,709 size=700x163
2026-12-01 15:35:56 UTC  CROP  P09 P09_c02.jpg scan_box=655,735,1225,827 size=700x113
2026-12-01 15:36:55 UTC  READINGS  places=22 letters=37 seen_sha256=b4929e1edb6694e8da9eb6338fa0ef0f9c33ae2a3a257b89ae7de17c07844860
2026-12-01 15:37:27 UTC  CROP  P16 P16_c02.jpg scan_box=1230,1315,1603,1419 size=700x195
2026-12-01 15:37:27 UTC  CROP  P18 P18_c02.jpg scan_box=947,1455,1034,1555 size=609x700
2026-12-01 15:37:27 UTC  CROP  P19 P19_c03.jpg scan_box=1051,1380,1119,1476 size=496x700
2026-12-01 15:37:27 UTC  CROP  P25 P25_c02.jpg scan_box=622,1815,955,1942 size=700x267
2026-12-01 15:37:27 UTC  CROP  P28 P28_c10.jpg scan_box=95,382,550,809 size=700x657 on=page.jpg
2026-12-01 15:37:27 UTC  CROP  P28 P28_c11.jpg scan_box=390,227,893,618 size=700x544 on=page.jpg
2026-12-01 15:37:27 UTC  CROP  P28 P28_c12.jpg scan_box=95,717,626,1100 size=700x505 on=page.jpg
2026-12-01 15:37:27 UTC  CROP  P28 P28_c13.jpg scan_box=394,530,953,917 size=700x485 on=page.jpg
2026-12-01 15:37:28 UTC  CROP  P28 P28_c14.jpg scan_box=55,1016,610,1407 size=700x493 on=page.jpg
2026-12-01 15:37:28 UTC  CROP  P28 P28_c15.jpg scan_box=338,773,873,1168 size=700x517 on=page.jpg
2026-12-01 15:38:42 UTC  CROP  P19 P19_c04.jpg scan_box=1071,1395,1178,1477 size=700x536
2026-12-01 15:38:42 UTC  CROP  P28 P28_c16.jpg scan_box=0,1176,407,1858 size=418x700 on=page.jpg
2026-12-01 15:38:42 UTC  CROP  P28 P28_c17.jpg scan_box=7,1132,203,1882 size=183x700 on=page.jpg
2026-12-01 15:38:43 UTC  CROP  P28 P28_c18.jpg scan_box=27,685,387,1068 size=658x700 on=page.jpg
2026-12-01 15:38:43 UTC  CROP  P12 P12_c02.jpg scan_box=1447,1013,1665,1116 size=700x331 on=G02
2026-12-01 15:41:35 UTC  APPLY  places=22 changed=13 page_sha256=ea338fd3b7a686fe5f46b5ecaa5d233b7c8e8d0d5c28fcda72e354e0d32dcfdf answers_sha256=66d0f0e9be064d91658f8d36d31c561dafd304fd04208843cc843e7f13c877a3 unknown_commands=0
2026-12-01 15:42:13 UTC  APPLY  places=22 changed=13 page_sha256=08f5692d280ea7e6b106ff0b1e5bf3688ae0196a152f69f64989f14026cdfe8f answers_sha256=b7fde384d2a35a9d81b797dc2387d42ed50381dedd3d472d3f8ed46135b382e9 unknown_commands=0
2026-12-01 15:42:18 UTC  DONE  all conditions hold
2026-12-01 15:43:03 UTC  DONE  all conditions hold
```
