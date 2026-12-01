# How the run worked: FIXS10_34_067

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS10_34_067

Page: cote 34, scan 67. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 7 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:39:47 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=0
2026-12-01 10:41:19 UTC  CROP  P01 P01_c01.jpg scan_box=247,80,857,213 size=700x153 on=page.jpg
2026-12-01 10:41:20 UTC  CROP  P01 P01_c02.jpg scan_box=822,83,1650,210 size=700x107 on=page.jpg
2026-12-01 10:41:21 UTC  CROP  P01 P01_c03.jpg scan_box=304,144,884,339 size=700x235 on=page.jpg
2026-12-01 10:41:22 UTC  CROP  P01 P01_c04.jpg scan_box=845,152,1562,339 size=700x183 on=page.jpg
2026-12-01 10:41:23 UTC  CROP  P01 P01_c05.jpg scan_box=285,297,930,427 size=700x141 on=page.jpg
2026-12-01 10:41:26 UTC  CROP  P01 P01_c06.jpg scan_box=906,274,1581,423 size=700x155 on=page.jpg
2026-12-01 10:41:28 UTC  CROP  P02 P02_c01.jpg scan_box=318,512,506,582 size=700x261
2026-12-01 10:41:29 UTC  CROP  P03 P03_c01.jpg scan_box=1347,523,1664,588 size=700x144
2026-12-01 10:41:32 UTC  CROP  P04 P04_c01.jpg scan_box=414,568,954,620 size=700x67
2026-12-01 10:41:36 UTC  CROP  P04 P04_c02.jpg scan_box=968,562,1351,623 size=700x111
2026-12-01 10:41:37 UTC  CROP  P04 P04_c03.jpg scan_box=1337,572,1666,640 size=700x145
2026-12-01 10:41:37 UTC  CROP  P05 P05_c01.jpg scan_box=1095,692,1181,747 size=700x448 on=G02
2026-12-01 10:41:38 UTC  CROP  P06 P06_c01.jpg scan_box=1188,673,1540,743 size=700x139 on=G02
2026-12-01 10:41:39 UTC  CROP  P06 P06_c02.jpg scan_box=1401,676,1453,738 size=587x700 on=G02
2026-12-01 10:41:39 UTC  CROP  P07 P07_c01.jpg scan_box=456,779,734,876 size=700x244
2026-12-01 10:41:40 UTC  CROP  P07 P07_c02.jpg scan_box=737,783,874,880 size=700x496
2026-12-01 10:41:40 UTC  CROP  P08 P08_c01.jpg scan_box=1034,757,1218,859 size=700x388
2026-12-01 10:41:41 UTC  CROP  P09 P09_c01.jpg scan_box=336,882,1020,989 size=700x110
2026-12-01 10:41:42 UTC  CROP  P10 P10_c01.jpg scan_box=505,934,846,1008 size=700x152
2026-12-01 10:41:43 UTC  CROP  P10 P10_c02.jpg scan_box=879,920,1557,1010 size=700x93
2026-12-01 10:41:43 UTC  CROP  P11 P11_c01.jpg scan_box=470,1075,923,1158 size=700x128
2026-12-01 10:41:44 UTC  CROP  P12 P12_c01.jpg scan_box=981,1174,1421,1254 size=700x127
2026-12-01 10:41:44 UTC  CROP  P13 P13_c01.jpg scan_box=1440,1165,1623,1241 size=700x291
2026-12-01 10:41:45 UTC  CROP  P14 P14_c01.jpg scan_box=258,1207,785,1357 size=700x199
2026-12-01 10:41:46 UTC  CROP  P14 P14_c02.jpg scan_box=1560,1165,1666,1273 size=687x700
2026-12-01 10:41:46 UTC  CROP  P15 P15_c01.jpg scan_box=565,1298,787,1364 size=700x208
2026-12-01 10:41:47 UTC  CROP  P16 P16_c01.jpg scan_box=827,1280,935,1335 size=700x356
2026-12-01 10:41:47 UTC  CROP  P17 P17_c01.jpg scan_box=944,1274,1461,1347 size=700x99
2026-12-01 10:41:48 UTC  CROP  P18 P18_c01.jpg scan_box=340,1368,418,1449 size=674x700
2026-12-01 10:41:48 UTC  CROP  P19 P19_c01.jpg scan_box=413,1355,605,1453 size=700x357
2026-12-01 10:41:49 UTC  CROP  P20 P20_c01.jpg scan_box=1376,1038,1594,1148 size=700x353 on=G03
2026-12-01 10:41:50 UTC  CROP  P20 P20_c02.jpg scan_box=368,1521,785,1630 size=700x183
2026-12-01 10:41:50 UTC  CROP  P20 P20_c03.jpg scan_box=745,1496,1176,1607 size=700x180
2026-12-01 10:41:51 UTC  CROP  P21 P21_c01.jpg scan_box=937,1616,1008,1674 size=700x572
2026-12-01 10:41:51 UTC  CROP  P22 P22_c01.jpg scan_box=358,1707,489,1782 size=700x401
2026-12-01 10:41:52 UTC  CROP  P23 P23_c01.jpg scan_box=1092,1687,1256,1754 size=700x286
2026-12-01 10:41:52 UTC  CROP  P24 P24_c01.jpg scan_box=1525,1690,1645,1773 size=700x484
2026-12-01 10:41:52 UTC  CROP  P25 P25_c01.jpg scan_box=364,1945,464,2026 size=700x567
2026-12-01 10:41:53 UTC  CROP  P26 P26_c01.jpg scan_box=483,1969,556,2012 size=700x412
2026-12-01 10:41:54 UTC  CROP  P27 P27_c01.jpg scan_box=1308,1902,1557,2000 size=700x276
2026-12-01 10:41:54 UTC  CROP  P28 P28_c01.jpg scan_box=476,2011,586,2087 size=700x484
2026-12-01 10:41:55 UTC  CROP  P29 P29_c01.jpg scan_box=801,2008,1002,2083 size=700x261
2026-12-01 10:41:55 UTC  CROP  P30 P30_c01.jpg scan_box=38,907,373,1254 size=676x700 on=page.jpg
2026-12-01 10:43:18 UTC  CROP  P01 P01_c07.jpg scan_box=1089,182,1299,263 size=700x270 on=page.jpg
2026-12-01 10:43:20 UTC  CROP  P01 P01_c08.jpg scan_box=457,316,812,412 size=700x189 on=page.jpg
2026-12-01 10:43:20 UTC  CROP  P12 P12_c02.jpg scan_box=1027,1177,1163,1254 size=700x396
2026-12-01 10:43:21 UTC  CROP  P16 P16_c02.jpg scan_box=804,1277,949,1333 size=700x270
2026-12-01 10:43:21 UTC  CROP  P20 P20_c04.jpg scan_box=1334,1400,1647,1509 size=700x244 on=G03
2026-12-01 10:43:21 UTC  CROP  P24 P24_c02.jpg scan_box=1502,1690,1650,1775 size=700x402
2026-12-01 10:43:21 UTC  CROP  P30 P30_c02.jpg scan_box=38,872,389,1151 size=700x556 on=page.jpg
2026-12-01 10:43:22 UTC  CROP  P30 P30_c03.jpg scan_box=15,1025,293,1338 size=622x700 on=page.jpg
2026-12-01 10:43:56 UTC  READINGS  places=30 letters=54 seen_sha256=e11031e463da4ce313a48a94dfc332afd23e993856b2b7ab329d4fbd96964787
2026-12-01 10:45:11 UTC  CROP  P07 P07_c03.jpg scan_box=808,787,861,862 size=495x700
2026-12-01 10:45:11 UTC  CROP  P09 P09_c02.jpg scan_box=548,884,895,954 size=700x141
2026-12-01 10:45:12 UTC  CROP  P14 P14_c03.jpg scan_box=585,1231,677,1296 size=700x495
2026-12-01 10:45:14 UTC  CROP  P20 P20_c05.jpg scan_box=1369,1366,1500,1446 size=700x427 on=G03
2026-12-01 10:45:16 UTC  CROP  P23 P23_c02.jpg scan_box=1091,1694,1139,1755 size=551x700
2026-12-01 10:46:34 UTC  APPLY  places=30 changed=12 page_sha256=32886498d45bba41f6a630aded692a463ddf7273a04029ff666c52f6952c4b30 answers_sha256=3b6c958d840daeddf26163286991fe0aa17f0962f8c841eb09445d988a957be2 unknown_commands=0
2026-12-01 10:46:46 UTC  DONE  all conditions hold
2026-12-01 15:21:29 UTC  DONE  all conditions hold
```
