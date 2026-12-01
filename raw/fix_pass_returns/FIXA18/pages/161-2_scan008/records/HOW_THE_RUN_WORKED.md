# How the run worked: FIXA18_161-2_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA18_161-2_008

Page: cote 161-2, scan 8. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 45 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 44 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

45 places listed.

| by choice | places |
|---|---|
| a letter | 35 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| PLAIN | 2 |
| SKELETON | 1 |
| STROKE | 28 |

| confidence | places |
|---|---|
| high | 35 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:00:08 UTC  PLACES  places=45 pictures=5 his=0 placed_by_map=44
2026-12-01 11:00:29 UTC  CROP  P01 P01_c01.jpg scan_box=983,185,1193,251 size=700x220
2026-12-01 11:00:29 UTC  CROP  P01 P01_c02.jpg scan_box=233,272,714,341 size=700x100
2026-12-01 11:00:30 UTC  CROP  P01 P01_c03.jpg scan_box=609,494,770,563 size=700x300
2026-12-01 11:00:30 UTC  CROP  P01 P01_c04.jpg scan_box=1048,498,1170,565 size=700x384
2026-12-01 11:00:30 UTC  CROP  P01 P01_c05.jpg scan_box=1378,491,1567,566 size=700x278
2026-12-01 11:00:31 UTC  CROP  P02 P02_c01.jpg scan_box=293,639,421,710 size=700x388
2026-12-01 11:00:31 UTC  CROP  P03 P03_c01.jpg scan_box=566,642,876,706 size=700x145
2026-12-01 11:00:31 UTC  CROP  P04 P04_c01.jpg scan_box=1085,658,1150,708 size=700x538
2026-12-01 11:00:32 UTC  CROP  P05 P05_c01.jpg scan_box=1144,655,1235,709 size=700x415
2026-12-01 11:00:41 UTC  CROP  P06 P06_c01.jpg scan_box=292,734,779,807 size=700x105
2026-12-01 11:00:42 UTC  CROP  P07 P07_c01.jpg scan_box=1315,808,1489,868 size=700x241
2026-12-01 11:00:42 UTC  CROP  P08 P08_c01.jpg scan_box=1508,813,1548,860 size=596x700
2026-12-01 11:00:43 UTC  CROP  P10 P10_c01.jpg scan_box=310,885,594,951 size=700x163
2026-12-01 11:00:43 UTC  CROP  P10 P10_c02.jpg scan_box=300,958,738,1024 size=700x105
2026-12-01 11:00:43 UTC  CROP  P10 P10_c03.jpg scan_box=777,953,1274,1017 size=700x90
2026-12-01 11:00:44 UTC  CROP  P10 P10_c04.jpg scan_box=329,1023,640,1129 size=700x239
2026-12-01 11:00:44 UTC  CROP  P10 P10_c05.jpg scan_box=1089,1026,1599,1127 size=700x139
2026-12-01 11:01:17 UTC  CROP  P12 P12_c01.jpg scan_box=465,1281,537,1323 size=700x408
2026-12-01 11:01:17 UTC  CROP  P13 P13_c01.jpg scan_box=915,1257,1098,1326 size=700x264
2026-12-01 11:01:18 UTC  CROP  P14 P14_c01.jpg scan_box=1336,1247,1399,1336 size=496x700
2026-12-01 11:01:18 UTC  CROP  P15 P15_c01.jpg scan_box=1387,1235,1529,1284 size=700x242
2026-12-01 11:01:18 UTC  CROP  P17 P17_c01.jpg scan_box=1076,1341,1337,1414 size=700x196
2026-12-01 11:01:19 UTC  CROP  P18 P18_c01.jpg scan_box=720,1419,960,1472 size=700x155
2026-12-01 11:01:19 UTC  CROP  P19 P19_c01.jpg scan_box=1380,1427,1657,1491 size=700x162
2026-12-01 11:01:20 UTC  CROP  P21 P21_c01.jpg scan_box=770,1488,1170,1568 size=700x140
2026-12-01 11:01:20 UTC  CROP  P22 P22_c01.jpg scan_box=1200,1509,1395,1565 size=700x201
2026-12-01 11:01:20 UTC  CROP  P23 P23_c01.jpg scan_box=582,1583,644,1642 size=700x666
2026-12-01 11:01:21 UTC  CROP  P24 P24_c01.jpg scan_box=661,1579,726,1642 size=700x678
2026-12-01 11:01:39 UTC  CROP  P26 P26_c01.jpg scan_box=1357,1575,1605,1640 size=700x183
2026-12-01 11:01:40 UTC  CROP  P27 P27_c01.jpg scan_box=655,1650,879,1722 size=700x225
2026-12-01 11:01:40 UTC  CROP  P28 P28_c01.jpg scan_box=882,1664,1003,1704 size=700x231
2026-12-01 11:01:40 UTC  CROP  P29 P29_c01.jpg scan_box=1267,1628,1572,1707 size=700x181
2026-12-01 11:01:41 UTC  CROP  P30 P30_c01.jpg scan_box=1247,1708,1608,1828 size=700x233
2026-12-01 11:01:41 UTC  CROP  P31 P31_c01.jpg scan_box=581,1736,626,1790 size=583x700
2026-12-01 11:01:42 UTC  CROP  P32 P32_c01.jpg scan_box=584,1784,1047,1880 size=700x145
2026-12-01 11:01:51 UTC  CROP  P33 P33_c01.jpg scan_box=1268,1798,1667,1876 size=700x137
2026-12-01 11:01:52 UTC  CROP  P34 P34_c01.jpg scan_box=512,1896,585,1959 size=700x604
2026-12-01 11:01:52 UTC  CROP  P35 P35_c01.jpg scan_box=839,1887,1074,1955 size=700x203
2026-12-01 11:01:52 UTC  CROP  P36 P36_c01.jpg scan_box=1342,1891,1437,1958 size=700x494
2026-12-01 11:01:53 UTC  CROP  P38 P38_c01.jpg scan_box=857,1971,1143,2036 size=700x159
2026-12-01 11:01:53 UTC  CROP  P39 P39_c01.jpg scan_box=1183,1972,1231,2022 size=672x700
2026-12-01 11:01:54 UTC  CROP  P40 P40_c01.jpg scan_box=1366,1967,1668,2040 size=700x169
2026-12-01 11:01:54 UTC  CROP  P43 P43_c01.jpg scan_box=1024,2050,1393,2106 size=700x106
2026-12-01 11:01:54 UTC  CROP  P44 P44_c01.jpg scan_box=673,2129,943,2196 size=700x174
2026-12-01 11:02:24 UTC  READINGS  places=45 letters=75 seen_sha256=bfb39f7acceea35ae1e830b8684372585041c11a5738a9b208759398f1e41522
2026-12-01 11:02:34 UTC  CROP  P10 P10_c06.jpg scan_box=851,961,952,1018 size=700x395
2026-12-01 11:02:34 UTC  CROP  P10 P10_c07.jpg scan_box=1292,1081,1483,1125 size=700x161
2026-12-01 11:02:35 UTC  CROP  P40 P40_c02.jpg scan_box=1366,1988,1483,2032 size=700x263
2026-12-01 11:02:35 UTC  CROP  P30 P30_c02.jpg scan_box=1292,1711,1346,1763 size=700x674
2026-12-01 11:02:35 UTC  CROP  P01 P01_c06.jpg scan_box=939,258,1202,331 size=700x194
2026-12-01 11:03:21 UTC  APPLY  places=45 changed=13 page_sha256=df7bb3298891bac9e9a919f9bf2df27c33d0be09cbb3d76c8137a9bcae064354 answers_sha256=46912d64e8650e93b1dd511f69f48eec67a0323a744cbca045b06a939021105f unknown_commands=0
2026-12-01 11:03:28 UTC  CROP  P32 P32_c02.jpg scan_box=710,1794,851,1869 size=700x372
2026-12-01 11:03:29 UTC  CROP  P32 P32_c03.jpg scan_box=912,1800,1041,1867 size=700x364
2026-12-01 11:03:42 UTC  DONE  all conditions hold
2026-12-01 11:34:26 UTC  DONE  all conditions hold
2026-12-01 11:35:14 UTC  DONE  all conditions hold
```
