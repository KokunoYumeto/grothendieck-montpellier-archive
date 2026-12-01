# How the run worked: FIXA84_77_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA84_77_106

Page: cote 77, scan 106. Written by tools/done.py from out/progress.log, 2026-12-01 15:32:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:56:06 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=0
2026-12-01 10:56:34 UTC  CROP  P02 P02_c01.jpg scan_box=275,119,539,242 size=700x326
2026-12-01 10:56:35 UTC  CROP  P02 P02_c02.jpg scan_box=541,124,896,243 size=700x235
2026-12-01 10:56:35 UTC  CROP  P02 P02_c03.jpg scan_box=877,115,1252,213 size=700x183
2026-12-01 10:56:35 UTC  CROP  P03 P03_c01.jpg scan_box=654,297,857,396 size=700x341
2026-12-01 10:56:35 UTC  CROP  P03 P03_c02.jpg scan_box=902,288,1107,404 size=700x396
2026-12-01 10:56:36 UTC  CROP  P04 P04_c01.jpg scan_box=1043,399,1436,535 size=700x242
2026-12-01 10:56:36 UTC  CROP  P05 P05_c01.jpg scan_box=739,500,932,631 size=700x475
2026-12-01 10:56:36 UTC  CROP  P08 P08_c01.jpg scan_box=299,872,412,965 size=700x576
2026-12-01 10:56:37 UTC  CROP  P09 P09_c01.jpg scan_box=754,824,1124,950 size=700x238
2026-12-01 10:56:37 UTC  CROP  P10 P10_c01.jpg scan_box=280,1074,463,1180 size=700x405
2026-12-01 10:56:37 UTC  CROP  P11 P11_c01.jpg scan_box=701,1061,943,1150 size=700x257
2026-12-01 10:56:38 UTC  CROP  P13 P13_c01.jpg scan_box=1169,994,1582,1144 size=700x254
2026-12-01 10:56:38 UTC  CROP  P13 P13_c02.jpg scan_box=387,1194,870,1287 size=700x135
2026-12-01 10:56:38 UTC  CROP  P14 P14_c01.jpg scan_box=1489,1281,1610,1392 size=700x642
2026-12-01 10:56:39 UTC  CROP  P16 P16_c01.jpg scan_box=265,1597,433,1695 size=700x408
2026-12-01 10:56:39 UTC  CROP  P18 P18_c01.jpg scan_box=193,1659,549,1745 size=700x169
2026-12-01 10:56:39 UTC  CROP  P18 P18_c02.jpg scan_box=1120,1604,1432,1697 size=700x209
2026-12-01 10:56:39 UTC  CROP  P22 P22_c01.jpg scan_box=465,2000,563,2112 size=612x700
2026-12-01 10:56:40 UTC  CROP  P23 P23_c01.jpg scan_box=616,2095,782,2191 size=700x405 on=G04
2026-12-01 10:56:40 UTC  CROP  P23 P23_c02.jpg scan_box=814,2023,1199,2125 size=700x185 on=G04
2026-12-01 10:56:40 UTC  CROP  P23 P23_c03.jpg scan_box=1539,2051,1630,2159 size=590x700 on=G04
2026-12-01 10:56:40 UTC  CROP  P25 P25_c01.jpg scan_box=610,2197,780,2313 size=700x478
2026-12-01 10:56:41 UTC  CROP  P25 P25_c02.jpg scan_box=963,2195,1055,2291 size=671x700
2026-12-01 10:56:41 UTC  CROP  P26 P26_c01.jpg scan_box=15,542,260,655 size=700x323 on=page.jpg
2026-12-01 10:57:09 UTC  CROP  P02 P02_c04.jpg scan_box=1051,120,1235,198 size=700x297
2026-12-01 10:57:09 UTC  CROP  P07 P07_c01.jpg scan_box=18,732,895,836 size=700x83
2026-12-01 10:57:10 UTC  CROP  P15 P15_c01.jpg scan_box=912,1442,1133,1537 size=700x301
2026-12-01 10:57:10 UTC  CROP  P17 P17_c01.jpg scan_box=1057,1527,1352,1646 size=700x282
2026-12-01 10:57:10 UTC  CROP  P19 P19_c01.jpg scan_box=237,1817,403,1957 size=700x590
2026-12-01 10:57:11 UTC  CROP  P20 P20_c01.jpg scan_box=938,1927,1588,2028 size=700x109
2026-12-01 10:57:11 UTC  CROP  P21 P21_c01.jpg scan_box=1263,1899,1625,1979 size=700x155 on=G04
2026-12-01 10:57:11 UTC  CROP  P23 P23_c04.jpg scan_box=850,2110,1029,2190 size=700x313 on=G04
2026-12-01 10:57:11 UTC  CROP  P23 P23_c05.jpg scan_box=1095,1993,1166,2115 size=407x700 on=G04
2026-12-01 10:57:12 UTC  CROP  P03 P03_c03.jpg scan_box=1441,965,1681,1106 size=700x411 on=page.jpg
2026-12-01 10:57:44 UTC  READINGS  places=26 letters=42 seen_sha256=374e6433c6292a668f187cbbabcc0cab6321b63c2680fd9e7bce91f123a1eb34
2026-12-01 10:58:25 UTC  CROP  P02 P02_c05.jpg scan_box=735,126,865,226 size=700x538
2026-12-01 10:58:28 UTC  CROP  P18 P18_c03.jpg scan_box=412,1673,538,1739 size=700x367
2026-12-01 10:58:28 UTC  CROP  P01 P01_c01.jpg scan_box=901,46,1319,120 size=700x124
2026-12-01 10:58:29 UTC  CROP  P04 P04_c02.jpg scan_box=1224,388,1441,539 size=700x487
2026-12-01 10:58:29 UTC  CROP  P21 P21_c02.jpg scan_box=1263,1904,1405,1973 size=700x340 on=G04
2026-12-01 10:58:30 UTC  CROP  P16 P16_c02.jpg scan_box=324,1589,426,1681 size=700x631
2026-12-01 10:58:30 UTC  CROP  P23 P23_c06.jpg scan_box=1056,2046,1167,2105 size=700x372 on=G04
2026-12-01 10:59:21 UTC  CROP  P23 P23_c07.jpg scan_box=1252,625,1359,713 size=700x576 on=G02
2026-12-01 10:59:24 UTC  CROP  P18 P18_c04.jpg scan_box=135,1620,639,1768 size=700x206 on=page.jpg
2026-12-01 10:59:27 UTC  CROP  P23 P23_c08.jpg scan_box=487,1983,803,2124 size=700x312 on=page.jpg
2026-12-01 10:59:29 UTC  CROP  P04 P04_c03.jpg scan_box=1056,428,1166,532 size=700x662
2026-12-01 10:59:31 UTC  CROP  P12 P12_c01.jpg scan_box=1021,1079,1161,1155 size=700x380
2026-12-01 10:59:32 UTC  CROP  P24 P24_c01.jpg scan_box=318,2229,441,2304 size=700x427
2026-12-01 11:01:03 UTC  APPLY  places=26 changed=6 page_sha256=a5a0d2a5bc4442c6b2bc07a16d04d7c2019130e03941e061742a110fc697dc91 answers_sha256=4b1e1d601ff7db605808eef8473a2f5ddd38e97ac3825a45f685c57526860cf3 unknown_commands=0
2026-12-01 11:01:37 UTC  DONE  all conditions hold
2026-12-01 15:32:28 UTC  DONE  all conditions hold
```
