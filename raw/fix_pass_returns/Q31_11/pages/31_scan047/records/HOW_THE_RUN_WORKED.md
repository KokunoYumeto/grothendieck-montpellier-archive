# How the run worked: Q31_11_31_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_11_31_047

Page: cote 31, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 08:57:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 15 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 29 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:47:01 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=36
2026-12-03 08:48:51 UTC  CROP  P02 P02_c01.jpg scan_box=258,125,383,198 size=700x409
2026-12-03 08:48:51 UTC  CROP  P03 P03_c01.jpg scan_box=259,211,520,280 size=700x185
2026-12-03 08:48:52 UTC  CROP  P04 P04_c01.jpg scan_box=1403,219,1500,308 size=700x642
2026-12-03 08:48:52 UTC  CROP  P05 P05_c01.jpg scan_box=1485,221,1687,310 size=700x308
2026-12-03 08:48:52 UTC  CROP  P06 P06_c01.jpg scan_box=153,295,198,359 size=492x700
2026-12-03 08:48:52 UTC  CROP  P07 P07_c01.jpg scan_box=259,296,367,371 size=700x486
2026-12-03 08:48:52 UTC  CROP  P08 P08_c01.jpg scan_box=1037,247,1617,378 size=700x158
2026-12-03 08:48:52 UTC  CROP  P09 P09_c01.jpg scan_box=1530,372,1631,460 size=700x610
2026-12-03 08:48:53 UTC  CROP  P10 P10_c01.jpg scan_box=1617,380,1727,440 size=700x382
2026-12-03 08:48:53 UTC  CROP  P11 P11_c01.jpg scan_box=187,531,241,589 size=652x700
2026-12-03 08:48:53 UTC  CROP  P12 P12_c01.jpg scan_box=262,526,650,594 size=700x123
2026-12-03 08:48:53 UTC  CROP  P13 P13_c01.jpg scan_box=631,603,1022,668 size=700x116
2026-12-03 08:48:53 UTC  CROP  P14 P14_c01.jpg scan_box=1404,599,1604,693 size=700x329
2026-12-03 08:48:54 UTC  CROP  P15 P15_c01.jpg scan_box=636,700,774,778 size=700x396
2026-12-03 08:48:54 UTC  CROP  P16 P16_c01.jpg scan_box=267,788,475,858 size=700x236
2026-12-03 08:48:54 UTC  CROP  P17 P17_c01.jpg scan_box=554,796,641,858 size=700x499
2026-12-03 08:48:54 UTC  CROP  P18 P18_c01.jpg scan_box=1578,791,1720,885 size=700x463
2026-12-03 08:48:54 UTC  CROP  P19 P19_c01.jpg scan_box=658,913,989,1000 size=700x184
2026-12-03 08:48:54 UTC  CROP  P20 P20_c01.jpg scan_box=187,1079,540,1163 size=700x167
2026-12-03 08:48:55 UTC  CROP  P21 P21_c01.jpg scan_box=709,1039,1003,1239 size=700x476
2026-12-03 08:48:55 UTC  CROP  P22 P22_c01.jpg scan_box=533,1260,674,1339 size=700x392
2026-12-03 08:48:55 UTC  CROP  P23 P23_c01.jpg scan_box=777,1243,984,1318 size=700x254
2026-12-03 08:48:55 UTC  CROP  P24 P24_c01.jpg scan_box=304,1365,489,1440 size=700x284
2026-12-03 08:48:55 UTC  CROP  P25 P25_c01.jpg scan_box=595,1350,949,1432 size=700x162
2026-12-03 08:48:56 UTC  CROP  P26 P26_c01.jpg scan_box=423,1452,620,1521 size=700x245
2026-12-03 08:48:56 UTC  CROP  P27 P27_c01.jpg scan_box=901,1400,1219,1483 size=700x183
2026-12-03 08:48:56 UTC  CROP  P28 P28_c01.jpg scan_box=1387,1392,1466,1454 size=700x549
2026-12-03 08:48:56 UTC  CROP  P29 P29_c01.jpg scan_box=1531,1356,1706,1445 size=700x356
2026-12-03 08:48:57 UTC  CROP  P30 P30_c01.jpg scan_box=389,1513,516,1595 size=700x452
2026-12-03 08:48:57 UTC  CROP  P31 P31_c01.jpg scan_box=533,1518,656,1588 size=700x398
2026-12-03 08:48:57 UTC  CROP  P32 P32_c01.jpg scan_box=1195,1482,1336,1545 size=700x313
2026-12-03 08:48:57 UTC  CROP  P32 P32_c02.jpg scan_box=1377,1464,1542,1534 size=700x297
2026-12-03 08:48:57 UTC  CROP  P33 P33_c01.jpg scan_box=737,1787,1132,1883 size=700x170
2026-12-03 08:48:58 UTC  CROP  P34 P34_c01.jpg scan_box=1364,1824,1588,1889 size=700x203
2026-12-03 08:48:58 UTC  CROP  P35 P35_c01.jpg scan_box=744,1927,830,1995 size=700x553
2026-12-03 08:48:58 UTC  CROP  P36 P36_c01.jpg scan_box=948,2069,1157,2137 size=700x228
2026-12-03 08:48:58 UTC  CROP  P36 P36_c02.jpg scan_box=1118,2072,1256,2139 size=700x340
2026-12-03 08:48:58 UTC  CROP  P37 P37_c01.jpg scan_box=22,241,165,489 size=404x700 on=G01
2026-12-03 08:51:49 UTC  READINGS  places=36 letters=71 seen_sha256=2e607011cb11180cb52e8dad9e1ca3381c998d69ff7c51699272f6bbe4eac882
2026-12-03 08:53:09 UTC  CROP  P21 P21_c02.jpg scan_box=907,1187,993,1243 size=700x456
2026-12-03 08:53:09 UTC  CROP  P37 P37_c02.jpg scan_box=16,377,103,472 size=641x700 on=G01
2026-12-03 08:53:09 UTC  CROP  P36 P36_c03.jpg scan_box=731,2075,951,2137 size=700x197
2026-12-03 08:53:09 UTC  CROP  X01 X01_c01.jpg scan_box=1331,1919,1561,1984 size=700x198 on=G06
2026-12-03 08:53:09 UTC  CROP  X02 X02_c01.jpg scan_box=1399,1981,1693,2036 size=700x131 on=G06
2026-12-03 08:56:47 UTC  APPLY  places=36 changed=20 page_sha256=a8abb66675cb4493beb01d39747da42f2909eebb172d4a6d7d29baa7fd99d82f answers_sha256=f7ca7ffd29651cea07ef9f46fc6806980f55d0c62ec5163b9d369fadf53390c9 unknown_commands=0
2026-12-03 08:56:47 UTC  DONE  all conditions hold
2026-12-03 08:57:33 UTC  DONE  all conditions hold
```
