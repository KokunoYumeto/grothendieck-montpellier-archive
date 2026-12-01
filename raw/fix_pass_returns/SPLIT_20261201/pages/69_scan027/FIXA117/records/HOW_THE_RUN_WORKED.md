# How the run worked: FIXA117_69_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_027

Page: cote 69, scan 27. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 4 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:09:11 UTC  PLACES  places=41 pictures=7 his=0 placed_by_map=37
2026-12-01 15:09:36 UTC  CROP  P01 P01_c01.jpg scan_box=323,43,486,129 size=700x369
2026-12-01 15:09:36 UTC  CROP  P02 P02_c01.jpg scan_box=580,41,1115,164 size=700x161
2026-12-01 15:09:36 UTC  CROP  P04 P04_c01.jpg scan_box=858,118,1108,185 size=700x188
2026-12-01 15:09:36 UTC  CROP  P03 P03_c01.jpg scan_box=1299,57,1370,124 size=700x661
2026-12-01 15:09:36 UTC  CROP  P06 P06_c01.jpg scan_box=923,170,1384,236 size=700x100
2026-12-01 15:09:36 UTC  CROP  P07 P07_c01.jpg scan_box=1068,242,1370,326 size=700x195
2026-12-01 15:09:36 UTC  CROP  P08 P08_c01.jpg scan_box=332,327,581,404 size=700x216
2026-12-01 15:09:36 UTC  CROP  P09 P09_c01.jpg scan_box=1001,323,1455,448 size=700x193
2026-12-01 15:09:36 UTC  CROP  P10 P10_c01.jpg scan_box=427,427,506,515 size=628x700 on=G02
2026-12-01 15:09:36 UTC  CROP  P11 P11_c01.jpg scan_box=1009,435,1077,512 size=618x700 on=G02
2026-12-01 15:09:36 UTC  CROP  P13 P13_c01.jpg scan_box=463,616,650,695 size=700x296 on=G02
2026-12-01 15:09:36 UTC  CROP  P14 P14_c01.jpg scan_box=460,612,728,823 size=700x551 on=G02
2026-12-01 15:09:37 UTC  CROP  P15 P15_c01.jpg scan_box=835,702,938,797 size=700x646
2026-12-01 15:09:37 UTC  CROP  P16 P16_c01.jpg scan_box=1292,726,1373,790 size=700x553
2026-12-01 15:09:37 UTC  CROP  P17 P17_c01.jpg scan_box=1439,712,1504,792 size=569x700
2026-12-01 15:09:37 UTC  CROP  P18 P18_c01.jpg scan_box=907,776,1150,850 size=700x213
2026-12-01 15:09:37 UTC  CROP  P19 P19_c01.jpg scan_box=1162,783,1479,853 size=700x155
2026-12-01 15:09:37 UTC  CROP  P19 P19_c02.jpg scan_box=956,837,1494,897 size=700x78
2026-12-01 15:09:37 UTC  CROP  P20 P20_c01.jpg scan_box=339,871,761,952 size=700x134
2026-12-01 15:09:38 UTC  CROP  P21 P21_c01.jpg scan_box=957,1129,1038,1195 size=700x570
2026-12-01 15:09:38 UTC  CROP  P22 P22_c01.jpg scan_box=609,1199,688,1274 size=700x665
2026-12-01 15:09:38 UTC  CROP  P23 P23_c01.jpg scan_box=543,1284,685,1364 size=700x394
2026-12-01 15:09:38 UTC  CROP  P24 P24_c01.jpg scan_box=719,1285,945,1370 size=700x263
2026-12-01 15:09:38 UTC  CROP  P26 P26_c01.jpg scan_box=588,1419,919,1518 size=700x209 on=G04
2026-12-01 15:09:38 UTC  CROP  P28 P28_c01.jpg scan_box=830,1503,1017,1577 size=700x277 on=G04
2026-12-01 15:09:38 UTC  CROP  P29 P29_c01.jpg scan_box=1268,1512,1432,1577 size=700x277
2026-12-01 15:10:01 UTC  CROP  P14 P14_c02.jpg scan_box=451,652,528,748 size=561x700 on=G02
2026-12-01 15:10:01 UTC  CROP  P14 P14_c03.jpg scan_box=466,766,545,859 size=595x700 on=G02
2026-12-01 15:10:01 UTC  CROP  P20 P20_c02.jpg scan_box=345,905,760,985 size=700x135 on=G03
2026-12-01 15:10:01 UTC  CROP  P30 P30_c01.jpg scan_box=366,1575,563,1660 size=700x302 on=page.jpg
2026-12-01 15:10:01 UTC  CROP  P31 P31_c01.jpg scan_box=559,1575,767,1657 size=700x276 on=page.jpg
2026-12-01 15:10:01 UTC  CROP  P34 P34_c01.jpg scan_box=277,1890,911,1983 size=700x103 on=page.jpg
2026-12-01 15:10:01 UTC  CROP  P35 P35_c01.jpg scan_box=910,1908,1108,1992 size=700x297
2026-12-01 15:10:01 UTC  CROP  P36 P36_c01.jpg scan_box=1068,1916,1226,1996 size=700x354
2026-12-01 15:10:02 UTC  CROP  P37 P37_c01.jpg scan_box=1451,1904,1532,1994 size=630x700
2026-12-01 15:10:02 UTC  CROP  P38 P38_c01.jpg scan_box=411,1990,644,2083 size=700x279 on=page.jpg
2026-12-01 15:10:02 UTC  CROP  P39 P39_c01.jpg scan_box=1169,2005,1371,2070 size=700x225
2026-12-01 15:10:02 UTC  CROP  P40 P40_c01.jpg scan_box=705,2056,882,2127 size=700x281
2026-12-01 15:10:02 UTC  CROP  P41 P41_c01.jpg scan_box=387,2141,656,2212 size=700x185
2026-12-01 15:10:02 UTC  CROP  P41 P41_c02.jpg scan_box=737,2139,986,2209 size=700x197
2026-12-01 15:10:02 UTC  CROP  P41 P41_c03.jpg scan_box=975,2096,1283,2206 size=700x250
2026-12-01 15:10:02 UTC  CROP  P42 P42_c01.jpg scan_box=92,1437,307,1614 size=700x576
2026-12-01 15:10:03 UTC  CROP  P43 P43_c01.jpg scan_box=76,1582,369,1731 size=700x356
2026-12-01 15:10:03 UTC  CROP  P44 P44_c01.jpg scan_box=73,1691,318,1879 size=700x537
2026-12-01 15:10:03 UTC  CROP  P45 P45_c01.jpg scan_box=73,1833,320,2005 size=700x487
2026-12-01 15:10:53 UTC  READINGS  places=41 letters=64 seen_sha256=a003dba8a9a8ee4eb4601a48a4571693285005f4b0f6e63663b17189e0d97e47
2026-12-01 15:11:06 UTC  CROP  P34 P34_c02.jpg scan_box=525,1849,974,1946 size=700x151 on=page.jpg
2026-12-01 15:11:06 UTC  CROP  P39 P39_c02.jpg scan_box=546,1997,868,2044 size=700x102 on=G06
2026-12-01 15:11:06 UTC  CROP  P19 P19_c03.jpg scan_box=1185,971,1337,1007 size=700x166 on=G03
2026-12-01 15:11:06 UTC  CROP  P18 P18_c02.jpg scan_box=961,788,1056,846 size=700x427
2026-12-01 15:11:06 UTC  CROP  P13 P13_c02.jpg scan_box=463,612,634,660 size=700x196 on=G02
2026-12-01 15:11:06 UTC  CROP  P42 P42_c02.jpg scan_box=336,694,473,768 size=700x378 on=G02
2026-12-01 15:11:06 UTC  CROP  P43 P43_c02.jpg scan_box=462,803,539,865 size=700x564 on=G02
2026-12-01 15:11:06 UTC  CROP  P14 P14_c04.jpg scan_box=851,619,965,693 size=700x454 on=G02
2026-12-01 15:11:07 UTC  CROP  P44 P44_c02.jpg scan_box=103,1446,254,1528 size=700x380 on=M01
2026-12-01 15:11:07 UTC  CROP  P45 P45_c02.jpg scan_box=53,1657,325,1893 size=700x607 on=M01
2026-12-01 15:11:07 UTC  CROP  P41 P41_c04.jpg scan_box=1129,2147,1232,2198 size=700x347
2026-12-01 15:13:39 UTC  APPLY  places=41 changed=14 page_sha256=0fb99b1a622543e7a9c584940e2cd3607c2ed823325fae2b31c3adf752baea86 answers_sha256=769a64c5bd645c1e5c6ed11366cb311e10ccd60bc9fcc324adb8930e1e6be13d unknown_commands=0
2026-12-01 15:14:22 UTC  DONE  all conditions hold
2026-12-01 15:44:45 UTC  DONE  all conditions hold
```
