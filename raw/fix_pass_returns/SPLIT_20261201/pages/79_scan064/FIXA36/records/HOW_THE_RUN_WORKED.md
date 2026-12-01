# How the run worked: FIXA36_79_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA36_79_064

Page: cote 79, scan 64. Written by tools/done.py from out/progress.log, 2026-12-01 15:40:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:07:49 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=0
2026-12-01 11:08:59 UTC  CROP  P01 P01_c01.jpg scan_box=748,71,946,154 size=700x293
2026-12-01 11:08:59 UTC  CROP  P02 P02_c01.jpg scan_box=895,192,1165,293 size=700x262
2026-12-01 11:08:59 UTC  CROP  P03 P03_c01.jpg scan_box=876,230,1557,402 size=700x177 on=page.jpg
2026-12-01 11:09:00 UTC  CROP  P03 P03_c02.jpg scan_box=294,306,872,410 size=700x126 on=page.jpg
2026-12-01 11:09:00 UTC  CROP  P03 P03_c03.jpg scan_box=1099,390,1613,493 size=700x140 on=page.jpg
2026-12-01 11:09:00 UTC  CROP  P03 P03_c04.jpg scan_box=1139,489,1542,589 size=700x174 on=page.jpg
2026-12-01 11:09:00 UTC  CROP  P04 P04_c01.jpg scan_box=932,617,1170,714 size=700x285
2026-12-01 11:09:00 UTC  CROP  P05 P05_c01.jpg scan_box=1194,631,1366,721 size=700x366
2026-12-01 11:09:00 UTC  CROP  P06 P06_c01.jpg scan_box=998,714,1309,826 size=700x252
2026-12-01 11:09:00 UTC  CROP  P08 P08_c01.jpg scan_box=678,849,1110,959 size=700x178
2026-12-01 11:09:00 UTC  CROP  P09 P09_c01.jpg scan_box=463,1017,604,1086 size=700x343
2026-12-01 11:09:00 UTC  CROP  P10 P10_c01.jpg scan_box=620,1061,969,1193 size=700x265
2026-12-01 11:09:00 UTC  CROP  P10 P10_c02.jpg scan_box=987,1021,1543,1160 size=700x175
2026-12-01 11:09:00 UTC  CROP  P10 P10_c03.jpg scan_box=686,1163,1178,1282 size=700x169
2026-12-01 11:09:00 UTC  CROP  P11 P11_c01.jpg scan_box=595,1214,947,1364 size=700x298
2026-12-01 11:09:00 UTC  CROP  P12 P12_c01.jpg scan_box=1240,1235,1510,1342 size=700x277
2026-12-01 11:09:00 UTC  CROP  P13 P13_c01.jpg scan_box=477,1356,608,1446 size=700x481
2026-12-01 11:09:00 UTC  CROP  P14 P14_c01.jpg scan_box=613,1359,853,1482 size=700x359
2026-12-01 11:09:00 UTC  CROP  P15 P15_c01.jpg scan_box=450,1564,980,1803 size=700x316 on=page.jpg
2026-12-01 11:09:00 UTC  CROP  P15 P15_c02.jpg scan_box=848,1556,1538,1783 size=700x230 on=page.jpg
2026-12-01 11:09:00 UTC  CROP  P16 P16_c01.jpg scan_box=709,1931,821,2007 size=700x475
2026-12-01 11:09:00 UTC  CROP  P17 P17_c01.jpg scan_box=710,2024,960,2171 size=700x412
2026-12-01 11:09:01 UTC  CROP  P18 P18_c01.jpg scan_box=1414,1989,1613,2125 size=700x478 on=page.jpg
2026-12-01 11:09:01 UTC  CROP  P19 P19_c01.jpg scan_box=27,437,586,1178 size=528x700 on=page.jpg
2026-12-01 15:07:24 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=15
2026-12-01 15:08:59 UTC  READINGS  places=16 letters=24 seen_sha256=724c4cef1a50c7cbd0a23c2e5958583d8fc82e71e4b0cdd13b8909f897cf6222
2026-12-01 15:09:21 UTC  CROP  P03 P03_c05.jpg scan_box=887,252,1011,343 size=700x514
2026-12-01 15:09:21 UTC  CROP  P03 P03_c06.jpg scan_box=1276,394,1479,478 size=700x290
2026-12-01 15:09:21 UTC  CROP  P15 P15_c03.jpg scan_box=608,1717,816,1801 size=700x283
2026-12-01 15:09:21 UTC  CROP  P15 P15_c04.jpg scan_box=890,1695,1094,1794 size=700x340
2026-12-01 15:09:21 UTC  CROP  P15 P15_c05.jpg scan_box=469,1630,671,1705 size=700x260
2026-12-01 15:09:21 UTC  CROP  P19 P19_c02.jpg scan_box=27,839,462,1106 size=700x430 on=page.jpg
2026-12-01 15:09:38 UTC  CROP  P19 P19_c03.jpg scan_box=239,644,486,895 size=689x700 on=page.jpg
2026-12-01 15:09:38 UTC  CROP  P13 P13_c02.jpg scan_box=1364,1240,1529,1343 size=700x437
2026-12-01 15:09:38 UTC  CROP  P15 P15_c06.jpg scan_box=236,1642,388,1726 size=700x387
2026-12-01 15:10:39 UTC  APPLY  places=16 changed=4 page_sha256=2ddbf04ccffa46f8bb97864b5f55cc6aa00823503660acb56b287d943f2c5a18 answers_sha256=086e4e7107c4d024cb44163d70db0cb7737297baa3e5a8066c28b005fb0ecb78 unknown_commands=0
2026-12-01 15:10:39 UTC  DONE  all conditions hold
2026-12-01 15:11:15 UTC  APPLY  places=16 changed=4 page_sha256=5c70dca947e84bcdeae0c9532a1150e9c2a35bdd6a2f25141ab4e1a23a70c297 answers_sha256=cf50d5e4e00c5aeaebad74140125b4c575dfd8617d20dabb23bd48bbb8938b76 unknown_commands=0
2026-12-01 15:11:15 UTC  DONE  all conditions hold
2026-12-01 15:40:21 UTC  DONE  all conditions hold
```
