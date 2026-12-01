# How the run worked: FIXA10_43_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_059

Page: cote 43, scan 59. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:15:38 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=0
2026-12-01 10:16:16 UTC  CROP  P01 P01_c01.jpg scan_box=57,11,236,217 size=608x700 on=page.jpg
2026-12-01 10:16:16 UTC  CROP  P02 P02_c01.jpg scan_box=76,91,651,442 size=700x427 on=page.jpg
2026-12-01 10:16:16 UTC  CROP  P02 P02_c02.jpg scan_box=807,80,1592,214 size=700x119 on=page.jpg
2026-12-01 10:16:16 UTC  CROP  P02 P02_c03.jpg scan_box=284,462,488,558 size=700x329
2026-12-01 10:16:16 UTC  CROP  P02 P02_c04.jpg scan_box=479,469,727,569 size=700x282
2026-12-01 10:16:16 UTC  CROP  P02 P02_c05.jpg scan_box=383,551,662,636 size=700x213
2026-12-01 10:16:16 UTC  CROP  P02 P02_c06.jpg scan_box=940,453,1185,667 size=700x611 on=page.jpg
2026-12-01 10:16:16 UTC  CROP  P02 P02_c07.jpg scan_box=285,758,602,896 size=700x305 on=page.jpg
2026-12-01 10:16:17 UTC  CROP  P02 P02_c08.jpg scan_box=807,736,1253,984 size=700x389 on=page.jpg
2026-12-01 10:16:32 UTC  CROP  P03 P03_c01.jpg scan_box=120,1064,252,1161 size=700x514
2026-12-01 10:16:33 UTC  CROP  P04 P04_c01.jpg scan_box=129,1154,399,1251 size=700x251
2026-12-01 10:16:33 UTC  CROP  P04 P04_c02.jpg scan_box=141,1288,377,1333 size=700x133
2026-12-01 10:16:33 UTC  CROP  P05 P05_c01.jpg scan_box=136,1275,369,1365 size=700x270
2026-12-01 10:16:33 UTC  CROP  P05 P05_c02.jpg scan_box=120,1486,468,1590 size=700x209
2026-12-01 10:16:33 UTC  CROP  P06 P06_c01.jpg scan_box=186,1561,348,1660 size=700x428
2026-12-01 10:16:33 UTC  CROP  P06 P06_c02.jpg scan_box=411,1556,577,1650 size=700x396
2026-12-01 10:16:33 UTC  CROP  P07 P07_c01.jpg scan_box=735,1060,1265,1167 size=700x141 on=page.jpg
2026-12-01 10:16:33 UTC  CROP  P08 P08_c01.jpg scan_box=528,1130,633,1232 size=700x680
2026-12-01 10:16:33 UTC  CROP  P08 P08_c02.jpg scan_box=506,1323,777,1424 size=700x261
2026-12-01 10:16:34 UTC  CROP  P08 P08_c03.jpg scan_box=770,1302,926,1398 size=700x431
2026-12-01 10:16:50 UTC  CROP  P08 P08_c04.jpg scan_box=755,1474,916,1581 size=700x465
2026-12-01 10:16:50 UTC  CROP  P08 P08_c05.jpg scan_box=1033,1480,1158,1579 size=700x554
2026-12-01 10:16:50 UTC  CROP  P09 P09_c01.jpg scan_box=1778,961,2126,1247 size=700x575 on=page.jpg
2026-12-01 10:16:50 UTC  CROP  P10 P10_c01.jpg scan_box=1447,1145,1855,1235 size=700x154
2026-12-01 10:16:50 UTC  CROP  P11 P11_c01.jpg scan_box=1162,1304,1450,1389 size=700x207
2026-12-01 10:16:50 UTC  CROP  P12 P12_c01.jpg scan_box=1200,1399,1407,1495 size=700x325
2026-12-01 10:16:50 UTC  CROP  P12 P12_c02.jpg scan_box=1410,1388,1668,1496 size=700x293
2026-12-01 10:16:50 UTC  CROP  P12 P12_c03.jpg scan_box=1676,1389,1935,1496 size=700x289
2026-12-01 10:17:07 UTC  CROP  P12 P12_c04.jpg scan_box=1445,1248,1677,1368 size=700x362
2026-12-01 10:17:08 UTC  CROP  P02 P02_c09.jpg scan_box=274,598,488,690 size=700x301 on=page.jpg
2026-12-01 10:17:08 UTC  CROP  P02 P02_c10.jpg scan_box=411,1037,724,1098 size=700x136 on=page.jpg
2026-12-01 10:17:08 UTC  CROP  P07 P07_c02.jpg scan_box=749,1073,1226,1169 size=700x141 on=G02
2026-12-01 10:17:08 UTC  CROP  P10 P10_c02.jpg scan_box=1620,1163,1851,1236 size=700x221
2026-12-01 10:17:37 UTC  READINGS  places=12 letters=24 seen_sha256=1e199c67f06774d24989a9a56f2d7c4650b5b318571fc1f14ff527cd76d9a074
2026-12-01 10:17:57 UTC  CROP  P07 P07_c03.jpg scan_box=962,1072,1065,1139 size=700x455 on=G02
2026-12-01 10:17:57 UTC  CROP  P11 P11_c02.jpg scan_box=1308,1321,1373,1367 size=700x495
2026-12-01 10:17:57 UTC  CROP  P02 P02_c11.jpg scan_box=64,495,232,667 size=684x700 on=page.jpg
2026-12-01 10:18:47 UTC  APPLY  places=12 changed=11 page_sha256=adcbf12e9fef56eb544fe9c97e48313125d3b36a8654a5a8aa911350e8b79504 answers_sha256=7055cfc5d7e1456d0c4c73d1aee3db55164b42de4f00e8b24b1fcfb2afb1c580 unknown_commands=0
2026-12-01 10:19:04 UTC  DONE  all conditions hold
2026-12-01 10:52:38 UTC  DONE  all conditions hold
```
