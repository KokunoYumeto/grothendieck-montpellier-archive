# How the run worked: FIXA87_77_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_138

Page: cote 77, scan 138. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:53:09 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=0
2026-12-01 10:53:28 UTC  CROP  P02 P02_c01.jpg scan_box=1154,67,1316,159 size=700x398
2026-12-01 10:53:28 UTC  CROP  P04 P04_c01.jpg scan_box=793,259,1007,340 size=700x265
2026-12-01 10:53:28 UTC  CROP  P04 P04_c02.jpg scan_box=1251,257,1520,346 size=700x232
2026-12-01 10:53:28 UTC  CROP  P06 P06_c01.jpg scan_box=662,317,1055,405 size=700x157
2026-12-01 10:53:29 UTC  CROP  P06 P06_c02.jpg scan_box=1081,335,1662,436 size=700x122
2026-12-01 10:53:29 UTC  CROP  P07 P07_c01.jpg scan_box=763,418,863,472 size=700x378
2026-12-01 10:53:36 UTC  CROP  P08 P08_c01.jpg scan_box=338,465,926,560 size=700x113
2026-12-01 10:53:36 UTC  CROP  P08 P08_c02.jpg scan_box=907,458,1547,561 size=700x113
2026-12-01 10:53:36 UTC  CROP  P08 P08_c03.jpg scan_box=264,543,843,673 size=700x157
2026-12-01 10:53:36 UTC  CROP  P08 P08_c04.jpg scan_box=812,559,1491,659 size=700x103
2026-12-01 10:53:36 UTC  CROP  P09 P09_c01.jpg scan_box=668,647,925,752 size=700x286 on=page.jpg
2026-12-01 10:53:37 UTC  CROP  P10 P10_c01.jpg scan_box=296,751,1373,860 size=700x71 on=page.jpg
2026-12-01 10:53:44 UTC  CROP  P11 P11_c01.jpg scan_box=605,865,1049,953 size=700x139
2026-12-01 10:53:44 UTC  CROP  P11 P11_c02.jpg scan_box=1104,840,1415,925 size=700x191
2026-12-01 10:53:44 UTC  CROP  P12 P12_c01.jpg scan_box=1057,926,1142,996 size=700x576
2026-12-01 10:53:44 UTC  CROP  P13 P13_c01.jpg scan_box=316,982,436,1035 size=700x309
2026-12-01 10:53:44 UTC  CROP  P14 P14_c01.jpg scan_box=966,976,1255,1062 size=700x208
2026-12-01 10:53:45 UTC  CROP  P14 P14_c02.jpg scan_box=1242,990,1616,1059 size=700x129
2026-12-01 10:53:51 UTC  CROP  P13 P13_c02.jpg scan_box=1473,967,1647,1029 size=700x249
2026-12-01 10:53:52 UTC  CROP  P15 P15_c01.jpg scan_box=1067,1056,1170,1123 size=700x455
2026-12-01 10:53:52 UTC  CROP  P16 P16_c01.jpg scan_box=314,1106,725,1190 size=700x143
2026-12-01 10:53:52 UTC  CROP  P17 P17_c01.jpg scan_box=1072,1172,1164,1239 size=700x510 on=G02
2026-12-01 10:53:52 UTC  CROP  P18 P18_c01.jpg scan_box=743,1259,884,1361 size=700x506
2026-12-01 10:53:52 UTC  CROP  P19 P19_c01.jpg scan_box=460,1374,665,1485 size=700x379
2026-12-01 10:54:00 UTC  CROP  P20 P20_c01.jpg scan_box=513,1506,841,1603 size=700x207 on=G03
2026-12-01 10:54:00 UTC  CROP  P21 P21_c01.jpg scan_box=1156,1441,1478,1548 size=700x233 on=G03
2026-12-01 10:54:00 UTC  CROP  P21 P21_c02.jpg scan_box=1484,1434,1612,1526 size=700x503 on=G03
2026-12-01 10:54:00 UTC  CROP  P22 P22_c01.jpg scan_box=1318,1713,1472,1797 size=700x382
2026-12-01 10:54:01 UTC  CROP  P26 P26_c01.jpg scan_box=734,2125,866,2213 size=700x467
2026-12-01 10:54:01 UTC  CROP  P28 P28_c01.jpg scan_box=1517,2134,1570,2182 size=700x634
2026-12-01 10:54:13 UTC  CROP  P08 P08_c05.jpg scan_box=551,465,937,516 size=700x92
2026-12-01 10:54:13 UTC  CROP  P08 P08_c06.jpg scan_box=935,462,1471,516 size=700x71
2026-12-01 10:54:13 UTC  CROP  P24 P24_c01.jpg scan_box=882,2031,1181,2105 size=700x173
2026-12-01 10:54:14 UTC  CROP  P25 P25_c01.jpg scan_box=1183,2017,1289,2072 size=700x363
2026-12-01 10:54:14 UTC  CROP  P29 P29_c01.jpg scan_box=1032,2202,1111,2251 size=700x434
2026-12-01 10:54:14 UTC  CROP  P30 P30_c01.jpg scan_box=534,2290,821,2339 size=700x120
2026-12-01 10:54:50 UTC  READINGS  places=30 letters=51 seen_sha256=8abe988c5402181a6f770ed79b447c48137a110cb4c18e4cfafc80d3240a2435
2026-12-01 10:55:07 UTC  CROP  P21 P21_c03.jpg scan_box=1149,1463,1302,1526 size=700x288 on=G03
2026-12-01 10:55:07 UTC  CROP  P04 P04_c03.jpg scan_box=1141,265,1226,315 size=700x412
2026-12-01 10:55:07 UTC  CROP  P06 P06_c03.jpg scan_box=1058,349,1321,431 size=700x218
2026-12-01 10:55:07 UTC  CROP  P06 P06_c04.jpg scan_box=1312,347,1666,420 size=700x144
2026-12-01 10:55:08 UTC  CROP  P24 P24_c02.jpg scan_box=878,2073,1002,2105 size=700x181
2026-12-01 10:55:08 UTC  CROP  P14 P14_c03.jpg scan_box=942,978,1160,1074 size=700x308
2026-12-01 10:55:52 UTC  APPLY  places=30 changed=7 page_sha256=d2414149e1f5879f365e6b984bd1282dec0eff5bf07b1ab47459fffe06d63783 answers_sha256=b8776bf3bca0edc5b81e575f52d34229f7ed01d4444c47acdc1e960de432854d unknown_commands=0
2026-12-01 10:56:07 UTC  APPLY  places=30 changed=7 page_sha256=d5da43dd7a01cb690ccde1accfe1bc9cc7839973f518c0fd7158ae0b1158cb58 answers_sha256=66419d58b2585ef8653dc0e38eea132f299c665e25f54fef2a4c50e3ce1db339 unknown_commands=0
2026-12-01 10:56:08 UTC  DONE  all conditions hold
2026-12-01 11:19:25 UTC  DONE  all conditions hold
```
