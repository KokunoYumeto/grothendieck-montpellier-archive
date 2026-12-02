# How the run worked: Q1_39_1_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_39_1_022

Page: cote 1, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 1 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:25 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=46
2026-12-02 09:25:58 UTC  CROP  P01 P01_c01.jpg scan_box=214,25,634,125 size=700x167
2026-12-02 09:25:58 UTC  CROP  P02 P02_c01.jpg scan_box=651,132,890,216 size=700x246
2026-12-02 09:25:58 UTC  CROP  P03 P03_c01.jpg scan_box=1048,243,1406,383 size=700x274
2026-12-02 09:25:58 UTC  CROP  P04 P04_c01.jpg scan_box=288,465,422,569 size=700x543
2026-12-02 09:25:58 UTC  CROP  P05 P05_c01.jpg scan_box=494,463,731,562 size=700x292
2026-12-02 09:25:59 UTC  CROP  P09 P09_c01.jpg scan_box=1236,567,1369,658 size=700x479
2026-12-02 09:25:59 UTC  CROP  P13 P13_c01.jpg scan_box=1261,679,1565,785 size=700x244
2026-12-02 09:25:59 UTC  CROP  P14 P14_c01.jpg scan_box=964,787,1099,861 size=700x384
2026-12-02 09:25:59 UTC  CROP  P15 P15_c01.jpg scan_box=313,881,620,974 size=700x212
2026-12-02 09:25:59 UTC  CROP  P19 P19_c01.jpg scan_box=1094,1180,1254,1261 size=700x354
2026-12-02 09:25:59 UTC  CROP  P21 P21_c01.jpg scan_box=354,1261,609,1345 size=700x231
2026-12-02 09:26:00 UTC  CROP  P22 P22_c01.jpg scan_box=823,1272,1269,1350 size=700x122
2026-12-02 09:26:00 UTC  CROP  P23 P23_c01.jpg scan_box=1461,1257,1727,1361 size=700x274
2026-12-02 09:26:00 UTC  CROP  P24 P24_c01.jpg scan_box=744,1337,856,1418 size=700x506
2026-12-02 09:26:00 UTC  CROP  P25 P25_c01.jpg scan_box=1252,1370,1633,1452 size=700x151
2026-12-02 09:26:00 UTC  CROP  P26 P26_c01.jpg scan_box=466,1443,559,1531 size=700x662
2026-12-02 09:26:01 UTC  CROP  P27 P27_c01.jpg scan_box=338,1552,426,1623 size=700x565
2026-12-02 09:26:01 UTC  CROP  P28 P28_c01.jpg scan_box=1344,1566,1548,1649 size=700x285
2026-12-02 09:26:01 UTC  CROP  P29 P29_c01.jpg scan_box=342,1733,653,1815 size=700x185
2026-12-02 09:26:01 UTC  CROP  P30 P30_c01.jpg scan_box=1109,1734,1608,1812 size=700x109
2026-12-02 09:26:01 UTC  CROP  P31 P31_c01.jpg scan_box=1344,1946,1517,2038 size=700x372
2026-12-02 09:26:01 UTC  CROP  P32 P32_c01.jpg scan_box=988,1990,1207,2099 size=700x348
2026-12-02 09:26:02 UTC  CROP  P33 P33_c01.jpg scan_box=1220,2051,1289,2130 size=611x700
2026-12-02 09:26:02 UTC  CROP  P34 P34_c01.jpg scan_box=748,2123,1150,2209 size=700x150
2026-12-02 09:26:02 UTC  CROP  P36 P36_c01.jpg scan_box=1393,2146,1637,2233 size=700x250
2026-12-02 09:26:02 UTC  CROP  P38 P38_c01.jpg scan_box=370,2218,641,2306 size=700x227
2026-12-02 09:26:02 UTC  CROP  P39 P39_c01.jpg scan_box=849,2317,946,2412 size=700x686
2026-12-02 09:26:02 UTC  CROP  P40 P40_c01.jpg scan_box=1389,2320,1609,2432 size=700x356
2026-12-02 09:26:03 UTC  CROP  P43 P43_c01.jpg scan_box=1421,2409,1621,2497 size=700x308
2026-12-02 09:26:03 UTC  CROP  P44 P44_c01.jpg scan_box=854,2479,948,2563 size=700x626
2026-12-02 09:26:03 UTC  CROP  P45 P45_c01.jpg scan_box=1312,2486,1420,2563 size=700x499
2026-12-02 09:26:03 UTC  CROP  P46 P46_c01.jpg scan_box=414,2521,857,2584 size=700x100
2026-12-02 09:27:29 UTC  READINGS  places=34 letters=66 seen_sha256=31730392b79f118fc79c88047cb80b83ba41cce0542be176fe55e2cba07745ca
2026-12-02 09:28:44 UTC  CROP  P22 P22_c02.jpg scan_box=844,1275,1266,1349 size=700x123 on=G03
2026-12-02 09:28:44 UTC  CROP  P23 P23_c02.jpg scan_box=1283,1278,1568,1360 size=700x201 on=G03
2026-12-02 09:28:45 UTC  CROP  X01 X01_c01.jpg scan_box=1409,483,1703,578 size=700x226 on=G02
2026-12-02 09:28:45 UTC  CROP  X02 X02_c01.jpg scan_box=824,1798,992,1889 size=700x379 on=G04
2026-12-02 09:28:45 UTC  CROP  X03 X03_c01.jpg scan_box=1220,127,1326,234 size=693x700 on=G01
2026-12-02 09:28:45 UTC  CROP-REFUSED  P31 used=37 cap=37
2026-12-02 09:33:36 UTC  CROP  X04 X04_c01.jpg scan_box=1098,1942,1206,2027 size=700x551 on=G05
2026-12-02 09:36:30 UTC  APPLY  places=34 changed=18 page_sha256=3919d78e087d947a97a204eee3c56b2ad9d833b947ec904875cac376208f6ba1 answers_sha256=21f067102c9b3f80bc0d92dc51261a2d62c0db2230e4de33ced0733d72daf4f1 unknown_commands=0
2026-12-02 09:36:30 UTC  DONE  all conditions hold
2026-12-02 09:38:42 UTC  DONE  all conditions hold
```
