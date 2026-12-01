# How the run worked: FIXA17_43_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA17_43_208

Page: cote 43, scan 208. Written by tools/done.py from out/progress.log, 2026-12-01 10:53:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 57 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:43:54 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=0
2026-12-01 10:44:33 UTC  CROP  P01 P01_c01.jpg scan_box=468,86,665,173 size=700x309 on=page.jpg
2026-12-01 10:44:34 UTC  CROP  P01 P01_c02.jpg scan_box=633,78,791,181 size=700x456 on=page.jpg
2026-12-01 10:44:34 UTC  CROP  P01 P01_c03.jpg scan_box=727,82,873,185 size=700x494 on=page.jpg
2026-12-01 10:44:34 UTC  CROP  P01 P01_c04.jpg scan_box=798,70,912,181 size=700x682 on=page.jpg
2026-12-01 10:44:34 UTC  CROP  P01 P01_c05.jpg scan_box=873,66,1054,181 size=700x445 on=page.jpg
2026-12-01 10:44:34 UTC  CROP  P02 P02_c01.jpg scan_box=245,275,465,355 size=700x255
2026-12-01 10:44:34 UTC  CROP  P02 P02_c02.jpg scan_box=486,269,689,352 size=700x286
2026-12-01 10:44:34 UTC  CROP  P03 P03_c01.jpg scan_box=887,232,985,329 size=700x693
2026-12-01 10:44:34 UTC  CROP  P04 P04_c01.jpg scan_box=1106,344,1237,439 size=700x508
2026-12-01 10:44:34 UTC  CROP  P04 P04_c02.jpg scan_box=1215,346,1389,450 size=700x418
2026-12-01 10:44:34 UTC  CROP  P04 P04_c03.jpg scan_box=1382,332,1637,429 size=700x266
2026-12-01 10:44:34 UTC  CROP  P05 P05_c01.jpg scan_box=1047,430,1248,505 size=700x261
2026-12-01 10:44:34 UTC  CROP  P06 P06_c01.jpg scan_box=1454,433,1535,523 size=630x700
2026-12-01 10:44:35 UTC  CROP  P07 P07_c01.jpg scan_box=1527,424,1709,509 size=700x327
2026-12-01 10:44:35 UTC  CROP  P08 P08_c01.jpg scan_box=413,501,508,591 size=700x663
2026-12-01 10:44:35 UTC  CROP  P09 P09_c01.jpg scan_box=1553,524,1693,599 size=700x375
2026-12-01 10:44:35 UTC  CROP  P10 P10_c01.jpg scan_box=533,621,733,708 size=700x304
2026-12-01 10:44:35 UTC  CROP  P10 P10_c02.jpg scan_box=691,609,864,715 size=700x429
2026-12-01 10:44:35 UTC  CROP  P10 P10_c03.jpg scan_box=1068,612,1383,704 size=700x204
2026-12-01 10:44:35 UTC  CROP  P10 P10_c04.jpg scan_box=1504,611,1726,707 size=700x303
2026-12-01 10:44:35 UTC  CROP  P11 P11_c01.jpg scan_box=1278,695,1471,790 size=700x345 on=page.jpg
2026-12-01 10:44:35 UTC  CROP  P11 P11_c02.jpg scan_box=1431,687,1601,778 size=700x375 on=page.jpg
2026-12-01 10:44:35 UTC  CROP  P12 P12_c01.jpg scan_box=298,802,388,867 size=700x506
2026-12-01 10:44:35 UTC  CROP  P12 P12_c02.jpg scan_box=539,790,703,893 size=700x440
2026-12-01 10:44:35 UTC  CROP  P13 P13_c01.jpg scan_box=785,785,901,881 size=700x579
2026-12-01 10:44:36 UTC  CROP  P13 P13_c02.jpg scan_box=883,772,1028,861 size=700x430
2026-12-01 10:44:36 UTC  CROP  P14 P14_c01.jpg scan_box=558,879,680,994 size=700x660 on=page.jpg
2026-12-01 10:44:36 UTC  CROP  P14 P14_c02.jpg scan_box=688,879,810,1017 size=619x700 on=page.jpg
2026-12-01 10:44:36 UTC  CROP  P14 P14_c03.jpg scan_box=798,875,909,1002 size=612x700 on=page.jpg
2026-12-01 10:44:36 UTC  CROP  P14 P14_c04.jpg scan_box=865,836,1030,986 size=700x636 on=page.jpg
2026-12-01 10:44:36 UTC  CROP  P15 P15_c01.jpg scan_box=623,1119,824,1197 size=700x272
2026-12-01 10:44:36 UTC  CROP  P15 P15_c02.jpg scan_box=839,1108,1006,1182 size=700x310
2026-12-01 10:44:36 UTC  CROP  P15 P15_c03.jpg scan_box=1024,1098,1188,1186 size=700x376
2026-12-01 10:44:36 UTC  CROP  P15 P15_c04.jpg scan_box=1175,1088,1314,1181 size=700x468
2026-12-01 10:44:36 UTC  CROP  P15 P15_c05.jpg scan_box=1358,1094,1479,1202 size=700x625
2026-12-01 10:44:36 UTC  CROP  P15 P15_c06.jpg scan_box=1485,1094,1563,1190 size=569x700
2026-12-01 10:44:36 UTC  CROP  P15 P15_c07.jpg scan_box=1542,1081,1673,1177 size=700x513
2026-12-01 10:44:37 UTC  CROP  P16 P16_c01.jpg scan_box=695,1238,834,1331 size=700x468
2026-12-01 10:44:37 UTC  CROP  P16 P16_c02.jpg scan_box=819,1237,936,1333 size=700x574
2026-12-01 10:44:37 UTC  CROP  P17 P17_c01.jpg scan_box=266,1351,373,1437 size=700x563
2026-12-01 10:44:37 UTC  CROP  P18 P18_c01.jpg scan_box=751,1467,814,1553 size=513x700
2026-12-01 10:44:37 UTC  CROP  P18 P18_c02.jpg scan_box=799,1455,909,1552 size=700x617
2026-12-01 10:44:37 UTC  CROP  P19 P19_c01.jpg scan_box=960,1471,1185,1549 size=700x243
2026-12-01 10:44:37 UTC  CROP  P19 P19_c02.jpg scan_box=1179,1469,1497,1555 size=700x189
2026-12-01 10:48:04 UTC  CROP  P02 P02_c03.jpg scan_box=245,284,365,336 size=700x303
2026-12-01 10:48:04 UTC  CROP  P02 P02_c04.jpg scan_box=364,284,461,335 size=700x368
2026-12-01 10:48:04 UTC  CROP  P04 P04_c04.jpg scan_box=1447,353,1620,416 size=700x255
2026-12-01 10:48:04 UTC  CROP  P06 P06_c02.jpg scan_box=1463,444,1530,520 size=617x700
2026-12-01 10:48:05 UTC  CROP  P06 P06_c03.jpg scan_box=948,544,1027,599 size=700x487
2026-12-01 10:48:05 UTC  CROP  P06 P06_c04.jpg scan_box=1240,357,1283,421 size=470x700
2026-12-01 10:48:05 UTC  CROP  P17 P17_c02.jpg scan_box=307,1357,347,1383 size=700x455
2026-12-01 10:48:05 UTC  CROP  P19 P19_c03.jpg scan_box=970,1486,1081,1552 size=700x416
2026-12-01 10:48:05 UTC  CROP  P19 P19_c04.jpg scan_box=1064,1473,1175,1549 size=700x479
2026-12-01 10:49:02 UTC  CROP  P01 P01_c06.jpg scan_box=491,58,1050,192 size=700x168 on=page.jpg
2026-12-01 10:49:02 UTC  CROP  P11 P11_c03.jpg scan_box=1419,679,1577,782 size=700x456 on=page.jpg
2026-12-01 10:49:02 UTC  CROP  P12 P12_c03.jpg scan_box=297,798,680,889 size=700x166
2026-12-01 10:49:02 UTC  CROP  P17 P17_c03.jpg scan_box=306,1349,345,1401 size=525x700
2026-12-01 10:49:32 UTC  READINGS  places=19 letters=30 seen_sha256=15880017504dc80ac5eac59aa680fa86307d4ffa075cce5af8d12f4561fbc32e
2026-12-01 10:52:07 UTC  APPLY  places=19 changed=9 page_sha256=923a483f2faea48e934c5e85a05e91db9b363ec2ffec1a31060109f927118ace answers_sha256=0ddc1ebb61072139ab7bf332761064b34101550efc86b19113bc7e6601f828d9 unknown_commands=0
2026-12-01 10:52:46 UTC  APPLY  places=19 changed=9 page_sha256=923a483f2faea48e934c5e85a05e91db9b363ec2ffec1a31060109f927118ace answers_sha256=d77975e09800355c61143c9376aab8984ff327c8123fc5e4eff38a34e7de19e8 unknown_commands=0
2026-12-01 10:53:27 UTC  DONE  all conditions hold
2026-12-01 10:53:34 UTC  DONE  all conditions hold
```
