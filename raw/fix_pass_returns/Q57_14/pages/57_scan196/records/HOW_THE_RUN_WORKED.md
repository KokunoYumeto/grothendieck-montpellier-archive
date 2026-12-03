# How the run worked: Q57_14_57_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_14_57_196

Page: cote 57, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 48 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

48 places listed.

| by choice | places |
|---|---|
| a letter | 31 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 14 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 38 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 31 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:09:36 UTC  PLACES  places=48 pictures=7 his=0 placed_by_map=56
2026-12-03 14:12:25 UTC  CROP  P01 P01_c01.jpg scan_box=1260,21,1655,138 size=700x207
2026-12-03 14:12:25 UTC  CROP  P02 P02_c01.jpg scan_box=604,33,754,112 size=700x369
2026-12-03 14:12:25 UTC  CROP  P03 P03_c01.jpg scan_box=864,68,935,111 size=700x424
2026-12-03 14:12:25 UTC  CROP  P04 P04_c01.jpg scan_box=353,102,785,150 size=700x78
2026-12-03 14:12:25 UTC  CROP  P08 P08_c01.jpg scan_box=791,204,863,254 size=700x486
2026-12-03 14:12:26 UTC  CROP  P09 P09_c01.jpg scan_box=1501,198,1713,257 size=700x195
2026-12-03 14:12:26 UTC  CROP  P11 P11_c01.jpg scan_box=400,283,669,346 size=700x164
2026-12-03 14:12:26 UTC  CROP  P12 P12_c01.jpg scan_box=683,282,750,337 size=700x575
2026-12-03 14:12:26 UTC  CROP  P13 P13_c01.jpg scan_box=744,277,887,342 size=700x318
2026-12-03 14:12:26 UTC  CROP  P14 P14_c01.jpg scan_box=255,358,329,410 size=700x492
2026-12-03 14:12:26 UTC  CROP  P17 P17_c01.jpg scan_box=995,558,1235,616 size=700x169
2026-12-03 14:12:27 UTC  CROP  P18 P18_c01.jpg scan_box=1285,555,1708,638 size=700x137
2026-12-03 14:12:28 UTC  CROP  P19 P19_c01.jpg scan_box=620,661,737,712 size=700x305
2026-12-03 14:12:28 UTC  CROP  P20 P20_c01.jpg scan_box=927,643,1151,699 size=700x175
2026-12-03 14:12:28 UTC  CROP  P21 P21_c01.jpg scan_box=1176,627,1357,676 size=700x190
2026-12-03 14:12:28 UTC  CROP  P23 P23_c01.jpg scan_box=349,705,422,753 size=700x460
2026-12-03 14:12:28 UTC  CROP  P24 P24_c01.jpg scan_box=1240,658,1716,716 size=700x85
2026-12-03 14:12:28 UTC  CROP  P26 P26_c01.jpg scan_box=705,750,795,823 size=700x568
2026-12-03 14:12:29 UTC  CROP  P27 P27_c01.jpg scan_box=653,917,782,973 size=700x304
2026-12-03 14:12:29 UTC  CROP  P28 P28_c01.jpg scan_box=881,914,1031,973 size=700x275
2026-12-03 14:12:29 UTC  CROP  P29 P29_c01.jpg scan_box=1194,858,1339,948 size=700x434
2026-12-03 14:12:29 UTC  CROP  P30 P30_c01.jpg scan_box=692,1041,778,1092 size=700x415
2026-12-03 14:12:29 UTC  CROP  P32 P32_c01.jpg scan_box=897,1162,1203,1236 size=700x169
2026-12-03 14:12:29 UTC  CROP  P33 P33_c01.jpg scan_box=679,1244,895,1306 size=700x201
2026-12-03 14:12:30 UTC  CROP  P34 P34_c01.jpg scan_box=824,1293,1214,1358 size=700x117
2026-12-03 14:12:31 UTC  CROP  P36 P36_c01.jpg scan_box=610,1343,695,1392 size=700x404
2026-12-03 14:12:31 UTC  CROP  P36 P36_c02.jpg scan_box=1362,1344,1655,1397 size=700x127
2026-12-03 14:12:31 UTC  CROP  P37 P37_c01.jpg scan_box=715,1393,829,1448 size=700x338
2026-12-03 14:12:31 UTC  CROP  P40 P40_c01.jpg scan_box=1401,1589,1601,1658 size=700x242
2026-12-03 14:12:31 UTC  CROP  P43 P43_c01.jpg scan_box=837,1629,909,1700 size=700x690
2026-12-03 14:12:31 UTC  CROP  P44 P44_c01.jpg scan_box=1430,1649,1686,1724 size=700x205
2026-12-03 14:12:31 UTC  CROP  P45 P45_c01.jpg scan_box=645,1704,736,1781 size=700x592
2026-12-03 14:12:32 UTC  CROP  P46 P46_c01.jpg scan_box=903,1705,975,1754 size=700x476
2026-12-03 14:12:32 UTC  CROP  P47 P47_c01.jpg scan_box=581,1780,728,1838 size=700x276
2026-12-03 14:12:32 UTC  CROP  P49 P49_c01.jpg scan_box=704,1890,1006,1967 size=700x178
2026-12-03 14:12:32 UTC  CROP  P49 P49_c02.jpg scan_box=1008,1890,1387,1969 size=700x146
2026-12-03 14:12:32 UTC  CROP  P50 P50_c01.jpg scan_box=861,1946,980,2015 size=700x406
2026-12-03 14:12:32 UTC  CROP  P51 P51_c01.jpg scan_box=585,2030,647,2072 size=700x474
2026-12-03 14:12:32 UTC  CROP  P52 P52_c01.jpg scan_box=713,2019,791,2080 size=700x547
2026-12-03 14:12:33 UTC  CROP  P53 P53_c01.jpg scan_box=1143,2023,1213,2070 size=700x470
2026-12-03 14:12:33 UTC  CROP  P54 P54_c01.jpg scan_box=826,2082,898,2128 size=700x447
2026-12-03 14:12:33 UTC  CROP  P55 P55_c01.jpg scan_box=1588,2074,1709,2129 size=700x318
2026-12-03 14:12:33 UTC  CROP  P56 P56_c01.jpg scan_box=1321,2172,1700,2212 size=700x74
2026-12-03 14:12:34 UTC  CROP  P60 P60_c01.jpg scan_box=35,1729,326,2162 size=470x700 on=page.jpg
2026-12-03 14:12:34 UTC  CROP  P60 P60_c02.jpg scan_box=35,1379,326,1761 size=533x700 on=page.jpg
2026-12-03 14:12:34 UTC  CROP  P60 P60_c03.jpg scan_box=35,1033,326,1411 size=539x700 on=page.jpg
2026-12-03 14:12:35 UTC  CROP  P60 P60_c04.jpg scan_box=35,695,326,1065 size=551x700 on=page.jpg
2026-12-03 14:15:32 UTC  READINGS  places=48 letters=94 seen_sha256=af1e9b43b600bc231e6d94531cfea389c1e7751cc577916179517042ba95af5a
2026-12-03 14:17:43 UTC  CROP  P07 P07_c01.jpg scan_box=773,165,989,209 size=700x143
2026-12-03 14:17:43 UTC  CROP  P49 P49_c03.jpg scan_box=1174,1898,1240,1962 size=700x679
2026-12-03 14:17:44 UTC  CROP  P60 P60_c05.jpg scan_box=117,1662,173,1828 size=236x700 on=page.jpg
2026-12-03 14:17:44 UTC  CROP  X01 X01_c01.jpg scan_box=442,1247,1112,1311 size=700x67 on=G04
2026-12-03 14:18:34 UTC  CROP  P27 P27_c02.jpg scan_box=352,918,658,984 size=700x151
2026-12-03 14:19:44 UTC  CROP  P48 P48_c01.jpg scan_box=1214,1788,1440,1856 size=700x211 on=G06
2026-12-03 14:22:48 UTC  APPLY  places=48 changed=12 page_sha256=2b73db7445d2ae11c8406ce8fc2ceadfd877bf29e060ced104e2ad62d6fbdc45 answers_sha256=e9632db51a34b332d2ec1e73c5f2b8603a734c0f99a22a43923e11c114787edd unknown_commands=1
2026-12-03 14:22:48 UTC  DONE  all conditions hold
2026-12-03 14:24:41 UTC  DONE  all conditions hold
```
