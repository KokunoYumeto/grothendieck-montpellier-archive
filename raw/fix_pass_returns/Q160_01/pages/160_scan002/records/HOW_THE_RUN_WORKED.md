# How the run worked: Q160_01_160_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_01_160_002

Page: cote 160, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:55 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=40
2026-12-02 08:18:30 UTC  CROP  P01 P01_c01.jpg scan_box=210,94,297,307 size=286x700
2026-12-02 08:18:30 UTC  CROP  P04 P04_c01.jpg scan_box=1413,18,1549,110 size=700x474
2026-12-02 08:18:30 UTC  CROP  P05 P05_c01.jpg scan_box=618,126,802,182 size=700x213
2026-12-02 08:18:31 UTC  CROP  P09 P09_c01.jpg scan_box=1188,356,1377,433 size=700x285
2026-12-02 08:18:31 UTC  CROP  P10 P10_c01.jpg scan_box=563,411,763,480 size=700x242
2026-12-02 08:18:31 UTC  CROP  P12 P12_c01.jpg scan_box=879,428,1097,503 size=700x241
2026-12-02 08:18:31 UTC  CROP  P13 P13_c01.jpg scan_box=1104,435,1360,499 size=700x175
2026-12-02 08:18:31 UTC  CROP  P16 P16_c01.jpg scan_box=1401,507,1676,593 size=700x219
2026-12-02 08:18:32 UTC  CROP  P17 P17_c01.jpg scan_box=738,596,898,671 size=700x328
2026-12-02 08:18:32 UTC  CROP  P19 P19_c01.jpg scan_box=1085,576,1164,660 size=658x700
2026-12-02 08:18:32 UTC  CROP  P21 P21_c01.jpg scan_box=158,642,247,713 size=700x558
2026-12-02 08:18:32 UTC  CROP  P23 P23_c01.jpg scan_box=626,653,1240,729 size=700x87
2026-12-02 08:18:32 UTC  CROP  P24 P24_c01.jpg scan_box=1294,666,1360,717 size=700x541
2026-12-02 08:18:32 UTC  CROP  P25 P25_c01.jpg scan_box=226,694,463,741 size=700x139
2026-12-02 08:18:32 UTC  CROP  P25 P25_c02.jpg scan_box=1358,644,1642,737 size=700x229
2026-12-02 08:18:33 UTC  CROP  P26 P26_c01.jpg scan_box=996,703,1670,773 size=700x73
2026-12-02 08:18:33 UTC  CROP  P26 P26_c02.jpg scan_box=1341,834,1661,908 size=700x162
2026-12-02 08:18:33 UTC  CROP  P27 P27_c01.jpg scan_box=397,897,621,994 size=700x303
2026-12-02 08:18:33 UTC  CROP  P28 P28_c01.jpg scan_box=625,896,715,993 size=649x700
2026-12-02 08:18:33 UTC  CROP  P30 P30_c01.jpg scan_box=954,944,1325,1062 size=700x223
2026-12-02 08:18:33 UTC  CROP  P31 P31_c01.jpg scan_box=1457,993,1540,1059 size=700x557
2026-12-02 08:18:34 UTC  CROP  P32 P32_c01.jpg scan_box=525,1061,880,1156 size=700x187
2026-12-02 08:18:34 UTC  CROP  P34 P34_c01.jpg scan_box=1253,1088,1318,1160 size=632x700
2026-12-02 08:18:34 UTC  CROP  P35 P35_c01.jpg scan_box=1035,1150,1193,1239 size=700x394
2026-12-02 08:18:34 UTC  CROP  P36 P36_c01.jpg scan_box=248,1275,457,1369 size=700x315
2026-12-02 08:18:34 UTC  CROP  P37 P37_c01.jpg scan_box=864,1272,959,1342 size=700x516
2026-12-02 08:18:34 UTC  CROP  P38 P38_c01.jpg scan_box=1191,1251,1673,1361 size=700x160
2026-12-02 08:18:35 UTC  CROP  P39 P39_c01.jpg scan_box=425,1409,976,1491 size=700x104
2026-12-02 08:18:35 UTC  CROP  P40 P40_c01.jpg scan_box=894,1689,1029,1758 size=700x358
2026-12-02 08:18:35 UTC  CROP  P41 P41_c01.jpg scan_box=16,2289,76,2346 size=700x665 on=page.jpg
2026-12-02 08:18:35 UTC  CROP  P42 P42_c01.jpg scan_box=196,72,341,320 size=409x700 on=page.jpg
2026-12-02 08:20:28 UTC  READINGS  places=30 letters=59 seen_sha256=925514e0a1b1773c27d31d23a231f40fc578cbdfbc8637e609eb4d6364c1614a
2026-12-02 08:21:50 UTC  CROP  P41 P41_c02.jpg scan_box=236,778,307,854 size=654x700 on=G03
2026-12-02 08:21:50 UTC  CROP  P28 P28_c02.jpg scan_box=699,890,853,981 size=700x414
2026-12-02 08:21:50 UTC  CROP  P26 P26_c03.jpg scan_box=335,718,583,839 size=700x342
2026-12-02 08:21:50 UTC  CROP  P38 P38_c02.jpg scan_box=1348,1265,1451,1333 size=700x462
2026-12-02 08:21:51 UTC  CROP  P23 P23_c02.jpg scan_box=828,653,909,724 size=700x614
2026-12-02 08:24:16 UTC  APPLY  places=30 changed=15 page_sha256=a10d76ad19506d487ab472b68e7bfa9d01dce7cdc1c5bbbd9cf08ba2b1434cce answers_sha256=b86c7c408ed27be4a72fd2f75072292eeb487590f692f233c520baae757fd64c unknown_commands=0
2026-12-02 08:24:17 UTC  DONE  all conditions hold
2026-12-02 08:57:30 UTC  APPLY  places=30 changed=15 page_sha256=122d5e44d2388c80a20716fa19d9fd262f38a7e92bf5c9d448878846b23aea05 answers_sha256=0379a73bdf6216c4fd1dfa097a363805f56ce6dccaa8cd8101ed4986c4402e31 unknown_commands=0
2026-12-02 08:57:31 UTC  DONE  all conditions hold
2026-12-02 09:01:31 UTC  DONE  all conditions hold
```
