# How the run worked: Q46_13_46_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_13_46_034

Page: cote 46, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:50:10 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=28
2026-12-03 14:53:21 UTC  CROP  P01 P01_c01.jpg scan_box=735,267,878,336 size=700x338
2026-12-03 14:53:21 UTC  CROP  P02 P02_c01.jpg scan_box=483,325,946,410 size=700x129
2026-12-03 14:53:21 UTC  CROP  P03 P03_c01.jpg scan_box=1088,302,1528,388 size=700x137
2026-12-03 14:53:22 UTC  CROP  P06 P06_c01.jpg scan_box=1437,394,1665,524 size=700x399
2026-12-03 14:53:22 UTC  CROP  P07 P07_c01.jpg scan_box=739,587,991,656 size=700x192
2026-12-03 14:53:22 UTC  CROP  P08 P08_c01.jpg scan_box=1191,545,1292,611 size=700x457
2026-12-03 14:53:22 UTC  CROP  P09 P09_c01.jpg scan_box=363,831,661,894 size=700x148
2026-12-03 14:53:22 UTC  CROP  P10 P10_c01.jpg scan_box=771,762,1078,859 size=700x221
2026-12-03 14:53:23 UTC  CROP  P12 P12_c01.jpg scan_box=1382,824,1662,963 size=700x348
2026-12-03 14:53:23 UTC  CROP  P13 P13_c01.jpg scan_box=493,1063,790,1155 size=700x217
2026-12-03 14:53:23 UTC  CROP  P14 P14_c01.jpg scan_box=916,1037,1209,1147 size=700x263
2026-12-03 14:53:23 UTC  CROP  P15 P15_c01.jpg scan_box=1262,1141,1368,1212 size=700x469
2026-12-03 14:53:24 UTC  CROP  P16 P16_c01.jpg scan_box=1051,1199,1404,1305 size=700x210
2026-12-03 14:53:24 UTC  CROP  P17 P17_c01.jpg scan_box=846,1293,1258,1387 size=700x160
2026-12-03 14:53:24 UTC  CROP  P18 P18_c01.jpg scan_box=884,1383,1149,1433 size=700x132
2026-12-03 14:53:24 UTC  CROP  P19 P19_c01.jpg scan_box=1183,1351,1462,1432 size=700x203
2026-12-03 14:53:24 UTC  CROP  P20 P20_c01.jpg scan_box=877,1483,1146,1698 size=700x559
2026-12-03 14:53:25 UTC  CROP  P21 P21_c01.jpg scan_box=286,1640,662,1792 size=700x283
2026-12-03 14:53:25 UTC  CROP  P22 P22_c01.jpg scan_box=710,1694,1062,1800 size=700x211
2026-12-03 14:53:25 UTC  CROP  P24 P24_c01.jpg scan_box=1449,1690,1677,1781 size=700x279
2026-12-03 14:53:25 UTC  CROP  P25 P25_c01.jpg scan_box=724,1811,1089,1934 size=700x236
2026-12-03 14:53:26 UTC  CROP  P26 P26_c01.jpg scan_box=1256,1887,1358,1944 size=700x391
2026-12-03 14:53:26 UTC  CROP  P28 P28_c01.jpg scan_box=934,2041,1213,2116 size=700x188
2026-12-03 14:53:26 UTC  CROP  P30 P30_c01.jpg scan_box=439,1327,840,1557 size=700x401
2026-12-03 14:53:26 UTC  CROP  P31 P31_c01.jpg scan_box=1397,1503,1673,1686 size=700x464
2026-12-03 14:56:31 UTC  READINGS  places=26 letters=52 seen_sha256=09c367c006e9147f7ae9155a89a9b7bb0550668acc37b7eb81d40b61eb097a57
2026-12-03 15:06:51 UTC  CROP  P02 P02_c02.jpg scan_box=629,328,794,398 size=700x297
2026-12-03 15:06:52 UTC  CROP  P03 P03_c02.jpg scan_box=1356,301,1517,379 size=700x339
2026-12-03 15:06:52 UTC  CROP  P06 P06_c02.jpg scan_box=1531,395,1650,448 size=700x312
2026-12-03 15:06:52 UTC  CROP  P19 P19_c02.jpg scan_box=1371,1355,1457,1400 size=700x366
2026-12-03 15:06:52 UTC  CROP  P30 P30_c02.jpg scan_box=279,1638,654,1795 size=700x293 on=G04
2026-12-03 15:06:52 UTC  CROP  P31 P31_c02.jpg scan_box=1441,1689,1674,1781 size=700x276 on=G05
2026-12-03 15:06:53 UTC  CROP  X01 X01_c01.jpg scan_box=317,2059,461,2131 size=700x350 on=G05
2026-12-03 15:06:53 UTC  CROP  X02 X02_c01.jpg scan_box=664,1404,798,1472 size=700x355 on=G03
2026-12-03 15:20:53 UTC  APPLY  places=26 changed=12 page_sha256=74bd5d1eab59e26f703d7af27c8a3c6fd4f7b5e6ea696d32d308b3c5d71f166e answers_sha256=699ee89eb50095555c3f6c3fec6ca5fc2259916863c5b88c2761bca541ce895e unknown_commands=0
2026-12-03 15:20:53 UTC  DONE  all conditions hold
2026-12-03 15:22:26 UTC  DONE  all conditions hold
```
