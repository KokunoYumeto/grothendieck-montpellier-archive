# How the run worked: FIXA19_161-2_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA19_161-2_023

Page: cote 161-2, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 11:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 28 |
| low | 1 |
| medium | 13 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:21:40 UTC  PLACES  places=42 pictures=6 his=0 placed_by_map=41
2026-12-01 11:22:06 UTC  CROP  P02 P02_c01.jpg scan_box=472,238,652,315 size=700x299
2026-12-01 11:22:06 UTC  CROP  P08 P08_c01.jpg scan_box=601,545,775,623 size=700x314
2026-12-01 11:22:06 UTC  CROP  P10 P10_c01.jpg scan_box=287,622,556,703 size=700x211
2026-12-01 11:22:06 UTC  CROP  P11 P11_c01.jpg scan_box=598,604,958,703 size=700x192
2026-12-01 11:22:06 UTC  CROP  P12 P12_c01.jpg scan_box=701,709,1052,787 size=700x156
2026-12-01 11:22:06 UTC  CROP  P13 P13_c01.jpg scan_box=632,865,984,926 size=700x121
2026-12-01 11:22:06 UTC  CROP  P13 P13_c02.jpg scan_box=975,867,1169,927 size=700x216
2026-12-01 11:22:15 UTC  CROP  P14 P14_c01.jpg scan_box=1272,852,1458,955 size=700x388
2026-12-01 11:22:15 UTC  CROP  P14 P14_c02.jpg scan_box=1460,858,1542,923 size=700x555
2026-12-01 11:22:15 UTC  CROP  P16 P16_c01.jpg scan_box=1171,916,1277,987 size=700x469
2026-12-01 11:22:15 UTC  CROP  P17 P17_c01.jpg scan_box=751,999,1278,1085 size=700x114
2026-12-01 11:22:15 UTC  CROP  P21 P21_c01.jpg scan_box=288,1170,392,1242 size=700x485
2026-12-01 11:22:16 UTC  CROP  P25 P25_c01.jpg scan_box=426,1326,525,1389 size=700x445
2026-12-01 11:22:16 UTC  CROP  P26 P26_c01.jpg scan_box=594,1329,795,1388 size=700x205
2026-12-01 11:22:32 UTC  CROP  P22 P22_c01.jpg scan_box=1122,1148,1598,1233 size=700x125
2026-12-01 11:22:32 UTC  CROP  P23 P23_c01.jpg scan_box=303,1241,658,1317 size=700x150
2026-12-01 11:22:32 UTC  CROP  P27 P27_c01.jpg scan_box=814,1324,1028,1405 size=700x265
2026-12-01 11:22:32 UTC  CROP  P28 P28_c01.jpg scan_box=1045,1324,1160,1392 size=700x414
2026-12-01 11:22:33 UTC  CROP  P29 P29_c01.jpg scan_box=306,1389,479,1468 size=700x320
2026-12-01 11:22:33 UTC  CROP  P31 P31_c01.jpg scan_box=310,1499,522,1669 size=700x561
2026-12-01 11:22:33 UTC  CROP  P31 P31_c02.jpg scan_box=473,1498,771,1658 size=700x376
2026-12-01 11:22:44 UTC  CROP  P31 P31_c03.jpg scan_box=310,1651,543,1912 size=625x700
2026-12-01 11:22:45 UTC  CROP  P31 P31_c04.jpg scan_box=485,1721,725,1828 size=700x312
2026-12-01 11:22:45 UTC  CROP  P31 P31_c05.jpg scan_box=623,1594,971,1778 size=700x370
2026-12-01 11:22:45 UTC  CROP  P31 P31_c06.jpg scan_box=688,1785,1115,1935 size=700x246
2026-12-01 11:22:45 UTC  CROP  P32 P32_c01.jpg scan_box=553,1501,627,1561 size=700x568
2026-12-01 11:22:45 UTC  CROP  P33 P33_c01.jpg scan_box=619,1501,684,1559 size=700x625
2026-12-01 11:22:45 UTC  CROP  P34 P34_c01.jpg scan_box=664,1498,786,1556 size=700x333
2026-12-01 11:23:01 UTC  CROP  P35 P35_c01.jpg scan_box=869,1483,982,1549 size=700x409
2026-12-01 11:23:01 UTC  CROP  P36 P36_c01.jpg scan_box=458,1728,560,1826 size=700x673
2026-12-01 11:23:01 UTC  CROP  P37 P37_c01.jpg scan_box=609,1831,706,1893 size=700x447
2026-12-01 11:23:01 UTC  CROP  P38 P38_c01.jpg scan_box=553,1856,724,1920 size=700x262
2026-12-01 11:23:01 UTC  CROP  P39 P39_c01.jpg scan_box=634,1736,742,1831 size=700x616
2026-12-01 11:23:01 UTC  CROP  P40 P40_c01.jpg scan_box=807,1891,911,1958 size=700x451
2026-12-01 11:23:01 UTC  CROP  P41 P41_c01.jpg scan_box=462,2010,827,2104 size=700x180
2026-12-01 11:23:13 UTC  CROP  P41 P41_c02.jpg scan_box=454,2083,870,2202 size=700x200
2026-12-01 11:23:13 UTC  CROP  P41 P41_c03.jpg scan_box=688,2023,819,2094 size=700x379
2026-12-01 11:23:13 UTC  CROP  P42 P42_c01.jpg scan_box=1186,1596,1709,1792 size=700x262 on=G05
2026-12-01 11:23:13 UTC  CROP  P42 P42_c02.jpg scan_box=1207,1773,1702,1978 size=700x290 on=G05
2026-12-01 11:23:13 UTC  CROP  P42 P42_c03.jpg scan_box=1216,1920,1657,2053 size=700x211 on=G05
2026-12-01 11:23:13 UTC  CROP  P42 P42_c04.jpg scan_box=1309,1725,1644,1783 size=700x121 on=G05
2026-12-01 11:23:33 UTC  CROP  P03 P03_c01.jpg scan_box=837,248,1171,317 size=700x145
2026-12-01 11:23:33 UTC  CROP  P04 P04_c01.jpg scan_box=575,395,1039,473 size=700x118
2026-12-01 11:23:33 UTC  CROP  P05 P05_c01.jpg scan_box=1051,383,1256,463 size=700x273
2026-12-01 11:23:33 UTC  CROP  P09 P09_c01.jpg scan_box=950,551,1262,619 size=700x153
2026-12-01 11:23:33 UTC  CROP  P11 P11_c02.jpg scan_box=964,634,1094,694 size=700x323
2026-12-01 11:23:33 UTC  CROP  P13 P13_c03.jpg scan_box=858,853,976,907 size=700x320
2026-12-01 11:23:34 UTC  CROP  P22 P22_c02.jpg scan_box=1133,1153,1294,1229 size=700x330
2026-12-01 11:24:18 UTC  READINGS  places=42 letters=75 seen_sha256=aa7728710ea76e5892bc6fc60d0aedfa5766c3e2d8243898292da531c55c84a4
2026-12-01 11:24:37 UTC  CROP  P15 P15_c01.jpg scan_box=402,922,690,1002 size=700x194
2026-12-01 11:24:37 UTC  CROP  P13 P13_c04.jpg scan_box=1066,864,1166,918 size=700x378
2026-12-01 11:24:37 UTC  CROP  P31 P31_c07.jpg scan_box=694,1643,861,1779 size=700x570
2026-12-01 11:24:37 UTC  CROP  P41 P41_c04.jpg scan_box=555,2023,636,2075 size=700x449
2026-12-01 11:24:37 UTC  CROP  P42 P42_c05.jpg scan_box=1342,1673,1562,1746 size=700x232 on=G05
2026-12-01 11:24:37 UTC  CROP  P42 P42_c06.jpg scan_box=1214,1761,1407,1838 size=700x279 on=G05
2026-12-01 11:25:26 UTC  CROP  P24 P24_c01.jpg scan_box=1158,1249,1261,1313 size=700x435
2026-12-01 11:25:26 UTC  CROP  P18 P18_c01.jpg scan_box=1357,1028,1471,1077 size=700x301
2026-12-01 11:25:26 UTC  CROP  P11 P11_c03.jpg scan_box=786,597,935,655 size=700x272
2026-12-01 11:25:26 UTC  CROP  P41 P41_c05.jpg scan_box=558,2132,643,2194 size=700x511
2026-12-01 11:26:42 UTC  APPLY  places=42 changed=15 page_sha256=9719be39ac1532311eabe5e1592aa5522cd9344e73db7c42c1cfe755a526dbb4 answers_sha256=75da0fa636bdce792569bc99fdaad2f87ca7d6fa669c7a2f8bb90908b85b0d5e unknown_commands=0
2026-12-01 11:27:12 UTC  APPLY  places=42 changed=16 page_sha256=d017fd1514605de222bba8bc7cc739c4b25f8bb071302e63fbbcf085b78b23b9 answers_sha256=788e235e38b78080d79ffa59bbb6b3025f1953cde69adb8566cf2228cd5ae025 unknown_commands=0
2026-12-01 11:27:14 UTC  DONE  all conditions hold
2026-12-01 11:53:04 UTC  DONE  all conditions hold
2026-12-01 11:58:13 UTC  DONE  all conditions hold
```
