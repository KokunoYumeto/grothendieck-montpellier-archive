# How the run worked: QA08A_34_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_044

Page: cote 34, scan 44. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 15 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:20:34 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=0
2026-12-01 12:20:57 UTC  CROP  P01 P01_c01.jpg scan_box=529,15,675,58 size=700x206
2026-12-01 12:20:58 UTC  CROP  P03 P03_c01.jpg scan_box=920,50,1267,111 size=700x123
2026-12-01 12:20:59 UTC  CROP  P03 P03_c02.jpg scan_box=1252,43,1581,111 size=700x145
2026-12-01 12:20:59 UTC  CROP  P04 P04_c01.jpg scan_box=949,136,1149,215 size=700x276
2026-12-01 12:21:00 UTC  CROP  P05 P05_c01.jpg scan_box=1172,109,1368,241 size=700x471
2026-12-01 12:21:00 UTC  CROP  P05 P05_c02.jpg scan_box=1358,137,1547,204 size=700x248
2026-12-01 12:21:01 UTC  CROP  P07 P07_c01.jpg scan_box=222,295,436,353 size=700x190
2026-12-01 12:21:01 UTC  CROP  P08 P08_c01.jpg scan_box=455,374,811,432 size=700x114
2026-12-01 12:21:02 UTC  CROP  P10 P10_c01.jpg scan_box=764,448,975,525 size=700x255
2026-12-01 12:21:15 UTC  CROP  P09 P09_c01.jpg scan_box=345,458,595,528 size=700x196
2026-12-01 12:21:15 UTC  CROP  P12 P12_c01.jpg scan_box=329,561,573,622 size=700x175
2026-12-01 12:21:16 UTC  CROP  P13 P13_c01.jpg scan_box=809,530,1120,623 size=700x209
2026-12-01 12:21:16 UTC  CROP  P17 P17_c01.jpg scan_box=590,975,673,1045 size=700x590
2026-12-01 12:21:17 UTC  CROP  P20 P20_c01.jpg scan_box=1191,1044,1425,1140 size=700x287
2026-12-01 12:21:17 UTC  CROP  P21 P21_c01.jpg scan_box=1118,1017,1597,1076 size=700x86
2026-12-01 12:21:18 UTC  CROP  P22 P22_c01.jpg scan_box=340,1243,447,1307 size=700x419
2026-12-01 12:21:18 UTC  CROP  P25 P25_c01.jpg scan_box=255,1472,449,1534 size=700x224
2026-12-01 12:21:19 UTC  CROP  P25 P25_c02.jpg scan_box=796,1465,1597,1705 size=700x210 on=page.jpg
2026-12-01 12:21:30 UTC  CROP  P25 P25_c03.jpg scan_box=220,1488,804,1701 size=700x255 on=page.jpg
2026-12-01 12:21:31 UTC  CROP  P25 P25_c04.jpg scan_box=747,1461,1328,1557 size=700x116 on=page.jpg
2026-12-01 12:21:31 UTC  CROP  P25 P25_c05.jpg scan_box=1138,1397,1586,1492 size=700x148 on=page.jpg
2026-12-01 12:21:32 UTC  CROP  P26 P26_c01.jpg scan_box=786,1709,1047,1763 size=700x145
2026-12-01 12:21:32 UTC  CROP  P28 P28_c01.jpg scan_box=236,1790,525,1864 size=700x179
2026-12-01 12:21:33 UTC  CROP  P30 P30_c01.jpg scan_box=1134,1865,1481,1935 size=700x141
2026-12-01 12:21:33 UTC  CROP  P31 P31_c01.jpg scan_box=612,1962,729,2028 size=700x395
2026-12-01 12:21:34 UTC  CROP  P34 P34_c01.jpg scan_box=939,2022,1050,2090 size=700x429
2026-12-01 12:21:35 UTC  CROP  P35 P35_c01.jpg scan_box=1411,2024,1500,2084 size=700x472
2026-12-01 12:21:35 UTC  CROP  P36 P36_c01.jpg scan_box=1558,2015,1647,2097 size=700x645
2026-12-01 12:21:48 UTC  CROP  P14 P14_c01.jpg scan_box=1097,689,1457,755 size=700x128
2026-12-01 12:21:49 UTC  CROP  P16 P16_c01.jpg scan_box=1499,890,1649,955 size=700x303
2026-12-01 12:21:49 UTC  CROP  P18 P18_c01.jpg scan_box=1029,967,1235,1026 size=700x200
2026-12-01 12:21:50 UTC  CROP  P19 P19_c01.jpg scan_box=229,1085,439,1149 size=700x213
2026-12-01 12:21:50 UTC  CROP  P29 P29_c01.jpg scan_box=228,1875,541,1967 size=700x206
2026-12-01 12:21:51 UTC  CROP  P25 P25_c06.jpg scan_box=220,1640,801,1731 size=700x110 on=page.jpg
2026-12-01 12:23:00 UTC  READINGS  places=36 letters=60 seen_sha256=1cc280efb0001cdae59df10703a27321080320afad62378d38b1e7bc9623d8be
2026-12-01 12:23:21 UTC  CROP  P05 P05_c03.jpg scan_box=1402,117,1551,199 size=700x385
2026-12-01 12:23:22 UTC  CROP  P03 P03_c03.jpg scan_box=920,73,1285,111 size=700x73
2026-12-01 12:23:23 UTC  CROP  P03 P03_c04.jpg scan_box=1247,68,1574,106 size=700x81
2026-12-01 12:23:23 UTC  CROP  P25 P25_c07.jpg scan_box=216,1636,713,1716 size=700x113 on=page.jpg
2026-12-01 12:23:24 UTC  CROP  P25 P25_c08.jpg scan_box=698,1628,1332,1724 size=700x106 on=page.jpg
2026-12-01 12:23:24 UTC  CROP  P25 P25_c09.jpg scan_box=1236,1621,1597,1712 size=700x176 on=page.jpg
2026-12-01 12:23:25 UTC  CROP  P23 P23_c01.jpg scan_box=444,1379,538,1449 size=700x521
2026-12-01 12:23:25 UTC  CROP  P13 P13_c02.jpg scan_box=812,563,878,624 size=700x647
2026-12-01 12:24:24 UTC  APPLY  places=36 changed=12 page_sha256=598e4c5ba6c6d89dc50e55181fc0d20fc9773fce63e56cc2b969a0695c7d1762 answers_sha256=9209f0570c8b0761bc3099e6b9952ded88e4de36c7b23a6a8dea3294927ffdee unknown_commands=0
2026-12-01 12:24:42 UTC  APPLY  places=36 changed=12 page_sha256=04134f30a9193b0bc7e59b5c754b20f71ac6b4ef3bfb5ddf3e5b12e09d36e835 answers_sha256=e4f5d9a19e47f80326f4f7cc374586b373f0f6b11b53a0a476f9bcf2b5bcc3ee unknown_commands=0
2026-12-01 12:24:44 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
