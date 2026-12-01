# How the run worked: FIXA64_83_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA64_83_068

Page: cote 83, scan 68. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 20 |

Flags (out/flags.tsv): 5.

## The log

```
2026-12-01 15:14:47 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=32
2026-12-01 15:15:44 UTC  CROP  P02 P02_c01.jpg scan_box=924,116,1078,195 size=700x359
2026-12-01 15:15:44 UTC  CROP  P03 P03_c01.jpg scan_box=1019,48,1220,130 size=700x286
2026-12-01 15:15:45 UTC  CROP  P04 P04_c01.jpg scan_box=1421,74,1680,180 size=700x286
2026-12-01 15:15:45 UTC  CROP  P05 P05_c01.jpg scan_box=946,165,1387,278 size=700x179
2026-12-01 15:15:45 UTC  CROP  P06 P06_c01.jpg scan_box=550,256,980,360 size=700x169
2026-12-01 15:15:45 UTC  CROP  P06 P06_c02.jpg scan_box=950,257,1352,339 size=700x143
2026-12-01 15:15:45 UTC  CROP  P07 P07_c01.jpg scan_box=1049,354,1663,434 size=700x91
2026-12-01 15:15:45 UTC  CROP  P08 P08_c01.jpg scan_box=561,626,750,716 size=700x333
2026-12-01 15:15:46 UTC  CROP  P08 P08_c02.jpg scan_box=962,614,1158,702 size=700x314
2026-12-01 15:15:46 UTC  CROP  P09 P09_c01.jpg scan_box=824,744,1255,805 size=700x99
2026-12-01 15:15:46 UTC  CROP  P10 P10_c01.jpg scan_box=1328,729,1491,809 size=700x344
2026-12-01 15:15:47 UTC  CROP  P15 P15_c01.jpg scan_box=344,1062,518,1134 size=700x290
2026-12-01 15:15:47 UTC  CROP  P16 P16_c01.jpg scan_box=1026,1021,1645,1092 size=700x80
2026-12-01 15:15:47 UTC  CROP  P18 P18_c01.jpg scan_box=748,1085,1001,1184 size=700x274
2026-12-01 15:15:47 UTC  CROP  P20 P20_c01.jpg scan_box=1498,1079,1615,1171 size=700x550
2026-12-01 15:15:47 UTC  CROP  P21 P21_c01.jpg scan_box=618,1322,1249,1421 size=700x110
2026-12-01 15:15:47 UTC  CROP  P22 P22_c01.jpg scan_box=588,1582,812,1687 size=700x328
2026-12-01 15:15:47 UTC  CROP  P22 P22_c02.jpg scan_box=822,1549,1375,1649 size=700x127
2026-12-01 15:15:48 UTC  CROP  P24 P24_c01.jpg scan_box=470,1689,641,1759 size=700x287
2026-12-01 15:15:48 UTC  CROP  P25 P25_c01.jpg scan_box=1025,1638,1109,1710 size=700x600
2026-12-01 15:15:48 UTC  CROP  P26 P26_c01.jpg scan_box=1379,1604,1495,1685 size=700x489
2026-12-01 15:15:48 UTC  CROP  P27 P27_c01.jpg scan_box=1191,1714,1370,1794 size=700x313
2026-12-01 15:15:49 UTC  CROP  P28 P28_c01.jpg scan_box=586,1932,1032,2058 size=700x198
2026-12-01 15:15:49 UTC  CROP  P28 P28_c02.jpg scan_box=1030,1914,1303,2009 size=700x244
2026-12-01 15:16:20 UTC  CROP  P29 P29_c01.jpg scan_box=342,2135,425,2221 size=676x700
2026-12-01 15:16:20 UTC  CROP  P30 P30_c01.jpg scan_box=619,2127,698,2196 size=700x611
2026-12-01 15:16:20 UTC  CROP  P31 P31_c01.jpg scan_box=722,2089,805,2178 size=653x700
2026-12-01 15:16:21 UTC  CROP  P32 P32_c01.jpg scan_box=811,2114,928,2181 size=700x401
2026-12-01 15:16:21 UTC  CROP  P33 P33_c01.jpg scan_box=976,2104,1079,2175 size=700x483
2026-12-01 15:16:21 UTC  CROP  P34 P34_c01.jpg scan_box=1071,2055,1198,2116 size=700x336
2026-12-01 15:16:21 UTC  CROP  P35 P35_c01.jpg scan_box=1094,2106,1179,2162 size=700x461
2026-12-01 15:16:22 UTC  CROP  P35 P35_c02.jpg scan_box=1179,2096,1291,2160 size=700x400
2026-12-01 15:16:22 UTC  CROP  P36 P36_c01.jpg scan_box=1343,2097,1476,2161 size=700x337
2026-12-01 15:16:22 UTC  CROP  P37 P37_c01.jpg scan_box=1477,2092,1561,2153 size=700x508
2026-12-01 15:16:22 UTC  CROP  P38 P38_c01.jpg scan_box=1564,2081,1659,2142 size=700x449
2026-12-01 15:16:22 UTC  CROP  P39 P39_c01.jpg scan_box=279,2218,792,2302 size=700x115
2026-12-01 15:16:22 UTC  CROP  P40 P40_c01.jpg scan_box=7,622,523,1170 size=659x700 on=page.jpg
2026-12-01 15:16:22 UTC  CROP  P40 P40_c02.jpg scan_box=15,886,388,1358 size=553x700 on=page.jpg
2026-12-01 15:16:22 UTC  CROP  P40 P40_c03.jpg scan_box=23,1645,244,1841 size=700x621 on=page.jpg
2026-12-01 15:16:59 UTC  CROP  P08 P08_c03.jpg scan_box=795,625,1046,693 size=700x190
2026-12-01 15:17:00 UTC  CROP  P16 P16_c02.jpg scan_box=982,1021,1158,1105 size=700x334
2026-12-01 15:17:00 UTC  CROP  P16 P16_c03.jpg scan_box=1449,982,1620,1082 size=700x409
2026-12-01 15:17:00 UTC  CROP  P17 P17_c01.jpg scan_box=267,1146,603,1237 size=700x190
2026-12-01 15:17:00 UTC  CROP  P21 P21_c02.jpg scan_box=618,1360,697,1422 size=700x549
2026-12-01 15:17:00 UTC  CROP  P21 P21_c03.jpg scan_box=865,1332,1015,1411 size=700x369
2026-12-01 15:17:00 UTC  CROP  P21 P21_c04.jpg scan_box=1072,1299,1249,1382 size=700x328
2026-12-01 15:17:00 UTC  CROP  P28 P28_c03.jpg scan_box=713,1935,1050,2047 size=700x233
2026-12-01 15:17:00 UTC  CROP  P40 P40_c04.jpg scan_box=227,571,595,1030 size=561x700 on=page.jpg
2026-12-01 15:17:43 UTC  READINGS  places=33 letters=65 seen_sha256=a7589f45ae1583b09fbcdfc571ab290f053d72341f37e4523b148658517c160b
2026-12-01 15:18:02 UTC  CROP  P05 P05_c02.jpg scan_box=1260,152,1392,222 size=700x371
2026-12-01 15:18:02 UTC  CROP  P07 P07_c02.jpg scan_box=1315,364,1389,409 size=700x426
2026-12-01 15:18:02 UTC  CROP  P08 P08_c04.jpg scan_box=561,637,644,704 size=700x565
2026-12-01 15:18:02 UTC  CROP  P18 P18_c02.jpg scan_box=748,1083,1001,1170 size=700x241
2026-12-01 15:18:02 UTC  CROP  P22 P22_c03.jpg scan_box=823,1577,942,1642 size=700x382
2026-12-01 15:18:02 UTC  CROP  P28 P28_c04.jpg scan_box=947,1928,1063,2001 size=700x441
2026-12-01 15:18:02 UTC  CROP  P40 P40_c05.jpg scan_box=59,782,356,1058 size=700x651 on=page.jpg
2026-12-01 15:18:02 UTC  CROP  P40 P40_c06.jpg scan_box=175,1050,372,1262 size=650x700 on=page.jpg
2026-12-01 15:18:15 UTC  CROP  P07 P07_c03.jpg scan_box=1256,358,1331,413 size=700x513
2026-12-01 15:18:15 UTC  CROP  P35 P35_c03.jpg scan_box=1084,2116,1168,2167 size=700x425
2026-12-01 15:18:16 UTC  CROP  P31 P31_c02.jpg scan_box=726,2084,811,2145 size=700x502
2026-12-01 15:18:16 UTC  CROP  P28 P28_c05.jpg scan_box=586,1990,675,2069 size=700x621
2026-12-01 15:19:49 UTC  APPLY  places=33 changed=9 page_sha256=b7269f7cc6607ceae32574a6e4c4a73cbd72547414581d6f7d3247c9ff366c29 answers_sha256=a4a4966d64b96722224f2ebe30fcde0e5d3bb917b156557f3fb3ed40c61f6c80 unknown_commands=0
2026-12-01 15:19:51 UTC  DONE  all conditions hold
2026-12-01 15:43:13 UTC  DONE  all conditions hold
2026-12-01 15:45:32 UTC  DONE  all conditions hold
```
