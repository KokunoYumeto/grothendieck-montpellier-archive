# How the run worked: FIXA78_77_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA78_77_044

Page: cote 77, scan 44. Written by tools/done.py from out/progress.log, 2026-12-01 15:35:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:30:55 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-01 15:31:15 UTC  CROP  P01 P01_c01.jpg scan_box=294,86,381,150 size=700x515
2026-12-01 15:31:15 UTC  CROP  P02 P02_c01.jpg scan_box=453,144,755,234 size=700x209
2026-12-01 15:31:15 UTC  CROP  P02 P02_c02.jpg scan_box=755,157,889,235 size=700x407
2026-12-01 15:31:15 UTC  CROP  P03 P03_c01.jpg scan_box=743,216,843,306 size=700x630
2026-12-01 15:31:15 UTC  CROP  P04 P04_c01.jpg scan_box=483,322,833,434 size=700x224
2026-12-01 15:31:15 UTC  CROP  P06 P06_c01.jpg scan_box=609,625,924,745 size=700x267
2026-12-01 15:31:15 UTC  CROP  P06 P06_c02.jpg scan_box=871,576,1061,689 size=700x416
2026-12-01 15:31:15 UTC  CROP  P06 P06_c03.jpg scan_box=1098,562,1449,723 size=700x321
2026-12-01 15:31:29 UTC  CROP  P01 P01_c02.jpg scan_box=291,161,406,243 size=700x499
2026-12-01 15:31:29 UTC  CROP  P04 P04_c02.jpg scan_box=288,345,405,438 size=700x556
2026-12-01 15:31:29 UTC  CROP  P08 P08_c01.jpg scan_box=1111,915,1359,999 size=700x237
2026-12-01 15:31:29 UTC  CROP  P09 P09_c01.jpg scan_box=862,1012,977,1099 size=700x530
2026-12-01 15:31:29 UTC  CROP  P12 P12_c01.jpg scan_box=281,1243,528,1337 size=700x266
2026-12-01 15:31:29 UTC  CROP  P13 P13_c01.jpg scan_box=288,1335,523,1441 size=700x316
2026-12-01 15:31:29 UTC  CROP  P15 P15_c01.jpg scan_box=830,1303,1039,1430 size=700x425
2026-12-01 15:31:29 UTC  CROP  P16 P16_c01.jpg scan_box=1434,1320,1594,1397 size=700x337
2026-12-01 15:31:29 UTC  CROP  P17 P17_c01.jpg scan_box=678,1447,1042,1540 size=700x179
2026-12-01 15:31:47 UTC  CROP  P18 P18_c01.jpg scan_box=1068,1412,1314,1538 size=700x359
2026-12-01 15:31:47 UTC  CROP  P20 P20_c01.jpg scan_box=616,1652,875,1740 size=700x238
2026-12-01 15:31:47 UTC  CROP  P20 P20_c02.jpg scan_box=874,1634,1093,1738 size=700x332
2026-12-01 15:31:48 UTC  CROP  P20 P20_c03.jpg scan_box=1092,1616,1338,1733 size=700x333
2026-12-01 15:31:48 UTC  CROP  P23 P23_c01.jpg scan_box=584,2038,795,2140 size=700x338
2026-12-01 15:31:48 UTC  CROP  P23 P23_c02.jpg scan_box=804,2031,1071,2137 size=700x278
2026-12-01 15:31:48 UTC  CROP  P23 P23_c03.jpg scan_box=641,2137,880,2219 size=700x240
2026-12-01 15:31:48 UTC  CROP  P23 P23_c04.jpg scan_box=895,2132,1178,2208 size=700x188
2026-12-01 15:31:48 UTC  CROP  P23 P23_c05.jpg scan_box=1155,2098,1537,2212 size=700x209
2026-12-01 15:32:04 UTC  CROP  P24 P24_c01.jpg scan_box=507,2224,764,2308 size=700x229
2026-12-01 15:32:04 UTC  CROP  P24 P24_c02.jpg scan_box=754,2217,1108,2299 size=700x162
2026-12-01 15:32:04 UTC  CROP  P24 P24_c03.jpg scan_box=1098,2207,1357,2298 size=700x246
2026-12-01 15:32:04 UTC  CROP  P25 P25_c01.jpg scan_box=264,2290,429,2351 size=700x259
2026-12-01 15:32:04 UTC  CROP  P26 P26_c01.jpg scan_box=975,2264,1264,2338 size=700x179
2026-12-01 15:32:04 UTC  CROP  P23 P23_c06.jpg scan_box=1140,2124,1219,2188 size=700x567
2026-12-01 15:32:04 UTC  CROP  P02 P02_c03.jpg scan_box=617,147,733,237 size=700x543
2026-12-01 15:32:05 UTC  CROP  P03 P03_c02.jpg scan_box=435,227,624,299 size=700x267
2026-12-01 15:32:05 UTC  CROP  P08 P08_c02.jpg scan_box=1362,915,1657,1000 size=700x202
2026-12-01 15:32:19 UTC  CROP  P26 P26_c02.jpg scan_box=1075,2241,1207,2342 size=700x536
2026-12-01 15:32:19 UTC  CROP  P13 P13_c02.jpg scan_box=296,1358,410,1447 size=700x546
2026-12-01 15:32:19 UTC  CROP  P09 P09_c02.jpg scan_box=805,1226,947,1335 size=700x537
2026-12-01 15:32:19 UTC  CROP  P06 P06_c04.jpg scan_box=1375,542,1603,762 size=700x675 on=page.jpg
2026-12-01 15:32:19 UTC  CROP  P20 P20_c04.jpg scan_box=254,1682,352,1758 size=700x543
2026-12-01 15:32:19 UTC  CROP  P23 P23_c07.jpg scan_box=240,2126,352,2212 size=700x538
2026-12-01 15:32:19 UTC  CROP  P17 P17_c02.jpg scan_box=799,1448,1037,1524 size=700x224
2026-12-01 15:32:19 UTC  CROP  P02 P02_c04.jpg scan_box=559,162,653,231 size=700x514
2026-12-01 15:33:09 UTC  READINGS  places=18 letters=28 seen_sha256=547178fcdd6f36af90d4b230a680d1c7ec37626b5efb4b2a84dbf31a077fb8e9
2026-12-01 15:33:51 UTC  CROP  P08 P08_c03.jpg scan_box=1171,912,1384,1013 size=700x332
2026-12-01 15:33:51 UTC  CROP  P08 P08_c04.jpg scan_box=1514,912,1668,1012 size=700x455
2026-12-01 15:33:51 UTC  CROP  P08 P08_c05.jpg scan_box=465,1159,945,1246 size=700x127
2026-12-01 15:33:51 UTC  CROP  P06 P06_c05.jpg scan_box=908,585,1011,696 size=650x700
2026-12-01 15:33:51 UTC  CROP  P26 P26_c03.jpg scan_box=1150,2261,1292,2340 size=700x389
2026-12-01 15:33:51 UTC  CROP  P09 P09_c03.jpg scan_box=882,1017,958,1087 size=700x645
2026-12-01 15:33:51 UTC  CROP  P16 P16_c02.jpg scan_box=638,1461,1010,1553 size=700x173 on=G03
2026-12-01 15:35:26 UTC  APPLY  places=18 changed=3 page_sha256=5c8daf4239793090797387509fe06919c2f18f10e3e8515b1478238c82ae9dc6 answers_sha256=e96f94b94db4d58fe486337eae50f2cba4357ddac4dbe9a8d0568771f5f753c9 unknown_commands=0
2026-12-01 15:35:28 UTC  DONE  all conditions hold
2026-12-01 15:35:58 UTC  DONE  all conditions hold
```
