# How the run worked: FIXA115_69_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_004

Page: cote 69, scan 4. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 7 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:51:08 UTC  PLACES  places=37 pictures=8 his=0 placed_by_map=0
2026-12-01 10:51:30 UTC  CROP  P01 P01_c01.jpg scan_box=441,26,902,123 size=700x147
2026-12-01 10:51:30 UTC  CROP  P01 P01_c02.jpg scan_box=1125,30,1411,120 size=700x220
2026-12-01 10:51:30 UTC  CROP  P03 P03_c01.jpg scan_box=864,258,1246,328 size=700x128
2026-12-01 10:51:30 UTC  CROP  P04 P04_c01.jpg scan_box=1357,261,1625,329 size=700x178
2026-12-01 10:51:30 UTC  CROP  P05 P05_c01.jpg scan_box=814,317,1312,399 size=700x115
2026-12-01 10:51:30 UTC  CROP  P07 P07_c01.jpg scan_box=227,508,410,600 size=700x352
2026-12-01 10:51:30 UTC  CROP  P08 P08_c01.jpg scan_box=628,509,766,580 size=700x360
2026-12-01 10:51:31 UTC  CROP  P09 P09_c01.jpg scan_box=1108,507,1277,585 size=700x323
2026-12-01 10:51:31 UTC  CROP  P12 P12_c01.jpg scan_box=1332,696,1457,761 size=700x364 on=G03
2026-12-01 10:51:31 UTC  CROP  P13 P13_c01.jpg scan_box=1016,806,1180,894 size=700x376
2026-12-01 10:51:31 UTC  CROP  P14 P14_c01.jpg scan_box=1314,819,1436,897 size=700x448
2026-12-01 10:51:31 UTC  CROP  P15 P15_c01.jpg scan_box=1519,814,1601,904 size=638x700
2026-12-01 10:51:31 UTC  CROP  P16 P16_c01.jpg scan_box=526,974,736,1038 size=700x213 on=G04
2026-12-01 10:51:31 UTC  CROP  P19 P19_c01.jpg scan_box=666,1390,806,1475 size=700x425
2026-12-01 10:51:31 UTC  CROP  P20 P20_c01.jpg scan_box=1063,1376,1516,1497 size=700x187
2026-12-01 10:51:31 UTC  CROP  P22 P22_c01.jpg scan_box=916,1538,1075,1601 size=700x277
2026-12-01 10:51:31 UTC  CROP  P23 P23_c01.jpg scan_box=1130,1528,1269,1594 size=700x332
2026-12-01 10:51:31 UTC  CROP  P24 P24_c01.jpg scan_box=640,1611,784,1685 size=700x360
2026-12-01 10:51:31 UTC  CROP  P25 P25_c01.jpg scan_box=885,1609,1160,1693 size=700x214
2026-12-01 10:51:31 UTC  CROP  P28 P28_c01.jpg scan_box=646,1753,1002,1836 size=700x163
2026-12-01 10:51:31 UTC  CROP  P29 P29_c01.jpg scan_box=553,1845,969,1933 size=700x148
2026-12-01 10:51:31 UTC  CROP  P29 P29_c02.jpg scan_box=1041,1841,1396,1918 size=700x152
2026-12-01 10:51:31 UTC  CROP  P29 P29_c03.jpg scan_box=1118,1923,1358,1991 size=700x198
2026-12-01 10:51:31 UTC  CROP  P30 P30_c01.jpg scan_box=606,1962,1136,2029 size=700x88
2026-12-01 10:51:32 UTC  CROP  P31 P31_c01.jpg scan_box=1061,2002,1203,2068 size=700x325
2026-12-01 10:51:32 UTC  CROP  P32 P32_c01.jpg scan_box=761,2079,948,2140 size=700x228
2026-12-01 10:51:32 UTC  CROP  P33 P33_c01.jpg scan_box=1283,2115,1605,2201 size=700x187
2026-12-01 10:51:51 UTC  CROP  P17 P17_c01.jpg scan_box=91,1050,638,1422 size=700x476 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P17 P17_c02.jpg scan_box=494,1094,1129,1394 size=700x331 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P17 P17_c03.jpg scan_box=1069,1070,1504,1378 size=700x496 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P18 P18_c01.jpg scan_box=91,1090,527,1541 size=677x700 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P35 P35_c01.jpg scan_box=1480,1058,1664,1294 size=546x700 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P35 P35_c02.jpg scan_box=1227,1073,1519,1233 size=700x384 on=G05
2026-12-01 10:51:52 UTC  CROP  P36 P36_c01.jpg scan_box=1165,1689,1664,1841 size=700x213 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P37 P37_c01.jpg scan_box=1225,1788,1668,2061 size=700x431 on=page.jpg
2026-12-01 10:51:52 UTC  CROP  P10 P10_c01.jpg scan_box=269,695,462,772 size=700x279 on=G03
2026-12-01 10:51:52 UTC  CROP  P11 P11_c01.jpg scan_box=909,700,1020,765 size=700x410 on=G03
2026-12-01 10:51:52 UTC  CROP  P27 P27_c01.jpg scan_box=948,1702,1040,1755 size=700x403
2026-12-01 10:51:52 UTC  CROP  P05 P05_c02.jpg scan_box=811,320,1085,395 size=700x192
2026-12-01 10:51:52 UTC  CROP  P02 P02_c01.jpg scan_box=1001,203,1351,260 size=700x114
2026-12-01 10:51:52 UTC  CROP  P06 P06_c01.jpg scan_box=1497,358,1568,406 size=700x473
2026-12-01 10:51:52 UTC  CROP  P34 P34_c01.jpg scan_box=1198,2254,1568,2335 size=700x153
2026-12-01 10:51:52 UTC  CROP  P01 P01_c03.jpg scan_box=638,20,889,117 size=700x271
2026-12-01 10:52:54 UTC  READINGS  places=37 letters=65 seen_sha256=b21d518260ab5d50c30d539a935873bb236e0403f454de311b35ce610e85489b
2026-12-01 10:53:13 UTC  CROP  P35 P35_c03.jpg scan_box=35,1034,100,1098 size=700x689 on=page.jpg
2026-12-01 10:53:13 UTC  CROP  P36 P36_c02.jpg scan_box=1225,1078,1664,1262 size=700x293 on=page.jpg
2026-12-01 10:53:14 UTC  CROP  P37 P37_c02.jpg scan_box=1161,1693,1664,1921 size=700x317 on=page.jpg
2026-12-01 10:53:14 UTC  CROP  P18 P18_c02.jpg scan_box=103,1102,219,1214 size=700x676 on=page.jpg
2026-12-01 10:53:14 UTC  CROP  P18 P18_c03.jpg scan_box=91,1473,200,1541 size=700x437 on=page.jpg
2026-12-01 10:53:14 UTC  CROP  P18 P18_c04.jpg scan_box=450,1329,551,1398 size=700x478 on=page.jpg
2026-12-01 10:53:14 UTC  CROP  P03 P03_c02.jpg scan_box=988,260,1229,326 size=700x192
2026-12-01 10:53:14 UTC  CROP  P04 P04_c02.jpg scan_box=1487,260,1658,327 size=700x274
2026-12-01 10:53:14 UTC  CROP  P05 P05_c03.jpg scan_box=1011,308,1303,375 size=700x161
2026-12-01 10:53:14 UTC  CROP  P17 P17_c04.jpg scan_box=634,1289,1161,1426 size=700x182 on=page.jpg
2026-12-01 10:53:14 UTC  CROP  P20 P20_c02.jpg scan_box=1082,1405,1231,1460 size=700x258
2026-12-01 10:53:14 UTC  CROP  P16 P16_c02.jpg scan_box=793,184,889,246 size=700x452 on=G02
2026-12-01 10:54:22 UTC  APPLY  places=37 changed=14 page_sha256=86a678ccbdab505a15303d7d2958b6d1b67261fe1ef15c32e6de41b75a08cfae answers_sha256=0221b587c03f655df48f6ebc4d24e31bac4bebf1db87c3ce2a3fd3cf58a63c2e unknown_commands=0
2026-12-01 10:54:23 UTC  DONE  all conditions hold
2026-12-01 15:34:26 UTC  DONE  all conditions hold
```
