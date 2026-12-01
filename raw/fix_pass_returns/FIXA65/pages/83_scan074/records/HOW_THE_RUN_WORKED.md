# How the run worked: FIXA65_83_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_074

Page: cote 83, scan 74. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:59:26 UTC  PLACES  places=26 pictures=9 his=0 placed_by_map=0
2026-12-01 11:00:50 UTC  CROP  P01 P01_c01.jpg scan_box=588,73,698,140 size=700x426
2026-12-01 11:00:53 UTC  CROP  P02 P02_c01.jpg scan_box=767,88,980,144 size=700x184
2026-12-01 11:00:55 UTC  CROP  P03 P03_c01.jpg scan_box=1309,63,1453,162 size=700x481
2026-12-01 11:00:59 UTC  CROP  P06 P06_c01.jpg scan_box=1331,164,1398,245 size=579x700
2026-12-01 11:01:02 UTC  CROP  P07 P07_c01.jpg scan_box=675,284,1156,463 size=700x260 on=G02
2026-12-01 11:01:07 UTC  CROP  P08 P08_c01.jpg scan_box=939,312,1149,436 size=700x413
2026-12-01 11:01:12 UTC  CROP  P09 P09_c01.jpg scan_box=842,578,897,636 size=664x700
2026-12-01 11:01:24 UTC  CROP  P10 P10_c01.jpg scan_box=276,683,371,750 size=700x494
2026-12-01 11:01:30 UTC  CROP  P11 P11_c01.jpg scan_box=691,642,814,748 size=700x603
2026-12-01 11:01:37 UTC  CROP  P12 P12_c01.jpg scan_box=1423,625,1532,698 size=700x469
2026-12-01 11:01:42 UTC  CROP  P13 P13_c01.jpg scan_box=444,785,580,871 size=700x443
2026-12-01 11:01:49 UTC  CROP  P14 P14_c01.jpg scan_box=1164,745,1300,808 size=700x324
2026-12-01 11:01:59 UTC  CROP  P15 P15_c01.jpg scan_box=442,902,758,997 size=700x210
2026-12-01 11:02:10 UTC  CROP  P16 P16_c01.jpg scan_box=854,845,968,950 size=700x645
2026-12-01 11:02:17 UTC  CROP  P17 P17_c01.jpg scan_box=284,1156,486,1257 size=700x350
2026-12-01 11:02:28 UTC  CROP  P18 P18_c01.jpg scan_box=578,1370,707,1531 size=561x700 on=G04
2026-12-01 11:02:34 UTC  CROP  P18 P18_c02.jpg scan_box=782,1347,924,1521 size=571x700 on=G04
2026-12-01 11:02:42 UTC  CROP  P18 P18_c03.jpg scan_box=986,1319,1143,1442 size=700x548 on=G04
2026-12-01 11:02:52 UTC  CROP  P19 P19_c01.jpg scan_box=751,1561,876,1707 size=599x700 on=G05
2026-12-01 11:02:57 UTC  CROP  P19 P19_c02.jpg scan_box=1289,1499,1444,1598 size=700x447 on=G05
2026-12-01 11:03:12 UTC  CROP  P20 P20_c01.jpg scan_box=70,1685,123,1725 size=700x528 on=M01
2026-12-01 11:03:23 UTC  CROP  P21 P21_c01.jpg scan_box=87,1583,168,1700 size=485x700 on=page.jpg
2026-12-01 11:03:31 UTC  CROP  P22 P22_c01.jpg scan_box=1252,1860,1417,1936 size=700x322
2026-12-01 11:03:39 UTC  CROP  P23 P23_c01.jpg scan_box=47,1935,423,2111 size=700x328 on=page.jpg
2026-12-01 11:03:42 UTC  CROP  P24 P24_c01.jpg scan_box=287,2194,591,2338 size=700x332 on=page.jpg
2026-12-01 11:03:49 UTC  CROP  P25 P25_c01.jpg scan_box=71,418,579,714 size=700x408 on=page.jpg
2026-12-01 11:03:58 UTC  CROP  P25 P25_c02.jpg scan_box=23,1779,507,2298 size=653x700 on=page.jpg
2026-12-01 11:04:04 UTC  CROP  P26 P26_c01.jpg scan_box=654,1595,802,1712 size=700x553 on=page.jpg
2026-12-01 11:04:20 UTC  CROP  P08 P08_c02.jpg scan_box=284,459,599,583 size=700x276 on=G03
2026-12-01 11:04:20 UTC  CROP  P08 P08_c03.jpg scan_box=603,459,1092,576 size=700x167 on=G03
2026-12-01 11:04:21 UTC  CROP  P20 P20_c02.jpg scan_box=291,1590,428,1640 size=700x255 on=M01
2026-12-01 11:04:21 UTC  CROP  P21 P21_c02.jpg scan_box=303,1879,459,2035 size=700x700 on=page.jpg
2026-12-01 11:04:21 UTC  CROP  P23 P23_c02.jpg scan_box=299,1994,650,2111 size=700x233 on=page.jpg
2026-12-01 11:04:22 UTC  CROP  P25 P25_c03.jpg scan_box=1420,1360,1680,1556 size=700x528 on=page.jpg
2026-12-01 11:04:22 UTC  CROP  P26 P26_c02.jpg scan_box=59,1703,503,2182 size=649x700 on=page.jpg
2026-12-01 11:04:22 UTC  CROP  P26 P26_c03.jpg scan_box=486,1552,770,1851 size=665x700 on=page.jpg
2026-12-01 11:06:37 UTC  READINGS  places=26 letters=46 seen_sha256=1151b4754b66beaaa6176cb586d4b5e233048fee244b57ac2f4bcefc96c8c397
2026-12-01 11:07:13 UTC  CROP  P09 P09_c02.jpg scan_box=686,534,774,618 size=700x668 on=page.jpg
2026-12-01 11:07:13 UTC  CROP  P18 P18_c04.jpg scan_box=1174,1324,1273,1414 size=700x636 on=G04
2026-12-01 11:07:13 UTC  CROP  P25 P25_c04.jpg scan_box=1448,1412,1676,1504 size=700x282 on=page.jpg
2026-12-01 11:07:13 UTC  CROP  P26 P26_c04.jpg scan_box=143,1675,710,2083 size=700x504 on=page.jpg
2026-12-01 11:08:33 UTC  APPLY  places=26 changed=9 page_sha256=51e841fccc5d2c475733b9c9b3e045ea1840d3ead5dd56d96b22fe1adcd57944 answers_sha256=84b216a0b0e516efc109e6f1c0d018af5ed7bf341f88ae72b1627e64d1d714ec unknown_commands=0
2026-12-01 11:08:36 UTC  DONE  all conditions hold
2026-12-01 15:38:50 UTC  DONE  all conditions hold
```
