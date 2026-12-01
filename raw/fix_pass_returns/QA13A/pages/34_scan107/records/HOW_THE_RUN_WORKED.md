# How the run worked: QA13A_34_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_107

Page: cote 34, scan 107. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 12:29:25 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=28
2026-12-01 12:29:46 UTC  CROP  P01 P01_c01.jpg scan_box=222,50,945,111 size=700x59
2026-12-01 12:29:47 UTC  CROP  P02 P02_c01.jpg scan_box=280,198,590,274 size=700x172
2026-12-01 12:29:47 UTC  CROP  P03 P03_c01.jpg scan_box=222,278,316,356 size=700x581
2026-12-01 12:29:47 UTC  CROP  P04 P04_c01.jpg scan_box=1045,252,1225,344 size=700x358
2026-12-01 12:29:47 UTC  CROP  P06 P06_c01.jpg scan_box=494,548,706,617 size=700x228
2026-12-01 12:29:47 UTC  CROP  P07 P07_c01.jpg scan_box=931,735,1136,815 size=700x273
2026-12-01 12:29:47 UTC  CROP  P08 P08_c01.jpg scan_box=1181,705,1400,779 size=700x237
2026-12-01 12:29:47 UTC  CROP  P11 P11_c01.jpg scan_box=793,934,872,1001 size=700x594
2026-12-01 12:29:47 UTC  CROP  P12 P12_c01.jpg scan_box=1240,925,1383,1001 size=700x372
2026-12-01 12:30:05 UTC  CROP  P13 P13_c01.jpg scan_box=1323,1004,1592,1116 size=700x291
2026-12-01 12:30:05 UTC  CROP  P14 P14_c01.jpg scan_box=589,1097,913,1211 size=700x246
2026-12-01 12:30:05 UTC  CROP  P18 P18_c01.jpg scan_box=1296,1217,1663,1293 size=700x145
2026-12-01 12:30:06 UTC  CROP  P19 P19_c01.jpg scan_box=441,1337,1342,1401 size=700x50
2026-12-01 12:30:06 UTC  CROP  P20 P20_c01.jpg scan_box=635,1393,920,1498 size=700x258
2026-12-01 12:30:06 UTC  CROP  P20 P20_c02.jpg scan_box=965,1365,1376,1511 size=700x249
2026-12-01 12:30:06 UTC  CROP  P20 P20_c03.jpg scan_box=1380,1364,1659,1491 size=700x319
2026-12-01 12:30:06 UTC  CROP  P24 P24_c01.jpg scan_box=598,1597,946,1720 size=700x247
2026-12-01 12:30:06 UTC  CROP  P24 P24_c02.jpg scan_box=956,1587,1419,1718 size=700x198
2026-12-01 12:30:17 UTC  CROP  P26 P26_c01.jpg scan_box=617,1873,947,1965 size=700x195
2026-12-01 12:30:18 UTC  CROP  P26 P26_c02.jpg scan_box=944,1869,1182,1982 size=700x332
2026-12-01 12:30:18 UTC  CROP  P26 P26_c03.jpg scan_box=1188,1814,1563,1966 size=700x284
2026-12-01 12:30:18 UTC  CROP  P26 P26_c04.jpg scan_box=915,1967,1171,2071 size=700x284
2026-12-01 12:30:18 UTC  CROP  P26 P26_c05.jpg scan_box=1204,1964,1615,2072 size=700x184
2026-12-01 12:30:18 UTC  CROP  P27 P27_c01.jpg scan_box=295,2014,739,2121 size=700x169
2026-12-01 12:30:18 UTC  CROP  P28 P28_c01.jpg scan_box=773,2052,1395,2133 size=700x91
2026-12-01 12:30:18 UTC  CROP  P29 P29_c01.jpg scan_box=36,1515,346,1852 size=644x700 on=G05
2026-12-01 12:30:18 UTC  CROP  P30 P30_c01.jpg scan_box=21,1976,218,2093 size=700x416 on=G05
2026-12-01 12:30:32 UTC  CROP  P17 P17_c01.jpg scan_box=1025,1181,1255,1265 size=700x256
2026-12-01 12:30:32 UTC  CROP  P21 P21_c01.jpg scan_box=455,1489,875,1586 size=700x162
2026-12-01 12:30:32 UTC  CROP  P22 P22_c01.jpg scan_box=877,1479,1210,1587 size=700x227
2026-12-01 12:30:32 UTC  CROP  P23 P23_c01.jpg scan_box=252,1575,484,1633 size=700x175
2026-12-01 12:30:32 UTC  CROP  P25 P25_c01.jpg scan_box=704,1703,1135,1788 size=700x138
2026-12-01 12:30:33 UTC  CROP  P28 P28_c02.jpg scan_box=1022,2059,1208,2134 size=700x282
2026-12-01 12:30:43 UTC  CROP  P23 P23_c02.jpg scan_box=261,1585,471,1657 size=700x240 on=G05
2026-12-01 12:30:43 UTC  CROP  P09 P09_c01.jpg scan_box=266,848,701,916 size=700x109
2026-12-01 12:30:44 UTC  CROP  P10 P10_c01.jpg scan_box=347,952,413,1007 size=700x583
2026-12-01 12:30:44 UTC  CROP  P05 P05_c01.jpg scan_box=353,384,1102,452 size=700x64
2026-12-01 12:30:44 UTC  CROP  P03 P03_c02.jpg scan_box=1196,1227,1291,1287 size=700x442 on=G03
2026-12-01 12:31:20 UTC  READINGS  places=30 letters=52 seen_sha256=9b37df2f73f779441a42b8dfe49cd846a3667e94a8e4ad45edfbf11bfb96b2aa
2026-12-01 12:31:33 UTC  CROP  P29 P29_c02.jpg scan_box=1262,1734,1473,1859 size=700x415 on=G05
2026-12-01 12:31:33 UTC  CROP  P30 P30_c02.jpg scan_box=174,1979,218,2055 size=405x700 on=G05
2026-12-01 12:31:34 UTC  CROP  P20 P20_c04.jpg scan_box=236,1439,407,1526 size=700x356
2026-12-01 12:31:34 UTC  CROP  P24 P24_c03.jpg scan_box=263,1654,465,1738 size=700x291
2026-12-01 12:31:34 UTC  CROP  P09 P09_c02.jpg scan_box=603,858,688,918 size=700x494
2026-12-01 12:32:29 UTC  APPLY  places=30 changed=16 page_sha256=b6b0fcc01792b2b0555584643ebc44c637ef69e251176c54914780129a38c094 answers_sha256=9d459193493081ee45eb4c4cf98eb906fb4ccad3d17c7741efbeca6217b6189c unknown_commands=0
2026-12-01 12:32:46 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:48:42 UTC  CROP  P26 P26_c06.jpg scan_box=1115,1929,1200,1986 size=700x469
2026-12-01 12:48:42 UTC  CROP  P26 P26_c07.jpg scan_box=1345,2021,1427,2078 size=700x487
2026-12-01 12:49:53 UTC  APPLY  places=30 changed=18 page_sha256=89efbfc3ec969282353838cfd425f4280b5f09432e65d646a54d6fb8ce4797df answers_sha256=9c390ea1f909a2e8fac7e59fd15721276154c5d81897167ad59f9feedb4f83e2 unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
