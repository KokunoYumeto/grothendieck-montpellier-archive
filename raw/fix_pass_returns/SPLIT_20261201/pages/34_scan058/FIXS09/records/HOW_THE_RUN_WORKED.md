# How the run worked: FIXS09_34_058

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_058

Page: cote 34, scan 58. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 56 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 13 |
| PLAIN | 8 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 25 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:37:25 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=0
2026-12-01 10:38:18 UTC  CROP  P01 P01_c01.jpg scan_box=290,14,828,110 size=700x125
2026-12-01 10:38:19 UTC  CROP  P01 P01_c02.jpg scan_box=819,10,1268,97 size=700x136
2026-12-01 10:38:19 UTC  CROP  P01 P01_c03.jpg scan_box=1253,7,1658,110 size=700x178
2026-12-01 10:38:19 UTC  CROP  P02 P02_c01.jpg scan_box=273,448,824,551 size=700x131 on=page.jpg
2026-12-01 10:38:20 UTC  CROP  P02 P02_c02.jpg scan_box=410,448,858,539 size=700x142 on=page.jpg
2026-12-01 10:38:20 UTC  CROP  P03 P03_c01.jpg scan_box=1246,441,1351,512 size=700x473 on=G02
2026-12-01 10:38:20 UTC  CROP  P04 P04_c01.jpg scan_box=330,509,877,634 size=700x160 on=page.jpg
2026-12-01 10:38:21 UTC  CROP  P05 P05_c01.jpg scan_box=307,672,551,756 size=700x241 on=page.jpg
2026-12-01 10:38:21 UTC  CROP  P06 P06_c01.jpg scan_box=517,676,688,744 size=700x278 on=G03
2026-12-01 10:38:21 UTC  CROP  P07 P07_c01.jpg scan_box=789,828,1221,896 size=700x110
2026-12-01 10:38:22 UTC  CROP  P07 P07_c02.jpg scan_box=1199,815,1606,892 size=700x132
2026-12-01 10:38:22 UTC  CROP  P08 P08_c01.jpg scan_box=286,885,518,952 size=700x202
2026-12-01 10:38:22 UTC  CROP  P09 P09_c01.jpg scan_box=617,845,1034,909 size=700x107
2026-12-01 10:38:23 UTC  CROP  P09 P09_c02.jpg scan_box=1032,845,1362,908 size=700x134
2026-12-01 10:38:23 UTC  CROP  P09 P09_c03.jpg scan_box=1336,832,1647,898 size=700x149
2026-12-01 10:38:24 UTC  CROP  P10 P10_c01.jpg scan_box=8,923,225,1125 size=700x652
2026-12-01 10:38:24 UTC  CROP  P11 P11_c01.jpg scan_box=296,964,613,1055 size=700x201
2026-12-01 10:38:24 UTC  CROP  P12 P12_c01.jpg scan_box=690,944,1042,1010 size=700x131
2026-12-01 10:38:24 UTC  CROP  P13 P13_c01.jpg scan_box=1317,937,1396,995 size=700x514
2026-12-01 10:38:25 UTC  CROP  P14 P14_c01.jpg scan_box=602,1040,768,1122 size=700x346
2026-12-01 10:38:25 UTC  CROP  P15 P15_c01.jpg scan_box=916,1028,1100,1096 size=700x259
2026-12-01 10:38:25 UTC  CROP  P16 P16_c01.jpg scan_box=1218,984,1591,1079 size=700x178
2026-12-01 10:38:25 UTC  CROP  P16 P16_c02.jpg scan_box=312,1121,618,1184 size=700x144
2026-12-01 10:38:25 UTC  CROP  P17 P17_c01.jpg scan_box=781,1109,924,1171 size=700x303
2026-12-01 10:38:26 UTC  CROP  P18 P18_c01.jpg scan_box=986,1200,1270,1274 size=700x182
2026-12-01 10:38:26 UTC  CROP  P20 P20_c01.jpg scan_box=841,1246,1133,1384 size=700x331
2026-12-01 10:38:26 UTC  CROP  P21 P21_c01.jpg scan_box=320,1421,482,1486 size=700x281
2026-12-01 10:38:26 UTC  CROP  P22 P22_c01.jpg scan_box=625,1396,797,1463 size=700x273
2026-12-01 10:38:26 UTC  CROP  P23 P23_c01.jpg scan_box=885,1397,1206,1473 size=700x166
2026-12-01 10:38:27 UTC  CROP  P24 P24_c01.jpg scan_box=1056,1394,1625,1512 size=700x145
2026-12-01 10:38:27 UTC  CROP  P25 P25_c01.jpg scan_box=1377,1437,1606,1503 size=700x202
2026-12-01 10:38:27 UTC  CROP  P27 P27_c01.jpg scan_box=1166,1485,1262,1566 size=700x591
2026-12-01 10:38:27 UTC  CROP  P28 P28_c01.jpg scan_box=1256,1489,1429,1566 size=700x312
2026-12-01 10:38:27 UTC  CROP  P29 P29_c01.jpg scan_box=341,1630,470,1721 size=700x494
2026-12-01 10:38:28 UTC  CROP  P30 P30_c01.jpg scan_box=1034,1596,1114,1680 size=667x700
2026-12-01 10:38:28 UTC  CROP  P33 P33_c01.jpg scan_box=1124,1703,1568,1785 size=700x129
2026-12-01 10:38:28 UTC  CROP  P33 P33_c02.jpg scan_box=332,1819,838,1896 size=700x107
2026-12-01 10:38:28 UTC  CROP  P33 P33_c03.jpg scan_box=827,1759,1390,1871 size=700x139
2026-12-01 10:38:28 UTC  CROP  P34 P34_c01.jpg scan_box=671,1919,1094,2015 size=700x159
2026-12-01 10:38:29 UTC  CROP  P34 P34_c02.jpg scan_box=1089,1879,1574,1994 size=700x166
2026-12-01 10:38:29 UTC  CROP  P35 P35_c01.jpg scan_box=355,1980,853,2057 size=700x108
2026-12-01 10:38:29 UTC  CROP  P35 P35_c02.jpg scan_box=847,1963,1424,2037 size=700x90
2026-12-01 10:38:29 UTC  CROP  P36 P36_c01.jpg scan_box=970,2025,1217,2098 size=700x207
2026-12-01 10:38:29 UTC  CROP  P37 P37_c01.jpg scan_box=7,121,346,334 size=700x440 on=page.jpg
2026-12-01 10:38:30 UTC  CROP  P37 P37_c02.jpg scan_box=11,311,342,501 size=700x402 on=page.jpg
2026-12-01 10:38:30 UTC  CROP  P37 P37_c03.jpg scan_box=15,486,323,638 size=700x345 on=page.jpg
2026-12-01 10:39:25 UTC  CROP  P02 P02_c03.jpg scan_box=254,113,843,357 size=700x290 on=page.jpg
2026-12-01 10:39:25 UTC  CROP  P02 P02_c04.jpg scan_box=801,98,1390,361 size=700x313 on=page.jpg
2026-12-01 10:39:26 UTC  CROP  P02 P02_c05.jpg scan_box=1336,83,1667,384 size=700x637 on=page.jpg
2026-12-01 10:39:26 UTC  CROP  P02 P02_c06.jpg scan_box=243,330,794,486 size=700x198 on=page.jpg
2026-12-01 10:39:27 UTC  CROP  P02 P02_c07.jpg scan_box=771,326,1341,475 size=700x183 on=page.jpg
2026-12-01 10:39:27 UTC  CROP  P02 P02_c08.jpg scan_box=1325,315,1667,467 size=700x311 on=page.jpg
2026-12-01 10:39:28 UTC  CROP  P04 P04_c02.jpg scan_box=771,486,1348,604 size=700x143 on=page.jpg
2026-12-01 10:39:28 UTC  CROP  P16 P16_c03.jpg scan_box=291,1130,617,1203 size=700x157
2026-12-01 10:39:31 UTC  CROP  P37 P37_c04.jpg scan_box=15,516,338,676 size=700x347 on=page.jpg
2026-12-01 10:39:32 UTC  CROP  P37 P37_c05.jpg scan_box=15,383,338,581 size=700x429 on=page.jpg
2026-12-01 10:40:56 UTC  READINGS  places=37 letters=59 seen_sha256=2c0029778158c19f4e84e551d6ebf5e1a1301fc1f20ccd46cef191cef57ccbc3
2026-12-01 10:41:56 UTC  CROP  P37 P37_c06.jpg scan_box=15,535,334,688 size=700x336 on=page.jpg
2026-12-01 10:42:46 UTC  CROP  P37 P37_c07.jpg scan_box=7,607,315,779 size=700x391 on=page.jpg
2026-12-01 10:43:55 UTC  APPLY  places=37 changed=16 page_sha256=d4ed849d3968eb259ffd098a104798e9e104a274da0aaf0f01408515e8aa99ac answers_sha256=8c0740c4ebb92df591989bd97e367781519bf9cb24e55a6e1469b876890101d5 unknown_commands=0
2026-12-01 10:43:56 UTC  DONE  all conditions hold
2026-12-01 10:44:18 UTC  APPLY  places=37 changed=16 page_sha256=a3e571b0e8a4b42d1a469b77293ea52b4d9e419216f8d0f2714efc391d1f08af answers_sha256=8c0740c4ebb92df591989bd97e367781519bf9cb24e55a6e1469b876890101d5 unknown_commands=0
2026-12-01 10:44:19 UTC  DONE  all conditions hold
2026-12-01 15:18:06 UTC  DONE  all conditions hold
```
