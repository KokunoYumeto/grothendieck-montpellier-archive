# How the run worked: FIXA117_69_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_026

Page: cote 69, scan 26. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:02:45 UTC  PLACES  places=35 pictures=5 his=0 placed_by_map=0
2026-12-01 11:06:12 UTC  CROP  P01 P01_c01.jpg scan_box=321,42,531,116 size=700x247
2026-12-01 11:06:12 UTC  CROP  P03 P03_c01.jpg scan_box=975,125,1160,181 size=700x212
2026-12-01 11:06:12 UTC  CROP  P04 P04_c01.jpg scan_box=213,157,367,250 size=700x423
2026-12-01 11:06:12 UTC  CROP  P05 P05_c01.jpg scan_box=1096,198,1320,265 size=700x209
2026-12-01 11:06:12 UTC  CROP  P06 P06_c01.jpg scan_box=880,274,1376,374 size=700x141
2026-12-01 11:06:12 UTC  CROP  P08 P08_c01.jpg scan_box=244,459,373,545 size=700x467
2026-12-01 11:06:12 UTC  CROP  P09 P09_c01.jpg scan_box=482,462,1012,545 size=700x110
2026-12-01 11:06:12 UTC  CROP  P10 P10_c01.jpg scan_box=321,589,562,668 size=700x229 on=G02
2026-12-01 11:06:12 UTC  CROP  P10 P10_c02.jpg scan_box=670,541,988,678 size=700x302 on=G02
2026-12-01 11:06:12 UTC  CROP  P12 P12_c01.jpg scan_box=608,749,979,873 size=700x234
2026-12-01 11:06:12 UTC  CROP  P13 P13_c01.jpg scan_box=759,888,860,957 size=700x478 on=G03
2026-12-01 11:06:12 UTC  CROP  P14 P14_c01.jpg scan_box=894,888,1140,954 size=700x188 on=G03
2026-12-01 11:06:12 UTC  CROP  P15 P15_c01.jpg scan_box=755,977,914,1036 size=700x260 on=G03
2026-12-01 11:06:12 UTC  CROP  P16 P16_c01.jpg scan_box=975,972,1333,1046 size=700x145 on=G03
2026-12-01 11:06:12 UTC  CROP  P17 P17_c01.jpg scan_box=274,1118,320,1164 size=700x700 on=G03
2026-12-01 11:06:12 UTC  CROP  P18 P18_c01.jpg scan_box=374,1085,638,1191 size=700x281 on=G03
2026-12-01 11:06:12 UTC  CROP  P19 P19_c01.jpg scan_box=1312,1091,1387,1165 size=700x691 on=G03
2026-12-01 11:06:13 UTC  CROP  P21 P21_c01.jpg scan_box=272,1271,1184,1386 size=700x88 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P22 P22_c01.jpg scan_box=1132,1378,1504,1485 size=700x201 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P23 P23_c01.jpg scan_box=470,1526,530,1568 size=700x490 on=G04
2026-12-01 11:06:13 UTC  CROP  P24 P24_c01.jpg scan_box=114,1492,655,1588 size=700x124 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P25 P25_c01.jpg scan_box=666,1565,1000,1664 size=700x207
2026-12-01 11:06:13 UTC  CROP  P26 P26_c01.jpg scan_box=853,1686,1290,1799 size=700x181
2026-12-01 11:06:13 UTC  CROP  P28 P28_c01.jpg scan_box=609,1966,748,2020 size=700x272
2026-12-01 11:06:13 UTC  CROP  P29 P29_c01.jpg scan_box=898,2019,984,2081 size=700x505
2026-12-01 11:06:13 UTC  CROP  P30 P30_c01.jpg scan_box=1361,2034,1437,2090 size=700x516
2026-12-01 11:06:13 UTC  CROP  P32 P32_c01.jpg scan_box=1135,2089,1222,2146 size=700x459
2026-12-01 11:06:13 UTC  CROP  P33 P33_c01.jpg scan_box=817,2132,928,2204 size=700x454
2026-12-01 11:06:13 UTC  CROP  P34 P34_c01.jpg scan_box=1044,1471,1490,1621 size=700x235 on=G04
2026-12-01 11:06:13 UTC  CROP  P35 P35_c01.jpg scan_box=1040,1586,1480,1724 size=700x220 on=G04
2026-12-01 11:07:05 UTC  CROP  P02 P02_c01.jpg scan_box=217,120,320,180 size=700x408
2026-12-01 11:07:05 UTC  CROP  P05 P05_c02.jpg scan_box=1232,198,1321,259 size=700x480
2026-12-01 11:07:05 UTC  CROP  P07 P07_c01.jpg scan_box=226,378,460,431 size=700x159
2026-12-01 11:07:05 UTC  CROP  P10 P10_c03.jpg scan_box=546,603,654,646 size=700x279 on=G02
2026-12-01 11:07:05 UTC  CROP  P10 P10_c04.jpg scan_box=985,602,1137,658 size=700x258 on=G02
2026-12-01 11:07:06 UTC  CROP  P11 P11_c01.jpg scan_box=265,716,364,782 size=700x467 on=G02
2026-12-01 11:07:06 UTC  CROP  P20 P20_c01.jpg scan_box=224,1194,596,1294 size=700x188 on=page.jpg
2026-12-01 11:07:06 UTC  CROP  P21 P21_c02.jpg scan_box=239,1378,791,1489 size=700x141 on=page.jpg
2026-12-01 11:07:06 UTC  CROP  P24 P24_c02.jpg scan_box=1322,1496,1451,1608 size=700x608 on=G04
2026-12-01 11:07:06 UTC  CROP  P24 P24_c03.jpg scan_box=1335,1623,1451,1736 size=700x682 on=G04
2026-12-01 11:07:06 UTC  CROP  P27 P27_c01.jpg scan_box=539,1900,588,1967 size=512x700
2026-12-01 11:07:06 UTC  CROP  P31 P31_c01.jpg scan_box=511,2101,635,2158 size=700x322
2026-12-01 11:07:06 UTC  CROP  P32 P32_c02.jpg scan_box=1182,2089,1222,2125 size=700x630
2026-12-01 11:07:06 UTC  CROP  P34 P34_c02.jpg scan_box=916,680,1454,760 size=700x104 on=G02
2026-12-01 11:07:06 UTC  CROP  P35 P35_c02.jpg scan_box=1065,1570,1376,1683 size=700x254 on=G04
2026-12-01 11:08:05 UTC  READINGS  places=35 letters=58 seen_sha256=f43fed2e93bc509d92d71a7e55c0898b8499798f6ddba5dfc2d312a2c4e8533e
2026-12-01 11:08:41 UTC  CROP  P21 P21_c03.jpg scan_box=268,1400,544,1485 size=700x216 on=page.jpg
2026-12-01 11:08:41 UTC  CROP  P28 P28_c02.jpg scan_box=612,1965,774,2020 size=700x238
2026-12-01 11:08:41 UTC  CROP  P35 P35_c03.jpg scan_box=1079,1527,1312,1576 size=700x147 on=G04
2026-12-01 11:08:41 UTC  CROP  P33 P33_c02.jpg scan_box=835,2138,923,2208 size=700x557
2026-12-01 11:08:41 UTC  CROP  P29 P29_c02.jpg scan_box=897,2009,991,2085 size=700x566
2026-12-01 11:10:10 UTC  APPLY  places=35 changed=5 page_sha256=9c233a4d80a5c3951a827853906f15ed1dfc8f36cfc7777e2185b130cca08afa answers_sha256=7e71cf3c959a244bc2a7f1e7a401f58177a8ee5dd0b00799f9fca7925167912f unknown_commands=0
2026-12-01 15:07:06 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=0
2026-12-01 15:07:52 UTC  READINGS  places=22 letters=35 seen_sha256=f942055ef4cdd94072e69d729ce0c02a7c6d39003579b1aa1f80b2cb85bd14a5
2026-12-01 15:08:56 UTC  READINGS  places=22 letters=35 seen_sha256=359fe585552f59af817ba0c4b07a560ad63725071a3b9505550cc2d40b7fc7c7
2026-12-01 15:08:56 UTC  APPLY  places=22 changed=3 page_sha256=d28b75bdf990e0fe210aef9bb1a8ee87f7add1cfd30bdf00ad497f043adbe424 answers_sha256=1fb9829048826dd9ee50b1bb2be4dc7b1599fd210c1139e580e320ff6b625a89 unknown_commands=0
2026-12-01 15:08:57 UTC  DONE  all conditions hold
2026-12-01 15:44:45 UTC  DONE  all conditions hold
```
