# How the run worked: FIXA79_77_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_053

Page: cote 77, scan 53. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:31:05 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=21
2026-12-01 15:31:30 UTC  CROP  P01 P01_c01.jpg scan_box=1155,123,1285,202 size=700x425
2026-12-01 15:31:31 UTC  CROP  P02 P02_c01.jpg scan_box=1410,235,1503,296 size=700x459
2026-12-01 15:31:31 UTC  CROP  P03 P03_c01.jpg scan_box=730,335,812,411 size=700x649
2026-12-01 15:31:31 UTC  CROP  P04 P04_c01.jpg scan_box=1502,293,1636,386 size=700x486
2026-12-01 15:31:31 UTC  CROP  P06 P06_c01.jpg scan_box=728,492,1073,605 size=700x229
2026-12-01 15:31:31 UTC  CROP  P06 P06_c02.jpg scan_box=1068,491,1263,612 size=700x434
2026-12-01 15:31:31 UTC  CROP  P07 P07_c01.jpg scan_box=1288,472,1676,722 size=700x451
2026-12-01 15:31:31 UTC  CROP  P07 P07_c02.jpg scan_box=1295,486,1606,593 size=700x241
2026-12-01 15:31:31 UTC  CROP  P07 P07_c03.jpg scan_box=1387,571,1675,719 size=700x360
2026-12-01 15:31:31 UTC  CROP  P08 P08_c01.jpg scan_box=208,637,960,899 size=700x244
2026-12-01 15:31:31 UTC  CROP  P08 P08_c02.jpg scan_box=903,473,1674,735 size=700x238
2026-12-01 15:31:31 UTC  CROP  P09 P09_c01.jpg scan_box=360,864,1106,999 size=700x127
2026-12-01 15:31:31 UTC  CROP  P09 P09_c02.jpg scan_box=1065,834,1518,968 size=700x207
2026-12-01 15:31:31 UTC  CROP  P09 P09_c03.jpg scan_box=236,975,978,1109 size=700x126
2026-12-01 15:31:31 UTC  CROP  P09 P09_c04.jpg scan_box=940,916,1665,1063 size=700x142
2026-12-01 15:31:58 UTC  CROP  P10 P10_c01.jpg scan_box=1292,1043,1546,1131 size=700x243
2026-12-01 15:31:58 UTC  CROP  P11 P11_c01.jpg scan_box=338,1230,434,1347 size=574x700
2026-12-01 15:31:58 UTC  CROP  P13 P13_c01.jpg scan_box=706,1277,1172,1390 size=700x170
2026-12-01 15:31:58 UTC  CROP  P15 P15_c01.jpg scan_box=965,1507,1088,1593 size=700x489
2026-12-01 15:31:59 UTC  CROP  P17 P17_c01.jpg scan_box=510,1656,779,1751 size=700x247
2026-12-01 15:31:59 UTC  CROP  P18 P18_c01.jpg scan_box=974,1587,1087,1683 size=700x595
2026-12-01 15:31:59 UTC  CROP  P19 P19_c01.jpg scan_box=1204,1569,1323,1670 size=700x594
2026-12-01 15:31:59 UTC  CROP  P21 P21_c01.jpg scan_box=1204,1664,1648,1779 size=700x181
2026-12-01 15:31:59 UTC  CROP  P22 P22_c01.jpg scan_box=479,1894,564,1977 size=700x684
2026-12-01 15:31:59 UTC  CROP  P23 P23_c01.jpg scan_box=1231,1830,1339,1921 size=700x590
2026-12-01 15:31:59 UTC  CROP  P24 P24_c01.jpg scan_box=392,2000,480,2091 size=677x700
2026-12-01 15:31:59 UTC  CROP  P26 P26_c01.jpg scan_box=1268,1914,1350,1995 size=700x691
2026-12-01 15:31:59 UTC  CROP  P27 P27_c01.jpg scan_box=757,2131,946,2225 size=700x348
2026-12-01 15:31:59 UTC  CROP  P27 P27_c02.jpg scan_box=1101,2098,1503,2203 size=700x183
2026-12-01 15:32:00 UTC  CROP  P04 P04_c02.jpg scan_box=1195,287,1633,379 size=700x147
2026-12-01 15:32:00 UTC  CROP  P06 P06_c03.jpg scan_box=812,488,1078,607 size=700x313
2026-12-01 15:32:00 UTC  CROP  P08 P08_c03.jpg scan_box=207,661,1331,890 size=700x143
2026-12-01 15:32:00 UTC  CROP  P09 P09_c05.jpg scan_box=821,905,1550,1049 size=700x138
2026-12-01 15:32:00 UTC  CROP  P27 P27_c03.jpg scan_box=1233,2110,1505,2199 size=700x229
2026-12-01 15:32:18 UTC  CROP  P09 P09_c06.jpg scan_box=889,934,1096,1033 size=700x335
2026-12-01 15:32:18 UTC  CROP  P09 P09_c07.jpg scan_box=1153,922,1414,1046 size=700x333
2026-12-01 15:32:18 UTC  CROP  P27 P27_c04.jpg scan_box=246,2137,440,2264 size=700x458
2026-12-01 15:32:18 UTC  CROP  P13 P13_c02.jpg scan_box=208,1351,364,1451 size=700x449
2026-12-01 15:32:46 UTC  READINGS  places=21 letters=38 seen_sha256=105fb5a98ba73cd3bec1ca803802794af8557b59c2c70baf60afe3bf35b6e67e
2026-12-01 15:33:19 UTC  CROP  P15 P15_c02.jpg scan_box=776,1511,1087,1611 size=700x225
2026-12-01 15:33:19 UTC  CROP  P09 P09_c08.jpg scan_box=924,922,1170,991 size=700x196
2026-12-01 15:33:19 UTC  CROP  P04 P04_c03.jpg scan_box=1364,303,1517,369 size=700x302
2026-12-01 15:33:19 UTC  CROP  P06 P06_c04.jpg scan_box=741,498,937,611 size=700x404
2026-12-01 15:33:19 UTC  CROP  P24 P24_c02.jpg scan_box=281,1976,853,2093 size=700x143
2026-12-01 15:34:25 UTC  APPLY  places=21 changed=13 page_sha256=74d74bffd72f6863dda72307bd3928d53489db0285277b9958c18643da4e7c24 answers_sha256=c535e5e9d516efbc87bed1aacd61fa45fdf64893555a6ab27813eca514c99b82 unknown_commands=0
2026-12-01 15:34:40 UTC  DONE  all conditions hold
2026-12-01 15:43:12 UTC  DONE  all conditions hold
```
