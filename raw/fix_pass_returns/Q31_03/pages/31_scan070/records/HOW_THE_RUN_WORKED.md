# How the run worked: Q31_03_31_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_03_31_070

Page: cote 31, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:49 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=30
2026-12-02 09:32:55 UTC  CROP  P02 P02_c01.jpg scan_box=1071,100,1584,217 size=700x160
2026-12-02 09:32:55 UTC  CROP  P03 P03_c01.jpg scan_box=285,223,570,299 size=700x187
2026-12-02 09:32:56 UTC  CROP  P04 P04_c01.jpg scan_box=1094,233,1522,325 size=700x150
2026-12-02 09:32:56 UTC  CROP  P06 P06_c01.jpg scan_box=557,334,654,406 size=700x520
2026-12-02 09:32:56 UTC  CROP  P07 P07_c01.jpg scan_box=1460,311,1590,379 size=700x366
2026-12-02 09:32:56 UTC  CROP  P08 P08_c01.jpg scan_box=1494,360,1584,405 size=700x350
2026-12-02 09:32:56 UTC  CROP  P09 P09_c01.jpg scan_box=296,440,423,525 size=700x469
2026-12-02 09:32:56 UTC  CROP  P10 P10_c01.jpg scan_box=490,423,1064,511 size=700x107
2026-12-02 09:32:56 UTC  CROP  P11 P11_c01.jpg scan_box=1156,428,1369,517 size=700x292
2026-12-02 09:32:57 UTC  CROP  P11 P11_c02.jpg scan_box=1522,428,1655,526 size=700x516
2026-12-02 09:32:57 UTC  CROP  P12 P12_c01.jpg scan_box=535,531,669,631 size=700x522
2026-12-02 09:32:57 UTC  CROP  P13 P13_c01.jpg scan_box=820,539,1528,621 size=700x81
2026-12-02 09:32:57 UTC  CROP  P14 P14_c01.jpg scan_box=1297,508,1544,574 size=700x187
2026-12-02 09:32:57 UTC  CROP  P15 P15_c01.jpg scan_box=690,784,1284,869 size=700x100
2026-12-02 09:32:57 UTC  CROP  P16 P16_c01.jpg scan_box=718,902,838,1023 size=694x700
2026-12-02 09:32:58 UTC  CROP  P16 P16_c02.jpg scan_box=1288,880,1458,987 size=700x441
2026-12-02 09:32:58 UTC  CROP  P17 P17_c01.jpg scan_box=323,1008,570,1075 size=700x190
2026-12-02 09:32:58 UTC  CROP  P18 P18_c01.jpg scan_box=876,967,1059,1075 size=700x413
2026-12-02 09:32:58 UTC  CROP  P19 P19_c01.jpg scan_box=614,1075,932,1149 size=700x163
2026-12-02 09:32:58 UTC  CROP  P20 P20_c01.jpg scan_box=732,1136,1193,1264 size=700x194
2026-12-02 09:32:59 UTC  CROP  P20 P20_c02.jpg scan_box=1484,1117,1585,1219 size=693x700
2026-12-02 09:32:59 UTC  CROP  P21 P21_c01.jpg scan_box=345,1254,467,1330 size=700x436
2026-12-02 09:32:59 UTC  CROP  P22 P22_c01.jpg scan_box=653,1254,1003,1330 size=700x152
2026-12-02 09:32:59 UTC  CROP  P23 P23_c01.jpg scan_box=353,1423,571,1516 size=700x299
2026-12-02 09:32:59 UTC  CROP  P24 P24_c01.jpg scan_box=454,1524,1008,1626 size=700x129
2026-12-02 09:32:59 UTC  CROP  P25 P25_c01.jpg scan_box=379,1618,541,1705 size=700x376
2026-12-02 09:33:00 UTC  CROP  P26 P26_c01.jpg scan_box=1341,1688,1535,1780 size=700x332
2026-12-02 09:33:00 UTC  CROP  P28 P28_c01.jpg scan_box=565,2004,746,2077 size=700x282
2026-12-02 09:33:00 UTC  CROP  P29 P29_c01.jpg scan_box=593,2072,877,2143 size=700x175
2026-12-02 09:33:00 UTC  CROP  P30 P30_c01.jpg scan_box=903,2053,1068,2136 size=700x352
2026-12-02 09:33:00 UTC  CROP  P31 P31_c01.jpg scan_box=27,1177,463,1567 size=700x626 on=page.jpg
2026-12-02 09:33:01 UTC  CROP  P32 P32_c01.jpg scan_box=38,1324,482,1749 size=700x670 on=page.jpg
2026-12-02 09:33:01 UTC  CROP  P32 P32_c02.jpg scan_box=30,1532,444,1969 size=663x700 on=page.jpg
2026-12-02 09:33:46 UTC  CROP  P13 P13_c02.jpg scan_box=993,545,1373,612 size=700x123
2026-12-02 09:33:46 UTC  CROP  P31 P31_c02.jpg scan_box=343,1165,455,1282 size=670x700 on=page.jpg
2026-12-02 09:37:07 UTC  READINGS  places=30 letters=58 seen_sha256=d41910d4d43a446fb4d3913d2c65c3d9d947b715c9d440747bfd2810734ab488
2026-12-02 09:43:07 UTC  APPLY  places=30 changed=15 page_sha256=4ba366a09c4797e5e3c053b3a263ab9c4c9a0ce412c3f8393f21a9283a445a17 answers_sha256=675f936f70d0746d390fd5c35c920c565ade4f8ef817f8dfd0e057dfdba70031 unknown_commands=0
2026-12-02 09:43:08 UTC  DONE  all conditions hold
2026-12-02 09:49:14 UTC  DONE  all conditions hold
```
